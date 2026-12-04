import sys

import torch
from diffusers import AutoPipelineForText2Image

NEGATIVE_HINT = ", no people, no faces, no text, no logos, no watermark"


def main():
    prompt = sys.argv[1] + NEGATIVE_HINT
    out = sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    torch.set_num_threads(max(1, torch.get_num_threads()))
    pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
    pipe.set_progress_bar_config(disable=True)
    img = pipe(prompt=prompt, num_inference_steps=2, guidance_scale=0.0, width=768, height=512, generator=torch.Generator().manual_seed(seed)).images[0]
    img.save(out)
    print(out)


if __name__ == "__main__":
    main()
