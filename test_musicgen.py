
import torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration

MODEL_ID = "facebook/musicgen-small"

print("Loading MusicGen processor...")
processor = AutoProcessor.from_pretrained(MODEL_ID)

print("Loading pretrained MusicGen model...")

model = MusicgenForConditionalGeneration.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    low_cpu_mem_usage=True
)

if torch.cuda.is_available():
    model = model.to("cuda")
    print("GPU:", torch.cuda.get_device_name(0))
else:
    print("Using CPU")

print("MusicGen model loaded successfully!")
