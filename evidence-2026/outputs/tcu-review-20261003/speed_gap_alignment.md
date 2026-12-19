# Speed before and after data gaps

The current 62-frame CSV now includes before/after speed, timestamp, time distance, source and units for every reviewed frame. These provide alignment clues for missing or obscured scope/Fluke/speed fields. Original speed fields remain unchanged. A bracket is context, not a filled-in value or proof that speed stayed between its endpoints.

**Recording identification:** the scope/Fluke pictures without an Autel device are from CSV-linked **IMG_5306**. Their speed and RPM come from the logger, not the picture. **IMG_5297** is the separate recording with an Autel device; its 35 → 2 km/h endpoints do not apply to the 5306 pictures. Every current frame row now explicitly identifies its speed and engine-RPM source.

**User clarification:** the dark footage without the Autel was recorded at a different time/test session. Its timeline stays separate from the Autel footage. Similar frame numbers, elapsed times, speeds or voltages do not establish a shared event across those sessions. Speed/RPM alignment for the dark footage uses its corresponding CSV only; the video-to-CSV timing assumption remains provisional.

## Actual gaps in the 5306 logger

Each boundary below is the last recorded sample before a missing interval and the first recorded sample after it. Speeds are mph. Times are logger elapsed seconds; corresponding video times assume zero offset with ±0.5 s uncertainty plus instrument refresh. Rear speed, engine/turbine RPM and gear boundaries are also saved in the gap CSV.

| Before s | After s | Missing interval s | Front mph before → after | Rear mph before → after | Engine rpm before → after | CSV rows |
| --- | --- | --- | --- | --- | --- | --- |
| 12.02 | 15.381 | 3.361 | 19 → 24 | 19 → 23 | 1889 → 1799 | original CSV row 54 / 19:37:16.244 → original CSV row 55 / 19:37:19.605 |
| 111.605 | 114.967 | 3.362 | 32 → 27 | 32 → 27 | 979 → 917 | original CSV row 479 / 19:38:55.829 → original CSV row 480 / 19:38:59.191 |
| 126.778 | 130.127 | 3.349 | 14 → 13 | 14 → 13 | 808 → 1145 | original CSV row 532 / 19:39:11.002 → original CSV row 533 / 19:39:14.351 |

## Unreadable speed runs among selected 5297 frames

These are runs in the reviewed selection, not established recording gaps. Other video frames may contain additional readings. Speed is km/h from Autel; source frame links identify the nearest readable selected point on each side. The unknown speeds remain unknown. The same endpoint speed does not prove constant speed throughout a run.

| Unclear speed times | Reviewed frames | Readable speed before | Readable speed after |
| --- | --- | --- | --- |
| 5.003–5.003 s | 5297_000020.jpg | [26 km/h at 0 s / 5297_000000.jpg](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000000.jpg>) | [27 km/h at 10.005 s / 5297_000040.jpg](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000040.jpg>) |
| 110.060–110.060 s | 5297_000440.jpg | [61 km/h at 105.058 s / 5297_000420.jpg](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000420.jpg>) | [63 km/h at 115.063 s / 5297_000460.jpg](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000460.jpg>) |
| 119.315–132.322 s | 5297_000477.jpg, 5297_000478.jpg, 5297_000479.jpg, 5297_000480.jpg, 5297_000500.jpg, 5297_000501.jpg, 5297_000502.jpg, 5297_000520.jpg, 5297_000527.jpg, 5297_000528.jpg, 5297_000529.jpg | [35 km/h at 119.065 s / 5297_000476.jpg](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000476.jpg>) | [2 km/h at 132.573 s / 5297_000530.jpg](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000530.jpg>) |

## End of logger coverage

The last original logger sample is at **156.913 s**, front **0 mph**, rear **0 mph**. The 5306 frame at 157.095 s is later than that; there is no after-speed sample. Its prior zero-speed sample is historical context only.

- [62-frame table with before/after speed context](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/front_frame_plot_points.csv>)
- [Logger gap boundaries, RPM, gear and source rows](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/logger_speed_gap_boundaries.csv>)
