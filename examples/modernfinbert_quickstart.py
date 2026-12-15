"""Quickstart: Drop-in 8,192-token financial sentiment with Tradestie-ModernFinBERT."""
from transformers import pipeline


def main():
    clf = pipeline(
        "text-classification",
        model="abhiphull/Tradestie-ModernFinBERT",
        truncation=True,
        max_length=8192,
    )
    samples = [
        "Quarterly revenue rose 18% YoY while operating margins expanded 310 bps on strong custom ASIC demand.",
        "EPS beat estimates by $0.08, but management cut full-year free cash flow guidance due to elevated CapEx.",
        "The company maintained full-year revenue guidance in line with prior expectations and renewed its credit facility.",
    ]
    for s in samples:
        print(clf(s)[0], "|", s[:85])


if __name__ == "__main__":
    main()
