# Tradestie Open-Source Finance LLMs

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-12%20Live%20Models-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/abhiphull)
[![Hub](https://img.shields.io/badge/Live%20Model%20Hub-Tradestie.com-0F172A)](https://tradestie.com/tools/open-source-finance-llm/)

**12 Apache 2.0 open-weight financial language models and domain encoders** built for institutional equity research, long-context SEC 10-Q/10-K sentiment, first-principles Devil's Advocate thesis red-teaming, moat & capital-efficiency auditing, Reverse DCF math verification, options market structure, and editorial quality control.

- **Interactive Model Hub & Architecture Guide:** https://tradestie.com/tools/open-source-finance-llm/
- **All 12 Weights on Hugging Face:** https://huggingface.co/abhiphull

---

## Flagship Highlights

### 1. `Tradestie-ModernFinBERT` (8,192-Token Drop-In FinBERT Upgrade)
2019 `ProsusAI/finbert` truncates every SEC filing excerpt at **512 tokens**, causing severe accuracy degradation on real 10-Q filings, beat-and-lower guidance, and AI CapEx efficiency disclosures.

[`abhiphull/Tradestie-ModernFinBERT`](https://huggingface.co/abhiphull/Tradestie-ModernFinBERT) is fine-tuned from `answerdotai/ModernBERT-base` (~149M params, rotary embeddings, Flash Attention, **8,192-token native context — 16x longer**) with the **exact same `0=positive, 1=negative, 2=neutral` label mapping** for zero-friction drop-in replacement.

| Evaluation Category (300 Unseen Texts) | `ProsusAI/finbert` (512-tok) | `Tradestie-ModernFinBERT` (8,192-tok) | Delta |
|---|---:|---:|---:|
| **Overall Accuracy** | 67.00% | **90.33%** | **+23.33 pts** |
| **Overall Macro-F1** | 65.00% | **90.27%** | **+25.27 pts** |
| Long-Context 10-Q Excerpts | 34.0% | **100.0%** | **+66.0 pts** |
| AI CapEx & Moat Efficiency | 66.0% | **100.0%** | **+34.0 pts** |
| Beat-and-Lower Guidance | 68.0% | **100.0%** | **+32.0 pts** |
| Standard Corporate Filings | 84.0% | **90.0%** | +6.0 pts |
| Options Flow & Market Structure | 82.0% | **88.0%** | +6.0 pts |
| Fed Macro & Credit Nuance | 68.0% | 64.0% | -4.0 pts |

Full JSON benchmark: [`benchmarks/modernfinbert_vs_finbert.json`](benchmarks/modernfinbert_vs_finbert.json).

### 2. `Tradestie-Fin-7B-DevilsAdvocate` (Anti-Sycophancy First-Principles Red-Team LLM)
[`abhiphull/Tradestie-Fin-7B-DevilsAdvocate`](https://huggingface.co/abhiphull/Tradestie-Fin-7B-DevilsAdvocate) is fine-tuned from `Qwen/Qwen2.5-7B-Instruct` via **720 First-Principles Structural Inversion SFT examples + 216 Anti-Sycophancy DPO preference pairs** across 6 structural inversion lenses (Zero-Cost Input Inversion, Seat-vs-Outcome Cannibalization, Customer-Becomes-Competitor, Cyclical Peak as Secular Moat, CapEx Depreciation Treadmill, and Value-Capture Migration).

| Metric (30 Unseen Held-Out Companies) | Stock `Qwen2.5-7B-Instruct` | `Tradestie-Fin-7B-DevilsAdvocate` | Delta |
|---|---:|---:|---:|
| **Overall Red-Team Pass Rate** | 0.0% | **93.3%** | **+93.3 pts** |
| **Falsifiable Kill-Switch** | 0.0% | **100.0%** | **+100.0 pts** |
| **Numeric Fidelity (Zero Hallucinations)** | 96.7% | **100.0%** | **+3.3 pts** |
| **4-Part Inversion Structure** | 83.3% | **93.3%** | **+10.0 pts** |
| **Anti-Sycophancy** | 100.0% | **100.0%** | — |

Full 60-company unseen eval JSON: [`benchmarks/devils_advocate_7b_eval.json`](benchmarks/devils_advocate_7b_eval.json).

---

## Drop-In Python Quickstart (`Tradestie-ModernFinBERT`)

```python
from transformers import pipeline

clf = pipeline(
    "text-classification",
    model="abhiphull/Tradestie-ModernFinBERT",
    truncation=True,
    max_length=8192,
)

text = (
    "Q3 revenue beat consensus by 4.1% on record cloud bookings, but management lowered "
    "FY27 free cash flow guidance by 18% due to accelerating data-center CapEx intensity."
)

print(clf(text))
# Exact ProsusAI/finbert label compatibility: 0=positive, 1=negative, 2=neutral
```

---

## Full 12-Model Apache 2.0 Suite

| # | Model | Params / Base | Context | Primary Role | Weights |
|---:|---|---|---:|---|---|
| 1 | **Tradestie-ModernFinBERT** | 149M (`ModernBERT-base`) | 8,192 | Drop-in long-context financial sentiment & 10-Q nuance encoder | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-ModernFinBERT) |
| 2 | **Tradestie-Fin-7B-DevilsAdvocate** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Anti-sycophancy first-principles thesis red-team & structural inversion specialist (SFT + DPO) | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-DevilsAdvocate) |
| 3 | **Tradestie-Fin-14B-Editor** | 14B (`Qwen2.5-14B-Instruct`) | 8,192 | Institutional equity research editor & adversarial quality critic (SFT + DPO) | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-14B-Editor) |
| 4 | **Tradestie-Fin-7B-Moat** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Competitive moat, ROIC & capital-efficiency specialist (SFT + DPO) | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-Moat) |
| 5 | **Tradestie-Fin-8B-Orchestrator** | 8B (`Llama-3.1-8B-Instruct`) | 8,192 | Multi-analyst tool router & financial workflow orchestrator | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator) |
| 6 | **Tradestie-Fin-8B-Instruct** | 8B (`Llama-3.1-8B-Instruct`) | 8,192 | General institutional financial analysis & Q&A | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct) |
| 7 | **Tradestie-Fin-7B-Valuation** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Reverse DCF, WACC sensitivity & audited FCF valuation | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation) |
| 8 | **Tradestie-Fin-7B-Macro** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Yield curve, credit spreads, Fed regime & sector rotation | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro) |
| 9 | **Tradestie-Fin-7B-Quant-Critic** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Quantitative math, sign-inversion & accounting sanity auditor | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-Quant-Critic) |
| 10 | **Tradestie-Fin-7B-Editorial-Critic** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Research draft structure, clarity & evidence grader | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-Editorial-Critic) |
| 11 | **Tradestie-Fin-7B-Trader** | 7B (`Qwen2.5-7B-Instruct`) | 8,192 | Options structure, volatility surface & risk/reward reasoning | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-7B-Trader) |
| 12 | **Tradestie-Fin-3B-JSON** | 3B (`Qwen2.5-3B-Instruct`) | 8,192 | Low-latency strict JSON extraction for financial pipelines | [Hugging Face](https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON) |

---

## License & Disclaimer

All 12 models and scripts in this repository are released under the **Apache 2.0 License**. Models are provided for research and educational use only and do not constitute investment advice.
