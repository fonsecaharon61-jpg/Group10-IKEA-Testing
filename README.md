# Group10-IKEA-Testing

BAM-3014 Basics of Software Testing, Final Group Project (Lambton College, Fall 2026).

We act as a small QA team testing the **IKEA Canada** website (https://www.ikea.com/ca/en/) before a major release. This repository holds our Selenium automation for two customer flows.

## The two automated flows

| Flow | What it tests | Data-driven test | Negative test |
|---|---|---|---|
| **Flow 1: Product search** | Searching for a product, finding a matching result and opening its product page | 3 search terms from `data/search_terms.csv` | 2 nonsense searches from `data/invalid_search_terms.csv` must show "There are no results" |
| **Flow 2: Cart and quantity** | Adding a product to the cart and updating the quantity | 3 products and quantities from `data/cart_items.csv` | 2 invalid discount codes from `data/invalid_discount_codes.csv` must show "Please enter a valid discount code." |

### Assertions

**Flow 1: Product search**
- The search returns at least one product.
- At least one result matches the keyword. We check all results, not just the first, because IKEA sometimes lists related products first.
- The product page shows the correct name, a price and an Add to cart button.

**Flow 2: Cart and quantity**
- The cart icon shows 1 item after adding.
- The product in the cart matches the product page.
- The quantity box and cart icon both show the new quantity.
- The cart total equals unit price × quantity.

**Negative tests**
- The correct error or no-results message appears.
- For Flow 2, the discount field is flagged as invalid and the total does not change.

All waits are explicit waits (`WebDriverWait`), with no fixed sleep timers. Every test opens a fresh Chrome window, so each one starts with an empty cart. **The tests stop at the cart and never go to checkout or complete a purchase.**

## Project structure

```
Group10-IKEA-Testing/
├── data/
│   ├── search_terms.csv            # Flow 1 test data
│   ├── invalid_search_terms.csv    # Flow 1 negative test data
│   ├── cart_items.csv              # Flow 2 test data
│   └── invalid_discount_codes.csv  # Flow 2 negative test data
├── tests/
│   ├── conftest.py                 # browser setup, shared helpers, screenshot on failure
│   ├── test_flow1_search.py        # Flow 1
│   └── test_flow2_cart.py          # Flow 2
├── pytest.ini
└── requirements.txt
```

## How to run the tests

**Requirements:** Python 3, Google Chrome and Git. Selenium downloads the matching ChromeDriver automatically.

1. Clone the repository:
   ```
   git clone https://github.com/gbemisolajimoh00-source/Group10-IKEA-Testing.git
   cd Group10-IKEA-Testing
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
   On macOS or Linux, activate it with `source .venv/bin/activate` instead.
3. Install the packages:
   ```
   pip install -r requirements.txt
   ```
4. Run all tests:
   ```
   pytest
   ```
   Or run one flow at a time:
   ```
   pytest tests/test_flow1_search.py
   pytest tests/test_flow2_cart.py
   ```

If a test fails, a screenshot is saved automatically in the `screenshots/` folder as evidence for the defect log.

## Changing the test data

To test different products, search terms or quantities, edit the CSV files in `data/` and run the tests again. No code changes are needed. For example, to change the BILLY quantity, edit its row in `data/cart_items.csv`:

```
/ca/en/p/billy-bookcase-white-20522046/,4
```
## 4. Defect Log and Usability Study

Two first-time users completed all three test scenarios on the IKEA Canada website (ikea.com/ca/en) without help. Finding and checking products worked as expected for both, but both struggled to find IKEA's online design tool, which is the main finding of this study and the source of every issue logged below.

### 4.1 Defect Log

No functional defects were found during the usability sessions: both participants completed every step of the three tasks on the live site. As the brief allows, the log below records the five most significant **usability issues** instead, each reproducible on the live site and timestamped in the session recordings. Section 4.6 explains each one in detail.

| Defect ID | Title | Steps to Reproduce | Expected vs Actual Result | Severity | Priority | Status | Evidence | Found By |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DEF-01 | Searching "wardrobe" does not lead to the wardrobe design tool; only "closet" does | 1. Open ikea.com/ca/en. 2. Type "wardrobe" in the search bar. 3. Look for the online planner. 4. Repeat with "closet". | **Expected:** a search for "wardrobe" shows the wardrobe planner. **Actual:** "wardrobe" returns products and a storage guide; the planner only appears when searching "closet". Participant 1 searched for 3 minutes (04:50–07:53) before finding it. | High | High | Open | P1 recording 04:50–07:53 | Usability |
| DEF-02 | "Wardrobe planning" option opens appointment booking instead of the planner | 1. Open Ideas & design. 2. Select Planning and design services. 3. Select the wardrobe planning option. | **Expected:** the option opens the online wardrobe planner. **Actual:** it leads to booking an online appointment with a designer. | Medium | High | Open | P1 recording 06:13 | Usability |
| DEF-03 | Main menu has no direct link to the self-service design tools | 1. Open the main menu. 2. Look for a way to design furniture yourself. | **Expected:** a clear "Design it yourself / Planners" entry. **Actual:** both participants went to Ideas & design first and did not find the tool there; Participant 2 returned to the home page to start again. | Medium | High | Open | P1 recording 05:50; P2 recording 03:07–03:23 | Usability |
| DEF-04 | Tool name "IKEA Kreativ" does not tell users what it does | 1. Open Planning and design services. 2. Read the first option, IKEA Kreativ. | **Expected:** a name or label that says it is a free online design tool. **Actual:** Kreativ is listed first, but Participant 1 skipped it and said afterwards she did not see it as a design-it-yourself tool. | Low | Medium | Open | P1 recording 05:50; post-session comment | Usability |
| DEF-05 | Checkout does not make clear whether sign-in is needed; guest checkout depends on the product | 1. Finish a design and go to checkout. 2. Look for a way to continue without an account. 3. Repeat with a product with different availability. | **Expected:** a visible guest checkout option on every order, or a message saying why sign-in is needed. **Actual:** Participant 2 hesitated over whether he had to log in before finding guest checkout; guest checkout is only offered for some products and the reason is not shown. | Low | Medium | Open | P1 recording 11:16; P2 recording 04:06–05:20 | Usability |

#### Bug of the Project: DEF-01

DEF-01 is our nomination for Bug of the Project. It cost Participant 1 three minutes and four wrong turns on the longest task, and it is the issue most likely to make a real customer give up or book a paid design service they did not need. Searching for "wardrobe" is the most natural way for a customer to start designing a wardrobe, and the site does not reward it. DEF-03 is the only issue that affected both participants, and it compounds DEF-01: when search fails, the menu does not offer a way out either.

### 4.2 Usability Study Method

#### Participants and recruitment

Two participants took part. Neither is enrolled in BAM-3014, and neither had used the IKEA website before. Each session was run one to one on MS Teams with screen sharing and recorded from start to finish. Section 4.3 describes the two participants.

#### Consent and instructions

Each recording begins with the facilitator asking for verbal consent to record the screen and voice, followed by a clear spoken "yes" from the participant. The facilitator then read the same opening script to both participants: we were testing the website, not them; there were no right or wrong answers; they should think out loud; and the facilitator could not help during a task. This part took 1 minute 50 seconds with Participant 1 and 1 minute 55 seconds with Participant 2.

#### How the tasks were run

The three tasks were given one at a time, in the same order and with the same wording for both participants. Each task described a goal, never the steps, so we could see how a first-time visitor finds their own way. The facilitator stayed neutral, gave no hints and wrote down the recording time of every action, hesitation, wrong turn and comment. No time limit was enforced; time on task was measured from the recordings, from the moment the participant started working on a task until they said they were done.

#### How results were measured

Each task was rated as **Yes** (all deliverables met), **Partial** (some deliverables met, or the participant needed repeated wrong turns) or **No** (the participant gave up or the result did not meet the goal). An error is any wrong click, wrong page, backtrack, wrong item chosen or incorrect value reported. Each problem observed was then mapped to one of Nielsen's 10 usability heuristics and rated on Nielsen's 0–4 severity scale.

### 4.3 Participant Profiles

The two participants are both in their twenties and use technology every day, but they differ in their field, in how they use technology and in their prior contact with IKEA.

#### Participant 1

Participant 1 is a woman in her twenties who studies health sciences and also works. She uses technology every day for school and work and is comfortable with it as an everyday user rather than a specialist. She knows IKEA from shopping in the physical store but had never used the website. Her session lasted 16 minutes.

**Recording:** [P1 video link - add OneDrive link here]

#### Participant 2

Participant 2 is a man in his twenties who works in technology, so using software and websites is part of his daily work. He had never used or bought anything from the IKEA website. His session lasted about 6 minutes.

**Recording:** [P2 video link - add OneDrive link here]

### 4.4 Test Scenarios: Expected vs Actual Results

Each scenario below sets out what we asked the participants to do, what we expected a successful first-time visitor to do, and what each participant actually did, with a comparison of their times.

#### Task 1: Find a product that fits a space

##### What we asked the participants to do

The participants were told they had just moved into a new apartment and had a free spot in the living room for a bookcase or shelving unit. The space measured 90 cm wide, 40 cm deep and 180 cm tall, and the unit had to fit inside it. Their goal was to find one shelving unit or bookcase on the IKEA website that fits the space and matches at least two of three features: white or a light colour, at least 120 cm tall, and a price of $150 or less. When they thought they had found it, they had to name the product and explain how it fits and which features it matches.

##### What this task tests

Whether a first-time visitor can find a suitable product using search, menus or filters, and can confirm that it fits the space using the dimensions on the product page. It exercises search and navigation, category pages, the size, colour and price filters, and the clarity of the product page.

##### Expected outcome

We expected participants to start either with the search bar (for example "bookcase") or with the main menu (Storage and organisation, then Bookcases and shelving units). They would then apply filters such as colour, price, width or depth, open a candidate product page, read its width, depth, height and price, and compare them against the space and the three features. A successful result ends on a product page for a unit whose listed dimensions fit within 90 x 40 x 180 cm and which matches at least two of the three features, with the participant checking the dimensions rather than guessing.

##### Actual result: Participant 1

Participant 1 started the task at 01:50 and went straight to the search bar at the top of the page to search for a bookcase. As soon as the results opened, she used the size filters in the left panel to match the space. At 02:39 she was still comparing sizes, pressing the filter options to narrow the list to the best fits. At 03:10 she opened the product's measurements and confirmed the width, depth and height fit the space, and she finished at 03:20. The product she chose was not recorded by name.

##### Actual result: Participant 2

Participant 2 started at 01:55 and also went directly to the search bar, typing "bookcase". By 02:01 he had recognised that he needed to match the size of the space and used the filters to limit the results to units that fit. At 02:40 he completed the task by choosing the HEMNES bookcase in white stain, which meets the colour feature. He described the task as simple, with the right amount of product detail.

##### Time comparison

| Participant | Start–end | Time on task | Errors | Completed |
| --- | --- | --- | --- | --- |
| Participant 1 | 01:50–03:20 | 1:30 | 0 | Yes |
| Participant 2 | 01:55–02:40 | 0:45 | 0 | Yes |

##### Expected vs actual

The actual results matched our expectations. Both participants followed the expected search-first path, used the size filters rather than guessing, and reached a suitable product without a single wrong turn. Participant 2 was twice as fast, mostly because he applied the filters within six seconds of searching. The search bar, filters and product pages worked as intended for both.

#### Task 2: Design it, then get it ready for delivery

##### What we asked the participants to do

The participants were asked to design their own storage furniture, such as a wardrobe, a kitchen or other storage, using one of IKEA's online design tools. They had to find and open a design tool, create a design no more than 200 cm wide in one colour or finish of their choice, get the design ready to order with delivery to the postal code M5V 2T6, and tell us the total cost shown, including delivery. There was no budget limit, and they were told to stop before paying and not to enter any personal or payment information.

##### What this task tests

Whether a first-time visitor can find and operate IKEA's design (planning) tool, create a design that meets stated requirements, move it to the cart and discover the delivery cost for a given postal code. It exercises how easy the planners are to find, how usable the planner is, the step from the planner to the cart, and how clearly delivery and total costs are shown.

##### Expected outcome

We expected participants to find a planner from the home page, the top menu, a category page or a search such as "planner" or "design"; choose an item to design and build it within 200 cm in a single finish; add the design to the cart, noting any request to log in; then open the cart, choose delivery, enter the postal code and read out the delivery cost and the total. A successful result is a design that meets both requirements, sitting in the cart, with delivery calculated for M5V 2T6 and a total cost that matches the screen, all without entering personal information.

##### Actual result: Participant 1

Participant 1 started at 04:50 by searching the top bar for a wardrobe, expecting to find a design tool, but the results led her to the storage guide instead of an online planner. After several attempts, at 05:50 she opened Ideas & design and chose Planning and design services. IKEA Kreativ was the first option on that page, but she passed it by; after the session she explained that it did not look like the "design it yourself" tool she expected. She then chose a wardrobe planning option, which at 06:13 only offered to book an online appointment with a designer. At 06:50 she went back to the search bar and searched "wardrobe" again, with the same result.

At 07:53 she tried "closet" instead, and this time the closet design tool appeared and took her to the planner. From there the tool worked well: she followed its instructions and arranged the closet to meet the task's requirements. At 11:16 the design was finished, and the next page showed the total package cost, financing options, delivery details and a breakdown of every part, without asking for any personal information. She selected the store with no trouble and finished at 12:00, reporting a total of $980 with free delivery. Guest checkout was available for her design, which she valued because she did not want to share her data.

##### Actual result: Participant 2

Participant 2 started at 03:07 and looked unsure where to begin, so he went to Ideas & design. At 03:23 he clicked back to the home page to start fresh and searched "storage cabinet". From the results he spotted the Design button in the corner of the page and went straight to the planning tool. He completed his design by 04:06, 59 seconds after starting the task, and moved on to find the delivery cost. Before checking out, he checked that delivery was available by entering the postal code M5V 2T6. At checkout he hesitated over whether he had to log in, then found the guest checkout option. The final cost included a $59 delivery fee for Toronto. He moved on to the next task at 05:20.

##### Time comparison

| Participant | Start–end | Time on task | Errors | Completed |
| --- | --- | --- | --- | --- |
| Participant 1 | 04:50–12:00 | 7:10 | 4 | Yes |
| Participant 2 | 03:07–05:20 | 2:13 | 1 | Yes |

##### Expected vs actual

Both participants completed every deliverable, but neither followed the expected path. We expected the planner to be reachable from the menu or from a search such as "wardrobe" or "design"; in practice, both went to Ideas & design first and did not find it there, and Participant 1's "wardrobe" searches never led to it. Participant 1 spent 3 minutes and 4 wrong turns before reaching the planner, while Participant 2 recovered after 16 seconds by restarting and searching a broader term. Once inside the planner, both designed, priced and prepared the order without difficulty, and both reached the cost and delivery information without entering personal data. The planner itself met our expectations; the route to it did not.

#### Task 3: Check stock in a Toronto store

##### What we asked the participants to do

The participants were told they had decided to buy the KALLAX shelf unit in white, 77x147 cm, and wanted to pick it up in person at the Toronto store that day. They had to use the postal code M5V 2T6 to set their location so the website shows the right store, find the product and its availability, and tell us which store the site shows and how many units are available.

##### What this task tests

Whether a first-time visitor can set a location and find how many units of a specific article are in stock at a Toronto store. It exercises location and store selection, whether the site remembers the location across pages, and how clearly the store name and stock quantity are shown.

##### Expected outcome

We expected participants to find the place to set their location (the header, a store selector or the availability area on a product page), enter the postal code, search for the KALLAX unit by name or article number, open its product page and read the store name and the quantity or stock status. A successful result is a correct store and quantity that match the screen.

##### Actual result: Participant 1

Participant 1 started at 14:46 and went directly to the search bar to look for the item named on the task card. Within 5 seconds of the results loading, the product description showed how many units were available and in which store, for the location already selected during Task 2. She finished at 14:51 without any wrong turns.

##### Actual result: Participant 2

Participant 2 started at 05:20, searched for the item and located its availability within 10 seconds: 26 units were available. He finished at 05:42 and made no complaints about the website, describing it as easy to use.

##### Time comparison

| Participant | Start–end | Time on task | Errors | Completed |
| --- | --- | --- | --- | --- |
| Participant 1 | 14:46–14:51 | 0:05 | 0 | Yes |
| Participant 2 | 05:20–05:42 | 0:22 | 0 | Yes |

##### Expected vs actual

The result was better than expected. We expected participants to set the postal code first and then look for the stock panel; instead, both searched for the product straight away and found the store and stock count at the top of the results within seconds, because the location chosen in Task 2 carried over. The site's stock information is accurate, immediate and easy to read, and it can be switched to another store if needed.

### 4.5 Task Metrics Summary

Both participants completed all three tasks. Participant 2 needed 3 minutes 20 seconds of task time against 8 minutes 45 seconds for Participant 1, and almost all of the gap comes from Task 2, where Participant 1 made four wrong turns looking for the design tool.

| Task | Participant | Completed | Time on task | Errors |
| --- | --- | --- | --- | --- |
| Task 1: Find a product | Participant 1 | Yes | 1:30 | 0 |
| Task 1: Find a product | Participant 2 | Yes | 0:45 | 0 |
| Task 2: Design and delivery | Participant 1 | Yes | 7:10 | 4 |
| Task 2: Design and delivery | Participant 2 | Yes | 2:13 | 1 |
| Task 3: Store stock | Participant 1 | Yes | 0:05 | 0 |
| Task 3: Store stock | Participant 2 | Yes | 0:22 | 0 |
| **Total** | Participant 1 | 3 of 3 | 8:45 | 4 |
| **Total** | Participant 2 | 3 of 3 | 3:20 | 1 |

### 4.6 Usability Issues

All five issues come from Task 2: four concern finding the design tool and one concerns checkout. Severity uses Nielsen's 0–4 scale, where 0 is not a usability problem and 4 is a usability catastrophe.

#### Issue 1: "Wardrobe" searches never reach the design tool (DEF-01)

**What happened:** Participant 1 searched "wardrobe" at 04:50 and again at 06:50, and both times the results showed products and a storage guide but no planner. Only when she searched "closet" at 07:53 did the design tool appear.

**Recording timestamp:** P1 04:50, 06:50 and 07:53.

**Heuristic violated:** #7 Flexibility and efficiency of use. The site accepts only one route to the tool and does not adapt to the words customers actually use.

**Severity:** 3 (Major). It cost 3 minutes on the main design task and could easily lead a customer to give up.

**Recommendation:** add synonyms (wardrobe, closet, PAX, planner, design) to site search so that all of them show the planner as the first result.

#### Issue 2: "Wardrobe planning" leads to appointment booking (DEF-02)

**What happened:** under Planning and design services, Participant 1 chose a wardrobe planning option expecting the online tool, but at 06:13 it only offered to book an appointment with a designer.

**Recording timestamp:** P1 06:13.

**Heuristic violated:** #4 Consistency and standards. A link labelled as planning behaves like a booking page, so its label does not match what it does.

**Severity:** 3 (Major). It sends customers who want a free tool towards a paid service.

**Recommendation:** label paid services clearly (for example "Book a designer") and keep them separate from the free online planners, each with its own link.

#### Issue 3: No route to the design tools from the main menu (DEF-03)

**What happened:** both participants looked for the design tool under Ideas & design and did not find it there. Participant 1 ended up in Planning and design services at 05:50; Participant 2 gave up on the menu and returned to the home page at 03:23.

**Recording timestamp:** P1 05:50; P2 03:07–03:23.

**Heuristic violated:** #6 Recognition rather than recall. Users have to know or guess where the tool is, because nothing in the menu shows it.

**Severity:** 3 (Major). It was the only issue that affected both participants.

**Recommendation:** add a "Design it yourself" item to the main menu and a planner banner on the wardrobe, kitchen and storage category pages.

#### Issue 4: The name "IKEA Kreativ" does not explain the tool (DEF-04)

**What happened:** Kreativ was the first option on the Planning and design services page, but Participant 1 skipped it. After the session she said it did not look like the "design it yourself" tool she was expecting.

**Recording timestamp:** P1 05:50, plus her post-session comment.

**Heuristic violated:** #2 Match between system and the real world. The brand name uses IKEA's own term rather than words that describe what the tool does.

**Severity:** 2 (Minor). Users can still reach a planner another way, but the most direct option is wasted.

**Recommendation:** add a plain-language subtitle under the name, for example "Design your room online, free".

#### Issue 5: Unclear whether sign-in is needed at checkout (DEF-05)

**What happened:** at checkout, Participant 2 hesitated over whether he had to log in before finding the guest checkout option. Participant 1 was able to use guest checkout for her design, but the site only offers it for some products, depending on availability, and does not explain why.

**Recording timestamp:** P1 11:16; P2 04:06–05:20.

**Heuristic violated:** #1 Visibility of system status. Users cannot see up front whether they can continue without an account.

**Severity:** 2 (Minor). It causes hesitation but did not stop either participant.

**Recommendation:** show "Continue as guest" as a clear option beside sign-in on every order, or explain on the summary page when sign-in is required.

### 4.7 Differences Between Participants

Both participants completed every task, but Participant 2 had finished his design 59 seconds after starting Task 2, while Participant 1 needed 3 minutes and four wrong turns just to find the tool. The site works well for anyone who knows where to look; the design tools are where less confident searching breaks down.

#### Where they behaved the same

Both went straight to the search bar in Tasks 1 and 3 and finished those tasks quickly with no errors, using the size filters in Task 1. Both first looked for the design tool under Ideas & design and did not find it there. Both valued being able to see costs and check out without an account: Participant 1 used guest checkout to avoid sharing her data, and Participant 2 used it after hesitating over login.

#### Where they behaved differently

Participant 2 abandoned his wrong turn after only 16 seconds, went back to the home page, searched a general term ("storage cabinet") and scanned the page for a Design button. Participant 1 kept searching "wardrobe", the word for the item she wanted, and only found the tool by switching to "closet". Participant 2 also checked delivery availability for the postal code before checkout, while Participant 1 relied on the summary page shown after the design. Overall, Participant 2 worked about two and a half times faster.

#### What this tells us about the site's users

Search, filters and live stock information serve first-time visitors well, whatever their background. Finding the design tools, however, depends on technical confidence: a technology worker scans the interface and changes approach quickly, while an everyday user trusts her own keyword and is sent to paid services instead. Knowing the IKEA store did not help Participant 1 either. Since most IKEA customers are not technology workers, making the design tools reachable from the menu and from common words like "wardrobe" (DEF-01 and DEF-03) should be the first fix.

### 4.8 Conclusion

The IKEA website is user-friendly for its core shopping tasks: both participants found a product that fits, checked stock in seconds, and saw clear costs and delivery details without giving personal information. The weak point is the route to the online design tools. Fixing how users reach them, through search synonyms, a menu entry and clearer labels, would make the self-design journey as smooth as the rest of the site.

## Latest results

Run on Nov 29, 2026 (Windows 11, Chrome, Python 3.14, Selenium 4.53, pytest 9.2):

| Flow | Result | Time |
|---|---|---|
| Flow 1: Product search | 5 passed | 1 min 35 s |
| Flow 2: Cart and quantity | 5 passed | 1 min 36 s |
| **Total** | **10 passed, 0 failed** | |

## Team

| Member | Role |
|---|---|
| Agnes Gbemisola Jimoh | Automation Lead |
| Nicolas Fonseca De Haro | Usability Lead |
| Precious Adesola Ojo | Project Coordinator and Presentation Lead |
| Prasun | Test Plan and Documentation Lead |
| Yatin Singh | Test Cases and Defect Log Lead |
