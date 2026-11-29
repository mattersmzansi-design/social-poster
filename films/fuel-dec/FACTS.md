# Your December petrol price (facts and sources)

Vertical 1080x1920, 58.5 s, 30 fps. Transit Map style, template `films/rand-line`. Voice: Kokoro `am_michael`
(`lines.json`), burned-in captions, score `tools/mix_fd.py`, mastered to -14 LUFS. Output media/2026-12-02-fuel-dec-line.mp4.
Planned post: Wed 2 Dec 2026, 18:30 (the day the new prices take effect).

Story: two feeder lines (oil price, the rand) meet at "Basic fuel price", run into "Fuel levy" (relief shrinks;
diesel branch), then to "Your pump price, from 2 December". No figure for the final change is given as fact.

| On screen / in voice | Value | Source 1 | Source 2 |
|---|---|---|---|
| Petrol levy relief Nov → Dec | R1.50 → R1.00 a litre (adds back 50c) | Treasury MTBPS 21 Oct 2026, reported by BusinessTech/CARmag ("4 Nov–1 Dec R1.50 petrol, R3.00 diesel; 2 Dec–5 Jan R1.00 petrol, R1.50 diesel") | IOL Sunday Tribune 23 Nov 2026 ("scaled back from 2 December, adding 50c/l"); SARS "What's new" fuel levy note (CHECK wording) |
| Diesel levy relief Nov → Dec | R3.00 → R1.50 a litre | same as above | same as above |
| Smaller relief runs until 5 January | 2 Dec 2026 – 5 Jan 2027 | BusinessTech | IOL |
| Main driver: oil fell, weaker rand clawed part back | qualitative | CEF data as reported by BusinessTech 27 Nov | News24 27 Nov 2026 "SA fuel prices set for big drop in December" |
| **Expected** petrol cut | about R3.20–R3.40 a litre (FORECAST, labelled on screen) | BusinessTech "Single biggest petrol price cut ... coming next week" (CEF end-of-month data, R3.21–R3.43) | Citizen/LNN "record petrol price cut" ; CARmag forecast |

CHECK before approving:
- Official DMPR prices (expected 29 Nov – 1 Dec on gov.za). When announced: replace EXPECT in site/film.js
  and v1 in lines.json/VO with the official figure, re-run voice (scratchpad k/tts_fd.py), re-render and re-mix.
- "Expected to fall by more than R3" in v1 must match the official number, or be reworded.
