
# Cosmic Crunch – Product Launch Challenge

## Step 1: My Original Ideas

### Idea 1: Cosmic Crunch Marvel Bites
Product: Small, colorful Marvel Studios shaped crunchy bites for Marvel fans.
Target customer: Marvel fans and general young people.
Why I think people would buy it: Fun, Something new, Huge Marvel fanbase

### Idea 2: Cosmic Crunch After Dark
Product: A late-night snack collection with different flavors and textures.
Target customer: College students who study or work late.
Why I think people would buy it: Offers convenient snacks for late-night cravings.

### Idea 3: Cosmic Crunch Mystery Universe
Product: Surprise snack boxes containing mystery flavors and collectible cards.
Target customer: Young adults and people who enjoy trying new products.
Why I think people would buy it: The surprise element makes each purchase exciting.

### Idea 4: Cosmic Crunch Study Fuel
Product: Portable snack boxes with different snack combinations.
Target customer: College students and busy young professionals.
Why I think people would buy it: Easy to carry to classes, libraries, and workplaces.

### Idea 5: Cosmic Crunch Customization
Product: A pop-up experience where customers create their own cereal and snack combinations.
Target customer: Families, college students, and young adults.
Why I think people would buy it: Customers enjoy customizing their own products and experiences.

## Step 1: Final Product Selection
Completed after brainstorming with Claude (see the sections below).

### Selected Product
Cosmic Crunch x Marvel: Heroes of the Galaxy

### Ideas I Combined
1. My original idea of Marvel superhero-shaped cereal.
2. Claude's collectible product concept.
3. Claude's interactive product experience concept.

### My Creative Contribution
I combined these ideas into a four-box collectible cereal collection. Each box features a different Marvel superhero, character-shaped cereal, a collectible superhero card, and a QR code connecting customers to a digital superhero challenge.

### Ideas I Rejected
I decided not to use ordinary cereal flavors, basic merchandise, or unrelated technology products because they did not fit the direction I wanted for this launch.

### Why I Selected This Product
I selected this concept because it combines food, entertainment, and collecting. It also creates opportunities for creative packaging, social media marketing, and an interactive customer experience.

---

## Step 5: Reflection

*Sources: `steering-log.md` entries and the delivered files. Each example below points to where it is recorded.*

### PART 1: Three Places I Made the Project My Own

#### 1. Collection tracker in Social Post 3 (steering-log Entries 4 and 5)
- **What Claude originally suggested:** Post 3 showed a "MY COLLECTION · 3/4" tracker, with three hero tiles filled in and a "?" slot for the fourth card, "to encourage completing the set" (Entry 4, Assumption 3).
- **What I decided instead:** I replaced the 3/4 tracker with a "Collect All Four" heading and all four heroes shown equally (Entry 5, Feedback 3). In the same review I required the QR code to stay a clearly labeled illustrative placeholder that does not imply it works (Entry 5, Feedback 2).
- **Why:** I did not want the post to suggest that a customer had already collected three cards. The final image in `social-posts/post-3-collectors-experience.png` invites people to collect all four without implying progress they have not made.

#### 2. Emoji use in the Instagram captions (steering-log Entries 4 and 5)
- **What Claude originally suggested:** Captions with emoji bullets and engagement prompts. Each caption had about 4–5 emojis (Entry 4, Assumption 4).
- **What I decided instead:** Keep emojis but use them moderately (Entry 5, Feedback 4). The final captions in `social-posts/captions.md` use one emoji each (🚀, 🃏, ⭐) and plain bullets or numbers.
- **Why:** I wanted the captions to stay playful without the emojis crowding the message.

#### 3. Call-to-action button wording on the website (steering-log Entries 2 and 3)
- **What Claude originally suggested:** Mixed button labels on the landing page: "Get the Bundle · $21.99," "Choose a Hero," and "Shop Single Boxes · $5.99" (Entry 2, Open Items).
- **What I decided instead:** Every bundle button says "Get the 4-Box Bundle – $21.99" and every single-box button says "Choose Your Hero – $5.99," with no change to the design or layout (Entry 3).
- **Why:** I wanted one consistent call to action that always shows the product and its price. The same "Get the 4-Box Bundle – $21.99" wording was then carried into the social posts, the storyboard's final frame, and the pitch deck.

---

### PART 2: Three Quality Checks

#### Check 1: Price and call-to-action consistency (website → social posts → storyboard → pitch deck)
- **What was checked:** Every deliverable uses only the approved prices, $5.99 per box and $21.99 for the 4-Box Bundle (saving $1.97 vs. $23.96), with the approved button wording. The website's button links were also checked to make sure they point to sections that exist (Entry 3).
- **What was corrected:** Three website buttons had inconsistent wording ("Get the Bundle · $21.99," "Choose a Hero," "Shop Single Boxes · $5.99"). They were changed to "Get the 4-Box Bundle – $21.99" and "Choose Your Hero – $5.99." The single-box pricing button was relinked to the hero collection section (Entry 3).
- **Evidence:** `website/index.html`; `social-posts/captions.md`; `storyboard/storyboard.html` (Frame 7); the pitch deck check, which found only $5.99, $21.99, $1.97, and $23.96 (Entry 10).

#### Check 2: QR-code placeholder, licensing disclaimers, and images
- **What was checked:** That the QR code never looks like a working code, that every image carries the hypothetical-licensing disclaimer, and that only original illustrations are used, with no official Marvel artwork (Entries 1, 4, 5, 6).
- **What was corrected:** In Post 3, a label was added under the QR code: "ILLUSTRATIVE PLACEHOLDER · Not a working QR code." The phone text "Scan the QR code on your box" became "Every box has a QR code for the digital superhero challenge," and the Post 3 caption now refers to "the QR code printed on your box" (Entry 5). The same labeled placeholder and disclaimer were applied to storyboard Frame 6 and every storyboard frame (Entry 6).
- **Evidence:** `social-posts/post-3-collectors-experience.png`; `social-posts/captions.md`; `storyboard/frames/frame-6.png`; website footer disclaimer.

#### Check 3: Metrics workbook accuracy and honesty (Entry 8)
- **What was checked:**
  1. That the 50,000 website visits are clearly labeled as an assumption.
  2. That the 2.5% conversion target is explained.
  3. That every benchmark has a working source URL.
  4. That all six formulas and variance calculations are correct.
  5. That the dashboard updates automatically when actuals are entered.
  6. That no test data remains in the workbook.
  7. That targets are labeled as projections.
- **What was corrected:**
  - The 50,000 visits were relabeled "Proposed planning assumption (NOT a historical figure, NOT an external benchmark)."
  - A three-part explanation of the 2.5% target was added.
  - A "URL check" column was added. 8 of 8 sources work; the DNV site blocks automated tools but loads in a browser.
  - A "projections, not guaranteed results" banner was added to the Dashboard, Metrics Plan, and Assumptions sheets.
  - The formulas were tested in three scenarios (above target, below target, and partial data with a zero denominator), and all passed. No formula changes were needed.
  - All 9 actual-data cells were confirmed empty.
- **Evidence:** `metrics/launch_week_metrics.xlsx` (Assumptions, Benchmarks, Dashboard, Data Check sheets); `metrics/metric_definitions.md`, section 6.
