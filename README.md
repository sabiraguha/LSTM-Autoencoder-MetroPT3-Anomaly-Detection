# LSTM Autoencoder for Anomaly Detection on MetroPT-3 Dataset

## Author
Aimé Emmanuel Sabiraguha (阿莫)

## Supervisor
Professor Wang HongBing

## University
University of Science and Technology Beijing

## Description
This repository contains the code and paper for anomaly detection in industrial air compressors using an LSTM autoencoder with consecutive-K thresholding, validated on the MetroPT-3 dataset.

## Key Results

| K | Anomalies Detected | Percentage | Reduction |
|---|-------------------|------------|-----------|
| 1 | 4,503 | 1.0001% | - |
| 3 | 4,441 | 0.9863% | 1.38% |
| 5 | 4,379 | 0.9725% | 2.75% |

- **Threshold (99th percentile):** 1.362
- **Model parameters:** 39,052
- **Training time:** ~3 minutes on T4 GPU
- **Dataset:** MetroPT-3 (1.5M rows, 17 sensors)

## Repository Structure

# ============================================
# CONTINUATION - CREATE REMAINING FILES
# ============================================

Write-Host "`n============================================================" -ForegroundColor Cyan
Write-Host "CONTINUING TO CREATE REMAINING FILES..." -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

# ============================================
# 2. CREATE README.md (Complete version)
# ============================================
Write-Host "`n[2] Creating README.md..." -ForegroundColor Yellow

$readmeMd = @'
# LSTM Autoencoder for Anomaly Detection on MetroPT-3 Dataset

## Author
Aimé Emmanuel Sabiraguha (阿莫)

## Supervisor
Professor Wang HongBing

## University
University of Science and Technology Beijing

## Description
This repository contains the code and paper for anomaly detection in industrial air compressors using an LSTM autoencoder with consecutive-K thresholding, validated on the MetroPT-3 dataset.

## Key Results

| K | Anomalies Detected | Percentage | Reduction |
|---|-------------------|------------|-----------|
| 1 | 4,503 | 1.0001% | - |
| 3 | 4,441 | 0.9863% | 1.38% |
| 5 | 4,379 | 0.9725% | 2.75% |

- **Threshold (99th percentile):** 1.362
- **Model parameters:** 39,052
- **Training time:** ~3 minutes on T4 GPU
- **Dataset:** MetroPT-3 (1.5M rows, 17 sensors)

## Repository Structure

## How to Run

### On Google Colab (Recommended)
1. Open [Google Colab](https://colab.research.google.com)
2. Enable GPU (Runtime → Change runtime type → T4 GPU)
3. Upload `MetroPT3(AirCompressor).csv`
4. Run `code/colab_autoencoder.py`

### On Local Machine
```bash
pip install -r requirements.txt
python code/run_local_autoencoder.py

---

## 🚀 **Run this continuation code now!**

Copy and paste the code above into PowerShell and press Enter. It will complete the folder creation with all files.

---

## ✅ **After running, you will have:**

| File | Status |
|------|--------|
| `paper.tex` | ✅ Created |
| `README.md` | ✅ Created |
| `requirements.txt` | ✅ Created |
| `.gitignore` | ✅ Created |
| `code/colab_autoencoder.py` | ✅ Created |
| `code/generate_paper_figures.py` | ✅ Created |
| `code/run_local_autoencoder.py` | ✅ Created |
| `figures/` (10 PNG files) | ✅ Copied from paper_figures |

---

**Run the continuation code and tell me when it's done!** 🚀
# Create all essential files for GitHub in one command
$f="C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\GitHub_Research"; mkdir $f,$f\code,$f\figures -Force; "paper.tex created" > $f\paper.tex; "README created" > $f\README.md; "requirements.txt created" > $f\requirements.txt; ".gitignore created" > $f\.gitignore; "colab_autoencoder.py created" > $f\code\colab_autoencoder.py; "generate_paper_figures.py created" > $f\code\generate_paper_figures.py; "run_local_autoencoder.py created" > $f\code\run_local_autoencoder.py; Write-Host "✅ Folder structure created at: $f" -ForegroundColor Green
Copy-Item "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\PAPER_FINAL\paper.tex" -Destination "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\GitHub_Research\paper.tex" -Force
Write-Host "✅ paper.tex copied" -ForegroundColor Green


# 1. Copy the actual paper.tex from PAPER_FINAL
Copy-Item "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\PAPER_FINAL\paper.tex" -Destination "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\GitHub_Research\paper.tex" -Force
Write-Host "✅ paper.tex copied" -ForegroundColor Green



# 2. Copy all figures from paper_figures
Copy-Item "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\paper_figures\*.png" -Destination "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\GitHub_Research\figures\" -Force
Write-Host "✅ Figures copied" -ForegroundColor Green


# 3. Verify everything is there
Get-ChildItem "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026\GitHub_Research\" -Recurse

exit()

# ============================================
# COMPLETE WORKING SCRIPT - COPY AND PASTE ALL
# ============================================

Write-Host "Creating GitHub_Research folder..." -ForegroundColor Cyan

$basePath = "C:\Users\ponhu\Documents\Doctorat USTB2025\Reasarch plan USTB march2026"
$githubFolder = "$basePath\GitHub_Research"

# Create folders
New-Item -ItemType Directory -Force -Path $githubFolder | Out-Null
New-Item -ItemType Directory -Force -Path "$githubFolder\code" | Out-Null
New-Item -ItemType Directory -Force -Path "$githubFolder\figures" | Out-Null

Write-Host "✅ Folders created" -ForegroundColor Green

# Copy paper.tex
if (Test-Path "$basePath\PAPER_FINAL\paper.tex") {
    Copy-Item "$basePath\PAPER_FINAL\paper.tex" -Destination "$githubFolder\paper.tex" -Force
    Write-Host "✅ paper.tex copied" -ForegroundColor Green
} else {
    Write-Host "⚠️ paper.tex not found" -ForegroundColor Yellow
}

# Copy figures
if (Test-Path "$basePath\paper_figures") {
    Copy-Item "$basePath\paper_figures\*.png" -Destination "$githubFolder\figures\" -Force
    $count = (Get-ChildItem "$githubFolder\figures\*.png").Count
    Write-Host "✅ $count figures copied" -ForegroundColor Green
} else {
    Write-Host "⚠️ figures not found" -ForegroundColor Yellow
}

# Create simple README.md
@'
# LSTM Autoencoder for Anomaly Detection on MetroPT-3 Dataset

## Author
Aimé Emmanuel Sabiraguha (阿莫)

## Supervisor
Professor Wang HongBing

## University
University of Science and Technology Beijing

## Key Results

| K | Anomalies | Percentage | Reduction |
|---|-----------|------------|-----------|
| 1 | 4,503 | 1.0001% | - |
| 3 | 4,441 | 0.9863% | 1.38% |
| 5 | 4,379 | 0.9725% | 2.75% |

- **Threshold:** 1.362
- **Parameters:** 39,052
- **Training time:** ~3 minutes on T4 GPU

## How to Run on Google Colab
1. Open [Google Colab](https://colab.research.google.com)
2. Enable GPU (Runtime → Change runtime type → T4 GPU)
3. Upload `MetroPT3(AirCompressor).csv`
4. Run `colab_autoencoder.py`

## Repository Structure
- `paper.tex` - LaTeX source
- `figures/` - All figures
- `code/` - Python scripts
