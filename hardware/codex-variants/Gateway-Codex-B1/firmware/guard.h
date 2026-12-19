#pragma once
#include <stdbool.h>
#include <stdint.h>

// Bench defaults only. These timings are not validated vehicle requirements.
enum { B1_TIMEOUT_MS = 50, B1_MAX_CYCLE_US = 10000,
       B1_RELEASE_US = 100000, B1_ARM_US = 25000 };
enum phase { WAIT_RELEASE, READY, ARMING, ACTIVE, FAULT };
typedef struct {
    enum phase phase;
    uint32_t last_us, since_us, last_seq;
} guard_t;

static inline guard_t guard_start(uint32_t now) {
    return (guard_t){WAIT_RELEASE, now, now, 0};
}

// Call once after each complete, verified application transaction, never from
// a timer/ISR. A repeated completion ID is not evidence of forward progress.
// A false result is terminal until reset. Do not refresh the watchdog.
static inline bool guard_complete(guard_t *g, uint32_t now, uint32_t completed,
                                  bool verified, bool request) {
    const uint32_t dt = now - g->last_us;
    if (!verified || !dt || dt > B1_MAX_CYCLE_US ||
        completed != g->last_seq + 1u || g->phase == FAULT) {
        g->phase = FAULT;
        return false;
    }
    g->last_seq = completed;
    g->last_us = now;
    switch (g->phase) {
    case WAIT_RELEASE:
        if (request) g->since_us = now;
        else if (now - g->since_us >= B1_RELEASE_US) g->phase = READY;
        break;
    case READY:
        if (request) { g->phase = ARMING; g->since_us = now; }
        break;
    case ARMING:
        if (!request) { g->phase = WAIT_RELEASE; g->since_us = now; }
        else if (now - g->since_us >= B1_ARM_US) g->phase = ACTIVE;
        break;
    case ACTIVE:
        if (!request) { g->phase = WAIT_RELEASE; g->since_us = now; }
        break;
    default:
        g->phase = FAULT;
        return false;
    }
    return true;
}
