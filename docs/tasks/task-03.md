# Task 3 · The <span class="qm-hl">time traveller</span> ⏳

<div class="qm-pills">
<span class="qm-pill">⏱ 15 to 20 min</span>
<span class="qm-pill qm-due" data-lesson="task-03"></span>
<span class="qm-pill">📦 Data: Financial Sample (same as Tasks 1 and 2)</span>
</div>

<div class="qm-lesson-bar" data-lesson="task-03"></div>

**Mission:** our data has been keeping a diary. Every row has a date. Build a chart that flips through it month by month, find the month the money peaked, then check whether the *profit* kept up. 📈

Think of the pencil marks on your door frame where your parents tracked your height every birthday. One mark tells you nothing. Sixteen marks tell you when you had your growth spurt.

??? note "Where's the data?"
    Same data as Tasks 1 and 2. Open your old file, or start fresh: **Try a sample dataset → Load sample data → financials → Load**.
    Skipped the earlier tasks? No problem, this one works on its own.

<div class="qm-step" data-id="t3-s1" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="A line chart of sales by month, zoomed in from years to months"><rect x="20" y="20" width="480" height="160" rx="10" class="fcard fline" stroke-width="2"/><path d="M50 140 L95 120 L140 130 L185 95 L230 105 L275 80 L320 90 L365 60 L410 70 L455 40" fill="none" class="sblue" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><g class="tm" font-size="12" text-anchor="middle"><text x="50" y="168">Sep</text><text x="140" y="168">Nov</text><text x="230" y="168">Jan</text><text x="320" y="168">Mar</text><text x="410" y="168">…</text></g><rect x="370" y="28" width="118" height="22" rx="11" class="fsoft"/><text x="429" y="44" text-anchor="middle" class="t" font-size="12">Year → Month 🔍</text></svg></div>

### <span class="qm-num">1</span> Sales over time

Add a **Line chart**. Drag **Date** onto the **X-axis** and **Sales** onto the **Y-axis**.

You'll only see years at first. At the top of the visual, click the **forked arrow** (*Expand all down one level in the hierarchy*) twice: Year → Quarter → Month. Now you've got a line that moves month by month.

🤔 **Why a line chart?** The question is *"how did it change over time?"*. Time flows left to right, and a line joins the months like a string through beads, so the climbs and dips pop out.
{ .qm-why }

**Gotcha:** a date is secretly a *hierarchy*: Year, Quarter, Month, Day. It's Google Maps for time. Start at the country, zoom into the city, then the street.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t3-s2" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 190" role="img" aria-label="Two measures feed into a third measure, like recipe cards"><rect x="30" y="25" width="150" height="56" rx="12" class="facc"/><text x="105" y="58" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="16" fill="#1f2430">Total Sales</text><rect x="30" y="110" width="150" height="56" rx="12" class="facc"/><text x="105" y="143" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="16" fill="#1f2430">Total Profit</text><path d="M190 53 Q260 53 300 88M190 138 Q260 138 300 103" fill="none" class="sblue" stroke-width="3"/><path d="M292 82l12 12-15 5" fill="none" class="sblue" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="315" y="65" width="180" height="60" rx="12" class="fgood"/><text x="405" y="101" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="16" fill="#fff">Profit Margin %</text><text x="260" y="182" text-anchor="middle" class="tm" font-size="13">measures built from measures 🧱</text></svg></div>

### <span class="qm-num">2</span> Write your first real measures

In the **Data** pane, right-click **financials → New measure** and type the first line. Press Enter. Repeat for the other two, one measure at a time:

```DAX
Total Sales = SUM ( financials[Sales] )
```

```DAX
Total Profit = SUM ( financials[Profit] )
```

```DAX
Profit Margin % = DIVIDE ( [Total Profit], [Total Sales] )
```

Click **Profit Margin %**, then in **Measure tools** set the format to **Percentage**.

**Gotcha:** measures are LEGO bricks. You build *Total Sales* once, and then other measures click onto it. Change one brick and everything built on it updates. (Did Task 1's side quest? You've met Profit Margin already. This time we build it the grown-up way.)
{ .qm-aha }
</div>

<div class="qm-step" data-id="t3-s3" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="Combo chart: columns for sales, a line for profit margin that dips at the tallest column"><rect x="20" y="20" width="480" height="160" rx="10" class="fcard fline" stroke-width="2"/><g class="fblue" opacity=".55"><rect x="50" y="110" width="40" height="60" rx="4"/><rect x="115" y="95" width="40" height="75" rx="4"/><rect x="180" y="100" width="40" height="70" rx="4"/><rect x="245" y="80" width="40" height="90" rx="4"/><rect x="310" y="45" width="40" height="125" rx="4"/><rect x="375" y="85" width="40" height="85" rx="4"/><rect x="440" y="75" width="40" height="95" rx="4"/></g><path d="M70 60 L135 55 L200 58 L265 62 L330 105 L395 60 L460 57" fill="none" class="sacc" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="330" cy="105" r="7" class="facc"/><text x="330" y="38" text-anchor="middle" class="t" font-size="13">tallest column…</text><text x="330" y="130" text-anchor="middle" font-family="Nunito, sans-serif" font-size="12" fill="#fff">…margin dips? 🤔</text></svg></div>

### <span class="qm-num">3</span> Build a combo chart

Click an empty spot and add a **Line and clustered column chart**. Drag:

- **Date** onto the **X-axis** (then use the forked arrow again until you see months)
- **Total Sales** onto **Column y-axis**
- **Profit Margin %** onto **Line y-axis**

🤔 **Why a combo chart?** We want two numbers in one picture that live on very different scales: sales in millions, margin in percent. On one ruler the percent line would be a flat worm on the floor. A combo gives each its own ruler.
{ .qm-why }

**Gotcha:** two questions, one chart. The columns say *how much did we sell?* The line says *how much of each rupee did we keep?* It has two rulers, one on each side, so a big number and a percentage can share a picture without one squashing the other.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t3-s4" markdown>
### <span class="qm-num">4</span> Find the peak

Look at your combo chart and answer:

- 📈 Which **month** has the **tallest** sales column?
- 🤔 In that same month, is the margin line at its **highest** too? Yes or no?

Write both down. That's your submission line.

**Gotcha:** selling more isn't the same as earning more. An ice cream stall can sell 500 cones on a sale day and still make less than on a normal day. Always check the margin, not just the pile of money.
{ .qm-aha }
</div>

## 🗺️ Side quests (bonus XP)

<div class="qm-step qm-side" data-id="t3-b1" markdown>
### Draw the average line

Click your line chart from step 1. Open the **Analytics** pane (the magnifying glass next to the paintbrush) → **Average line** → **Add line**. Now every month above the line is a good month, and every month below it owes us an explanation. 🧐
</div>

<div class="qm-step qm-side" data-id="t3-b2" markdown>
### The discount detective

Add one more measure:

```DAX
Discount % = DIVIDE ( SUM ( financials[Discounts] ), SUM ( financials[Gross Sales] ) )
```

Format it as **Percentage** and drag it onto **Line y-axis** of your combo chart, next to Profit Margin %. When the discount line jumps, does the margin line drop? You've just caught the culprit for step 4. 🕵️
</div>

<div class="qm-step qm-side" data-id="t3-b3" markdown>
### Year buttons

1. Click an **empty spot** on the page (so nothing is selected), then click the **Slicer** icon in the Visualizations pane. A new, empty box appears.
2. In the Data pane, expand **Date** and drag the **Year** that sits *under Date* into it. (Not the plain Year column. That one makes a slider, and sliders can't be buttons.)
3. With the **slicer** selected (not your chart!), open **Format visual → Visual → Slicer settings → Options → Style** and pick **Tile**.

Now you've got two chunky buttons, 2013 and 2014, that time-travel the whole page. Like a TV remote, but with a DeLorean. 🚗⚡
</div>

## 🧠 Mini quiz

<div class="qm-quiz" data-id="t3-q1">
<p class="qm-q">1. Your line chart only shows years. What does the forked arrow at the top do?</p>
<button>Deletes the years so you can start again</button>
<button data-correct>Expands every year down one level, to quarters and then months</button>
<button>Forks the chart into two charts, like a road</button>
<p class="qm-explain">Dates are a hierarchy (Year → Quarter → Month → Day). The forked arrow zooms the whole chart one level deeper.</p>
</div>

<div class="qm-quiz" data-id="t3-q2">
<p class="qm-q">2. Why write Total Profit as a measure instead of just dragging the Profit column every time?</p>
<button>Power BI charges you for every drag</button>
<button>Measures make the data download faster</button>
<button data-correct>You write it once, reuse it everywhere, and build other measures on top of it</button>
<p class="qm-explain">Profit Margin % is built from Total Profit and Total Sales. Fix a brick once and every measure that uses it is fixed too.</p>
</div>

<div class="qm-quiz" data-id="t3-q3">
<p class="qm-q">3. On your combo chart, one month has the tallest sales column, but the margin line dips. What does that tell you?</p>
<button data-correct>We sold a lot that month, but kept a smaller share of each sale as profit</button>
<button>The chart is broken, call IT</button>
<button>The line is jealous of the column</button>
<p class="qm-explain">Big sales with a low margin often means big discounts or costly products. Lots of money in, less of it stays.</p>
</div>

<div class="qm-quiz" data-id="t3-q4">
<p class="qm-q">4. Your manager asks "how did sales change month by month?" Which visual answers best?</p>
<button>A card with one big number</button>
<button data-correct>A line chart with months on the X-axis</button>
<button>A pie chart with 16 slices, one per month</button>
<p class="qm-explain">Lines are made for "over time". A card has no time in it, and a 16-slice pie is a pizza nobody can read.</p>
</div>

## 📸 Submit it

Post in **#weekly-challenge** on Discord. It shows up in the [dashboard gallery](../gallery/index.md) automatically:

1. A screenshot of your combo chart.
2. One line: **which month had the most sales, and was its profit margin the best too? (yes/no)**

Messy is fine. Half done is fine. Not posting is the only way to lose. *(Pictures are sketches. Your screen and numbers will look different.)*

<div class="qm-complete" data-lesson="task-03"></div>
