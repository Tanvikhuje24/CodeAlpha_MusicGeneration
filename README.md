\# 🎵 MelodyAI – AI Music Generation



MelodyAI is an AI-powered music generation application developed using Meta's MusicGen model and Streamlit. It generates short music tracks from text descriptions, moods, and selected instruments.



\## ✨ Features



\- Generate music from text prompts.

\- Select different moods: Happy, Sad, Calm, and Energetic.

\- Choose instruments such as Piano, Guitar, Drums, Violin, Flute, and Synthesizer.

\- Customize music duration.

\- Listen to generated music directly in the application.

\- Download generated music in WAV format.

\- GPU acceleration support with CUDA when available.



\## 🛠️ Technologies Used



\- Python

\- Streamlit

\- PyTorch

\- Hugging Face Transformers

\- Meta MusicGen Small

\- NumPy

\- SciPy

\- SoundFile



\## 📁 Project Structure



```text

CodeAlpha\_MusicGeneration/

│

├── utils/

│   └── music\_generator.py

│

├── app.py

├── requirements.txt

├── README.md

└── .gitignore

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR\_USERNAME/CodeAlpha\_MusicGeneration.git

```



\### 2. Navigate to the project directory



```bash

cd CodeAlpha\_MusicGeneration

```



\### 3. Create a virtual environment



```bash

python -m venv musicgen\_env

```



\### 4. Activate the virtual environment



For Windows PowerShell:



```powershell

.\\musicgen\_env\\Scripts\\Activate.ps1

```



\### 5. Install dependencies



```bash

pip install -r requirements.txt

```



\### 6. Run the application



```bash

streamlit run app.py

```



\## 🤖 AI Model



This project uses Meta's `facebook/musicgen-small` model through Hugging Face Transformers.



The model generates music based on the text prompt provided by the user.



\## 💻 Hardware Requirements



\- Python 3.11 or later

\- NVIDIA GPU with CUDA support recommended.

\- CPU execution may also be possible, but generation can be slower.



\## 📌 License and Usage



The MusicGen model has its own license and usage restrictions. Refer to the official model documentation before using generated music, especially for commercial purposes.



\## 👩‍💻 Author



Developed as part of the CodeAlpha Internship Program.

