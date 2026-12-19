# Planned simultaneous front/rear capture

Purpose: collect front and rear signal timing during one video/CSV session while continuing front-sensor characterization. This is a proposed setup, not confirmation that probes have already been moved or a calibrated rear interface.

| Zoyi channel | Probe tip at TCU B55 | Sensor | Diagram color |
| --- | --- | --- | --- |
| CH1/A, right scope input with screen upright | 27 | Front signal | L, blue |
| CH2/B, left scope input with screen upright | 26 | Rear signal | Sb, sky blue |

Both probe ground clips attach to the same verified chassis reference. Identify cavities carefully: 26 and 27 are distinct sensor outputs, despite both wire colors being blue shades. Keep the vehicle stationary and ignition off when arranging connections. Leave the original sensor wiring and normal rear supply connected; B55-16 and B55-15 remain the front and rear returns respectively, rather than ground-clip attachment points.

Enable both channels. Record probe attenuation switches and matching channel settings, coupling and each channel's volts/division. Use a shared visible timebase with complete readable cycles on both traces; do not clip either waveform. Per-channel scales may differ if both are documented. Keep settings fixed during a steady section and record any changes. A passenger or fixed camera handles video during motion.

Pair the original video with its own CSV containing front/rear speed in known units, engine/turbine RPM and gear where available. Include an explicit timing reference, stationary baseline, several safe steady-speed sections and the return to zero. Do not merge previous sessions or fill logger gaps. Describe the actual connections at the start of the recording.

Interpretation: these are two separate signal-to-chassis waveforms. CH1 minus CH2 here would compare front signal with rear signal, not give either sensor's across-pair voltage. This run can support separate frequency-versus-speed checks. A complete voltage specification still needs front 27 minus 16 and rear 26 minus 15, using their own returns and suitable simultaneous/reference measurements.

References: local manual findings in continuation_review.md (Subaru WI-74 and AT4 routes); Zoyi ZT-703S user manual (shared channel reference, CH1/CH2 input positions).
