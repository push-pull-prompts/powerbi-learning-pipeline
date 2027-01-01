// The list of tasks (challenges), oldest first. Add one entry per new task.
//   id      must match data-lesson="..." on that task's page
//   prefix  the start of every step/quiz data-id on that page (e.g. "t2-")
//   page    the page's address inside the site
//   opens   when the challenge starts (IST)
//   due     the deadline (IST). Pick it per challenge: a 10 to 15 minute task gets about 3 days.
// After the deadline a task "closes": it counts as done for everyone, and stays open
// for practice, but gives no more XP.
window.QM_LESSONS = [
  {
    id: "task-01", prefix: "w1-", title: "Task 1 · Your first report", page: "tasks/task-01/",
    opens: "2026-11-30T09:00:00+05:30", due: "2026-12-05T23:59:00+05:30",
  },
  {
    id: "task-02", prefix: "t2-", title: "Task 2 · The profit detective", page: "tasks/task-02/",
    opens: "2026-12-07T17:30:00+05:30", due: "2026-12-10T23:59:00+05:30",
  },
  {
    id: "task-03", prefix: "t3-", title: "Task 3 · The time traveller", page: "tasks/task-03/",
    opens: "2026-12-13T13:45:00+05:30", due: "2026-12-17T23:59:00+05:30",
  },
  {
    id: "task-04", prefix: "t4-", title: "Task 4 · The pizza party", page: "tasks/task-04/",
    opens: "2026-12-20T12:45:00+05:30", due: "2026-12-23T23:59:00+05:30",
  },
  {
    id: "task-05", prefix: "t5-", title: "Task 5 · The discount trap", page: "tasks/task-05/",
    opens: "2026-12-27T12:00:00+05:30", due: "2026-12-30T23:59:00+05:30",
  },
  {
    id: "task-06", prefix: "t6-", title: "Task 6 · The kitchen sink", page: "tasks/task-06/",
    opens: "2027-01-01T12:00:00+05:30", due: "2027-01-07T23:59:00+05:30",
  },
];
