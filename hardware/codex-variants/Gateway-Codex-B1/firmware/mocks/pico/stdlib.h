// Fake peripherals only for the Arm emulator test. Do not link to a device.
#include <stdint.h>
#include <stdbool.h>
#define GPIO_OUT 1
static void *exit_point[5];
static volatile unsigned failure, boot;
static bool level[32], drove, rearmed;
static uint32_t now;
static inline void fail(unsigned line) {
    failure=line;
    __builtin_longjmp(exit_point,1);
}
static inline void gpio_init(unsigned pin) { level[pin]=false; }
static inline void gpio_pull_up(unsigned pin) { level[pin]=true; }
static inline void gpio_set_dir(unsigned pin, unsigned output) {
    if (!output || (pin==2 && level[pin])) fail(__LINE__);
}
static inline bool gpio_get(unsigned pin) {
    if (pin==5) return boot ? (now>=200000 && now<320000) : now<110000;
    if (pin==6) return boot || now<140000;
    return level[pin];
}
static inline void gpio_put(unsigned pin, bool value) {
    if (pin==2 && value) {
        if (!boot && now<135000) fail(__LINE__);
        if (boot && now<345000) fail(__LINE__);
        if (boot) rearmed=true;
        else drove=true;
    }
    level[pin]=value;
}
static inline uint32_t time_us_32(void) { return now; }
static inline void busy_wait_us_32(uint32_t delay) {
    now+=delay;
    if (!boot && now>141000) fail(__LINE__);
    if (boot && now>360000) __builtin_longjmp(exit_point,1);
}
