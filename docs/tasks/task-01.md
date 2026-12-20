# Task 1 · Your <span class="qm-hl">first report</span>

<div class="qm-pills">
<span class="qm-pill">⏱ 30 to 45 min</span>
<span class="qm-pill">🧑‍🎓 Zero experience OK</span>
<span class="qm-pill qm-due" data-lesson="task-01"></span>
<span class="qm-pill">📦 Data: Financial Sample</span>
</div>

<div class="qm-lesson-bar" data-lesson="task-01"></div>

**Mission:** build one small page with a big number, a bar chart, and visuals that talk to each other. Think of it as your first LEGO model: small, a bit wobbly, and 100% yours.

??? note "Where's the data?"
    It's built into Power BI Desktop, so there's nothing to download. Step 1 shows you how to load it.
    Want the Excel file anyway, to poke at it? Microsoft hosts it here: [Financial Sample download page](https://learn.microsoft.com/en-us/power-bi/create-reports/sample-financial-download).

<div class="qm-step" data-id="w1-s1" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 190" role="img" aria-label="Original data stays safe; Power BI works on its own copy"><rect x="30" y="40" width="150" height="110" rx="10" class="fcard fline" stroke-width="2"/><g class="fline" stroke-width="2"><path d="M30 70h150M30 95h150M30 120h150M80 40v110M130 40v110"/></g><text x="105" y="30" text-anchor="middle" class="t" font-size="15">Original data</text><circle cx="165" cy="45" r="16" class="fgood"/><path d="M158 45l5 5 9-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M200 95h100" class="sblue" stroke-width="4" stroke-dasharray="8 8" stroke-linecap="round"/><path d="M290 82l14 13-14 13" fill="none" class="sblue" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="250" y="80" text-anchor="middle" class="tm" font-size="13">copy</text><rect x="330" y="40" width="160" height="110" rx="10" class="facc"/><g stroke="#1f2430" stroke-opacity=".35" stroke-width="2"><path d="M330 70h160M330 95h160M330 120h160M383 40v110M436 40v110"/></g><text x="410" y="30" text-anchor="middle" class="t" font-size="15">Power BI's copy</text><text x="260" y="178" text-anchor="middle" class="tm" font-size="13">You can't break the original 👍</text></svg></div>

### <span class="qm-num">1</span> Load the data

Open Power BI Desktop. On the blank page, click **Try a sample dataset**, then **Load sample data**. Tick the **financials** table and click **Load**.

**Gotcha:** Power BI makes its own copy, like photocopying a page from a library book. Scribble all over the photocopy. The book stays clean.
{ .qm-aha }
</div>

<div class="qm-step" data-id="w1-s2" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="Table view: number columns have a sigma, text columns are labels"><rect x="20" y="30" width="480" height="150" rx="10" class="fcard fline" stroke-width="2"/><rect x="20" y="30" width="480" height="36" rx="10" class="fsoft"/><g class="fline" stroke-width="2"><path d="M20 66h480M20 104h480M20 142h480M140 30v150M260 30v150M380 30v150"/></g><text x="80" y="54" text-anchor="middle" class="t" font-size="15">Country</text><text x="200" y="54" text-anchor="middle" class="t" font-size="15">Product</text><text x="320" y="54" text-anchor="middle" class="t" font-size="15">Σ Sales</text><text x="440" y="54" text-anchor="middle" class="t" font-size="15">Σ Profit</text><g class="tm" font-size="14" text-anchor="middle"><text x="80" y="90">Canada</text><text x="200" y="90">Paseo</text><text x="320" y="90">32,370</text><text x="440" y="90">16,185</text><text x="80" y="128">France</text><text x="200" y="128">Velo</text><text x="320" y="128">26,420</text><text x="440" y="128">13,210</text><text x="80" y="166">Mexico</text><text x="200" y="166">Amarilla</text><text x="320" y="166">32,670</text><text x="440" y="166">16,335</text></g><rect x="262" y="32" width="236" height="146" rx="6" fill="none" class="sacc" stroke-width="3"/><text x="140" y="20" text-anchor="middle" class="tm" font-size="13">labels (words)</text><text x="380" y="20" text-anchor="middle" class="tm" font-size="13">numbers it can add up</text></svg></div>

### <span class="qm-num">2</span> Peek at the table

Click the **table icon** on the left edge (Table view) and scroll around.

**Gotcha:** each column is a *field*. **Σ** means "a number Power BI can add up". The rest are labels, like name tags on lunch boxes.
{ .qm-aha }
</div>

<div class="qm-step" data-id="w1-s3" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 190" role="img" aria-label="Many rows of sales are added into one big number on a card"><g class="fcard fline" stroke-width="2"><rect x="30" y="20" width="110" height="26" rx="6"/><rect x="30" y="54" width="110" height="26" rx="6"/><rect x="30" y="88" width="110" height="26" rx="6"/><rect x="30" y="122" width="110" height="26" rx="6"/></g><g class="tm" font-size="13" text-anchor="middle"><text x="85" y="38">32,370</text><text x="85" y="72">26,420</text><text x="85" y="106">32,670</text><text x="85" y="140">13,320</text></g><text x="85" y="172" text-anchor="middle" class="tm" font-size="13">…700 rows</text><path d="M150 33 Q230 85 290 85M150 67 Q220 85 290 85M150 101 Q220 85 290 85M150 135 Q230 85 290 85" fill="none" class="sblue" stroke-width="3"/><circle cx="232" cy="85" r="20" class="fblue"/><text x="232" y="92" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="22" fill="#fff">Σ</text><rect x="300" y="40" width="190" height="96" rx="14" class="facc"/><text x="395" y="95" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="34" fill="#1f2430">118M</text><text x="395" y="122" text-anchor="middle" font-family="Nunito, sans-serif" font-size="14" fill="#1f2430">Sum of Sales</text></svg></div>

### <span class="qm-num">3</span> Make a Card

Back on the report page (the bar-chart icon on the left), pick the **Card** visual and drag **Sales** into it.

🤔 **Why a Card?** The question is *"how much in total?"*. One question, one number. A whole chart for one number would be a full orchestra playing a single note.
{ .qm-why }

**Gotcha:** you never said "add it all up". Power BI did. That's *aggregation*: 700 piggy banks emptied into one big jar. It's most of what dashboards do.
{ .qm-aha }
</div>

<div class="qm-step" data-id="w1-s4" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 210" role="img" aria-label="Bar chart: country is the by-what, sales is the how-much"><g class="t" font-size="14" text-anchor="end"><text x="120" y="42">USA</text><text x="120" y="77">Canada</text><text x="120" y="112">France</text><text x="120" y="147">Germany</text><text x="120" y="182">Mexico</text></g><g class="fblue"><rect x="132" y="28" width="300" height="20" rx="5"/><rect x="132" y="63" width="270" height="20" rx="5"/><rect x="132" y="98" width="255" height="20" rx="5"/><rect x="132" y="133" width="240" height="20" rx="5"/><rect x="132" y="168" width="215" height="20" rx="5"/></g><rect x="8" y="4" width="120" height="18" rx="9" class="fsoft"/><text x="68" y="17" text-anchor="middle" class="t" font-size="12">BY WHAT? 🏷</text><rect x="380" y="192" width="130" height="18" rx="9" class="fsoft"/><text x="445" y="205" text-anchor="middle" class="t" font-size="12">HOW MUCH? 🔢</text></svg></div>

### <span class="qm-num">4</span> Make a Bar chart

Click an empty spot on the page, add a **bar chart**, put **Country** on the axis and **Sales** as the value.

🤔 **Why a bar chart?** We're comparing countries against each other. Eyes are brilliant at comparing lengths lined up side by side, like kids standing in a row for a height check. Sideways bars also leave room for long names.
{ .qm-why }

**Gotcha:** every chart is a *category* (by what?) plus a *number* (how much?). "Sales by Country" is the whole recipe. Ice cream sold *by flavour*. Goals scored *by player*. Same trick.
{ .qm-aha }
</div>

<div class="qm-step" data-id="w1-s5" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="Clicking Canada in the bar chart changes the number on the card"><rect x="20" y="20" width="250" height="160" rx="12" class="fcard fline" stroke-width="2"/><g class="fblue" opacity=".3"><rect x="40" y="40" width="190" height="18" rx="4"/><rect x="40" y="100" width="160" height="18" rx="4"/><rect x="40" y="130" width="150" height="18" rx="4"/><rect x="40" y="160" width="135" height="14" rx="4"/></g><rect x="40" y="70" width="170" height="18" rx="4" class="fblue"/><text x="216" y="84" class="t" font-size="13">Canada</text><path d="M150 74 l0 28 l7 -7 l6 12 l5 -2 l-6 -12 l10 0 z" class="fink" stroke="#fff" stroke-width="1.5"/><path d="M285 100h50" class="sink" stroke-width="4" stroke-linecap="round"/><path d="M325 87l14 13-14 13" fill="none" class="sink" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="355" y="50" width="150" height="100" rx="14" class="facc"/><text x="430" y="85" text-anchor="middle" font-family="Fredoka, sans-serif" font-size="18" fill="#1f2430" text-decoration="line-through" opacity=".55">118M</text><text x="430" y="122" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="32" fill="#1f2430" class="pulse">25M</text><text x="430" y="172" text-anchor="middle" class="tm" font-size="13">Canada only</text></svg></div>

### <span class="qm-num">5</span> Click a bar

Click **Canada** in the bar chart and watch the card.

**Gotcha:** visuals on a page gossip with each other. Click one and the others instantly change their story. That's *cross-filtering*, and it's why Power BI beats a static Excel chart.
{ .qm-aha }
</div>

## 🗺️ Side quests (bonus XP)

Finished in 10 minutes? Show-off. Here's more.

<div class="qm-step qm-side" data-id="w1-b1" markdown>
### Sales by Month (and the weird bit)

Add a **line chart** with **Month Name** on the axis and **Sales** as the value. Now look at the month order. Something's off. 👀

🤔 **Why a line chart?** Months happen one after another. A line joins them like a string through beads, so you see the ups and downs over time at a glance. Bars would work too, but a line *feels* like time moving.
{ .qm-why }


??? tip "Spoiler: how to fix it"
    Power BI sorts words alphabetically, so April comes first. It's lining kids up by first name instead of by birthday.
    Fix: go to **Table view**, click the **Month Name** column, then **Column tools → Sort by column → Month Number**. Back on the chart, click the **⋯** on the visual and sort by **Month Name**, ascending.
</div>

<div class="qm-step qm-side" data-id="w1-b2" markdown>
### Add a Segment slicer

Add a **Slicer** visual and drag **Segment** into it. Click *Government*, then *Small Business*.

A slicer is a TV remote for your whole page: one button, every visual changes channel.

🤔 **Why a slicer?** It isn't a chart, it's a filter button. Use one when people want to ask the same page different questions, like *"now show me just Government"*.
{ .qm-why }

</div>

<div class="qm-step qm-side" data-id="w1-b3" markdown>
### Your first DAX measure: Profit Margin

In the **Data** pane, right-click **financials → New measure** and type:

```DAX
Profit Margin = DIVIDE ( SUM ( financials[Profit] ), SUM ( financials[Sales] ) )
```

Then in **Measure tools**, set the format to **Percentage**. Drop it on a new card and click around your bar chart.

A *measure* is a recipe card, not a cake. Power BI re-bakes it fresh every time you click something. `DIVIDE` is a polite divide that won't explode if Sales is zero.
</div>

## 🧠 Mini quiz

<div class="qm-quiz" data-id="w1-q1">
<p class="qm-q">1. You clicked "Canada" and the card's number changed. Why?</p>
<button>Power BI deleted the other countries' data</button>
<button data-correct>The bar chart filtered the card to Canada only (cross-filtering)</button>
<button>The card refreshed from the internet</button>
<p class="qm-explain">Visuals on the same page filter each other. Nothing was deleted. Click Canada again and everything comes back.</p>
</div>

<div class="qm-quiz" data-id="w1-q2">
<p class="qm-q">2. What does the Σ next to a column mean?</p>
<button>It's a Greek column, handle with care</button>
<button>The column has an error</button>
<button data-correct>It's a number Power BI can add up</button>
<p class="qm-explain">Σ (sigma) is maths shorthand for "sum". Those columns get added up automatically when you drop them in a visual.</p>
</div>

<div class="qm-quiz" data-id="w1-q3">
<p class="qm-q">3. In "Sales by Country", which part is the category (by what)?</p>
<button data-correct>Country</button>
<button>Sales</button>
<button>By</button>
<p class="qm-explain">Country is the label you group by. Sales is the number you measure. Every chart has both.</p>
</div>

<div class="qm-quiz" data-id="w1-q4">
<p class="qm-q">4. You loaded the sample data and then deleted a column in Power BI. What happened to the original data?</p>
<button>It's gone forever. Panic.</button>
<button data-correct>Nothing. Power BI works on its own copy.</button>
<button>Microsoft gets an email</button>
<p class="qm-explain">Photocopy, not the library book. The source stays safe, so experiment freely.</p>
</div>

## 📸 Submit it

Post in **#weekly-challenge** on Discord. It shows up in the [dashboard gallery](../gallery/index.md) automatically:

1. A screenshot of your page.
2. One line: **why did the card's number change when you clicked a bar?**

Messy is fine. Half done is fine. Not posting is the only way to lose. *(Pictures above are sketches. Your screen and numbers may look a little different.)*

<div class="qm-complete" data-lesson="task-01"></div>
