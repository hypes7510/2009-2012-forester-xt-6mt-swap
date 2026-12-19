// Included only when compiling tests with -I mocks. Model time in microseconds.
static uint32_t last_feed;
static bool enabled;
static inline bool watchdog_enable_caused_reboot(void) { return boot != 0; }
static inline void watchdog_enable(unsigned delay, bool pause) {
    if (delay!=50 || pause || enabled || level[2]) fail(__LINE__);
    enabled=true;
    last_feed=now;
}
static inline void watchdog_update(void) {
    if (!enabled || !level[10] || !level[21] || !level[28]) fail(__LINE__);
    last_feed=now;
}
static inline void tight_loop_contents(void) {
    if (!enabled || !level[2] || boot || now<140000) fail(__LINE__);
    now+=1000;
    if (now-last_feed>=50000) __builtin_longjmp(exit_point,1);
}
