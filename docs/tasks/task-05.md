# Task 5 · The <span class="qm-hl">discount trap</span> 🪤

<div class="qm-pills">
<span class="qm-pill">⏱ 15 to 20 min</span>
<span class="qm-pill qm-due" data-lesson="task-05"></span>
<span class="qm-pill">📦 Data: Financial Sample (same as before)</span>
</div>

<div class="qm-lesson-bar" data-lesson="task-05"></div>

**Mission:** shops love shouting "50% OFF!". But do discounts actually bring in profit, or do they quietly eat it? You'll answer that with a new kind of chart that compares **two numbers at once**: the scatter chart.

Think of a school sports day. If you want to know "do taller kids jump higher?", you don't make two lists. You put each kid on one picture: height across, jump up. If the dots climb, the answer is yes. That's a scatter chart.

??? note "Where's the data?"
    Same data as Tasks 1 to 4. Open your old file, or start fresh: **Try a sample dataset → Load sample data → financials → Load**.

<div class="qm-step" data-id="t5-s1" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 190" role="img" aria-label="Four columns, one per discount band"><rect x="20" y="15" width="480" height="160" rx="10" class="fcard fline" stroke-width="2"/><g class="fblue"><rect x="70" y="60" width="70" height="100" rx="4"/><rect x="180" y="80" width="70" height="80" rx="4"/><rect x="290" y="95" width="70" height="65" rx="4"/><rect x="400" y="115" width="70" height="45" rx="4"/></g><g class="tm" font-size="12" text-anchor="middle"><text x="105" y="52">band ?</text><text x="215" y="72">band ?</text><text x="325" y="87">band ?</text><text x="435" y="107">band ?</text></g></svg></div>

### <span class="qm-num">1</span> Margin by discount band

Add a **Clustered column chart**. Drag:

- **Discount Band** into **X-axis**
- **Profit Margin %** into **Y-axis** (the measure you built in Task 3)

No Profit Margin % in your file? Make it in 30 seconds: **Home → New measure** and type `Profit Margin % = DIVIDE ( SUM ( financials[Profit] ), SUM ( financials[Sales] ) )`, then set its format to **Percentage**.

🤔 **Why a column chart?** The question is *"which of these 4 groups is biggest?"* Four bands, one number each. Columns standing side by side are the quickest way to compare a handful of groups, like kids lined up by height.
{ .qm-why }

**Gotcha:** Power BI sorts the bands **alphabetically** (High, Low, Medium, None), not from small to big discount. Read the labels, not the order.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t5-s2" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 210" role="img" aria-label="A scatter chart: dots placed by discount across and profit up"><rect x="20" y="15" width="480" height="170" rx="10" class="fcard fline" stroke-width="2"/><path d="M60 160 H480 M60 160 V30" class="sink" stroke-width="2"/><g class="fblue"><circle cx="120" cy="70" r="8"/><circle cx="190" cy="95" r="8"/><circle cx="260" cy="60" r="8"/><circle cx="330" cy="120" r="8"/><circle cx="400" cy="105" r="8"/><circle cx="450" cy="140" r="8"/></g><text x="270" y="202" text-anchor="middle" class="tm" font-size="12">Discounts →</text><text x="40" y="95" text-anchor="middle" class="tm" font-size="12" transform="rotate(-90 40 95)">Profit →</text></svg></div>

### <span class="qm-num">2</span> Your first scatter chart

Click an empty spot and add a **Scatter chart**. Drag:

- **Product** into **Values** (one dot per product)
- **Discounts** into **X-axis**
- **Profit** into **Y-axis**

You get 6 dots. Hover over one to see which product it is.

🤔 **Why a scatter chart?** Now each product has **two** numbers, and the question is *"do they move together?"* A bar chart can only show one number per product. A scatter puts each product at a spot: discount across, profit up. Then you just look at the pattern. Dots sliding downhill to the right means "more discount, less profit".
{ .qm-why }

**Gotcha:** if you only get **one** dot, Product went into the wrong box. It has to be in **Values**, or Power BI adds everything into one giant dot.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t5-s3" markdown>
<div class="qm-pic"><svg viewBox="0 0 520 200" role="img" aria-label="The same dots, now in different sizes"><rect x="20" y="15" width="480" height="170" rx="10" class="fcard fline" stroke-width="2"/><g class="fblue" opacity=".75"><circle cx="120" cy="70" r="22"/><circle cx="190" cy="100" r="10"/><circle cx="270" cy="60" r="16"/><circle cx="340" cy="120" r="26"/><circle cx="410" cy="100" r="8"/><circle cx="450" cy="145" r="13"/></g></svg></div>

### <span class="qm-num">3</span> Turn dots into bubbles

Drag **Units Sold** into the scatter's **Size** box. The dots grow or shrink with how many units each product sold.

🤔 **Why add size?** It squeezes a **third** number into the same picture without adding another chart. Now one glance tells you: how much discount, how much profit, and how popular. Like a map where bigger city dots mean more people.
{ .qm-why }

**Gotcha:** don't stuff more than 3 numbers into one chart. Past that it stops being a picture and becomes a puzzle.
{ .qm-aha }
</div>

<div class="qm-step" data-id="t5-s4" markdown>
### <span class="qm-num">4</span> Make them talk

Click the **biggest bubble** in your scatter chart. Watch the column chart from step 1: it now shows only that product's margins by discount band. Click the same bubble again to go back.

🤔 **Why click instead of building another chart?** Charts on one page are connected (you met this in Task 4). One click turns "all products" into "just this one" without building anything new.
{ .qm-why }
</div>

<div class="qm-step" data-id="t5-s5" markdown>
### <span class="qm-num">5</span> Spring the trap

Use your charts to answer:

- 📉 Which **discount band** has the **lowest** profit margin?
- 🎯 Which **product** got the **most** discount (the dot furthest right)? Is it also the **most profitable** (the highest dot)?

Write both down. That's your submission line.

**Gotcha:** "bigger discount" can still mean "more total profit" if it sells loads more. That's exactly why we look at margin *and* the scatter, not just one.
{ .qm-aha }
</div>

## 🗺️ Side quests (bonus XP)

<div class="qm-step qm-side" data-id="t5-b1" markdown>
### Draw the trend line

First drag **Units Sold** back out of the **Size** box: Power BI hides the trend line while the dots are bubbles. Then select the scatter chart, open the **Analytics** pane (the magnifying glass next to the paintbrush), scroll to the bottom and turn on **Trend line**. Does it slope **down** to the right? You can put Units Sold back into Size afterwards, but the trend line will vanish again.

🤔 **Why a trend line?** With dots scattered about, your eyes can argue with themselves. The trend line is the referee: it draws the one straight line that best follows all the dots, so "uphill or downhill?" has a clear answer.
{ .qm-why }
</div>

<div class="qm-step qm-side" data-id="t5-b2" markdown>
### More dots, more truth

Drag **Segment** into the scatter's **Legend** box. Each product now splits into one coloured dot per segment, so you get about 30 dots instead of 6. Does one colour sit mostly at the bottom?

🤔 **Why split it up?** Six dots is a small class photo; a pattern might be luck. Thirty dots makes the pattern (or the lack of one) much harder to fake. Colour then tells you which group is pulling the line down.
{ .qm-why }
</div>

<div class="qm-step qm-side" data-id="t5-b3" markdown>
### Make it move ▶️

Take Segment back out of Legend first. Then drag **Month Number** into the scatter's **Play axis** box. A ▶️ button appears under the chart. Press it and watch the bubbles dance month by month.

🤔 **Why animate?** It adds *time* without a fourth axis. Great for showing off in a meeting, but for careful reading a normal line chart (Task 3) is still easier, because you can see every month at once.
{ .qm-why }
</div>

## 🧠 Mini quiz

<div class="qm-quiz" data-id="t5-q1">
<p class="qm-q">1. When is a scatter chart the right pick?</p>
<button>When you want to show one total</button>
<button data-correct>When each thing has two numbers and you want to see if they move together</button>
<button>When you want to show how one total is split up</button>
<p class="qm-explain">Scatter = two numbers per thing, looking for a pattern. One total is a card, and "how is it split" is a donut or treemap.</p>
</div>

<div class="qm-quiz" data-id="t5-q2">
<p class="qm-q">2. Your scatter chart shows just one big dot. What went wrong?</p>
<button>The data is broken</button>
<button data-correct>Product isn't in the Values box, so everything was added into one dot</button>
<button>Scatter charts only ever show one dot</button>
<p class="qm-explain">The Values box decides "one dot per what?". Leave it empty and Power BI makes one dot for everything.</p>
</div>

<div class="qm-quiz" data-id="t5-q3">
<p class="qm-q">3. What does the Size box on a scatter chart add?</p>
<button data-correct>A third number, shown as how big each bubble is</button>
<button>It makes the chart bigger on the page</button>
<button>It changes the font size</button>
<p class="qm-explain">X is one number, Y is another, and bubble size squeezes in a third. That's why it's also called a bubble chart.</p>
</div>

<div class="qm-quiz" data-id="t5-q4">
<p class="qm-q">4. The dots slide downhill from left to right (more discount, less profit). What does that suggest?</p>
<button>Discounts always increase profit</button>
<button data-correct>Bigger discounts tend to come with smaller profits</button>
<button>Nothing, the dots are random</button>
<p class="qm-explain">Downhill means one goes up while the other goes down. It's a hint, not proof, but it's exactly what a scatter is great at spotting.</p>
</div>

## 📸 Submit it

Post in **#weekly-challenge** on Discord. It shows up in the [dashboard gallery](../gallery/index.md) automatically:

1. A screenshot of your page with the column chart and the scatter (bubble) chart.
2. One line: **the discount band with the lowest margin, and the most-discounted product (and whether it's also the most profitable).**

Messy is fine. Half done is fine. Not posting is the only way to lose. *(Pictures are sketches. Your screen and numbers will look different.)*

<div class="qm-complete" data-lesson="task-05"></div>
