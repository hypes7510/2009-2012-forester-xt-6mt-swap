# User-reported probe setups

## Front

User reports leftmost Zoyi scope input connected to red and rightmost to blue, with both grounds to chassis. With the screen viewed upright, manual socket order is left CH2, right CH1. Recovered Subaru TCM-end diagram gives red B55-16, blue B55-27. Current color/socket-derived assignment: **CH1/A → blue/27, changing trace; CH2/B → red/16, other trace.** Physical cavity verification remains outstanding. Earlier tentative active-pin-16 recollection is superseded.

## Turbine

Latest direct user clarification: **pin 1, red, showed the waveform; pin 2, green, was mostly flat with some spikes; measured relative to chassis.** Historical A/B channel assignment was not explicitly supplied in that clarification and is not imported from the front setup.

The reported green wire is preserved. The recovered Subaru diagram labels B55-2 blue at the TCM end. The exact connector/loom location of the observed green wire is unresolved; use pin identification and connection provenance rather than silently replacing either color. This observation does not independently verify a differential waveform or assign an exact turbine RPM to the older measurement set.

## Interpretation

Each chassis-referenced trace describes one sensor lead relative to chassis. Pair voltage requires the difference between simultaneously acquired lead voltages, accounting for channel scales and attenuation. A mostly flat trace with spikes does not establish an ideal zero-voltage reference. Keep front and turbine data, recordings and operating references separate.

Detailed records: front_probe_setup.json and turbine_probe_setup.json. Original measurement_ledger.csv remains unchanged.
