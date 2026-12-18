### A brief clear enough to delegate

Start with one viewer and one action or feeling. For the teaser *An Afternoon by the Pond* (*Một buổi chiều bên ao*), the viewer is scrolling on a phone and has 15 seconds. They need to see a cat by a pond and feel the slow rhythm of the afternoon. The deliverables are a vertical video, a cover image, a separate subtitle file and a source record. When a brief says "beautiful, emotional film", an agent can generate many assets but has no basis for choosing one.

The brief below is an internal template. `max_motion_variants` is a limit chosen by the person doing the exercise. The number of image attempts and video attempts can differ because their time costs differ.

~~~json
{
  "project_id": "buoi-chieu-ben-ao",
  "audience": "Người xem tiếng Việt trên điện thoại",
  "message": "Một khoảnh khắc bình yên bên ao làng",
  "delivery": {
    "duration_seconds": 15,
    "width": 1080,
    "height": 1920,
    "fps": 24,
    "files": ["teaser-v1.mp4", "cover-v1.png", "teaser-vi.srt"]
  },
  "must_keep": ["Một mèo cam", "Màu chiều ấm", "Giọng đọc nghe rõ"],
  "max_image_variants": 3,
  "max_motion_variants": 2
}
~~~

(The Vietnamese values are project data. `audience` is "Vietnamese viewers on a phone", `message` is "A peaceful moment by a village pond", and `must_keep` lists "One orange cat", "Warm afternoon colours" and "Clearly audible voice-over".)

Turn each item into a criterion you can see or hear. "One orange cat" means watching the shots to count subjects and comparing the fur colour between the start and the end. "Clearly audible voice-over" means playing the export on a phone speaker and asking someone who has not read the script to write down the line. "15 seconds" is checked with FFprobe and the timeline. A draft can pass the technical checks and still need fixing because the line comes in too late or the cover is hard to read.

### Assign decisions by type of work

A fixed workflow does repetitive work well. For example, use the same preset to make a 540×960 preview of each clip. An agent is useful when a choice depends on context. For example, it can read two transcript passages and explain which one stands on its own when taken out of the interview. The editing software and the encoder handle the deterministic transformations.

~~~text
Brief → shot list / đề xuất dựng → người dựng duyệt
                                     ↓
Nguồn thu hoặc sinh cục bộ → kiểm tra tài sản → ghép timeline
                                                       ↓
                                      bản nháp → duyệt → bàn giao
~~~

(The diagram reads: brief → shot list / edit proposal → editor approves; captured or locally generated sources → asset check → timeline assembly; draft → review → handover.)

One model can write the brief, compare images and reread the timeline in three separate passes. Each pass needs clear inputs and a clear role. The editing pass only proposes. The review pass only points out errors and the timestamps that prove them. If a single LLM call already produces a good proposal and the editor fixes it quickly, a one-pass workflow is enough.

**Exercise.** Write a brief for a video you actually want to make. Decide in advance on three faults that would make you reject a draft. If the answer depends on taste, add examples that pass and examples that do not.
