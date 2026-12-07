// The list of weekly challenges, oldest first. Add one entry per new week.
//   id      must match data-lesson="..." on that week's page
//   prefix  the start of every step/quiz data-id on that page (e.g. "w2-")
//   page    the page's address inside the site
//   opens   when the challenge starts (IST)
//   due     the deadline (IST). Pick it per challenge: a 10 to 15 minute task gets about 3 days.
// After the deadline a week "closes": it counts as done for everyone, and stays open
// for practice, but gives no more XP.
window.QM_LESSONS = [
  {
    id: "week-01", prefix: "w1-", title: "Week 1 · Your first report", page: "weeks/week-01/",
    opens: "2026-11-30T09:00:00+05:30", due: "2026-12-05T23:59:00+05:30",
  },
];
