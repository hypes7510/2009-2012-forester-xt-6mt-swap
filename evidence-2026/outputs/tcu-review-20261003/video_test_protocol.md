# Standard setup for future sensor test videos

Optional simultaneous front/rear session: CH1/A tip on B55-27 (front), CH2/B tip on B55-26 (rear), both grounds at the same chassis reference. This is a deliberate two-sensor setup, distinct from the one-sensor/two-lead arrangement below. See front_rear_capture_plan.md. Label the actual arrangement in each video; do not assume B always probes the first sensor's return.

User confirmed that the described arrangement will apply to testing in every video:

- Channel A probe tip on the sensor lead displaying the changing waveform.
- Channel B probe tip on the other lead of the tested pair.
- Both probe ground clips attached to chassis.

Record each session's actual A/B pin assignments, sensor identity, probe attenuation and scope settings rather than inferring them from trace color or another recording. Latest front setup, derived from user-reported socket positions and wire colors: right CH1/A input → blue wire/B55-27; left CH2/B input → red wire/B55-16. Both ground clips go to chassis. Physical cavity verification remains outstanding. This standard does not establish exact historical pin assignments or make different sessions simultaneous.

For each new capture, keep the waveform and horizontal timebase legible; include steady-speed sections and stationary/start/stop context. Preserve the video with its own CSV and a visible timing reference. CSV and video timing must be established per session; retain units and any gaps. Note any wiring or setting changes in the recording.

Each scope channel measures its lead relative to chassis. Use clear channel A cycle spacing for the first frequency/speed check. A calibrated pair-voltage assessment requires the difference between simultaneous lead voltages with confirmed pin orientation and channel scaling. No device subtraction/export capability is assumed.
