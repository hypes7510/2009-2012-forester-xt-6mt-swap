# Gateway wiring review questions

1. **Stock bypass (note 1).** Which faults does this claim cover? The table keeps board A connected to the car bus when K1 releases. A short on board A could still affect that bus. A stuck K1 contact could also prevent the TCM from reconnecting to the car.
2. **Watchdog (note 7).** What test result confirms that K1 releases after a firmware hang while the relay is energized? The table gives GP15 control of the relay, and the plan describes an intended watchdog reset. Neither document records an observed release or its timing.
3. **CAN termination (note 3).** Does the TCM contain an end resistor, and what termination does each bus segment have in each relay position? The plan leaves the TCM measurement open. The table gives board B a fixed jumper setting and leaves board A undecided.
