#  Nymira AI

**Turn your imagination into art.**

Nymira AI is an AI-powered image generation web application that transforms text prompts into beautiful digital artwork. It also features an intelligent prompt enhancement system that enriches user prompts with relevant visual details to help create more descriptive image-generation requests.

##  Features

- **AI Image Generation:** Generate images from text descriptions using Stable Diffusion XL.
- **Smart Prompt Enhancement:** Automatically enrich prompts with context-aware visual details.
- **Context-Based Suggestions:** Adds relevant descriptions based on subjects such as people, animals, fantasy environments, celestial scenes and nature.
- **Interactive User Interface:** A modern, visually engaging interface for creating artwork.
- **Image Preview:** View generated artwork directly in the application.
- **Download Artwork:** Save generated images to your device.
- **Style Presets:** Explore different artistic styles for your creations.

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML, CSS, JavaScript | Frontend development |
| Hugging Face | AI model integration |
| Gradio Client | Communication with the image generation Space |
| Stable Diffusion XL | AI image generation |
| Pillow (PIL) | Image processing |

##  How It Works

1. Enter a creative text prompt.
2. Use **Enhance Prompt** to improve the description.
3. Choose an available artistic style.
4. Click **Generate Image**.
5. Preview and download your generated artwork.

##  Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Nymira-AI.git
cd Nymira-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root if your Hugging Face integration requires authentication.

```env
HF_API_TOKEN=your_huggingface_token
```

Keep your token private. Never upload your `.env` file to GitHub.

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

##  Project Structure

```text
Nymira-AI/
│
├── templates/
│   └── index.html
│
├── app.py
├── huggingface_api.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🤖 AI Model

Nymira AI uses the Hugging Face Gradio Space:

[hysts/SDXL](https://huggingface.co/spaces/hysts/SDXL)

Image generation availability depends on the Space's GPU availability and usage limits.

##  Future Enhancements

- More artistic styles and customization options.
- Advanced AI-powered prompt generation.
- User accounts and personal artwork galleries.
- Generation history and favorites.
- Improved image resolution and customization.

##  Author

**Hemamalini S A**

Computer Science and Engineering Student

- GitHub: [@hemamalini004](https://github.com/hemamalini004)

---

<p align="center">
  Made with 💜 and imagination.
  <br>
  <strong>Nymira AI — Where imagination becomes art.</strong>
</p>
