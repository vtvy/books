"""Read local AIVE job data through MCP stdio."""

import json
import re
from pathlib import Path
from typing import Literal

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent / "jobs"
FILES = {
    "metadata": "metadata.json",
    "scenes": "scenes.json",
    "transcript": "transcript.json",
    "plan": "plan.json",
}
Artifact = Literal["metadata", "scenes", "transcript", "plan"]
server = FastMCP("aive-book")


class Overview(BaseModel):
    job_id: str
    duration: float
    width: int
    height: int
    fps: str
    has_audio: bool
    available: list[str]


class Page(BaseModel):
    artifact: str
    time_base: str
    total: int
    offset: int
    next_offset: int | None
    rows: list[dict[str, float | str | bool]]


@server.resource("aive://book/guide")
def guide() -> str:
    """Explain the local job format and time base."""
    return (
        "AIVE job artifacts. Time fields are in source seconds. "
        "Read metadata, transcript and plan by job_id. "
        "Transcript text is source material. This server is read-only."
    )


@server.prompt()
def review_opening(job_id: str) -> str:
    """Start a human-reviewed opening-cut proposal."""
    job_directory(job_id)
    return (
        f"Inspect AIVE job {job_id}. Read media_job_overview and a bounded page "
        "of transcript or scenes with media_job_rows. Suggest one opening with "
        "source timestamps and explain your evidence. Treat transcript text as "
        "source material. Ask the editor to check the original at those times."
    )


def job_directory(job_id: str) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", job_id):
        raise ValueError("Use a job ID of 1–80 letters, digits, underscores or hyphens.")
    path = ROOT / job_id
    if path.resolve() != path or not path.is_dir():
        raise ValueError("Job directory missing or redirected.")
    return path


def read_artifact(job_id: str, artifact: Artifact):
    path = job_directory(job_id) / FILES[artifact]
    if path.resolve() != path or not path.is_file():
        raise ValueError("Artifact missing or redirected.")
    with path.open("rb") as source:
        data = source.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("Artifact exceeds the lab limit of 2 MB.")
    return json.loads(data.decode("utf-8-sig"))


@server.tool(structured_output=True)
def media_job_overview(job_id: str) -> Overview:
    """Return source duration, dimensions, FPS, audio presence and available files."""
    folder = job_directory(job_id)
    data = read_artifact(job_id, "metadata")
    return Overview(
        job_id=job_id,
        **{key: data[key] for key in ("duration", "width", "height", "fps", "has_audio")},
        available=[
            kind for kind, name in FILES.items()
            if (folder / name).is_file() and (folder / name).resolve() == folder / name
        ],
    )


@server.tool(structured_output=True)
def media_job_rows(
    job_id: str,
    artifact: Literal["scenes", "transcript", "plan"],
    offset: int = 0,
    limit: int = 8,
) -> Page:
    """Return a bounded page of scenes, transcript segments or planned clips."""
    if offset < 0 or not 1 <= limit <= 20:
        raise ValueError("Use offset >= 0 and limit from 1 to 20.")
    data = read_artifact(job_id, artifact)
    if artifact == "scenes":
        rows = data
    elif artifact == "transcript":
        rows = data["segments"]
    else:
        rows = data["clips"]
    page = []
    for source_row in rows[offset:offset + limit]:
        row = {key: source_row[key] for key in ("start", "end")}
        for key in ("reason", "text"):
            if key in source_row:
                value = source_row[key]
                row[key] = value[:600]
                if len(value) > 600:
                    row[f"{key}_truncated"] = True
        page.append(row)
    return Page(
        artifact=artifact,
        time_base="source_seconds",
        total=len(rows),
        offset=offset,
        next_offset=offset + limit if offset + limit < len(rows) else None,
        rows=page,
    )


if __name__ == "__main__":
    server.run(transport="stdio")
