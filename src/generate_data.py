"""Create synthetic PDF reports and an 80-question golden set."""
import json, random
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
FIRMS = ["Aster", "Banyan", "Cedar", "Deodar", "Ebony", "Fern", "Gulmohar", "Hibiscus", "Indigo", "Jasmine"]
FIELDS = [("revenue", "Total revenue was INR {} crore.", "What revenue did {} report?"),
          ("profit", "Net profit stood at INR {} crore.", "How much did {} earn after all costs?"),
          ("debt", "Outstanding borrowings were INR {} crore.", "How much does {} owe lenders?"),
          ("staff", "The workforce numbered {} employees.", "How many people work at {}?"),
          ("capex", "Capital expenditure reached INR {} crore.", "What did {} spend on capital assets?"),
          ("npa", "The non-performing asset ratio was {} percent.", "What share of {} loans went bad?"),
          ("dividend", "A dividend of INR {} per share was declared.", "What payout per share did {} announce?"),
          ("alerts", "Compliance teams reviewed {} transaction alerts.", "How many suspicious activity flags did {} examine?")]
def main():
    rng = random.Random(3)
    docs = Path("data/pdfs"); docs.mkdir(parents=True, exist_ok=True)
    golden = []
    for firm in FIRMS:
        c = canvas.Canvas(str(docs / f"{firm.lower()}.pdf"), pagesize=A4)
        y = 800
        c.drawString(50, y, f"{firm} Finance Ltd annual report (synthetic)")
        for key, sentence, question in FIELDS:
            v = rng.randint(2, 9000)
            y -= 40
            c.drawString(50, y, f"{firm}: " + sentence.format(v))
            golden.append({"q": question.format(firm), "source": f"{firm.lower()}.pdf", "answer": str(v)})
        c.save()
    Path("data/golden.json").write_text(json.dumps(golden, indent=2))
if __name__ == "__main__":
    main()
