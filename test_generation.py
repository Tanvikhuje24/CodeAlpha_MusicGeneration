
import torch
import soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration

MODEL_ID = "facebook/musicgen-small"

print("Loading MusicGen...")

processor = AutoProcessor.from_pretrained(MODEL_ID)

model = MusicgenForConditionalGeneration.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16,
    low_cpu_mem_usage=True
).to("cuda")

prompt = "Happy upbeat instrumental music with piano, guitar and soft drums"

print("Generating music...")

inputs = processor(
    text=[prompt],
    padding=True,
    return_tensors="pt"
).to("cuda")

with torch.inference_mode():
    audio_values = model.generate(
        **inputs,
        max_new_tokens=128,
        do_sample=True,
        guidance_scale=3.0
    )

audio = audio_values[0].float().cpu().numpy().T
sampling_rate = model.config.audio_encoder.sampling_rate

sf.write("musicgen_test.wav", audio, sampling_rate)

print("Music generated successfully!")
print("Saved as: musicgen_test.wav")
print("GPU memory used:", round(
    torch.cuda.max_memory_allocated() / 1024**3, 2
), "GB")
