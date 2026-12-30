
import torch
import soundfile as sf
import io

MODEL_ID = "facebook/musicgen-small"


def load_musicgen():
    """Load the pretrained MusicGen model."""

    processor = __import__(
        "transformers"
    ).AutoProcessor.from_pretrained(MODEL_ID)

    from transformers import MusicgenForConditionalGeneration

    device = "cuda" if torch.cuda.is_available() else "cpu"

    dtype = torch.float16 if device == "cuda" else torch.float32

    model = MusicgenForConditionalGeneration.from_pretrained(
        MODEL_ID,
        torch_dtype=dtype,
        low_cpu_mem_usage=True
    )

    model = model.to(device)
    model.eval()

    return processor, model, device


def generate_music(prompt, duration, processor, model, device):
    """Generate music using pretrained MusicGen."""

    inputs = processor(
        text=[prompt],
        padding=True,
        return_tensors="pt"
    ).to(device)

    # MusicGen generates approximately 50 audio tokens per second.
    max_tokens = int(duration * 50)

    with torch.inference_mode():
        audio_values = model.generate(
            **inputs,
            max_new_tokens=max_tokens,
            do_sample=True,
            guidance_scale=3.0
        )

    audio = audio_values[0].float().cpu().numpy().T

    sample_rate = model.config.audio_encoder.sampling_rate

    # Convert generated audio into WAV format.
    audio_buffer = io.BytesIO()

    sf.write(
        audio_buffer,
        audio,
        sample_rate,
        format="WAV"
    )

    audio_buffer.seek(0)

    return audio_buffer.getvalue(), sample_rate
