# Hantek listing supplied 2026-10-06

User supplied Amazon ASIN B01EZWJRGG. The retrieved Amazon title identifies **Hantek 1008B**, not the 1008C previously mentioned as ordered in the historical archive. A supplied link is not confirmation of ownership, purchase or delivery; check the actual hardware label before choosing software/manual/settings.

Sources checked:

- Listing: https://www.amazon.com/dp/B01EZWJRGG
- Manufacturer 1008B: https://www.hantek.com/m/productdetail/13169
- Manufacturer 1008C: https://www.hantek.com/products/detail/13170
- Manufacturer 1008-series manual indexed recording section: https://api.e.hantek.com/upload/2022/3/25/Hantek1008_Manual_EN.pdf

Manufacturer lists eight analog channels, DC coupling, 1 megohm input resistance, 12-bit resolution, 4K memory, advertised 2.4 MSa/s, USB power/communication, waveform recording/replay, CSV and other storage formats, and subtraction math. It lists generator output as LVTTL. The advertised sample rate is not evidence of that rate independently on every channel, of synchronized channel sampling, or of a gap-free raw stream to disk.

Assessment: a plausible acquisition candidate for these low-frequency sensor tests, provided an actual bench recording verifies the active-channel sample interval, retained timebase/scaling, sample export and recording gaps. A CSV save option alone does not prove timestamped continuous raw-voltage capture. The generator's digital output is not an established direct substitute for the front sensor's analog waveform.

Potential four-channel session: CH1 front 27, CH2 front 16, CH3 rear 26, CH4 rear 15; all ordinary probe grounds at one verified chassis reference only after checking the actual scope/probe grounding and input specifications. Pair signals would be computed as 27 minus 16 and 26 minus 15, accounting for scaling and any interchannel timing skew. USB introduces a computer reference path; do not assume isolated inputs or connect ground clips across separate sensor leads.

Keep same-session vehicle CSV separate from oscilloscope sample CSV and establish a common timing reference. Continue front-only first if this keeps the capture small. No software was installed, no hardware was purchased, and no vehicle connection was changed during this review.

## Additional candidate: FNIRSI 2C53P

Second user-supplied listing, Amazon ASIN B0D3L78C6K, identifies **FNIRSI 2C53P**, not 2C23T. Manufacturer source: https://www.fnirsi.com/products/2c53p ; Amazon: https://www.amazon.com/dp/B0D3L78C6K .

Manufacturer lists two channels, a 4.3-inch touch screen, advertised 50 MHz/250 MSa/s, 8-bit vertical resolution, channel subtraction (1-2), waveform screenshots and USB computer transfer. Its webpage establishes screenshot storage/transfer but does not establish continuous timestamped raw waveform recording or numerical CSV sample export. Those capabilities remain unverified rather than declared absent. The documentation states generator amplitude 0.1–3.0 V; that is not proof of direct front-sensor replacement capability.

Project assessment: larger screen and on-device subtraction could improve spot checks, but this overlaps the existing Zoyi handheld role. The project benefit sought from buying another instrument is inspectable recorded waveform data across a driving session. Retain the Zoyi for the immediate front frequency check; prefer a verified recording/export workflow over another handheld based only on screen/sampling specifications. Hantek remains a more promising recording candidate, subject to an actual bench export and timing/gap check. No purchase or software installation authorized by the supplied links was inferred.
