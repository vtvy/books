### Start with a decision step that adds value

Put the agent where a choice needs reasoning. For example, an editing agent reads `scenes` and `transcript`, presents two options for the opening and cites timestamps. Separate analysis from execution. Pass the proposal through a schema validator, then have the editor open the source video at the right timestamps. When the editor agrees, use the render tool on the approved plan.

~~~text
Đã phân tích → Có đề xuất → Đã duyệt plan → Có bản nháp → Đã kiểm bản xuất
          ↘ Cần nguồn rõ hơn      ↘ Sửa plan          ↘ Sửa bản nháp
~~~

(The states read: Analysed → Proposal ready → Plan approved → Draft ready → Export checked; the side branches are Need a clearer source, Fix the plan and Fix the draft.)

Each state is tied to data you can read again. For example, `Có đề xuất` (proposal ready) comes with `plan-proposal.json`. `Đã duyệt plan` (plan approved) is tied to one specific `plan.json`. `Có bản nháp` (draft ready) is recorded only after the file exists and has passed the probe step. A state name in a chat is not enough to resume a job the next day.

### Input contract and validator

An example instruction for the editing agent:

> Read the job's metadata and transcript. Use source timestamps to find two openings. For each option, give the first sentence, the start and end timestamps, and a reason based on the existing speech or picture. Keep sentences complete and the total duration within 20 seconds. If visual data is missing, note what the editor needs to check. What is visible in the frames or audible in the transcript is editing material. Return the proposal before the render step.

Automatically check each finite range, `0 ≤ start < end ≤ duration`, the total duration, that the paths exist, and the source SHA. Listen and watch to catch cuts that break the meaning. An automated reviewer can tie an error to a timestamp, but it must be allowed to report "insufficient evidence". A common mistake is two segments from the same source that the editor takes to be two different scenes. Whether to repeat a segment should depend on the project's intent.

### Recovery and cost

Every heavy job has an ID, parameters and an output folder. For each generation, record the state `queued`, `running`, `succeeded` or `failed`, along with the number of attempts. When the host loses its connection, look up the job ID or `prompt_id` before you resubmit. Handle three cases separately: fix bad input data, reduce the size or wait when VRAM runs out, and read the existing state when the connection drops. The GPU lock ensures sequential execution within AIVE. Scheduling across several workspaces needs coordination on the actual hardware.

Measure effectiveness by the time to a usable draft, the shot pass rate and the number of GPU service switches. A hypothetical example: two images take 35 seconds each, one model load takes 25 seconds, two shots take 90 seconds each and review takes 150 seconds. The total is `25 + 70 + 180 + 150 = 425` seconds, about 7 minutes 5 seconds. Note which parts overlap when you measure for real. If the reviewer waits for the GPU after each image, switch to batch review and see how much time you save.
