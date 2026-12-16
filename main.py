import os

ENTRY = """ONE FORMULA (Sheets / Excel 365, paste in D2):
=LET(d,FILTER(A2:B,(A2:A<>"")*(B2:B>0)),u,UNIQUE(CHOOSECOLS(d,1)),SORT(HSTACK(u,MAP(u,LAMBDA(c,SUMIF(CHOOSECOLS(d,1),c,CHOOSECOLS(d,2))))),2,FALSE))

WHEN: Month-end billing. One paste replaces pivot table, subtotals and sort: raw invoices become per-client totals, biggest first, self-updating as rows are added.

EXAMPLE (A:B in -> D:E out):
Acme 1200 | Globex 2000 | Acme 300 | Globex 1050 | Initech 750 | (blank) 999 | Acme -50
=> Globex 3050, Acme 1500, Initech 750  (blank row and refund dropped)

ERROR CHECKLIST:
- Amounts stored as text look numeric but SUMIF skips them: format column B as Number.
- "Acme " with a trailing space counts as a second client; TRIM names on entry.
- Start at row 2, or the header becomes a client named "Amount".
- B>0 excludes refunds on purpose; use B<>0 to net them in.
- #REF! = something blocks the spill: clear D:E below the formula.
- Needs LET/MAP/HSTACK: Sheets or Microsoft 365, not old Excel.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
