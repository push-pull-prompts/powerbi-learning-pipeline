# Task 6 · The <span class="qm-hl">kitchen sink</span> 🧽

<div class="qm-pills">
<span class="qm-pill">⏱ 20 to 25 min</span>
<span class="qm-pill qm-due" data-lesson="task-06"></span>
<span class="qm-pill">📦 Data: a messy snack shop file (download below)</span>
</div>

<div class="qm-lesson-bar" data-lesson="task-06"></div>

**Mission:** a snack shop's till machine spat out a sales file, and it's a disaster. Junk rows on top, city names in every possible spelling, rupee signs stuck to the numbers, blank rows, copy-pasted duplicates and a TOTAL row hiding at the bottom. Clean it, then find out which city really sells the most.

Up to now the Financial Sample came pre-washed, like vegetables from a fancy supermarket. Real data comes straight from the farm, mud included. **Power Query** is the kitchen sink where you wash it before cooking. And the best bit: it remembers every wash step, so next month's file gets cleaned with one click.

<div class="qm-step" data-id="t6-s1" markdown>
### <span class="qm-num">1</span> Get the muddy file

1. Download the file: [📥 snack-shop-sales-messy.csv](../data/snack-shop-sales-messy.csv)
2. In Power BI Desktop: **Home → Get data → Text/CSV**, pick the file.
3. In the preview window, click **Transform Data** (not Load!).

A new window opens. That's the Power Query Editor, your kitchen sink.

**Gotcha:** **Load** skips the sink and throws the muddy vegetables straight into the pot. Always **Transform Data** when a file looks even slightly weird.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t6-s2" markdown>
### <span class="qm-num">2</span> Throw away the junk on top

Look at the right side: **Applied Steps**. That's your recipe, one line per thing done to the data. Power BI already guessed a couple of steps (like **Promoted Headers** and **Changed Type**). Its guesses are wrong here, because of the junk rows. Delete every step except **Source** by clicking the ❌ next to each one.

Now:

1. **Home → Remove Rows → Remove Top Rows**, type **2**, OK. The "Snack Shop sales export" lines are gone.
2. **Home → Use First Row as Headers**. Now the columns are called Order ID, Order Date, City and so on.

**Gotcha:** Power BI adds a new **Changed Type** step on its own right after this. Delete it too. We'll set the types ourselves in step 4, properly.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t6-s3" markdown>
### <span class="qm-num">3</span> One city, one spelling

Click the little ▾ on the **City** column. You'll see "Mumbai", "  mumbai", "MUMBAI " and friends. To Power BI, those are all different cities. 🙃

Select the **City** column, then:

1. **Transform → Format → Trim** (removes the extra spaces at the start and end).
2. **Transform → Format → Capitalize Each Word** (mumbai and MUMBAI both become Mumbai).

Open the ▾ again. Four cities, one spelling each.

**Gotcha:** the spaces are invisible, which makes them the sneakiest mud of all. "Mumbai" and "Mumbai " look the same to you and completely different to a computer.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t6-s4" markdown>
### <span class="qm-num">4</span> Numbers that are actually numbers

**Amount** looks like "₹240". That's text, not a number, so Power BI can't add it up.

1. Right-click the **Amount** header → **Replace Values**. Value to find: **₹**. Replace with: leave it empty. OK.
2. Click the **ABC** icon on the Amount header and pick **Whole Number**. Do the same for **Qty**.
3. Dates: right-click **Order Date** → **Change Type → Using Locale…**. Pick **Date** and **English (India)**. OK.

**Gotcha:** why "Using Locale"? The file writes dates the Indian way, day first: 01-10-2026 means 1 October. A computer set to US style reads it as January 10, and chokes on 16-10-2026 because there's no 16th month. Locale tells Power BI which way round to read it.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t6-s5" markdown>
### <span class="qm-num">5</span> Remove blanks, duplicates and the sneaky TOTAL

1. **Home → Remove Rows → Remove Blank Rows**.
2. Click the ▾ on **Order ID** and untick **TOTAL**. OK.
3. Right-click the **Order ID** header → **Remove Duplicates**.

**Gotcha:** that TOTAL row is a trap. Leave it in, and every sum you make later counts the whole shop **twice**. Totals belong in charts, never in the data.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t6-s6" markdown>
### <span class="qm-num">6</span> Split product and size

**Product** says things like "Samosa - Large". That's two facts glued together.

Select **Product** → **Home → Split Column → By Delimiter**. Choose **--Custom--** and type a space, a dash and a space: ` - `. Split at **each occurrence**. OK.

Double-click the new column names and rename them **Product** and **Size**. Then **Home → Close & Apply**.

**Gotcha:** one column, one fact. If you can't filter "all Large items" easily, your columns are still glued.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t6-s7" markdown>
### <span class="qm-num">7</span> Prove it's clean

Back on the report page, make:

- a **Card** with **Amount**
- a **Clustered bar chart** with **City** on Y-axis and **Amount** on X-axis

🤔 **Why a bar chart?** The question is *"which of 4 cities sells the most?"* A handful of groups, one number each, long-ish names: bars lying down, biggest on top, done. It's also the quickest cleanliness test there is: if you see more than 4 bars, some mud survived.
{ .qm-why }

Now answer:

- 🧮 How many **rows** are left? (Back in Power Query, the row count is in the bottom-left corner.)
- 🏆 Which **city** sells the most?

**Gotcha:** if you skipped a step, the answers change. That's the whole point: dirty data gives confident, wrong answers.
{ .qm-aha }
</div>

## 🗺️ Side quests (bonus XP)

<div class="qm-step qm-side" data-id="t6-b1" markdown>
### Time travel through the recipe

Reopen Power Query (**Home → Transform data**). Click any earlier line in **Applied Steps**, for example the one before Trim. The data jumps back to how it looked then. Click the last step to come back. Nothing is lost: each step is a recipe line, not a permanent change to your file.

Next month, when the shop sends a new file with the same mess, you just swap the file and every step runs again by itself.
</div>

<div class="qm-step qm-side" data-id="t6-b2" markdown>
### X-ray vision

In Power Query, go to **View** and tick **Column quality** and **Column distribution**. Little bars appear under every header, showing how many values are **valid**, **errors** and **empty**. Try it on the raw file first: click the **Source** step and watch the reds and greys light up.

Pros do this first on any new file. It's a doctor checking your pulse before anything else.
</div>

<div class="qm-step qm-side" data-id="t6-b3" markdown>
### Big order or small?

In Power Query: **Add Column → Conditional Column**. Name it **Order Size**. If **Qty** is greater than or equal to **5**, then **Big**, else **Small**. OK, then Close & Apply.

Make a **Card** with the count of Order ID and drag **Order Size** into a slicer. How many big orders are there?
</div>

## 🧠 Mini quiz

<div class="qm-quiz" data-id="t6-q1">
<p class="qm-q">1. What is Power Query for?</p>
<button>Making charts look pretty</button>
<button data-correct>Cleaning and shaping data before it reaches your report</button>
<button>Sending reports by email</button>
<p class="qm-explain">Power Query is the kitchen sink: wash and chop first, cook (make charts) after.</p>
</div>

<div class="qm-quiz" data-id="t6-q2">
<p class="qm-q">2. Your bar chart shows "Mumbai" and "Mumbai " as two separate bars. What fixes it?</p>
<button data-correct>Trim the City column in Power Query</button>
<button>Make the chart wider</button>
<button>Sort the bars</button>
<p class="qm-explain">The second one has an invisible space at the end. Trim removes it, and both become the same city.</p>
</div>

<div class="qm-quiz" data-id="t6-q3">
<p class="qm-q">3. Why remove the TOTAL row from the data?</p>
<button>It looks untidy</button>
<button data-correct>Every sum would count everything twice</button>
<button>Power BI can't read the word TOTAL</button>
<p class="qm-explain">The TOTAL row already adds up all the others. Sum the column with it left in, and you count the shop twice.</p>
</div>

<div class="qm-quiz" data-id="t6-q4">
<p class="qm-q">4. What happens to your cleaning steps when next month's messy file arrives?</p>
<button>You have to redo them all by hand</button>
<button data-correct>They're saved in Applied Steps and run again automatically</button>
<button>They're lost when you close Power BI</button>
<p class="qm-explain">Applied Steps is a saved recipe. Same mess, new file, one refresh.</p>
</div>

## 📸 Submit it

Post in **#weekly-challenge** on Discord. It shows up in the [dashboard gallery](../gallery/index.md) automatically:

1. A screenshot of your **Applied Steps** list (in Power Query) and your bar chart.
2. One line: **how many rows are left, and which city sells the most.**

Messy is fine. Half done is fine. Not posting is the only way to lose. *(Your screen will look a little different from the descriptions here.)*

<div class="qm-complete" data-lesson="task-06"></div>
