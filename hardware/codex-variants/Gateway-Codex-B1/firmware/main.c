// B1 isolated bench exerciser for U3 (main Pico 2) only. No CAN traffic.
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
#include "guard.h"

enum { K1_CMD = 2, STATUS = 3, ARM_N = 5, FREEZE_N = 6,
       SILENT_B = 10, SILENT_A = 21, SILENT_D = 28 };

static void output(unsigned pin, bool level) {
    gpio_init(pin);
    gpio_put(pin, level);
    gpio_set_dir(pin, GPIO_OUT);
}

static void wait_for_reset(void) {
    while (true) tight_loop_contents(); // no watchdog refresh
}

int main(void) {
    output(K1_CMD, false);
    output(SILENT_A, true);
    output(SILENT_B, true);
    output(SILENT_D, true);
    output(STATUS, false);
    gpio_init(ARM_N);
    gpio_pull_up(ARM_N);
    gpio_init(FREEZE_N);
    gpio_pull_up(FREEZE_N);
    const bool recovered = watchdog_enable_caused_reboot();
    watchdog_enable(B1_TIMEOUT_MS, false);
    guard_t g = guard_start(time_us_32());
    uint32_t completed = 0;
    for (;;) {
        busy_wait_us_32(1000);
        const bool freeze = !gpio_get(FREEZE_N);
        // Fault injection deliberately leaves the output latch untouched.
        // Reset must release GP2 even when foreground code cannot run.
        if (freeze && g.phase == ACTIVE) wait_for_reset();
        const bool request = !gpio_get(ARM_N);
        const bool quiet = gpio_get(SILENT_A) && gpio_get(SILENT_B) && gpio_get(SILENT_D);
        const bool readback = gpio_get(K1_CMD) == (g.phase == ACTIVE);
        const uint32_t now = time_us_32();
        // This sequence represents ONLY the bench sample and readback above.
        // A gateway must supply its own completed-work ID and health conditions.
        if (!guard_complete(&g, now, ++completed, quiet && readback, request || freeze)) {
            gpio_put(K1_CMD, false);
            wait_for_reset();
        }
        if (freeze) g = (guard_t){WAIT_RELEASE, now, now, completed};
        gpio_put(K1_CMD, g.phase == ACTIVE);
        gpio_put(STATUS, g.phase == ACTIVE || (recovered && (now / 250000u) % 2u));
        watchdog_update();
    }
}
