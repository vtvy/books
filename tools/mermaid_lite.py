"""Dựng một tập con của cú pháp flowchart mermaid thành SVG tĩnh, không cần trình duyệt.

Hỗ trợ:
  flowchart LR | RL | TD | TB   (hoặc graph ...)
  nút  A[chữ]  A(chữ)  A([chữ])  A[(chữ)]  A{chữ}  A{{chữ}}   — xuống dòng bằng <br>
  cạnh A --> B   A -.-> B   A ==> B   A -->|nhãn| B   A -- nhãn --> B   và chuỗi A --> B --> C
  %% alt: mô tả cho người đọc bằng trình đọc màn hình (bắt buộc)
Các dòng khác (classDef, style, %% ghi chú) được bỏ qua.
"""
import re
from html import escape

SURFACE, INK, MUTED = "#fffefa", "#24233a", "#524e63"
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, 'Noto Sans', sans-serif"
SHAPES = [("([", "])", "stadium"), ("[(", ")]", "cylinder"), ("{{", "}}", "hexagon"),
          ("[", "]", "box"), ("(", ")", "round"), ("{", "}", "diamond")]
NODE = r"([A-Za-z_][\w]*)(\(\[.*?\]\)|\[\(.*?\)\]|\{\{.*?\}\}|\[.*?\]|\(.*?\)|\{.*?\})?"
ARROW = r"\s*(-->|-\.->|==>|--\s*[^-|>][^>]*?\s*-->)\s*(?:\|([^|]*)\|)?\s*"


def text_width(line, size=14):
    wide = sum(1 for ch in line if ch.isupper() or ch in "mwMW@%")
    return (len(line) - wide) * size * 0.56 + wide * size * 0.72


def parse(source):
    lines = [line.strip() for line in source.strip().splitlines()]
    alt, direction = None, "TD"
    nodes, order, edges = {}, [], []

    def node(token, shape_text):
        if token not in nodes:
            nodes[token] = {"label": token, "shape": "box"}
            order.append(token)
        if shape_text:
            for start, end, shape in SHAPES:
                if shape_text.startswith(start) and shape_text.endswith(end):
                    label = shape_text[len(start):-len(end)].strip().strip('"')
                    nodes[token].update(label=label, shape=shape)
                    break
        return token

    for line in lines:
        if not line:
            continue
        if line.startswith("%%"):
            match = re.match(r"%%\s*alt:\s*(.+)", line)
            if match:
                alt = match[1].strip()
            continue
        header = re.match(r"(?:flowchart|graph)\s+(LR|RL|TD|TB)\b", line)
        if header:
            direction = header[1]
            continue
        if re.match(r"(classDef|class|style|linkStyle|subgraph|end)\b", line):
            continue
        position, previous = 0, None
        while position < len(line):
            match = re.compile(NODE).match(line, position)
            if not match:
                raise ValueError(f"mermaid: không đọc được '{line[position:]}'")
            current = node(match[1], match[2])
            if previous is not None:
                edges.append({"from": previous[0], "to": current, "style": previous[1], "label": previous[2]})
            position = match.end()
            arrow = re.compile(ARROW).match(line, position)
            if not arrow:
                break
            kind = arrow[1]
            label = arrow[2]
            if kind.startswith("--") and kind not in ("-->",):
                label = kind[2:-3].strip()
                kind = "-->"
            style = {"-->": "solid", "-.->": "dotted", "==>": "thick"}[kind]
            previous = (current, style, (label or "").strip() or None)
            position = arrow.end()
    if not alt:
        raise ValueError("mermaid: thiếu dòng '%% alt: ...'")
    return direction, nodes, order, edges, alt


def layout(nodes, order, edges):
    index = {name: i for i, name in enumerate(order)}
    back = set()
    state = {}

    def visit(name):
        state[name] = 1
        for edge_id, edge in enumerate(edges):
            if edge["from"] != name:
                continue
            target = edge["to"]
            if state.get(target) == 1:
                back.add(edge_id)
            elif target not in state:
                visit(target)
        state[name] = 2

    for name in order:
        if name not in state:
            visit(name)
    forward = [e for i, e in enumerate(edges) if i not in back]
    rank = {name: 0 for name in order}
    for _ in range(len(order)):
        changed = False
        for edge in forward:
            if rank[edge["to"]] < rank[edge["from"]] + 1:
                rank[edge["to"]] = rank[edge["from"]] + 1
                changed = True
        if not changed:
            break
    layers = {}
    for name in order:
        layers.setdefault(rank[name], []).append(name)
    chains, links = {}, []
    for edge_id, edge in enumerate(edges):
        if edge_id in back:
            continue
        a, b = edge["from"], edge["to"]
        steps = [a]
        for r in range(rank[a] + 1, rank[b]):
            virtual = f"__v{edge_id}_{r}"
            layers[r].append(virtual)
            index[virtual] = index[a] + 0.5
            steps.append(virtual)
        steps.append(b)
        chains[edge_id] = steps[1:-1]
        links += list(zip(steps, steps[1:]))
    for _ in range(6):
        for r in sorted(layers)[1:]:
            above = layers[r - 1]
            parents = {name: [above.index(x) for x, y in links if y == name and x in above] for name in layers[r]}
            layers[r].sort(key=lambda n: (sum(parents[n]) / len(parents[n]) if parents[n] else index[n], index[n]))
    return rank, layers, back, chains


def node_size(node):
    lines = node["label"].split("<br>")
    width = max(text_width(line) for line in lines) + 32
    height = 22 * len(lines) + 20
    if node["shape"] == "diamond":
        width, height = width * 1.35 + 10, height * 1.5 + 6
    elif node["shape"] == "hexagon":
        width += 30
    elif node["shape"] == "cylinder":
        height += 12
    return max(width, 72), max(height, 42)


def render(source, title_suffix=""):
    direction, nodes, order, edges, alt = parse(source)
    rank, layers, back, chains = layout(nodes, order, edges)
    horizontal = direction in ("LR", "RL")
    sizes = {name: node_size(nodes[name]) for name in order}
    for virtual in (v for vs in chains.values() for v in vs):
        sizes[virtual] = (0, 14) if horizontal else (14, 0)
    gap_rank, gap_cross, margin = (70, 28, 28) if horizontal else (58, 36, 28)
    ranks = sorted(layers)
    depth = [max((sizes[n][0] if horizontal else sizes[n][1]) for n in layers[r]) for r in ranks]
    spans = [sum((sizes[n][1] if horizontal else sizes[n][0]) for n in layers[r]) + gap_cross * (len(layers[r]) - 1) for r in ranks]
    cross_total = max(spans)
    loop_room = 46 if back else 0
    pos = {}
    along = margin
    for r, d, span in zip(ranks, depth, spans):
        cross = margin + (cross_total - span) / 2
        for name in layers[r]:
            w, h = sizes[name]
            if horizontal:
                pos[name] = (along + d / 2, cross + h / 2)
                cross += h + gap_cross
            else:
                pos[name] = (cross + w / 2, along + d / 2)
                cross += w + gap_cross
        along += d + gap_rank
    along_total = along - gap_rank + margin
    if horizontal:
        width, height = along_total, cross_total + 2 * margin + loop_room
    else:
        width, height = cross_total + 2 * margin + loop_room, along_total
    if direction in ("RL",):
        pos = {n: (width - x, y) for n, (x, y) in pos.items()}
    parts = []
    extent = [width, height]

    def boundary(name, toward):
        (x, y), (w, h) = pos[name], sizes[name]
        dx, dy = toward[0] - x, toward[1] - y
        if dx == 0 and dy == 0:
            return x, y
        if nodes[name]["shape"] == "diamond":
            t = 1 / (abs(dx) / (w / 2) + abs(dy) / (h / 2))
        else:
            t = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
        return x + dx * t, y + dy * t

    def label_box(x, y, text):
        w = text_width(text, 12) + 12
        extent[0] = max(extent[0], x + w / 2 + 10)
        extent[1] = max(extent[1], y + 20)
        parts.append(f'<rect x="{x - w / 2:.1f}" y="{y - 10:.1f}" width="{w:.1f}" height="20" rx="4" fill="{SURFACE}"/>')
        parts.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="12" fill="{MUTED}" text-anchor="middle">{escape(text)}</text>')

    for edge_id, edge in enumerate(edges):
        a, b = edge["from"], edge["to"]
        color = S2 if edge["style"] == "thick" else MUTED
        stroke = {"solid": 'stroke-width="1.6"', "dotted": 'stroke-width="1.6" stroke-dasharray="5 4"', "thick": 'stroke-width="3"'}[edge["style"]]
        marker = "mm-arrow-orange" if edge["style"] == "thick" else "mm-arrow"
        if edge_id in back or a == b:
            (ax, ay), (aw, ah) = pos[a], sizes[a]
            (bx, by), (bw, bh) = pos[b], sizes[b]
            if horizontal:
                low = max(pos[n][1] + sizes[n][1] / 2 for n in order) + 30
                path = f"M{ax:.1f},{ay + ah / 2:.1f} C{ax:.1f},{low:.1f} {bx:.1f},{low:.1f} {bx:.1f},{by + bh / 2 + 2:.1f}"
                mid = ((ax + bx) / 2, low - 8)
            else:
                side = max(pos[n][0] + sizes[n][0] / 2 for n in order) + 34
                path = f"M{ax + aw / 2:.1f},{ay:.1f} C{side:.1f},{ay:.1f} {side:.1f},{by:.1f} {bx + bw / 2 + 2:.1f},{by:.1f}"
                mid = (side - 10, (ay + by) / 2)
        else:
            via = [pos[v] for v in chains.get(edge_id, [])]
            start = boundary(a, via[0] if via else pos[b])
            end = boundary(b, via[-1] if via else pos[a])
            points = [start, *via, end]
            path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
            if via:
                mid = via[len(via) // 2]
            else:
                mid = ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
        parts.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-linejoin="round" {stroke} marker-end="url(#{marker})"/>')
        if edge["label"]:
            edge["_mid"] = mid
    for name in order:
        (x, y), (w, h) = pos[name], sizes[name]
        shape = nodes[name]["shape"]
        if shape == "diamond":
            parts.append(f'<polygon points="{x:.1f},{y - h / 2:.1f} {x + w / 2:.1f},{y:.1f} {x:.1f},{y + h / 2:.1f} {x - w / 2:.1f},{y:.1f}" '
                         f'fill="#fdeee4" stroke="{S2}" stroke-width="1.5"/>')
        elif shape == "hexagon":
            k = 15
            parts.append(f'<polygon points="{x - w / 2:.1f},{y:.1f} {x - w / 2 + k:.1f},{y - h / 2:.1f} {x + w / 2 - k:.1f},{y - h / 2:.1f} '
                         f'{x + w / 2:.1f},{y:.1f} {x + w / 2 - k:.1f},{y + h / 2:.1f} {x - w / 2 + k:.1f},{y + h / 2:.1f}" '
                         f'fill="#fdeee4" stroke="{S2}" stroke-width="1.5"/>')
        elif shape == "cylinder":
            top, bottom, ry = y - h / 2 + 7, y + h / 2 - 7, 7
            parts.append(f'<path d="M{x - w / 2:.1f},{top:.1f} L{x - w / 2:.1f},{bottom:.1f} A{w / 2:.1f},{ry} 0 0 0 {x + w / 2:.1f},{bottom:.1f} '
                         f'L{x + w / 2:.1f},{top:.1f} A{w / 2:.1f},{ry} 0 0 0 {x - w / 2:.1f},{top:.1f} Z" fill="#eef4fc" stroke="{S1}" stroke-width="1.5"/>')
            parts.append(f'<path d="M{x - w / 2:.1f},{top:.1f} A{w / 2:.1f},{ry} 0 0 0 {x + w / 2:.1f},{top:.1f}" fill="none" stroke="{S1}" stroke-width="1.5"/>')
        else:
            radius = h / 2 if shape == "stadium" else 12 if shape == "round" else 5
            fill, stroke = ("#e3f6f1", S3) if shape == "stadium" else ("#eef4fc", S1)
            parts.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{radius:.1f}" '
                         f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        lines = nodes[name]["label"].split("<br>")
        top = y - (len(lines) - 1) * 11 + 5
        for i, line in enumerate(lines):
            parts.append(f'<text x="{x:.1f}" y="{top + i * 22:.1f}" font-size="14" fill="{INK}" text-anchor="middle">{escape(line)}</text>')
    for edge in edges:
        if edge.get("_mid"):
            label_box(*edge["_mid"], edge["label"])
    width, height = extent
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" '
            f'role="img" font-family="{FONT}">\n<title>{escape(alt)}</title>\n<defs>'
            f'<marker id="mm-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker>'
            f'<marker id="mm-arrow-orange" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{S2}"/></marker>'
            f'</defs>\n<rect width="{width:.0f}" height="{height:.0f}" fill="{SURFACE}"/>\n')
    return head + "\n".join(parts) + "\n</svg>\n", alt
