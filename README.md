# TOEFL Speaking Checkbot

An automated TOEFL Independent Speaking evaluator powered by a fine-tuned Llama 3.2 model. Get instant scores (0-4 scale) and detailed feedback based on the official TOEFL iBT rubric.

## Model Performance

| Metric | Score |
|--------|-------|
| Exact Accuracy | 86.1% |
| Adjacent Accuracy | 99.7% |
| Correlation | 0.943 |
| Mean Error | 0.142 points |

## Requirements

- **Platform:** Apple Silicon Mac (M1/M2/M3) - Uses MLX framework
- **Python:** 3.9+

## Quick Start

### 1. Clone this repository

```bash
git clone https://github.com/YOUR_USERNAME/toefl-speaking-checkbot.git
cd toefl-speaking-checkbot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the model adapter

Download the fine-tuned LoRA adapter from Hugging Face:

```bash
# Using huggingface_hub
python -c "from huggingface_hub import snapshot_download; snapshot_download('Ylemnox/llama-toefl-checkbot', local_dir='toefl_judge_adapter', allow_patterns=['*.safetensors', '*.json'])"
```

Or manually download from: https://huggingface.co/Ylemnox/llama-toefl-checkbot

### 4. Run the app

```bash
streamlit run app/deploy.py
```

The web interface will open in your browser where you can:
- Enter TOEFL speaking questions
- Input student responses (transcribed)
- Get automated scores with detailed feedback

## Project Structure

```
toefl-speaking-checkbot/
├── app/
│   └── deploy.py           # Streamlit web application
├── training/
│   ├── fine_tune.py        # Model fine-tuning script
│   ├── data_formatter.py   # Data preprocessing
│   ├── evaluator.py        # Model evaluation tools
│   └── training_workflow.md
├── utils/
│   ├── cleanup.py          # Data cleaning utilities
│   ├── shuffler.py         # Data shuffling
│   └── wrap.py             # Text wrapping utilities
├── cli/
│   └── cli.py              # Command-line interface
├── requirements.txt
└── README.md
```

## Scoring Rubric

| Score | Description |
|-------|-------------|
| **4** | Excellent - Sustained, coherent discourse with well-developed ideas |
| **3** | Good - Addresses task appropriately with minor limitations |
| **2** | Limited - Basic response with limited development |
| **1** | Poor - Very limited content with major issues |
| **0** | No attempt or unrelated to topic |

## Fine-tuning Your Own Model

See [training/training_workflow.md](training/training_workflow.md) for detailed instructions on:
- Preparing training data
- Running the fine-tuning process
- Evaluating model performance

## Links

- **Model Weights:** [Hugging Face - Ylemnox/llama-toefl-checkbot](https://huggingface.co/Ylemnox/llama-toefl-checkbot)
- **Base Model:** [Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)

## License

This project uses the Llama 3.2 model. Please ensure compliance with [Meta's Llama license](https://llama.meta.com/llama3/license/).

## Author

ylemnox
