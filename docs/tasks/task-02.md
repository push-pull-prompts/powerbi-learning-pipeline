# Task 2 · The <span class="qm-hl">profit detective</span> 🕵️

<div class="qm-pills">
<span class="qm-pill">⏱ 10 to 15 min</span>
<span class="qm-pill qm-due" data-lesson="task-02"></span>
<span class="qm-pill">📦 Data: Financial Sample (same as Task 1)</span>
</div>

<div class="qm-lesson-bar" data-lesson="task-02"></div>

**Mission:** a crime has been committed. Somewhere in this data, one product is making a *lot* of money in one country, and another is barely scraping by. Build a heat map and catch them both. 🔍

Think of it like a classroom seating chart where every desk glows hotter the more pocket money that kid has. One look and you know exactly who's buying the snacks.

??? note "Where's the data?"
    Same data as Task 1. Open your Task 1 file, or start fresh: **Try a sample dataset → Load sample data → financials → Load**.
    Didn't do Task 1? No problem, this one works on its own.

<div class="qm-step" data-id="t2-s1" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="A matrix: products down the side, countries across the top, profit in every box"><rect x="20" y="20" width="480" height="165" rx="10" class="fcard fline" stroke-width="2"/><rect x="20" y="20" width="480" height="36" rx="10" class="fsoft"/><g class="fline" stroke-width="2"><path d="M20 56h480M20 99h480M20 142h480M140 20v165M260 20v165M380 20v165"/></g><g class="t" font-size="14" text-anchor="middle"><text x="200" y="44">Canada</text><text x="320" y="44">France</text><text x="440" y="44">Mexico</text></g><g class="t" font-size="14" text-anchor="middle"><text x="80" y="83">Paseo</text><text x="80" y="126">Velo</text><text x="80" y="169">Amarilla</text></g><g class="tm" font-size="14" text-anchor="middle"><text x="200" y="83">? ? ?</text><text x="320" y="83">? ? ?</text><text x="440" y="83">? ? ?</text><text x="200" y="126">? ? ?</text><text x="320" y="126">? ? ?</text><text x="440" y="126">? ? ?</text><text x="200" y="169">? ? ?</text><text x="320" y="169">? ? ?</text><text x="440" y="169">? ? ?</text></g><text x="80" y="14" text-anchor="middle" class="tm" font-size="12">ROWS ↓</text><text x="320" y="14" text-anchor="middle" class="tm" font-size="12">COLUMNS →</text></svg></div>

### <span class="qm-num">1</span> Build a Matrix

On the report page, click an empty spot and pick the **Matrix** visual (it looks like a little grid). Drag:

- **Product** into **Rows**
- **Country** into **Columns**
- **Profit** into **Values**

🤔 **Why a Matrix?** We want *two* "by whats" at once: product **and** country. A bar chart can only line up one. A grid gives every pair its own box, like cinema seats: row letter plus seat number.
{ .qm-why }

**Gotcha:** a matrix is a bar chart's nerdy cousin. Instead of one "by what", it answers *two at once*: profit by product **and** by country. Like a times table, but for money.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t2-s2" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="The same matrix, now coloured: bigger numbers get darker boxes"><rect x="20" y="20" width="480" height="165" rx="10" class="fcard fline" stroke-width="2"/><rect x="20" y="20" width="480" height="36" rx="10" class="fsoft"/><rect x="141" y="57" width="118" height="41" fill="#1f9d63" opacity=".25"/><rect x="261" y="57" width="118" height="41" fill="#1f9d63" opacity=".55"/><rect x="381" y="57" width="118" height="41" fill="#1f9d63" opacity=".15"/><rect x="141" y="100" width="118" height="41" fill="#1f9d63" opacity=".95"/><rect x="261" y="100" width="118" height="41" fill="#1f9d63" opacity=".35"/><rect x="381" y="100" width="118" height="41" fill="#1f9d63" opacity=".45"/><rect x="141" y="143" width="118" height="41" fill="#1f9d63" opacity=".1"/><rect x="261" y="143" width="118" height="41" fill="#1f9d63" opacity=".2"/><rect x="381" y="143" width="118" height="41" fill="#1f9d63" opacity=".05"/><g class="fline" stroke-width="2"><path d="M20 56h480M20 99h480M20 142h480M140 20v165M260 20v165M380 20v165"/></g><g class="t" font-size="14" text-anchor="middle"><text x="200" y="44">Canada</text><text x="320" y="44">France</text><text x="440" y="44">Mexico</text><text x="80" y="83">Paseo</text><text x="80" y="126">Velo</text><text x="80" y="169">Amarilla</text></g><text x="200" y="126" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="20" fill="#fff" class="pulse">🔥 hot!</text><text x="440" y="169" text-anchor="middle" class="tm" font-size="13">🥶 cold</text></svg></div>

### <span class="qm-num">2</span> Turn on the heat map

In the **Values** box, click the little **⌄ arrow** next to **Sum of Profit** → **Conditional formatting** → **Background color**. Leave **Format style** on **Gradient** and click **OK**.

🤔 **Why colour it?** A grid of 30 numbers is homework. Colour turns it into a weather map: the hot spots jump out before you read a single number.
{ .qm-why }

**Gotcha:** this is *conditional formatting*: the colour depends on the number. Your eyes find the darkest box in half a second. Reading 50 numbers one by one would take, well, homework time.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t2-s3" markdown>
### <span class="qm-num">3</span> Name the suspects

Look at your heat map and find:

- 🔥 the **darkest** box: which product, in which country, made the **most** profit?
- 🥶 the **palest** box: which made the **least**?

Write both down. That's your answer for the submission.

**Gotcha:** a dashboard isn't art, it's a question-answering machine. Always know what question your visual answers.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t2-s4" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 190" role="img" aria-label="A funnel keeps only the top 3 products"><g class="fblue" opacity=".35"><rect x="40" y="30" width="60" height="22" rx="5"/><rect x="40" y="60" width="60" height="22" rx="5"/><rect x="40" y="90" width="60" height="22" rx="5"/><rect x="40" y="120" width="60" height="22" rx="5"/><rect x="40" y="150" width="60" height="22" rx="5"/><rect x="110" y="45" width="60" height="22" rx="5"/><rect x="110" y="135" width="60" height="22" rx="5"/></g><path d="M200 40h120l-40 55v50l-40 15v-65z" class="facc"/><text x="260" y="70" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="18" fill="#1f2430">Top 3</text><path d="M335 95h40" class="sink" stroke-width="4" stroke-linecap="round"/><path d="M365 82l14 13-14 13" fill="none" class="sink" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><g class="fgood"><rect x="400" y="55" width="80" height="22" rx="5"/><rect x="400" y="85" width="80" height="22" rx="5"/><rect x="400" y="115" width="80" height="22" rx="5"/></g><text x="440" y="165" text-anchor="middle" class="tm" font-size="13">only the winners</text></svg></div>

### <span class="qm-num">4</span> Keep only the Top 3

Click your matrix. In the **Filters** pane (right side), open **Product** → change **Filter type** to **Top N** → **Show items: Top 3** → drag **Profit** into **By value** → click **Apply filter**.

**Gotcha:** Top N is a bouncer with a guest list. Only the 3 most profitable products get in. Want the losers instead? Switch **Top** to **Bottom**. 😈
{ .qm-aha }
</div>

## 🗺️ Side quests (bonus XP)

<div class="qm-step qm-side" data-id="t2-b1" markdown>
### Data bars

Same menu as step 2, but pick **Conditional formatting → Data bars** instead. Now every box has a mini bar chart inside it. Charts inside your table. Chart-ception. 🌀
</div>

<div class="qm-step qm-side" data-id="t2-b2" markdown>
### Percent of the whole pie

In **Values**, click the **⌄** next to **Sum of Profit** → **Show value as** → **Percent of grand total**. Now each box tells you its *share* of all the profit, not just the amount. Is your 🔥 box a quarter of everything? A tenth?
</div>

<div class="qm-step qm-side" data-id="t2-b3" markdown>
### Drill down by Segment

Drag **Segment** into **Rows**, *above* Product. Little **+** buttons appear. Click one to open up a segment and see its products inside. Like nesting dolls, but made of money. 🪆
</div>

## 🧠 Mini quiz

<div class="qm-quiz" data-id="t2-q1">
<p class="qm-q">1. What can a Matrix do that a simple bar chart can't?</p>
<button>Use more colours</button>
<button data-correct>Break a number down by two things at once (rows and columns)</button>
<button>Load data from the internet</button>
<p class="qm-explain">A bar chart answers "profit by product". A matrix answers "profit by product AND country" in one grid.</p>
</div>

<div class="qm-quiz" data-id="t2-q2">
<p class="qm-q">2. Conditional formatting means…</p>
<button>Formatting that only works on Tuesdays</button>
<button data-correct>The look (like colour) changes based on the value</button>
<button>Power BI fixes spelling mistakes in your data</button>
<p class="qm-explain">Big number, dark colour. Small number, pale colour. The format depends on the condition (the value).</p>
</div>

<div class="qm-quiz" data-id="t2-q3">
<p class="qm-q">3. You set a Top N filter to "Top 3 by Profit" on Product. What do you see?</p>
<button data-correct>Only the 3 products with the most profit</button>
<button>The first 3 products in alphabetical order</button>
<button>3 random products, for fun</button>
<p class="qm-explain">Top N ranks by the value you give it (Profit) and keeps the top few. Switch to Bottom to find the strugglers.</p>
</div>

<div class="qm-quiz" data-id="t2-q4">
<p class="qm-q">4. Your boss asks "which country is our money tree?" Which visual answers fastest?</p>
<button>A table with 700 rows</button>
<button data-correct>A heat-mapped matrix (or a sorted bar chart)</button>
<button>A pie chart with 40 slices</button>
<p class="qm-explain">Colour or length lets your eyes do the work. 700 rows is a punishment, and a 40-slice pie is a crime scene.</p>
</div>

## 📸 Submit it

Post in **#weekly-challenge** on Discord. It shows up in the [dashboard gallery](../gallery/index.md) automatically:

1. A screenshot of your heat map.
2. One line: **who's your 🔥 suspect (most profit) and your 🥶 suspect (least)?** Product + country for each.

Messy is fine. Half done is fine. Not posting is the only way to lose. *(Pictures are sketches. Your screen and numbers will look different.)*

<div class="qm-complete" data-lesson="task-02"></div>
