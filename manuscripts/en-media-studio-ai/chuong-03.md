### From shot brief to master image

A still image can serve as a cover, a storyboard and a reference frame for video. Choose one base composition, then keep its identifying features when you edit. This exercise uses an orange cat with a small white chest patch, a pond bank in the lower half and afternoon light from the left. For vertical video, leave space at the top and bottom for text, and check it on a phone. List the details to lock from the approved image. A seed helps comparison within the same configuration. To reproduce a result, also record the model, workflow, resolution, steps and runtime environment.

~~~powershell
$project = 'buoi-chieu-ben-ao'
$imagePrompt = 'Vertical watercolor frame, one orange cat with a small white chest patch on a village pond bank, warm golden light from the left, dark reeds, peaceful, open space above the cat, no text'
.\Run.cmd image --project $project --model flux-klein --prompt $imagePrompt --width 576 --height 1024 --seed 7
.\Run.cmd image --project $project --model flux-klein --prompt $imagePrompt --width 576 --height 1024 --seed 18
~~~

The two commands keep the prompt and change the seed. Reject images with obvious faults such as two cats, a missing white patch, a subject pressed against the edge or random text in the scene. On the third attempt, change only a variable you have a clear hypothesis about. For example, add "cat occupying the middle-third of the frame" if the cat is too small. `flux-klein` is an existing preset key that points to the FLUX.2 Klein 4B weights in the ComfyUI deployment. The ComfyUI documentation describes the image generation and editing flow. The Black Forest Labs model card lists Apache 2.0 for this 4B version. When you switch variants, check the matching model card and the downloaded file again. [FLUX.2 Klein in ComfyUI](https://docs.comfy.org/tutorials/flux/flux-2-klein) · [FLUX.2 Klein 4B model card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)

To keep the composition but change the background, feed the exact approved image into `edit-image`. Replace `cover-base.png` with the file you copied from the CLI output. For the SDXL family, the CLI has `--negative` and `--strength` to configure img2img. Distilled FLUX takes the main instruction, with the reference image in the edit flow.

~~~powershell
$base = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\cover-base.png'
.\Run.cmd edit-image --project $project --model flux-klein --input $base --prompt 'Keep the exact cat markings and position. Change only the sky to soft lavender dusk.' --width 576 --height 1024
.\Run.cmd review-image --input $base --brief 'One orange cat with white chest, room above subject, no accidental text'
~~~

A local review may need a switch from ComfyUI to the LLM. Finish the image batch and check the queue first. Save the machine's comments as suggestions, then open the image at 100% and look at the eyes, ears, paws, shadow edges and background. Shrink the image to icon size to check the composition. If editing one area changes the cat's colour or pose, note the new area and go back to the master to try again.

### Vertical cover and horizontal thumbnail

Keep the vertical cover for the teaser. For the horizontal thumbnail, use a backdrop with the subject on the right and empty space on the left. The `thumbnail` CLI adds the Vietnamese title after generating the background. Check the font and diacritics of the 1280×720 version by eye.

~~~powershell
.\Run.cmd thumbnail --project $project --model flux-klein --prompt 'Wide watercolor, orange cat at right beside a pond, dark open sky at left for a title, no writing' --title 'CHIỀU BÊN AO'
~~~

**Exercise.** Choose two images from the same brief and write your reasons for the composition and consistency scores. Add the title and export a vertical and a horizontal version. If the text loses its diacritics, fix the text overlay step or the font in the editor. If fake text remains in the background image, fix the image before you add the title.
