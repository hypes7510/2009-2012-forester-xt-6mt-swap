// Offline tests for the same state machine used on the Pico. No peripheral access.
#include "guard.h"
#define CHECK(x) do { if (!(x)) return __LINE__; } while (0)
static bool step(guard_t *g, bool on) {
    return guard_complete(g,g->last_us+1000,g->last_seq+1,true,on);
}
int test(void) {
    guard_t g=guard_start(0);
    CHECK(g.phase==WAIT_RELEASE);
    for(unsigned i=0;i<250;i++) CHECK(step(&g,true) && g.phase==WAIT_RELEASE);
    for(unsigned i=0;i<99;i++) CHECK(step(&g,false) && g.phase==WAIT_RELEASE);
    CHECK(step(&g,false) && g.phase==READY);
    CHECK(step(&g,true) && g.phase==ARMING);
    CHECK(step(&g,false) && g.phase==WAIT_RELEASE);
    for(unsigned i=0;i<100;i++) CHECK(step(&g,false));
    for(unsigned i=0;i<25;i++) CHECK(step(&g,true) && g.phase==ARMING);
    CHECK(step(&g,true) && g.phase==ACTIVE);
    guard_t active=g;
    CHECK(step(&g,false) && g.phase==WAIT_RELEASE);
    g=active;
    CHECK(!guard_complete(&g,g.last_us+1000,g.last_seq,true,true) && g.phase==FAULT);
    CHECK(!step(&g,true) && g.phase==FAULT);
    g=active;
    CHECK(!guard_complete(&g,g.last_us+1000,g.last_seq+2,true,true) && g.phase==FAULT);
    g=active;
    CHECK(!guard_complete(&g,g.last_us+1000,g.last_seq+1,false,true) && g.phase==FAULT);
    g=active;
    CHECK(!guard_complete(&g,g.last_us+10001,g.last_seq+1,true,true) && g.phase==FAULT);
    g=active;
    CHECK(!guard_complete(&g,g.last_us,g.last_seq+1,true,true) && g.phase==FAULT);
    g=guard_start(UINT32_MAX-50000);
    g.last_seq=UINT32_MAX-20;
    for(unsigned i=0;i<100;i++) CHECK(step(&g,false));
    CHECK(g.phase==READY);
    for(unsigned i=0;i<26;i++) CHECK(step(&g,true));
    CHECK(g.phase==ACTIVE);
    // Model a watchdog reset by creating a fresh guard. No prior arm survives.
    g=guard_start(0);
    for(unsigned i=0;i<500;i++) CHECK(step(&g,true) && g.phase==WAIT_RELEASE);
    return 0;
}
