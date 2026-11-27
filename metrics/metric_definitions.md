# Launch-Week Metrics: Definitions, Sources & Target Logic

**Product:** Cosmic Crunch x Marvel: Heroes of the Galaxy
**Prices:** $5.99 individual box · $21.99 4-Box Bundle (saves $1.97 vs. 4 × $5.99)
**Launch week:** the first 7 days of sales
**Workbook:** `metrics/launch_week_metrics.xlsx` (rebuild with `python build_metrics_workbook.py`)
**Status:** FINAL. Assumptions and targets approved by the project owner on 2026-11-27.

> **Important: targets are projections, not guaranteed results.** Every launch-week target in this plan is a planning projection built from proposed assumptions and external industry benchmarks. Actual performance may be higher or lower. This note also appears as a banner on the Dashboard, Metrics Plan, and Assumptions sheets.

---

## 1. Data Check: Historical Data

On 2026-11-27 the whole project was searched for a `data` folder and for any `.csv`, `.xlsx`, or `.json` files. **None exist.** There are no historical Cosmic Crunch sales or marketing results.

Therefore:
- No historical results are used or implied anywhere.
- Targets are built from **researched external benchmarks** plus clearly labeled **planning assumptions**.
- Every "Actual result" cell is blank and shows **"Awaiting data"** until real launch-week numbers are entered.

---

## 2. The Six Metrics

| # | Metric | Definition | Formula | Launch-week target | Target basis |
|---|---|---|---|---|---|
| 1 | Units sold | Total boxes sold in launch week. A bundle counts as 4 units. | Individual boxes + (Bundles × 4) | **2,813 boxes** | Proposed target (assumption-based) |
| 2 | Website conversion rate | Share of website sessions that end in a purchase | Orders ÷ Sessions × 100 | **2.50%** | Proposed target (benchmark-informed) |
| 3 | Advertising CTR | Share of paid ad impressions that get a link click | Link clicks ÷ Impressions × 100 | **2.70%** | Proposed target (benchmark-informed) |
| 4 | Social media engagement rate | Interactions on launch-week Instagram posts relative to views | (Likes + Comments + Shares + Saves) ÷ Views × 100 | **3.50%** | Proposed target (benchmark-informed) |
| 5 | QR code scans | Unique scans of the on-box QR codes for the digital superhero challenge | Count of unique scans | **563 scans** | Proposed target (assumption-based) |
| 6 | Four-box bundle sales % | Share of website orders that are the $21.99 bundle | Bundle orders ÷ Total orders × 100 | **30%** | Proposed target (assumption-based) |

**Workbook columns for each metric:** Definition, Formula, Target, **Actual result**, **Variance** (actual − target; percentage points for rates), % of target, **Status** (Achieved / Not achieved / Awaiting data), Why it matters, Target basis, Benchmark reference.

### Why each target matters
1. **Units sold:** shows whether week-one demand justifies the limited-edition production run and guides restocking of the four heroes.
2. **Website conversion rate:** tests whether the landing page, the $5.99 and $21.99 price points, and the "Get the 4-Box Bundle" call to action turn visitors into buyers.
3. **Advertising CTR:** tests whether the creative (hero colors, collectible cards, "Four Heroes. Four Boxes.") earns attention and drives traffic efficiently.
4. **Social engagement rate:** shows whether fans and collectors are actively interacting (sharing collections, tagging friends), not just seeing posts.
5. **QR code scans:** measures use of the digital superhero challenge, a core product feature that drives repeat engagement and collecting.
6. **Bundle sales %:** shows whether the "Collect All Four" proposition and the $1.97 bundle saving persuade customers to buy the full set.

---

## 3. Researched External Benchmarks

These are third-party industry figures, **not** Cosmic Crunch results. Sources were checked 2026-11-27.

| ID | Metric | Benchmark | Value | Period | Source |
|---|---|---|---|---|---|
| B1 | Conversion | Food & beverage e-commerce conversion | 4.58% | June 2026 | Dynamic Yield, as reported by Shopify: https://www.shopify.com/blog/ecommerce-conversion-rate |
| B2 | Conversion | Food & drink e-commerce conversion (UK) | 1.32% | Oct 2026 | IRP Commerce: https://www.irpcommerce.com/en/gb/ecommercemarketdata.aspx |
| B3 | Ad CTR | Facebook traffic campaigns, Restaurants & Food | 2.68% | 2026 report | LocaliQ / WordStream: https://localiq.com/blog/facebook-advertising-benchmarks/ |
| B4 | Engagement | Instagram food & beverage average, engagement by views | 3.2% | Jan–Jun 2026 | Dash Social: https://www.dashsocial.com/social-media-benchmarks/food-beverage-industry |
| B5 | Engagement | Instagram median, all industries, engagement by followers | 0.36% | 2025 report | Rival IQ: https://www.rivaliq.com/blog/good-engagement-rate-instagram/ |
| B6 | QR scans | US consumers who have scanned a food-pack QR code | 39% | 2020 survey | DNV: https://www.dnv.com/assurance/viewpoint/viewpoint-surveys/2020q2/qrcode-insights/ |
| B7 | QR scans | Packaging as a place consumers most often scan | 40% | 2026 report | Uniqode: https://www.uniqode.com/unique-angles/playbooks/state-of-qr-codes-2026/consumer-behaviour |
| B8 | Bundle / pricing | Parents who consider cost when buying cereal | 34% | 2026 | C.S. Mott Children's Hospital poll (launch brief): https://www.mottnpch.org/reports/starting-day-healthy-way |

**Caveats**
- **B1:** a secondary citation. The original Dynamic Yield page now redirects, so it could not be checked directly.
- **B1 vs. B2:** both measure the same thing but differ widely (1.32% vs. 4.58%) because their samples and markets differ. The target sits between them.
- **B4 vs. B5:** they use different formulas (by views vs. by followers). The workbook uses the by-views formula (B4); B5 is context only.
- **B6 and B7:** self-reported surveys. B7 is vendor-published, and B6 is from 2020.
- **Not found:** no credible public benchmark for launch-week units of a licensed limited-edition cereal, or for collector-bundle share. Those targets are assumption-based.

---

## 4. Assumptions & Target-Setting Logic

All assumptions live on the workbook's **Assumptions** sheet (pink cells). Changing them recalculates every target.

| ID | Assumption | Value | Reasoning |
|---|---|---|---|
| A3 | Launch-week website sessions (visits) | 50,000 | **PROPOSED PLANNING ASSUMPTION. Not a historical figure and not an external benchmark.** Cosmic Crunch has no traffic history, and no public benchmark exists for launch-week visits to a licensed limited-edition cereal. Replace it with the media plan's traffic forecast once budgets are set. |
| A4 | Conversion rate target | 2.50% | See "Why 2.5%" below. |
| A5 | Bundle share of orders | 30% | No benchmark. Collectors and fans buy the set; most parents (34% weigh cost, B8) start with one box. |
| A6 | Boxes per single-box order | 1.5 | Assumes some shoppers buy two heroes. No basket history exists. |
| A7 | QR scans per box sold | 20% | Well below the 39% "ever scanned" figure (B6), because one-week scans of a specific code are lower. |
| A8 | Ad CTR target | 2.70% | Matches the top relevant 2026 categories: Restaurants & Food 2.68%, Arts & Entertainment 2.71% (B3). |
| A9 | Engagement rate target | 3.50% | Slightly above the 3.2% food & beverage average (B4), assuming licensed-character and collectible content performs better. |

### Why 2.5% is the conversion target
1. **It stays inside the researched range.** The two food & beverage benchmarks disagree widely: 1.32% (IRP Commerce, UK, Oct 2026) and 4.58% (Dynamic Yield via Shopify, June 2026). 2.5% sits inside that range rather than relying on either extreme.
2. **It sits just below the 2.66% all-industry average.** Launch-week visitors are mostly new, arriving from paid social and Instagram, and new visitors convert less often than returning shoppers.
3. **It stays well above the 1.32% low end.** Marvel fan demand, a clear $5.99 / $21.99 offer, and a focused single-product landing page should lift conversion.

**Derived targets (calculated):**
- Orders = 50,000 × 2.5% = **1,250**
- Bundle orders = 1,250 × 30% = **375**; single-box orders = **875**
- Units sold = 375 × 4 + 875 × 1.5 = **2,813 boxes**
- QR scans = 2,813 × 20% = **563**
- Implied revenue (reference only, not a tracked metric) = 375 × $21.99 + 875 × 1.5 × $5.99 = **$16,108.13**

**Scope:** the units and revenue targets cover **direct-to-consumer website sales only**. No retail distribution data exists, so retail sell-through is not targeted.

---

## 5. Workbook Structure

| Sheet | Purpose |
|---|---|
| Dashboard | Target, actual, variance, % of target, and status for all six metrics, a targets-achieved count, and a bar chart of performance vs. target (gold = target 100%, navy = actual) |
| Metrics Plan | Full table: definition, formula, target, actual, variance, status, why it matters, basis, benchmark |
| Actuals Input | Yellow cells for raw launch-week numbers (sessions, orders, impressions, etc.). Leave blank until real data exists. |
| Assumptions | Editable planning assumptions and the derived targets |
| Benchmarks | Researched external benchmarks with source, URL, period, and how each was used |
| Data Check | Record of the historical-data search and the color key |

**Color key:** Blue = researched benchmark · Gold = proposed campaign target · Pink = planning assumption · Yellow = enter actual data · Grey = calculated.

## 6. Review Checks (2026-11-27)

| Check | Result |
|---|---|
| Source URLs | All 8 benchmark URLs are clickable in the Benchmarks sheet. 7 returned HTTP 200. The DNV page blocks automated tools (HTTP 403) but opened and its figures were confirmed during research. A "URL check" column records this. |
| Metric formulas | All 6 checked. Rate metrics are guarded against blank or zero denominators. |
| Variance | Counts: actual − target. Rates: (actual − target) × 100, shown in percentage points. Verified against hand calculations in three test scenarios: above target, below target, and partial data with a zero denominator. All passed. |
| Dashboard auto-update | The dashboard actuals, variance, status, chart, and "targets achieved" count all changed correctly when test inputs were entered. The workbook is set to recalculate fully when opened in Excel. |
| No test data | Tests ran only on scratch copies, which were then deleted. All 9 input cells in the delivered workbook are confirmed empty. |
| Projection note | Banner added to the Dashboard, Metrics Plan, and Assumptions sheets, the Data Check sheet, and this document. |
