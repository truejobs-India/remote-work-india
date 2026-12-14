# Remote shift planner for India

[Open the shift planner](https://truejobs-india.github.io/remote-work-india/) or download index.html and open it in a recent browser. There are no dependencies or build steps.

## Does a “US overlap” role fit your day?

A vacancy asks for 9 am to 11 am Pacific time. Select San Francisco, set the team's date, and enter those times. On 15 January 2027, the answer is 10:30 pm to 12:30 am in India. On 15 July it is 9:30 pm to 11:30 pm. Ask whether that window is fixed or whether the team can rotate it. For a Friday meeting, check the Saturday boundary.

1. Confirm the permitted country on the employer's careers page. “Remote” describes where you work, while the country list tells you where the company can hire.
2. Check the date of the meeting in the team's own time zone. An earlier end time means the next day.
3. Use **Copy this shift link** to send just the schedule. No application information is needed.

[Browse the TrueJobs India shortlist](https://truejobs.co.in/remote-jobs/india?utm_source=github_readme&utm_medium=referral&utm_campaign=india_shortlist#recent-openings) or [read the guide to asynchronous work](https://truejobs.co.in/guides/async-communication-and-time-zones?utm_source=github_readme&utm_medium=referral&utm_campaign=ist_shift).

## How to verify the calculation

The planner uses the browser's Intl time zone data. It tests the offsets before and after the chosen date, converts candidate instants back to local time and warns if a local time is skipped or repeated.

| Team time | Expected result in India |
|---|---|
| 1 July 2027, 19:00–21:00 UTC | 2 July, 00:30–02:30 |
| 15 January 2027, 22:00–02:00 London | 16 January, 03:30–07:30 |
| 14 March 2027, 02:30–03:30 New York | Clock change warning |
| 7 November 2027, 01:30–03:30 New York | Clock change warning |

Maintained by TrueJobs. Dates and times stay in the link fragment. The tool uses no analytics or cookies of its own.


## Use the shift in an application

Save the city, date and converted hours beside the vacancy. If a shift ends after midnight, record the next calendar day as well. Compare two dates before telling a recruiter which hours you can cover.

The [free India job search kit](https://truejobs.co.in/resources/remote-work-india?utm_source=github_readme&utm_medium=referral&utm_campaign=job_kit#job-kit) includes a time-zone interview exercise, an hourly versus monthly pay example, a 30-day checklist and two editable Word resumes. Download the files before entering your own details. Keep completed copies private.
