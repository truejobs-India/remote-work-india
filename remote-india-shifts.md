# Can you work from Pune and finish by 9 pm IST?

Try two support postings reviewed on 15 December 2026. A quick search for “remote” and “IST” finds both. Neither gives an applicant a guaranteed 9 pm finish.

| Posting | Does Pune fit the stated location rule? | Does the time window work? |
| --- | --- | --- |
| [Twilio · Technical Support Engineer 2](https://job-boards.greenhouse.io/twilio/jobs/8473209) | Yes. Maharashtra was eligible. | Of four possible shifts, only 06:30–15:30 IST finished by 21:00. The other shifts ended at 21:30, 22:00 and 22:30. Confirm the assigned roster and rotations. |
| [NeuraFlash · Support Engineer, Amazon Connect](https://job-boards.greenhouse.io/neuraflash/jobs/6249909004) | Yes. Pune was one of six named cities. | The 08:30–20:30 window described weekend on-call coverage twice per month. Weekday hours still needed confirmation. |

Change the home city to Mumbai. The state rule still covers the applicant for the first role. The second employer's city list did not include Mumbai. Before applying, ask the recruiter which city must be on the employment record and how often the shift can change.

## What the 20 notices actually said

TrueJobs reviewed 20 selected listings from nine employers. The table separates an explicit subnational residence requirement from start and finish times for a regular shift. A missing detail is an open question. The count excludes occasional meetings and on-call windows from regular shifts.

| Field | Both | Location restriction only | Shift times only | Neither |
| --- | ---: | ---: | ---: | ---: |
| Customer and technical support | 1 | 1 | 0 | 3 |
| Engineering and data | 0 | 4 | 2 | 5 |
| Operations | 0 | 1 | 0 | 0 |
| Sales | 0 | 0 | 1 | 2 |
| **All postings** | **1** | **6** | **3** | **10** |

All seven location restrictions came from just two employers, Twilio and NeuraFlash. Do not generalise from this small selection to the Indian job market. The examples are dated and may have closed.

## Check the counts

Read the [TrueJobs study and definitions](https://truejobs.co.in/news/india-hiring#shift-data) or inspect the [public CSV with employer sources](https://truejobs.co.in/news/india-hiring/shift-study.csv). The local copy `study.csv` preserves the 15 December snapshot. With Python 3, run the following from this folder.

```sh
python review.py study.csv
```

Running `python review.py` without a file reads the latest public CSV. Compare observation dates before comparing results.

For a group exercise, [try the 15-minute location and shift check](https://truejobs.co.in/check#campus). Change the finish time and compare the questions you would put to each recruiter.
