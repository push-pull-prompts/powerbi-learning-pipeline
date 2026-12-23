# Task 4 · The <span class="qm-hl">pizza party</span> 🍕

<div class="qm-pills">
<span class="qm-pill">⏱ 15 to 20 min</span>
<span class="qm-pill qm-due" data-lesson="task-04"></span>
<span class="qm-pill">📦 Data: Financial Sample (same as before)</span>
</div>

<div class="qm-lesson-bar" data-lesson="task-04"></div>

**Mission:** our sales are one big pizza. Find out who eats the biggest slice, whether every country shares the pizza the same way, and which product brings home the most profit. Along the way you'll learn *when* a pie chart is a good idea (rarely) and what to use when it isn't.

Think of splitting a pizza with friends. "Who got the most?" is easy to see on one pizza. Comparing how five different pizzas were split? That needs a different picture.

??? note "Where's the data?"
    Same data as Tasks 1 to 3. Open your old file, or start fresh: **Try a sample dataset → Load sample data → financials → Load**.

<div class="qm-step" data-id="t4-s1" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="A donut chart split into five slices, one per segment"><g transform="translate(150 100)"><circle r="78" fill="none" stroke="#3b6cf6" stroke-width="40" stroke-dasharray="180 490"/><circle r="78" fill="none" stroke="#ffc83d" stroke-width="40" stroke-dasharray="110 490" stroke-dashoffset="-180"/><circle r="78" fill="none" stroke="#1f9d63" stroke-width="40" stroke-dasharray="90 490" stroke-dashoffset="-290"/><circle r="78" fill="none" stroke="#e5534b" stroke-width="40" stroke-dasharray="60 490" stroke-dashoffset="-380"/><circle r="78" fill="none" stroke="#9b6cf6" stroke-width="40" stroke-dasharray="50 490" stroke-dashoffset="-440"/></g><g font-size="14" class="t"><rect x="290" y="40" width="14" height="14" rx="3" fill="#3b6cf6"/><text x="312" y="52">Government</text><rect x="290" y="68" width="14" height="14" rx="3" fill="#ffc83d"/><text x="312" y="80">Small Business</text><rect x="290" y="96" width="14" height="14" rx="3" fill="#1f9d63"/><text x="312" y="108">Enterprise</text><rect x="290" y="124" width="14" height="14" rx="3" fill="#e5534b"/><text x="312" y="136">Midmarket</text><rect x="290" y="152" width="14" height="14" rx="3" fill="#9b6cf6"/><text x="312" y="164">Channel Partners</text></g></svg></div>

### <span class="qm-num">1</span> Bake the donut

Click an empty spot and add a **Donut chart**. Drag:

- **Segment** into **Legend**
- **Sales** into **Values**

🤔 **Why a donut?** The question is *"how is ONE total split up?"* There are only 5 segments, and together they make 100% of sales. That's the one job pies and donuts are good at: a few slices of a single whole. You can see the biggest slice before you've finished blinking.
{ .qm-why }

**Gotcha:** a donut is just a pie with the middle eaten. Same idea, and the hole is handy for a total later.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t4-s2" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 170" role="img" aria-label="Labels change from money amounts to percentages"><rect x="40" y="45" width="170" height="70" rx="14" class="fcard fline" stroke-width="2"/><text x="125" y="88" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="22" class="tm" text-decoration="line-through">₹ amount</text><path d="M230 80h60" class="sink" stroke-width="4" stroke-linecap="round"/><path d="M280 67l14 13-14 13" fill="none" class="sink" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="310" y="45" width="170" height="70" rx="14" class="facc"/><text x="395" y="90" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="26" fill="#1f2430" class="pulse">?%</text><text x="260" y="150" text-anchor="middle" class="tm" font-size="13">"how big is my slice?" not "how much money?"</text></svg></div>

### <span class="qm-num">2</span> Show the slice sizes

With the donut selected, open **Format visual → Visual → Detail labels**, and set **Label contents** to **Category, percent of total**.

Now each slice says its name and its share, like *Segment X: 30%*.

🤔 **Why percentages here?** With a split-up-the-pizza chart, the story is the *share*, not the rupees. "this segment is almost half of everything" lands harder than "52,504,260".
{ .qm-why }

**Gotcha:** the same number can be shown as an amount or a share. Pick the one that answers the question you're asking.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t4-s3" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 210" role="img" aria-label="Five bars, all the same length, each split into coloured segment pieces of different sizes"><g class="t" font-size="13" text-anchor="end"><text x="95" y="42">Canada</text><text x="95" y="77">France</text><text x="95" y="112">Germany</text><text x="95" y="147">Mexico</text><text x="95" y="182">USA</text></g><g><rect x="105" y="28" width="160" height="20" fill="#3b6cf6"/><rect x="265" y="28" width="90" height="20" fill="#ffc83d"/><rect x="355" y="28" width="70" height="20" fill="#1f9d63"/><rect x="425" y="28" width="45" height="20" fill="#e5534b"/><rect x="470" y="28" width="30" height="20" fill="#9b6cf6"/><rect x="105" y="63" width="200" height="20" fill="#3b6cf6"/><rect x="305" y="63" width="70" height="20" fill="#ffc83d"/><rect x="375" y="63" width="60" height="20" fill="#1f9d63"/><rect x="435" y="63" width="35" height="20" fill="#e5534b"/><rect x="470" y="63" width="30" height="20" fill="#9b6cf6"/><rect x="105" y="98" width="130" height="20" fill="#3b6cf6"/><rect x="235" y="98" width="120" height="20" fill="#ffc83d"/><rect x="355" y="98" width="80" height="20" fill="#1f9d63"/><rect x="435" y="98" width="35" height="20" fill="#e5534b"/><rect x="470" y="98" width="30" height="20" fill="#9b6cf6"/><rect x="105" y="133" width="175" height="20" fill="#3b6cf6"/><rect x="280" y="133" width="80" height="20" fill="#ffc83d"/><rect x="360" y="133" width="70" height="20" fill="#1f9d63"/><rect x="430" y="133" width="40" height="20" fill="#e5534b"/><rect x="470" y="133" width="30" height="20" fill="#9b6cf6"/><rect x="105" y="168" width="150" height="20" fill="#3b6cf6"/><rect x="255" y="168" width="100" height="20" fill="#ffc83d"/><rect x="355" y="168" width="75" height="20" fill="#1f9d63"/><rect x="430" y="168" width="40" height="20" fill="#e5534b"/><rect x="470" y="168" width="30" height="20" fill="#9b6cf6"/></g><text x="302" y="205" text-anchor="middle" class="tm" font-size="12">every bar = 100% · compare the blue pieces</text></svg></div>

### <span class="qm-num">3</span> Five pizzas, one picture

Click an empty spot and add a **100% stacked bar chart**. Drag:

- **Country** into **Y-axis**
- **Sales** into **X-axis**
- **Segment** into **Legend**

🤔 **Why not five donuts?** Now the question is *"does every country split its pizza the same way?"* Five donuts side by side make your eyes ping-pong between circles, and nobody can compare angles. Stacked bars line the same slice up in the same place, so you just compare where the blue part ends. Bars beat circles whenever you compare *across* groups.
{ .qm-why }

**Gotcha:** in a 100% chart every bar is the same length on purpose. It hides *how much* each country sold and shows only *how it's split*. Want the size too? That's a normal stacked bar.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t4-s4" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="A treemap: one big rectangle and several smaller ones, sized by profit"><rect x="20" y="20" width="230" height="160" rx="6" class="fblue"/><text x="135" y="98" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="20" fill="#fff">Product A</text><rect x="255" y="20" width="135" height="95" rx="6" fill="#1f9d63"/><text x="322" y="72" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="16" fill="#fff">B</text><rect x="395" y="20" width="105" height="95" rx="6" fill="#ffc83d"/><text x="447" y="72" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="15" fill="#1f2430">C</text><rect x="255" y="120" width="95" height="60" rx="6" fill="#e5534b"/><text x="302" y="155" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="14" fill="#fff">D</text><rect x="355" y="120" width="80" height="60" rx="6" fill="#9b6cf6"/><text x="395" y="155" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="13" fill="#fff">E</text><rect x="440" y="120" width="60" height="60" rx="6" class="fsoft"/><text x="470" y="155" text-anchor="middle" class="t" font-size="12">F</text></svg></div>

### <span class="qm-num">4</span> The treemap

Click an empty spot and add a **Treemap**. Drag:

- **Product** into **Category**
- **Profit** into **Values**

🤔 **Why a treemap?** It's still *"who gets the biggest share?"*, but now with 6 products and long names. Thin pie slices get hard to compare and their labels fall off the edge. A treemap cuts the box into rectangles sized by profit, with the name written *inside*. It's a floor plan: the biggest room is the biggest earner.
{ .qm-why }

**Gotcha:** the treemap puts the biggest box top-left and goes smaller from there, so it ranks for you as well.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t4-s5" markdown>
### <span class="qm-num">5</span> Read the pizza

Use your three visuals to answer:

- 🍕 Which **segment** has the biggest slice of sales, and what **%** is it?
- 🌍 Which **country** has the biggest **Government** piece in the 100% bar?
- 🏆 Which **product** has the biggest box in the treemap?

Write all three down. That's your submission line.

**Gotcha:** three different charts, three different questions. That's the whole trick of picking visuals: question first, chart second.
{ .qm-aha }
</div>

## 🗺️ Side quests (bonus XP)

<div class="qm-step qm-side" data-id="t4-b1" markdown>
### The pie that should never exist

Make a **Pie chart** with **Month Name** in Legend and **Sales** in Values. Twelve skinny slices. Power BI is sneaky here: it sorts the slices biggest first and writes the numbers on them, so it *looks* readable. Now do two things:

1. Turn the labels off: **Format visual → Visual → Detail labels → Off**. Which is bigger, **March** or **August**? No peeking at the legend numbers. 😵
2. Turn the labels back on. Did sales go **up or down from January to June**? The months are scrambled by size, so you have to hunt for each one around the circle.

Then, with the pie selected, click **Clustered column chart** in the Visualizations pane to switch it. Same data. Are both questions easier now?

🤔 **Why does the pie fail?** Pies only work with a few slices of one whole. Without the labels, two thin slices of almost the same size are a coin toss: the pie was only readable because the numbers did the work. And months aren't really "parts of a pizza", they're steps in time, so sorting them by size breaks their order. Columns (or a line, from Task 3) keep January to December in a row and let you compare heights, which eyes do far better than comparing angles.
{ .qm-why }
</div>

<div class="qm-step qm-side" data-id="t4-b2" markdown>
### Make the charts talk properly

Click the **Government** slice of your donut. The treemap *highlights* Government's part but keeps the rest faded. Sometimes you'd rather it *filters* (only Government left).

Select the donut → **Format** tab on the ribbon → **Edit interactions**. Little icons appear on the other visuals. On the treemap, click the **funnel** icon (filter) instead of the **pie** icon (highlight). Click the slice again and see the difference.

🤔 **Why does this matter?** Highlight answers *"how big is this part compared with the whole?"*. Filter answers *"show me only this part"*. Same click, different question, so choose on purpose.
{ .qm-why }
</div>

<div class="qm-step qm-side" data-id="t4-b3" markdown>
### Secret extra info on hover

Select the treemap. In the **Visualizations** pane, under the boxes you've been filling (Category, Values), there's one more box called **Tooltips**. Scroll down a little if you can't see it. Drag **Units Sold** into it. Now hover your mouse over a product in the treemap. Bonus info, zero extra clutter. A pop-up fun fact, like the back of a trading card. 🃏

🤔 **Why a tooltip and not another chart?** Units Sold is a "nice to know", not the main question. Hiding it in the hover keeps the page clean and still lets curious people dig.
{ .qm-why }
</div>

## 🧠 Mini quiz

<div class="qm-quiz" data-id="t4-q1">
<p class="qm-q">1. When is a pie or donut chart a good choice?</p>
<button>Whenever you want the report to look fun</button>
<button data-correct>When a few parts make up one whole, like 5 segments adding up to 100% of sales</button>
<button>When you want to show sales over 16 months</button>
<p class="qm-explain">Pies are for a few slices of one total. More slices, or anything over time, and a bar or line does the job better.</p>
</div>

<div class="qm-quiz" data-id="t4-q2">
<p class="qm-q">2. You want to compare how 5 countries split their sales across segments. Best visual?</p>
<button>Five donut charts in a row</button>
<button data-correct>A 100% stacked bar chart, one bar per country</button>
<button>One card per country</button>
<p class="qm-explain">Stacked bars line the same slice up in the same place for every country, so you can compare straight across. Five donuts make you compare angles, which eyes are bad at.</p>
</div>

<div class="qm-quiz" data-id="t4-q3">
<p class="qm-q">3. In a 100% stacked bar chart, why is every bar exactly the same length?</p>
<button>Power BI ran out of space</button>
<button>Every country sold exactly the same amount</button>
<button data-correct>Each bar shows shares that add up to 100%, not the total amount</button>
<p class="qm-explain">It's a "how is it split?" chart. The length is always 100%, so you compare the pieces, not the totals.</p>
</div>

<div class="qm-quiz" data-id="t4-q4">
<p class="qm-q">4. You have 6 products with long names and want to show who earns the biggest share. Which fits best?</p>
<button data-correct>A treemap, with names written inside boxes sized by profit</button>
<button>A pie chart with tiny labels outside</button>
<button>A line chart</button>
<p class="qm-explain">Treemaps handle more pieces and long names neatly, and they rank biggest to smallest for you. A line chart is for change over time, not shares.</p>
</div>

## 📸 Submit it

Post in **#weekly-challenge** on Discord. It shows up in the [dashboard gallery](../gallery/index.md) automatically:

1. A screenshot of your page with the donut, the 100% stacked bar and the treemap.
2. One line: **biggest segment (and its %), the country with the biggest Government piece, and the top product.**

Messy is fine. Half done is fine. Not posting is the only way to lose. *(Pictures are sketches. Your screen and numbers will look different.)*

<div class="qm-complete" data-lesson="task-04"></div>
