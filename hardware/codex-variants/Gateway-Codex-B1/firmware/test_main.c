// Execute the actual bench loop against a deterministic model, including the stall.
#define main bench_main
#include "main.c"
#undef main
int test(void) {
    if (!__builtin_setjmp(exit_point)) bench_main();
    if (failure || !drove || now-last_feed!=50000 || !level[2]) return failure+100;
    // Model reset, then hold the arm button across boot before releasing and rearming.
    boot=1;
    now=0;
    enabled=false;
    if (!__builtin_setjmp(exit_point)) bench_main();
    if (failure || !rearmed || !level[2] || now<=360000) return failure+200;
    return 0;
}
