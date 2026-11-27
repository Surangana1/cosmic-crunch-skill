"""Build metrics/launch_week_metrics.xlsx for
Cosmic Crunch x Marvel: Heroes of the Galaxy.

Every target is a live Excel formula driven by the 'Assumptions' sheet, and
every actual result is calculated from raw numbers typed into 'Actuals Input'.
No actual results are pre-filled: the project has no historical data, and
none is invented.

Usage:  python build_metrics_workbook.py     (requires openpyxl)
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(__file__).parent / "launch_week_metrics.xlsx"

PRODUCT = "Cosmic Crunch x Marvel: Heroes of the Galaxy"
PRICE_SINGLE, PRICE_BUNDLE = 5.99, 21.99
CHECK_DATE = "2026-11-27"
PROJECTION_NOTE = ("IMPORTANT: All launch-week targets are PROJECTIONS for planning, not guaranteed results. "
                   "They are built from proposed planning assumptions and external industry benchmarks; "
                   "real performance may be higher or lower.")

# ---- palette (matches the website: navy space, gold accent) -------------------
NAVY, NAVY2, GOLD, PINK = "0B0E2E", "161A4A", "FFD23F", "FF3D6E"
F_HEAD = PatternFill("solid", fgColor=NAVY)
F_SUB = PatternFill("solid", fgColor=NAVY2)
F_INPUT = PatternFill("solid", fgColor="FFF4C2")     # cells the user types into
F_CALC = PatternFill("solid", fgColor="EEF0FA")      # formula cells
F_BENCH = PatternFill("solid", fgColor="DCEBFF")     # researched benchmark
F_TARGET = PatternFill("solid", fgColor="FFE7B3")    # proposed campaign target
F_ASSUME = PatternFill("solid", fgColor="FDE2E4")    # assumption
F_GOOD = PatternFill("solid", fgColor="D5F5E3")
F_BAD = PatternFill("solid", fgColor="FADBD8")
F_WAIT = PatternFill("solid", fgColor="ECECEC")
THIN = Side(style="thin", color="C9CCE0")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)

PCT2 = "0.00%"
INT = "#,##0"
PP = '+0.00" pp";-0.00" pp";0.00" pp"'   # percentage-point variance
DIFF_INT = "+#,##0;-#,##0;0"
USD = '"$"#,##0.00'


def title(ws, text, sub=None, width_cols=8):
    ws["A1"] = text
    ws["A1"].font = Font(bold=True, size=18, color=GOLD)
    ws["A1"].fill = F_HEAD
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=width_cols)
    ws.row_dimensions[1].height = 34
    ws["A1"].alignment = Alignment(vertical="center", indent=1)
    if sub:
        ws["A2"] = sub
        ws["A2"].font = Font(italic=True, size=10, color="FFFFFF")
        ws["A2"].fill = F_SUB
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=width_cols)
        ws["A2"].alignment = Alignment(vertical="center", indent=1, wrap_text=True)
        ws.row_dimensions[2].height = 30


def projection_banner(ws, row, width_cols):
    c = ws.cell(row=row, column=1, value=PROJECTION_NOTE)
    c.font = Font(bold=True, color="7A1F2B")
    c.fill = PatternFill("solid", fgColor="FDE2E4")
    c.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=width_cols)
    ws.row_dimensions[row].height = 34


def header_row(ws, row, labels):
    for c, label in enumerate(labels, 1):
        cell = ws.cell(row=row, column=c, value=label)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = F_HEAD
        cell.alignment = CENTER
        cell.border = BOX
    ws.row_dimensions[row].height = 32


def widths(ws, ws_widths):
    for col, w in ws_widths.items():
        ws.column_dimensions[col].width = w


def cell(ws, ref, value, fmt=None, fill=None, bold=False, wrap=True, align=None):
    c = ws[ref]
    c.value = value
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if bold:
        c.font = Font(bold=True)
    c.border = BOX
    c.alignment = align or (WRAP if wrap else Alignment(vertical="top"))
    return c


wb = Workbook()

# =============================================================================
# Sheet: Assumptions (drives every target)
# =============================================================================
asm = wb.active
asm.title = "Assumptions"
title(asm, "Target-Setting Assumptions",
      f"{PRODUCT} · Launch week = first 7 days of sales · Pink cells are planning assumptions "
      "(edit them to re-plan); grey cells are calculated.", 5)
projection_banner(asm, 3, 5)
header_row(asm, 4, ["ID", "Assumption / input", "Value", "Type", "Rationale (see Benchmarks sheet for sources)"])
A = {}  # name -> cell ref
rows = [
    ("A1", "Individual box price", PRICE_SINGLE, USD, "Approved price", "Approved in launch brief and website. Not a variable."),
    ("A2", "Four-box bundle price", PRICE_BUNDLE, USD, "Approved price", "Approved in launch brief and website ($1.97 saving vs. 4 × $5.99)."),
    ("A3", "Launch-week website sessions (visits)", 50000, INT,
     "Proposed planning assumption (NOT a historical figure, NOT an external benchmark)",
     "PROPOSED PLANNING ASSUMPTION. Cosmic Crunch has no historical website traffic, and no public benchmark "
     "exists for launch-week visits to a licensed limited-edition cereal. 50,000 is a round planning figure for "
     "visits driven by paid social, Instagram posts, and the commercial in week one. Replace it with the media "
     "plan's traffic forecast once budgets are set; every dependent target recalculates automatically."),
    ("A4", "Website conversion rate target", 0.025, PCT2, "Proposed planning assumption (benchmark-informed)",
     "WHY 2.5%: (1) The two researched food & beverage benchmarks disagree widely: 1.32% (IRP Commerce, UK, "
     "Oct 2026) and 4.58% (Dynamic Yield via Shopify, June 2026). 2.5% sits inside that range rather than at "
     "either extreme. (2) It is just under the 2.66% all-industry average because launch-week traffic is mostly "
     "new visitors from paid social and Instagram, who convert less often than returning shoppers. "
     "(3) The upside factors (Marvel fan demand, a clear $5.99 / $21.99 offer, a single-product page) justify "
     "staying well above the 1.32% low end."),
    ("A5", "Bundle share of orders target", 0.30, PCT2, "Assumption",
     "No public benchmark found for collector-bundle uptake. 30% assumes collectors and fans buy the full "
     "set while most parents start with a single $5.99 box (Mott poll: 34% of parents weigh cost)."),
    ("A6", "Average boxes per single-box order", 1.5, "0.0", "Proposed planning assumption",
     "Assumes some single-box shoppers buy two heroes. No historical basket data exists."),
    ("A7", "QR scans per box sold", 0.20, PCT2, "Proposed planning assumption (benchmark-informed)",
     "Set well below the 39% of US consumers who report ever scanning a food-pack QR code (DNV survey), "
     "because one-week scanning of a specific code is lower than lifetime 'ever scanned'."),
    ("A8", "Advertising CTR target", 0.027, PCT2, "Proposed planning assumption (benchmark-informed)",
     "Matches the top relevant 2026 LocaliQ Facebook traffic-campaign benchmarks: Restaurants & Food 2.68% "
     "and Arts & Entertainment 2.71% (all-industry 1.93%)."),
    ("A9", "Social media engagement rate target", 0.035, PCT2, "Proposed planning assumption (benchmark-informed)",
     "Slightly above the Dash Social food & beverage Instagram average of 3.2% (engagement by views, "
     "H1 2026). The premium assumes licensed-character and collectible content performs above average."),
]
r = 5
for rid, label, val, fmt, typ, why in rows:
    cell(asm, f"A{r}", rid, bold=True)
    cell(asm, f"B{r}", label)
    fill = F_ASSUME if "assumption" in typ.lower() else F_CALC
    cell(asm, f"C{r}", val, fmt, fill, wrap=False)
    cell(asm, f"D{r}", typ)
    cell(asm, f"E{r}", why)
    A[rid] = f"Assumptions!$C${r}"
    r += 1

r += 1
cell(asm, f"A{r}", "Derived targets (calculated from the assumptions above)", bold=True, wrap=False)
asm[f"A{r}"].fill = F_TARGET
asm.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
r += 1
header_row(asm, r, ["ID", "Derived value", "Value", "Type", "Formula"])
r += 1
derived = [
    ("D1", "Target website orders", f"=ROUND(C7*C8,0)", INT, "Sessions (A3) × conversion target (A4)"),
    ("D2", "Target bundle orders", None, INT, "Orders (D1) × bundle share (A5)"),
    ("D3", "Target single-box orders", None, INT, "Orders (D1) − bundle orders (D2)"),
    ("D4", "Target units sold (boxes)", None, INT, "Bundle orders × 4 + single orders × A6"),
    ("D5", "Target QR code scans", None, INT, "Units sold (D4) × scans per box (A7)"),
    ("D6", "Implied launch-week revenue (reference only, not a tracked metric)", None, USD,
     "Bundle orders × $21.99 + single orders × A6 × $5.99"),
]
first = r
for i, (rid, label, f, fmt, expl) in enumerate(derived):
    rr = first + i
    A[rid] = f"Assumptions!$C${rr}"
    cell(asm, f"A{rr}", rid, bold=True)
    cell(asm, f"B{rr}", label)
    cell(asm, f"D{rr}", "Proposed campaign target" if rid != "D6" else "Derived reference")
    cell(asm, f"E{rr}", expl)
d = {rid: first + i for i, (rid, *_rest) in enumerate(derived)}
formulas_ = {
    "D1": "=ROUND(C7*C8,0)",
    "D2": f"=ROUND(C{d['D1']}*C9,0)",
    "D3": f"=C{d['D1']}-C{d['D2']}",
    "D4": f"=ROUND(C{d['D2']}*4+C{d['D3']}*C10,0)",
    "D5": f"=ROUND(C{d['D4']}*C11,0)",
    "D6": f"=C{d['D2']}*C6+C{d['D3']}*C10*C5",
}
for rid, rr in d.items():
    fmt = USD if rid == "D6" else INT
    cell(asm, f"C{rr}", formulas_[rid], fmt, F_TARGET if rid != "D6" else F_CALC, wrap=False)
r = first + len(derived) + 1
asm[f"A{r}"] = ("Scope note: the units-sold target covers direct-to-consumer website sales only. No retail "
                "distribution or sell-through data exists in the project, so retail units are not targeted.")
asm[f"A{r}"].alignment = WRAP
asm[f"A{r}"].font = Font(italic=True, color="5B5F86")
asm.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
asm.row_dimensions[r].height = 32
widths(asm, {"A": 8, "B": 38, "C": 14, "D": 30, "E": 90})
for row in asm.iter_rows(min_row=5, max_row=13):
    asm.row_dimensions[row[0].row].height = 62
asm.row_dimensions[8].height = 92
asm.freeze_panes = "A5"

# =============================================================================
# Sheet: Actuals Input (raw numbers; empty until launch week ends)
# =============================================================================
inp = wb.create_sheet("Actuals Input")
title(inp, "Launch-Week Actuals: Data Entry",
      "Type real launch-week numbers into the yellow cells after the campaign runs. Leave blank until real data "
      "exists. Do not enter estimates. All metrics, variances, statuses, and the chart update automatically.", 4)
header_row(inp, 4, ["ID", "Raw input", "Actual value", "Where to get it"])
I = {}
inputs = [
    ("R1", "Total boxes sold (individual + 4 × bundles)", "Store / e-commerce order report"),
    ("R2", "Website sessions", "Web analytics (e.g., Google Analytics 4)"),
    ("R3", "Website orders (purchases)", "Store / e-commerce order report"),
    ("R4", "Bundle orders (4-Box Bundle)", "Store / e-commerce order report, filtered to the $21.99 bundle"),
    ("R5", "Ad impressions", "Ads Manager (paid campaigns only)"),
    ("R6", "Ad link clicks", "Ads Manager (paid campaigns only)"),
    ("R7", "Instagram engagements (likes + comments + shares + saves)", "Instagram Insights, launch-week posts"),
    ("R8", "Instagram views / reach of those posts", "Instagram Insights, launch-week posts"),
    ("R9", "QR code scans", "QR platform dashboard (unique scans of on-box codes)"),
]
for i, (rid, label, src) in enumerate(inputs):
    rr = 5 + i
    cell(inp, f"A{rr}", rid, bold=True)
    cell(inp, f"B{rr}", label)
    cell(inp, f"C{rr}", None, INT, F_INPUT, wrap=False)
    cell(inp, f"D{rr}", src)
    I[rid] = f"'Actuals Input'!$C${rr}"
dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True,
                    showErrorMessage=True, errorTitle="Invalid value", error="Enter a number of 0 or more.")
inp.add_data_validation(dv)
dv.add("C5:C13")
widths(inp, {"A": 8, "B": 52, "C": 16, "D": 58})
inp.freeze_panes = "A5"

# =============================================================================
# Sheet: Metrics Plan (the six measures)
# =============================================================================
mp = wb.create_sheet("Metrics Plan", 0)
title(mp, "Launch-Week Metrics Plan",
      f"{PRODUCT} · Individual box ${PRICE_SINGLE} · 4-Box Bundle ${PRICE_BUNDLE} · "
      "Targets are PROPOSED campaign targets (gold), not historical results. Actuals stay blank until real "
      "launch data is entered.", 12)
cols = ["#", "Metric", "Definition", "Calculation formula", "Launch-week target", "Actual result",
        "Variance (actual − target)", "% of target", "Status", "Why this target matters",
        "Target basis", "Benchmark reference (see Benchmarks sheet)"]
projection_banner(mp, 3, 12)
header_row(mp, 4, cols)

def safe_div(num, den):
    return f'=IF(OR({den}="",{den}=0,{num}=""),"",{num}/{den})'

metrics = [
    dict(name="Units sold",
         definition="Total cereal boxes sold during launch week. A 4-Box Bundle counts as 4 units.",
         formula="Individual boxes sold + (4-Box Bundles sold × 4)",
         target=f"={A['D4']}", fmt=INT, vfmt=DIFF_INT,
         actual=f'=IF({I["R1"]}="","",{I["R1"]})',
         why="Shows whether week-one demand is strong enough to justify the limited-edition production run "
             "and to plan restocking for the four heroes.",
         basis="Proposed campaign target (assumption-based)",
         ref="No public benchmark. Built from proposed planning assumptions A3–A6: 50,000 sessions (planning "
             "assumption, not historical) × 2.5% conversion = 1,250 orders; 375 bundles × 4 + 875 single orders × 1.5 boxes."),
    dict(name="Website conversion rate",
         definition="Share of website sessions that end in a purchase.",
         formula="Website orders ÷ Website sessions × 100",
         target=f"={A['A4']}", fmt=PCT2, vfmt=PP,
         actual=safe_div(I["R3"], I["R2"]),
         why="Tells us whether the landing page, the $5.99 and $21.99 price points, and the 'Get the 4-Box Bundle' "
             "call to action turn visitors into buyers.",
         basis="Proposed campaign target (benchmark-informed)",
         ref="Food & beverage: 1.32% (IRP Commerce, Oct 2026) to 4.58% (Dynamic Yield via Shopify, June 2026). "
             "All-industry average 2.66%. 2.5% chosen inside this range; see Assumptions A4 for the full reasoning."),
    dict(name="Advertising click-through rate (CTR)",
         definition="Share of paid ad impressions that receive a link click.",
         formula="Ad link clicks ÷ Ad impressions × 100",
         target=f"={A['A8']}", fmt=PCT2, vfmt=PP,
         actual=safe_div(I["R6"], I["R5"]),
         why="Measures whether the creative (hero colors, collectible cards, 'Four Heroes. Four Boxes.') "
             "stops the scroll and drives traffic efficiently.",
         basis="Proposed campaign target (benchmark-informed)",
         ref="Facebook traffic campaigns 2026 (LocaliQ): Restaurants & Food 2.68%, Arts & Entertainment 2.71%, "
             "all industries 1.93%."),
    dict(name="Social media engagement rate",
         definition="Interactions on launch-week Instagram posts relative to how many times they were viewed.",
         formula="(Likes + Comments + Shares + Saves) ÷ Views (reach) × 100",
         target=f"={A['A9']}", fmt=PCT2, vfmt=PP,
         actual=safe_div(I["R7"], I["R8"]),
         why="Shows whether fans and collectors are actively interacting with the posts (sharing collections, "
             "tagging friends), not just seeing them.",
         basis="Proposed campaign target (benchmark-informed)",
         ref="Instagram, food & beverage brands, average engagement by views: 3.2% (Dash Social, Jan–Jun 2026)."),
    dict(name="QR code scans",
         definition="Unique scans of the on-box QR codes that open the digital superhero challenge.",
         formula="Count of unique QR scans (QR platform dashboard)",
         target=f"={A['D5']}", fmt=INT, vfmt=DIFF_INT,
         actual=f'=IF({I["R9"]}="","",{I["R9"]})',
         why="Measures whether the digital challenge (a key product feature) is being used, which drives repeat "
             "engagement and 'collect all four' behavior.",
         basis="Proposed campaign target (assumption-based)",
         ref="Units target × 20% scan rate (A7). Context: 39% of US consumers report having scanned a food-pack "
             "QR code (DNV)."),
    dict(name="Four-box bundle sales percentage",
         definition="Share of all website orders that are the $21.99 4-Box Bundle.",
         formula="Bundle orders ÷ Total website orders × 100",
         target=f"={A['A5']}", fmt=PCT2, vfmt=PP,
         actual=safe_div(I["R4"], I["R3"]),
         why="Shows whether the collector proposition ('Collect All Four') and the $1.97 bundle saving are "
             "persuading customers to buy the full set.",
         basis="Proposed campaign target (assumption-based)",
         ref="No public benchmark found for collector-bundle uptake. Assumption A5."),
]
for i, m in enumerate(metrics):
    rr = 5 + i
    pct_var = m["fmt"] == PCT2
    cell(mp, f"A{rr}", i + 1, align=CENTER)
    cell(mp, f"B{rr}", m["name"], bold=True)
    cell(mp, f"C{rr}", m["definition"])
    cell(mp, f"D{rr}", m["formula"])
    cell(mp, f"E{rr}", m["target"], m["fmt"], F_TARGET, align=CENTER)
    cell(mp, f"F{rr}", m["actual"], m["fmt"], F_CALC, align=CENTER)
    var = f'=IF(F{rr}="","",(F{rr}-E{rr})*100)' if pct_var else f'=IF(F{rr}="","",F{rr}-E{rr})'
    cell(mp, f"G{rr}", var, m["vfmt"], F_CALC, align=CENTER)
    cell(mp, f"H{rr}", f'=IF(F{rr}="","",F{rr}/E{rr})', "0%", F_CALC, align=CENTER)
    cell(mp, f"I{rr}", f'=IF(F{rr}="","Awaiting data",IF(F{rr}>=E{rr},"Achieved","Not achieved"))',
         align=CENTER)
    cell(mp, f"J{rr}", m["why"])
    cell(mp, f"K{rr}", m["basis"])
    cell(mp, f"L{rr}", m["ref"])
    mp.row_dimensions[rr].height = 92
last = 5 + len(metrics) - 1
for text, fill in (("Achieved", F_GOOD), ("Not achieved", F_BAD), ("Awaiting data", F_WAIT)):
    mp.conditional_formatting.add(f"I5:I{last}", FormulaRule(formula=[f'$I5="{text}"'], fill=fill))
note = last + 2
mp[f"A{note}"] = ("How to read: Variance for rate metrics is in percentage points (pp); for counts it is the "
                  "unit difference. Status = 'Achieved' when actual ≥ target. All targets recalculate if "
                  "the Assumptions sheet changes.")
mp[f"A{note}"].alignment = WRAP
mp[f"A{note}"].font = Font(italic=True, color="5B5F86")
mp.merge_cells(start_row=note, start_column=1, end_row=note, end_column=12)
mp.row_dimensions[note].height = 32
widths(mp, {"A": 5, "B": 22, "C": 30, "D": 28, "E": 13, "F": 13, "G": 14, "H": 11, "I": 15,
            "J": 40, "K": 22, "L": 40})
mp.freeze_panes = "C5"

# =============================================================================
# Sheet: Dashboard
# =============================================================================
db = wb.create_sheet("Dashboard", 0)
title(db, "Launch-Week Performance Dashboard",
      f"{PRODUCT} · Four Heroes. Four Boxes. One Galactic Adventure. · Box ${PRICE_SINGLE} · "
      f"4-Box Bundle ${PRICE_BUNDLE}", 8)
projection_banner(db, 3, 8)
header_row(db, 4, ["Metric", "Target", "Actual", "Variance", "% of target", "Status", "Target (=100%)",
                   "Actual (% of target)"])
for i, m in enumerate(metrics):
    rr, src = 5 + i, 5 + i
    cell(db, f"A{rr}", f"='Metrics Plan'!B{src}", bold=True)
    cell(db, f"B{rr}", f"='Metrics Plan'!E{src}", m["fmt"], F_TARGET, align=CENTER)
    cell(db, f"C{rr}", f"='Metrics Plan'!F{src}", m["fmt"], F_CALC, align=CENTER)
    cell(db, f"D{rr}", f"='Metrics Plan'!G{src}", m["vfmt"], F_CALC, align=CENTER)
    cell(db, f"E{rr}", f"='Metrics Plan'!H{src}", "0%", F_CALC, align=CENTER)
    cell(db, f"F{rr}", f"='Metrics Plan'!I{src}", align=CENTER)
    cell(db, f"G{rr}", 1, "0%", align=CENTER)
    cell(db, f"H{rr}", f'=IF(E{rr}="",0,E{rr})', "0%", align=CENTER)
    db.row_dimensions[rr].height = 22
for text, fill in (("Achieved", F_GOOD), ("Not achieved", F_BAD), ("Awaiting data", F_WAIT)):
    db.conditional_formatting.add(f"F5:F{last}", FormulaRule(formula=[f'$F5="{text}"'], fill=fill))

sm = last + 2
cell(db, f"A{sm}", "Targets achieved", bold=True)
cell(db, f"B{sm}", f'=COUNTIF(F5:F{last},"Achieved")&" of 6"', align=CENTER)
cell(db, f"A{sm+1}", "Metrics awaiting data", bold=True)
cell(db, f"B{sm+1}", f'=COUNTIF(F5:F{last},"Awaiting data")', align=CENTER)
db[f"A{sm+2}"] = ("Chart: gold bars show each target (100%); navy bars show actual performance as a % of "
                  "target. Navy bars stay at 0% until real launch-week data is entered on 'Actuals Input'.")
db[f"A{sm+2}"].alignment = WRAP
db[f"A{sm+2}"].font = Font(italic=True, color="5B5F86")
db.merge_cells(start_row=sm + 2, start_column=1, end_row=sm + 2, end_column=8)
db.row_dimensions[sm + 2].height = 32

chart = BarChart()
chart.type = "bar"
chart.grouping = "clustered"
chart.title = "Launch-Week Performance vs. Target (% of target)"
chart.y_axis.title = "% of target"
chart.y_axis.number_format = "0%"
chart.y_axis.scaling.min = 0
chart.y_axis.majorGridlines = None
chart.x_axis.title = None
data = Reference(db, min_col=7, max_col=8, min_row=4, max_row=last)
cats = Reference(db, min_col=1, min_row=5, max_row=last)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.series[0].graphicalProperties.solidFill = GOLD
chart.series[0].graphicalProperties.line.solidFill = GOLD
chart.series[1].graphicalProperties.solidFill = NAVY
chart.series[1].graphicalProperties.line.solidFill = NAVY
chart.series[1].dLbls = DataLabelList()
chart.series[1].dLbls.showVal = True
chart.height, chart.width = 9.5, 22
chart.legend.position = "b"
db.add_chart(chart, f"A{sm+4}")
widths(db, {"A": 34, "B": 13, "C": 13, "D": 14, "E": 12, "F": 15, "G": 14, "H": 16})
db.sheet_properties.tabColor = GOLD

# =============================================================================
# Sheet: Benchmarks (researched, external)
# =============================================================================
bm = wb.create_sheet("Benchmarks")
title(bm, "Researched External Benchmarks",
      "These are published third-party industry figures, NOT Cosmic Crunch results. Blue = researched benchmark. "
      f"Sources checked {CHECK_DATE}. Definitions differ between sources; see notes.", 10)
header_row(bm, 4, ["ID", "Metric", "Benchmark", "Value", "Data period", "Source", "URL",
                   "Definition / sample", "How it was used", "URL check (2026-11-27)"])
bench = [
    ("B1", "Website conversion rate", "Food & beverage e-commerce conversion rate", "4.58%", "June 2026",
     "Dynamic Yield benchmark, as reported by Shopify", "https://www.shopify.com/blog/ecommerce-conversion-rate",
     "Purchases ÷ sessions. Secondary citation: the original Dynamic Yield benchmark page now redirects. "
     "The same article also cites 2.66% as the global all-industry average.",
     "Upper bound of the target range (A4)."),
    ("B2", "Website conversion rate", "Food & drink e-commerce conversion rate (UK market)", "1.32%", "October 2026",
     "IRP Commerce e-commerce market data", "https://www.irpcommerce.com/en/gb/ecommercemarketdata.aspx",
     "UK retailers. Overall market rate 1.83% in the same month.", "Lower bound of the target range (A4)."),
    ("B3", "Advertising CTR", "Facebook ads CTR, traffic campaigns: Restaurants & Food", "2.68%", "2026 report",
     "LocaliQ / WordStream Facebook Ads Benchmarks", "https://localiq.com/blog/facebook-advertising-benchmarks/",
     "Link clicks ÷ impressions. Same report: Arts & Entertainment 2.71%; Shopping, Collectibles & Gifts 1.88%; "
     "all industries 1.93%.", "Target A8 set at 2.7%."),
    ("B4", "Social engagement rate", "Instagram engagement rate, food & beverage brands (average)", "3.2%",
     "Jan 1 – Jun 30, 2026", "Dash Social Food & Beverage Social Media Benchmarks",
     "https://www.dashsocial.com/social-media-benchmarks/food-beverage-industry",
     "Engagement by views. 3,313 Instagram handles with 1K+ followers (organic, boosted, promoted; paid ads "
     "excluded). All-industry Instagram average 2.6%.", "Basis for target A9 (3.5%)."),
    ("B5", "Social engagement rate", "Instagram median engagement rate, all industries", "0.36%", "2025 report",
     "Rival IQ 2025 Social Media Industry Benchmark Report",
     "https://www.rivaliq.com/blog/good-engagement-rate-instagram/",
     "Engagements ÷ FOLLOWERS (a different formula from B4).",
     "Context only. Not used because a new campaign account's follower count is not a fair denominator."),
    ("B6", "QR code scans", "US consumers who have scanned a QR code on food packaging", "39%",
     "Survey published 2020 (Q2)", "DNV ViewPoint survey",
     "https://www.dnv.com/assurance/viewpoint/viewpoint-surveys/2020q2/qrcode-insights/",
     "Self-reported 'ever scanned'. Europe 33%. About 75% have noticed one. Sample size not stated on page.",
     "Upper reference for scan rate. Target A7 set lower at 20%."),
    ("B7", "QR code scans", "Product packaging as a place consumers most often scan QR codes", "40%",
     "2026 report", "Uniqode, State of QR Codes 2026",
     "https://www.uniqode.com/unique-angles/playbooks/state-of-qr-codes-2026/consumer-behaviour",
     "Multi-select survey answer (restaurants 58%, websites 42%). Vendor-published; sample not stated.",
     "Context: packaging is a common scan location."),
    ("B8", "Bundle % / pricing", "Parents who consider cost when buying cereal", "34%", "2026",
     "University of Michigan C.S. Mott Children's Hospital National Poll (from launch brief)",
     "https://www.mottnpch.org/reports/starting-day-healthy-way",
     "Same poll: 65% consider their child's preference. Cited in launch-brief.md.",
     "Supports a bundle target below 50%: many parents will start with one box."),
]
URL_CHECK = {
    "B6": "Working. Page opened and figures confirmed; the site blocks some automated tools (HTTP 403) but loads in a browser.",
}
for i, row in enumerate(bench):
    rr = 5 + i
    row = row + (URL_CHECK.get(row[0], "Working (HTTP 200). Figures confirmed on page."),)
    for c, v in enumerate(row, 1):
        x = bm.cell(row=rr, column=c, value=v)
        x.border = BOX
        x.alignment = WRAP
        if c == 4:
            x.fill = F_BENCH
            x.font = Font(bold=True)
            x.alignment = CENTER
        if c == 7:
            x.hyperlink = v
            x.font = Font(color="1F4FB8", underline="single")
    bm.row_dimensions[rr].height = 75
rr = 5 + len(bench) + 1
bm[f"A{rr}"] = ("Not found: no credible public benchmark for (a) launch-week units for a licensed limited-edition "
                "cereal or (b) collector-bundle share of orders. Those targets are labeled assumption-based.")
bm[f"A{rr}"].alignment = WRAP
bm[f"A{rr}"].font = Font(italic=True, color="5B5F86")
bm.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=10)
bm.row_dimensions[rr].height = 32
widths(bm, {"A": 6, "B": 18, "C": 30, "D": 10, "E": 16, "F": 28, "G": 40, "H": 46, "I": 34, "J": 30})
bm.freeze_panes = "A5"

# =============================================================================
# Sheet: Data Check
# =============================================================================
dc = wb.create_sheet("Data Check")
title(dc, "Historical Data Check", None, 2)
lines = [
    ("Date checked", CHECK_DATE),
    ("What was searched", "The whole project folder: any 'data' folder and any .csv, .xlsx, or .json files."),
    ("Result", "No data folder and no historical marketing or sales files exist in the project."),
    ("Consequence", "No historical Cosmic Crunch results are used anywhere in this workbook. Targets come from "
                    "researched external benchmarks (Benchmarks sheet) plus clearly labeled planning assumptions "
                    "(Assumptions sheet)."),
    ("Actual results", "All 'Actual' cells are intentionally blank and show 'Awaiting data' until real "
                       "launch-week numbers are entered on 'Actuals Input'."),
    ("Approval status", f"FINAL. Assumptions and targets approved by the project owner on {CHECK_DATE}."),
    ("Targets are projections", PROJECTION_NOTE),
    ("Test data", "No sample or test data is stored in this workbook. Formula tests were run on a separate "
                  "scratch copy that was never delivered."),
    ("Color key", "Blue = researched benchmark · Gold = proposed campaign target · Pink = planning assumption · "
                  "Yellow = enter actual data · Grey = calculated"),
]
for i, (k, v) in enumerate(lines):
    rr = 3 + i
    cell(dc, f"A{rr}", k, bold=True)
    cell(dc, f"B{rr}", v)
    dc.row_dimensions[rr].height = 46
widths(dc, {"A": 22, "B": 100})

wb.active = 0
wb.calculation.fullCalcOnLoad = True   # Excel recalculates every formula when the file is opened
wb.save(OUT)
print("wrote", OUT)
