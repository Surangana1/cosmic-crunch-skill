# Cosmic Crunch x Marvel – Steering Log

This log records my instructions, Claude's work, my feedback, and the revisions I approve.

---

## Step 4 – Entry 1: Product Landing Page

**Date:** 2026-11-27

### My Instructions
- Read `notes.md`, `creative-direction.md`, and `launch-brief.md`. Follow the creative direction and use the launch brief as the source of truth.
- Product: Cosmic Crunch x Marvel: Heroes of the Galaxy. The heroes are Spider-Man, Iron Man, Captain America, and Thor.
- Prices: $5.99 per box and $21.99 for the four-box bundle. Do not change them.
- Do not change the product concept, invent nutritional claims, or use unlicensed official Marvel artwork. Assume hypothetical licensing approval.
- Create the folders `website`, `social-posts`, `storyboard`, `metrics`, and `pitch`, plus this log.
- First task only: build a responsive HTML/CSS landing page at `website/index.html`, then stop for review.

### Claude's Work
- Created the five folders.
- Built `website/index.html` as a single self-contained HTML/CSS file with these sections: headline, introduction, the four hero boxes, features, collectible cards, pricing, call to action, and footer.
- Used the campaign message from the launch brief as the main headline: "Four Heroes. Four Boxes. One Galactic Adventure."
- Drew all visuals in CSS and inline SVG: cereal boxes, card mockups, and simple original emblems (web, energy core, star, lightning bolt). No official Marvel artwork, logos, or character likenesses are used.
- Added no nutrition, health, or flavor claims.
- Kept the copy free of the words "innovative" and "revolutionary" and avoided superhero puns.

### Assumptions Made (awaiting my review)
1. Card numbering: Spider-Man #1, Iron Man #2, Captain America #3, Thor #4.
2. The bundle savings line ("Save $1.97 compared with $23.96") is calculated from the approved prices.
3. The call-to-action buttons scroll to sections on the page. They do not connect to a store.
4. Each hero's colors and emblem are original placeholders.
5. The QR activity is described only as a "digital superhero challenge," because the brief gives no further details.
6. The footer includes a fictional-brand and hypothetical-licensing disclaimer.

### My Feedback
I reviewed the landing page and approved the assumptions above as final decisions. I asked Claude to help me preview the site and check it on desktop and mobile before any social media work begins.

### Approved Decisions (2026-11-27)
1. **Pricing:** Keep the $21.99 four-box bundle price and the $1.97 savings compared with buying four individual boxes at $5.99 ($23.96).
2. **Card numbering:** Spider-Man #1, Iron Man #2, Captain America #3, Thor #4.
3. **Visual identity:** Keep the current hero colors and the original emblem illustrations (web, energy core, star, lightning bolt).
4. **Call-to-action wording:** Use "Get the Collection" and "Get the 4-Box Bundle."
5. **QR experience:** Keep the digital superhero challenge accessed through the QR code.
6. **Footer disclaimer:** Keep the disclaimer explaining that the Marvel collaboration is hypothetical.

**Status:** Landing page approved. Social media posts are not started and are waiting for my go-ahead.

---

## Step 4 – Entry 2: Website Preview Review

**Date:** 2026-11-27

### Claude's Work
- Started a local preview server on port 8000 so I could view the page in the browser.
- Ran code checks: the page loads, every link points to a section that exists, no tags are broken or unclosed, and none of the banned words or nutrition claims appear.
- Gave me a checklist for reviewing the page on desktop, mobile (390px), and tablet (820px).

### My Feedback
I reviewed the website preview. I like the visual design, the dark space theme, the colorful gradients, the typography, and the four character-themed packaging designs.

### Approved Decisions
1. **Overall visual direction approved:** the dark space theme, colorful gradients, typography, and the four character-themed packaging designs.
2. **No further design changes for now.** We will revisit the website only if later deliverables reveal inconsistencies.

### Open Items (not changed, kept for a later review)
- The bundle pricing card's button reads "Get the Bundle · $21.99" instead of the approved "Get the 4-Box Bundle."
- The single-box buttons, "Choose a Hero" and "Shop Single Boxes · $5.99," are not covered by the approved wording.

**Status:** Website visual direction approved. Social media posts are not started and are waiting for my go-ahead.

---

## Step 4 – Entry 3: Button Wording Fix

**Date:** 2026-11-27

### My Instructions
1. Every four-box bundle button should say "Get the 4-Box Bundle – $21.99".
2. Every individual character button should say "Choose Your Hero – $5.99".
3. Keep the visual design and layout unchanged.
4. Check that the buttons link to the correct sections.
5. Record the changes here, then stop and wait.

### Claude's Work
Only button text and one link changed. No styles, layout, or other copy changed.

| Location | Before | After | Links to |
|---|---|---|---|
| Top section | Get the 4-Box Bundle · $21.99 | Get the 4-Box Bundle – $21.99 | #pricing (Pricing) |
| Bundle pricing card | Get the Bundle · $21.99 | Get the 4-Box Bundle – $21.99 | #get (final call to action), unchanged |
| Single-box pricing card | Choose a Hero | Choose Your Hero – $5.99 | #get → **#collection** (the four heroes) |
| Final call to action, bundle | Get the 4-Box Bundle · $21.99 | Get the 4-Box Bundle – $21.99 | #pricing (Pricing) |
| Final call to action, single box | Shop Single Boxes · $5.99 | Choose Your Hero – $5.99 | #collection (the four heroes) |

Unchanged: the top menu button "Get the Collection" (links to #pricing) and the top section's "Meet the Heroes" button (links to #collection).

### Checks
- Every button link points to a section that exists on the page.
- The preview server still loads the page (HTTP 200).
- The open items from Entry 2 are resolved.

### My Feedback
Approved. At the start of the social media step I confirmed: "The website is approved."

**Status:** Button wording updated. Waiting for my next instruction.

---

## Step 4 – Entry 4: Instagram Social Media Posts

**Date:** 2026-11-27

### My Instructions
- The website is approved. Create three Instagram promotional posts. Read `notes.md`, `creative-direction.md`, `launch-brief.md`, and `website/index.html` first.
- **Post 1: Launch Announcement.** Introduce the four-character collection and use "Four Heroes. Four Boxes. One Galactic Adventure."
- **Post 2: Collect All Four.** Feature Spider-Man, Iron Man, Captain America, and Thor, and highlight the collectible cards.
- **Post 3: The Collector's Experience.** Focus on the cards and the QR-code digital superhero challenge, and encourage customers to complete the collection.
- Use original illustrations only, include captions and hashtags, keep prices consistent with the website, and use a 1080 x 1080 square format.
- Save everything in `social-posts/`. Do not start the storyboard. Show the posts for approval.

### Claude's Work
Files saved in `social-posts/`:

| File | Description |
|---|---|
| `post-1-launch-announcement.png` / `.svg` | Campaign headline, four hero boxes fanned over a planet, and a price bar ($5.99 per box · 4-Box Bundle $21.99) |
| `post-2-collect-all-four.png` / `.svg` | "Collect All Four" headline and the four numbered hero cards (#1–#4), with a "Get the 4-Box Bundle – $21.99" button |
| `post-3-collectors-experience.png` / `.svg` | "Open. Scan. Complete the set." headline, a card fan, a phone showing the QR superhero challenge and a 3/4 collection tracker, three steps, and a "Get the 4-Box Bundle – $21.99" button |
| `captions.md` | Captions, hashtags, and review notes for all three posts |
| `generate_posts.py` | Python script that rebuilds all the graphics (SVG to PNG) |

**Consistency with the approved website:**
- Same dark space background, gold/pink/violet gradient, Bungee display font, hero colors, emblems, box design, and card numbering.
- Same prices, same approved button wording ("Get the 4-Box Bundle – $21.99"), and the same campaign message.
- No nutrition or health claims, no "innovative" or "revolutionary," and no superhero puns.
- Each image ends with a small disclaimer: hypothetical Marvel licensing, original illustrations.

**Process:** Claude rendered each post, reviewed the images, and fixed layout problems: overlapping step text and a cropped card fan in Post 3, a badge too narrow for its text, and empty space in Post 2.

### Assumptions (awaiting my review)
1. Body text uses DejaVu Sans instead of the website's Inter font, which was not available for image rendering. Headlines use Bungee, the same as the website.
2. The QR code in Post 3 is a decorative placeholder and cannot be scanned.
3. The collection tracker in Post 3 shows 3 of 4 cards found, to encourage completing the set.
4. Captions use emojis and end with engagement prompts (comment, tag a friend, share your collection).

### My Feedback
I requested revisions (see Entry 5). The final posts were approved in Entry 12.

**Status:** Three posts drafted. Waiting for my approval. The storyboard has not been started.

---

## Step 4 – Entry 5: Social Media Post Revisions

**Date:** 2026-11-27

### My Feedback
1. Keep the current typography and visual style.
2. Keep the QR code as a clearly labeled illustrative placeholder. Do not imply it works.
3. Change the 3/4 collection tracker in Post 3 to "Collect All Four," without suggesting a customer has already collected three cards.
4. Keep emojis in captions, but use them moderately.
5. Keep the licensing disclaimer on every image.

Regenerate the affected image, update the captions if needed, record the feedback, and show the final three images. Do not start the storyboard.

### Claude's Revisions
**Post 3 image (the only image changed):**
- Added a gold label directly under the QR code: "ILLUSTRATIVE PLACEHOLDER · Not a working QR code."
- Changed the phone text from "Scan the QR code on your box" to "Every box has a QR code for the digital superhero challenge," so the image no longer invites viewers to scan the placeholder.
- Replaced "MY COLLECTION · 3/4" and the "?" slot with a "COLLECT ALL FOUR" heading above all four hero tiles, shown equally with no progress implied.
- Re-rendered the image and checked it twice. The first label overflowed its badge, so it was changed to two lines.

**Posts 1 and 2:** No visual changes. They were re-exported from the same script.

**Captions (`captions.md`):**
- Reduced emojis from 4–5 per caption to 1 per caption (🚀, 🃏, ⭐). Emoji bullets became plain bullets or numbers.
- Post 3 caption now says "the QR code printed on your box," so it refers to the real product, not the image.
- Added a note that the QR placeholder is labeled on the image.

**Kept unchanged, as instructed:** typography, visual style, prices, button wording, hashtags, and the licensing disclaimer on all three images.

### Approved Revisions
Approved on 2026-11-27. See Entry 12.

**Status:** Revised posts ready for final approval. The storyboard has not been started.

---

## Step 4.3 – Entry 6: 30-Second Commercial Storyboard

**Date:** 2026-11-27

### My Instructions
- Read `notes.md`, `creative-direction.md`, `launch-brief.md`, `website/index.html`, and `social-posts/captions.md` first.
- Create a 7-frame storyboard lasting exactly 30 seconds. Concept: **"The Galaxy Needs Its Heroes,"** a cinematic space adventure.
- Use my frame structure exactly:

| # | Frame | Duration | On-screen words |
|---|---|---|---|
| 1 | The Galaxy | 3s | "Somewhere in the galaxy..." |
| 2 | The Arrival | 4s | "Four heroes are about to arrive." |
| 3 | Meet the Heroes | 5s | "Spider-Man. Iron Man. Captain America. Thor." |
| 4 | What's Inside | 4s | "A different adventure in every box." |
| 5 | The Collection | 5s | "Four heroes. Four cards. One collection." |
| 6 | The Digital Challenge | 4s | "Scan. Play. Complete your collection." |
| 7 | Final Product Reveal | 5s | "Cosmic Crunch x Marvel. Get the 4-Box Bundle for $21.99." |

- Use Python to generate original visuals, with no Marvel artwork. Give each frame a shot description, on-screen words, and duration.
- Save everything in `storyboard/`, with a polished `storyboard.html` or `.pdf`. Keep the product, pricing, and visual identity consistent. Stop for approval.

### Claude's Work
Files saved in `storyboard/`:

| File | Description |
|---|---|
| `storyboard.html` | Presentation board: title, runtime summary, color-coded 30-second timeline, and one panel per frame (image, timecode, shot, on-screen words, duration, camera & motion, sound) |
| `frames/frame-1.png` … `frame-7.png` | 1280 x 720 (16:9) rendered frames |
| `frames/frame-1.svg` … `frame-7.svg` | Editable masters |
| `generate_storyboard.py` | Python script that rebuilds the frames and the HTML |

**Timing check:** 3 + 4 + 5 + 4 + 5 + 4 + 5 = **30 seconds**. The script checks this total automatically.

**Timecodes:** F1 0:00–0:03 · F2 0:03–0:07 · F3 0:07–0:12 · F4 0:12–0:16 · F5 0:16–0:21 · F6 0:21–0:25 · F7 0:25–0:30.

### Decisions Made
1. **Shared visuals:** The storyboard imports the drawing code from `social-posts/generate_posts.py`, so boxes, cards, emblems, hero colors, card numbers, the planet, and the QR placeholder match the website and posts exactly.
2. **Widescreen format:** Frames are 16:9 (1280 x 720), the standard commercial format, instead of the 1:1 Instagram square.
3. **On-screen words:** Shown as a lower-third title in the Bungee display font. Frame 7 uses the brand lockup plus the approved button wording, "Get the 4-Box Bundle – $21.99," with "Single boxes $5.99 · Limited edition" underneath.
4. **Character-shaped cereal (Frame 4):** Shown as golden pieces stamped with each hero's original emblem. This is an illustrative interpretation; the real piece shapes are not yet defined.
5. **QR code (Frame 6):** Clearly labeled "ILLUSTRATIVE PLACEHOLDER · Not a working QR code," as approved for the posts. The phone screen shows "Collect All Four" with all four heroes equal and no progress count.
6. **Disclaimer:** Every frame carries a small line: "Storyboard concept · Hypothetical Marvel licensing · Original illustrations." The HTML footer has the full disclaimer.
7. **Extra production notes:** Each frame includes suggested **camera & motion** and **sound** notes. These are additions for review, not part of my original structure.
8. **Copy rules:** No nutrition or health claims, no "innovative" or "revolutionary," and no superhero puns.

**Quality fixes during the build:** Frame 4's box was first drawn pouring from its bottom, so it was rotated to pour from the top, and the bowl was raised above the subtitle band. Frame 6's QR code covered the box name, so it was moved beside the box. The renderer ignores blur effects, so the glows in Frames 2, 4, 5, and 7 were changed to soft gradient halos.

### My Feedback
Approved as delivered. See Entry 13.

**Status:** Storyboard complete. Waiting for my approval.

---

## Step 4.4 – Entry 7: Launch-Week Metrics Plan (Excel)

**Date:** 2026-11-27

### My Instructions
- Read `notes.md`, `creative-direction.md`, `launch-brief.md`, `website/index.html`, `social-posts/captions.md`, and `steering-log.md`, and check the project's data folder for historical data.
- Create `metrics/launch_week_metrics.xlsx` tracking six launch-week measures: units sold, website conversion rate, advertising CTR, social media engagement rate, QR code scans, and four-box bundle sales percentage.
- For each metric include: definition, formula, target, actual-result column, variance, status, and why the target matters. Add a dashboard with a simple chart.
- Use historical data if available; otherwise research credible benchmarks with source and URL. Keep researched benchmarks separate from proposed targets. Never invent historical results, and explain all assumptions.
- Keep prices at $5.99 and $21.99. Also create `metrics/metric_definitions.md`. Do not start the pitch deck.

### Data Check
- No `data` folder and no historical `.csv`, `.xlsx`, or `.json` files exist in the project.
- No historical results are used. Actual cells are blank and show "Awaiting data."

### Claude's Work
| File | Description |
|---|---|
| `metrics/launch_week_metrics.xlsx` | Six sheets: Dashboard (KPI table and bar chart), Metrics Plan, Actuals Input, Assumptions, Benchmarks, Data Check |
| `metrics/metric_definitions.md` | Definitions, formulas, sources, assumptions, and target-setting logic |
| `metrics/build_metrics_workbook.py` | Python script (openpyxl) that rebuilds the workbook |

### Proposed Targets (awaiting my approval)
| Metric | Target | Basis |
|---|---|---|
| Units sold | 2,813 boxes | Assumption-based: 50,000 sessions × 2.5% = 1,250 orders; 375 bundles × 4 + 875 single orders × 1.5 |
| Website conversion rate | 2.50% | Between food & beverage benchmarks of 1.32% (IRP Commerce) and 4.58% (Dynamic Yield via Shopify) |
| Advertising CTR | 2.70% | Facebook traffic campaigns, 2026 (LocaliQ): Restaurants & Food 2.68%, Arts & Entertainment 2.71% |
| Social engagement rate | 3.50% | Above the 3.2% Instagram food & beverage average by views (Dash Social, H1 2026) |
| QR code scans | 563 | Assumption: 20% of boxes sold; 39% of US consumers report ever scanning a food-pack QR code (DNV) |
| Bundle sales % | 30% of orders | Assumption: no public benchmark found; supported by Mott poll (34% of parents weigh cost) |

### Decisions Made
1. **Live formulas:** Targets are calculated from editable assumption cells, so changing an assumption re-plans everything.
2. **Raw data entry:** Actuals are typed in as raw numbers (sessions, orders, clicks, etc.) on the Actuals Input sheet, and the workbook calculates each metric. This avoids hand-calculated errors.
3. **Variance units:** percentage points for rate metrics, unit difference for counts. Status shows "Achieved" when actual ≥ target.
4. **Engagement formula:** engagement ÷ views (reach), matching the Dash Social benchmark. The Rival IQ follower-based figure (0.36%) is listed as context only, because a new campaign account's follower count is a poor denominator.
5. **Bundle % defined by orders:** share of orders that are bundles, not share of units.
6. **Scope:** the units target covers direct-to-consumer website sales only, since no retail data exists.
7. **Color coding:** Blue = researched benchmark · Gold = proposed target · Pink = assumption · Yellow = data entry · Grey = calculated.
8. **Chart:** a horizontal bar chart showing target (100%, gold) vs. actual as a % of target (navy). The navy bars stay at 0% until real data is entered.
9. **Verification:** formulas were tested in a scratch copy with test inputs. All metrics, variances, statuses, and the summary calculated correctly. No test values were saved to the workbook.

### Source Caveats
- The Dynamic Yield 4.58% figure is a secondary citation via Shopify; the original page now redirects.
- A European Commission-linked QR experiment (24% average scan rate) appeared in search results but could not be opened (HTTP 403), so it was **not used**.
- The QR survey sources are self-reported, and one is vendor-published.

### My Feedback
I requested review checks before approving (see Entry 8). Approved in Entry 9.

**Status:** Metrics workbook complete. Waiting for my approval. Pitch deck not started.

---

## Step 4.4 – Entry 8: Metrics Workbook Review Checks

**Date:** 2026-11-27

### My Instructions
Before I approve the workbook:
1. Label the 50,000 website visits as a proposed planning assumption, not a historical benchmark.
2. Explain why 2.5% is the conversion target.
3. Make sure every external benchmark has a working source URL.
4. Check all six metric formulas and the variance calculations.
5. Confirm the dashboard updates automatically when actuals are entered.
6. Make sure no sample test data remains in the final workbook.
7. Add a note that launch targets are projections, not guaranteed results.

Do not change prices or the campaign concept. Record the checks and show the final assumptions.

### Review Checks and Results
| # | Check | What Claude did | Result |
|---|---|---|---|
| 1 | 50,000 visits label | Type changed to "Proposed planning assumption (NOT a historical figure, NOT an external benchmark)." The rationale now opens with "PROPOSED PLANNING ASSUMPTION." The Metrics Plan reference text also says "planning assumption, not historical." | Done |
| 2 | 2.5% explanation | Three-part reasoning added to Assumptions A4, the Metrics Plan reference, and `metric_definitions.md` | Done |
| 3 | Source URLs | Tested all 8 URLs. 7 returned HTTP 200. DNV blocks automated tools (HTTP 403) but opened and was confirmed during research. A "URL check" column was added to the Benchmarks sheet. | 8 of 8 working |
| 4 | Formulas and variance | Inspected all 6 stored formulas. Tested three scenarios (above target, below target, partial data with a zero denominator) against hand-calculated answers. | All passed |
| 5 | Dashboard auto-update | In every scenario, the dashboard actuals, status, chart values, and "targets achieved" count updated correctly. The workbook is set to recalculate fully when opened in Excel. | Confirmed |
| 6 | No test data | Tests ran only on scratch copies, which were then deleted. All 9 input cells in the delivered workbook are confirmed empty. | Confirmed |
| 7 | Projections note | A red banner, "All launch-week targets are PROJECTIONS for planning, not guaranteed results…", was added to the Dashboard, Metrics Plan, and Assumptions sheets, plus the Data Check sheet and `metric_definitions.md`. | Done |

**Unchanged:** prices ($5.99 / $21.99), product, campaign concept, the six metrics, and all target values.

### Final Assumptions Presented for Approval
| ID | Assumption | Value | Label |
|---|---|---|---|
| A3 | Launch-week website visits | 50,000 | Proposed planning assumption (not historical, not a benchmark) |
| A4 | Website conversion rate | 2.50% | Proposed planning assumption (benchmark-informed) |
| A5 | Bundle share of orders | 30% | Proposed planning assumption |
| A6 | Boxes per single-box order | 1.5 | Proposed planning assumption |
| A7 | QR scans per box sold | 20% | Proposed planning assumption (benchmark-informed) |
| A8 | Advertising CTR | 2.70% | Proposed planning assumption (benchmark-informed) |
| A9 | Social engagement rate | 3.50% | Proposed planning assumption (benchmark-informed) |

### My Feedback
Final assumptions and targets approved. See Entry 9.

**Status:** Review checks complete. Waiting for my approval. Pitch deck not started.

---

## Step 4.4 – Entry 9: Metrics Workbook Approved and Finalized

**Date:** 2026-11-27

### My Decision
I approve the final assumptions and targets. Finalize the workbook at `metrics/launch_week_metrics.xlsx`. Do not start the pitch deck.

### Approved Targets (final)
| Metric | Target |
|---|---|
| Units sold | 2,813 boxes |
| Website conversion rate | 2.50% |
| Advertising CTR | 2.70% |
| Social media engagement rate | 3.50% |
| QR code scans | 563 |
| Four-box bundle sales % | 30% of orders |

**Approved assumptions:** 50,000 launch-week visits (proposed planning assumption), 2.5% conversion, 30% bundle share, 1.5 boxes per single-box order, 20% QR scans per box, 2.7% CTR, 3.5% engagement. Prices unchanged at $5.99 per box and $21.99 for the 4-Box Bundle.

### Claude's Finalization
- Added an approval line to the workbook's Data Check sheet: "FINAL. Assumptions and targets approved by the project owner on 2026-11-27."
- Changed the status in `metric_definitions.md` to FINAL.
- Rebuilt and saved `metrics/launch_week_metrics.xlsx`. Confirmed: all 6 sheets present, assumption values match the approved list, and all 9 actual-data input cells are empty (no test data).
- No targets, prices, formulas, or the campaign concept were changed.

**Status:** Metrics workbook FINAL and approved. Waiting for my next instruction. Pitch deck not started.

---

## Step 4.5 – Entry 10: 60-Second Leadership Pitch Deck

**Date:** 2026-11-27

### My Instructions
- Read `notes.md`, `creative-direction.md`, `launch-brief.md`, `website/index.html`, `social-posts/captions.md`, `metrics/metric_definitions.md`, and `steering-log.md`.
- Create a six-slide deck, `pitch/cosmic_crunch_leadership_pitch.pptx`, about 60 seconds long:
  1. The Big Idea
  2. The Opportunity
  3. The Product
  4. Customer and Pricing ($5.99 / $21.99)
  5. Launch Strategy
  6. Success and The Ask (six metrics and approved targets, labeled as projections, ending with a request for approval)
- Use the website's cosmic identity: dark backgrounds, purple gradients, yellow accents, original illustrations. No paragraphs or overcrowding.
- Also create `pitch/presentation_script.md` (about 60 seconds). Do not create the bonus MP4. Stop for approval.

### Claude's Work
| File | Description |
|---|---|
| `pitch/cosmic_crunch_leadership_pitch.pptx` | 6 slides, 16:9, editable PowerPoint text and shapes, with the script in each slide's speaker notes |
| `pitch/presentation_script.md` | 143-word spoken script with per-slide timecodes (about 57–60 seconds) |
| `pitch/build_pitch.py` | Python script (python-pptx and cairosvg) that rebuilds the deck, artwork, and previews |
| `pitch/assets/` | Original artwork: background, boxes on planet, boxes row, cards fan, website mockup, QR phone |
| `pitch/preview/slide-1.png` … `slide-6.png` | Layout previews used to check each slide |

**Slide summary**
1. **The Big Idea:** product name, "Heroes of the Galaxy," the campaign line, and the four boxes on the planet
2. **The Opportunity:** three customer cards (kids & teens, parents, adult collectors) and three reasons collectibles work, with the Mott poll and General Mills sources cited
3. **The Product:** four hero boxes, four numbered cards, and an "In every box" checklist
4. **Customer and Pricing:** $5.99 single box vs. $21.99 bundle ("Collector's Pick," saves $1.97 vs. $23.96), plus three value-proposition points
5. **Launch Strategy:** website mockup, the three approved Instagram posts, the QR challenge phone (placeholder labeled), and a launch-week timeline
6. **Success & The Ask:** six approved targets (2,813 · 2.5% · 2.7% · 3.5% · 563 · 30%) under a "PROJECTED TARGETS, NOT GUARANTEED RESULTS" banner, the 50,000-visit planning-assumption footnote, and an Ask panel requesting approval of the launch, the pricing, and the campaign and metrics plan

### Decisions Made
1. **Shared artwork:** Reuses the approved drawing code and social-post images, so boxes, cards, emblems, colors, and the QR placeholder match every other deliverable.
2. **Fonts:** Headlines use Arial Black and body text uses Arial, so the deck displays correctly on any computer. The website's Bungee font is not installed on most machines and cannot be embedded with python-pptx.
3. **Editable deck:** All text is native PowerPoint text and can be edited. Only the illustrations and background are images.
4. **Website visual:** an illustrative mockup redrawn from the site's design, not a browser screenshot (no browser was available to capture one).
5. **Launch-week timeline (new proposal):** Day 1 website, bundle, launch post, and commercial premiere · Day 3 "Collect All Four" post · Day 5 "Collector's Experience" post · Days 1–7 paid social and daily metric tracking. The sequence follows the approved posts but has not been approved yet.
6. **The Ask:** requests approval of the launch, the pricing, and the campaign and metrics plan. No budget figure is included, because none exists in the project files.
7. **Script:** says "about twenty-eight hundred boxes" for the 2,813 target to sound natural when spoken; the slide shows the exact number.
8. **Rules followed:** no nutrition or health claims, no "innovative" or "revolutionary," no superhero puns, prices only $5.99, $21.99, $1.97 savings, and the hypothetical-licensing footer on every slide.

### Checks
- The deck has 6 slides at 13.33 × 7.5 in, each with speaker notes.
- Prices found in the deck: $5.99, $21.99, $1.97, $23.96 (all consistent).
- Previews were reviewed. Overflowing text on Slides 3 and 6 was fixed with explicit line breaks, and the cards on Slide 3 were enlarged.
- **Limitation:** PowerPoint and LibreOffice are not available here, so the previews approximate the final look (fonts render slightly differently). Please review the deck once in PowerPoint.

### My Feedback
Approved as delivered. See Entry 13.

**Status:** Pitch deck and script complete. Waiting for my approval. The MP4 commercial has not been created.

---

## Step 5 – Entry 11: Documentation Status Fixes

**Date:** 2026-11-27

### My Instructions
Fix the two out-of-date status lines found in the final review. Do not change any approved content, designs, prices, targets, or deliverables.

### Claude's Changes
| File | Line | Before | After |
|---|---|---|---|
| `social-posts/captions.md` | 3 | `**Status:** Revision 1. Waiting for final approval.` | `**Status:** Revision 1 – final version. All revisions requested in steering-log Entry 5 have been applied.` |
| `notes.md` | 32 | `To be completed after brainstorming with Claude.` | `Completed after brainstorming with Claude (see the sections below).` |

**Not changed:** captions, hashtags, images, prices, targets, designs, and all other deliverables. The new caption status does not claim my approval, because that approval is not yet recorded in this log.

**Status:** Status lines corrected. Remaining items from the final review: record my approvals of the posts, storyboard, and pitch deck; finalize the notes.md Step 5 draft; commit the project.

---

## Step 5 – Entry 12: Social Media Posts Approved

**Date:** 2026-11-27

### My Decision
I reviewed and approve all three social media posts. No design or content changes.

### Approved Deliverables (final, unchanged from Entry 5)
| File | Post |
|---|---|
| `social-posts/post-1-launch-announcement.png` / `.svg` | Post 1: Launch Announcement |
| `social-posts/post-2-collect-all-four.png` / `.svg` | Post 2: Collect All Four |
| `social-posts/post-3-collectors-experience.png` / `.svg` | Post 3: The Collector's Experience (labeled QR placeholder, "Collect All Four" row) |
| `social-posts/captions.md` | Captions and hashtags (one emoji per caption) |

**Claude's action:** Recorded this approval only. No images, captions, hashtags, prices, or designs were changed.

**Status:** Social media posts APPROVED. Next: storyboard review. Still pending: storyboard approval, pitch deck approval, finalizing the notes.md Step 5 draft, and committing the project.

---

## Step 5 – Entry 13: Final Approvals, Notes Finalized, Project Committed

**Date:** 2026-11-27

### My Decision
I approve all three social media posts, the storyboard, and the required pitch deck. Record all approvals, finalize the notes.md Step 5 draft, verify that all required deliverables exist, and commit the completed project to GitHub. Do not make unnecessary changes to approved content.

### Approval Record (all deliverables)
| Deliverable | Files | Approved in |
|---|---|---|
| Landing page | `website/index.html` | Entries 1–3 ("The website is approved.") |
| Social media posts | `social-posts/` (3 posts and `captions.md`) | Entry 12, reconfirmed here |
| 30-second storyboard | `storyboard/storyboard.html`, `storyboard/frames/` | **Entry 13**: approved as delivered, including the 16:9 format, the emblem-stamped cereal in Frame 4, the Frame 7 end card, and the camera & sound notes |
| Metrics workbook | `metrics/launch_week_metrics.xlsx`, `metric_definitions.md` | Entry 9 |
| Pitch deck and script | `pitch/cosmic_crunch_leadership_pitch.pptx`, `presentation_script.md` | **Entry 13**: approved as delivered, including the Arial Black / Arial fonts, the Slide 5 website mockup and launch-week timeline, and the "about twenty-eight hundred" script rounding |

### Claude's Actions
- Recorded these approvals. Replaced the six "To be added after review" placeholders in Entries 3, 4, 6, 7, 8, and 10 with accurate pointers to where each approval is recorded.
- Finalized `notes.md` Step 5 by removing the "DRAFT – for my review" label from its heading. The content is unchanged.
- Verified that all required deliverables exist, then committed the project to the `main` branch and pushed it to GitHub.
- No designs, prices, targets, captions, images, or other approved content were changed.

**Status:** PROJECT COMPLETE. All deliverables approved and committed. The bonus MP4 commercial was not created, as instructed.
