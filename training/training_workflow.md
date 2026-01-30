# TOEFL Judge Fine-tuning Workflow

## Initial Setup
```bash
python fine_tune.py
```

## Data Preparation (handled by fine_tune.py)
```bash
# These files were created automatically:
# - toefl_speaking_data_train.jsonl
# - toefl_speaking_data_val.jsonl
# - run_training.sh
# - test_inference.py

# Rename data files for MLX compatibility:
cp toefl_speaking_data_train.jsonl train.jsonl
cp toefl_speaking_data_val.jsonl valid.jsonl
```

## Training Command
```bash
mlx_lm.lora \
    --model mlx-community/Llama-3.2-3B-Instruct-4bit \
    --train \
    --data . \
    --adapter-path toefl_judge_adapter \
    --iters 1000 \
    --learning-rate 1e-05 \
    --batch-size 4 \
    --num-layers 16 \
    --save-every 100 \
    --max-seq-length 2048 \
    --grad-checkpoint
```

## Resume Training (if interrupted)
```bash
mlx_lm.lora \
    --model mlx-community/Llama-3.2-3B-Instruct-4bit \
    --train \
    --data . \
    --adapter-path toefl_judge_adapter \
    --resume-adapter-file toefl_judge_adapter/adapters.safetensors \
    --iters 1000 \
    --learning-rate 1e-05 \
    --batch-size 4 \
    --num-layers 16 \
    --save-every 100 \
    --max-seq-length 2048 \
    --grad-checkpoint
```

## Test the Model
```bash
python test_inference.py
```