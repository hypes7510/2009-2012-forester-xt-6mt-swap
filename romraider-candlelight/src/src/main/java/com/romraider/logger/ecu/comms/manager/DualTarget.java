/*
 * RomRaider Open-Source Tuning, Logging and Reflashing
 * Copyright (C) 2006-2025 RomRaider.com
 *
 * This program is free software; you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation; either version 2 of the License, or
 * (at your option) any later version.
 *
 * Local modification: "Log ECU + TCU together" (experimental).
 */

package com.romraider.logger.ecu.comms.manager;

import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

import org.apache.log4j.Logger;

import com.romraider.logger.ecu.comms.query.EcuInit;
import com.romraider.logger.ecu.comms.query.EcuInitCallback;
import com.romraider.logger.ecu.comms.query.EcuQuery;
import com.romraider.logger.ecu.definition.Module;
import com.romraider.util.SettingsManager;

/**
 * Shared state for the experimental dual-target (ECU + TCU) logging mode.
 *
 * When enabled, and the selected logger target is the ECU:
 *  - the TCU is initialised first, then the ECU (normal callback path);
 *  - logger definition parameters with target="2" are filtered against the
 *    TCU init response and are queried from the TCU; every other parameter
 *    (target 1, 3 or none) is queried from the ECU as before;
 *  - fast polling is disabled, since it streams from one module only;
 *  - on ISO15765 (CAN) a second flow-control filter is opened for the TCU.
 */
public final class DualTarget {
    private static final Logger LOGGER = Logger.getLogger(DualTarget.class);
    private static final String TCU_TARGET = "2";

    private static volatile boolean enabled;
    private static volatile boolean reloadRequested;
    private static volatile EcuInit tcuInit;
    private static volatile Collection<Module> modules = Collections.emptyList();
    private static final Map<String, String> paramTargets =
            new ConcurrentHashMap<String, String>();

    private DualTarget() {
    }

    public static boolean isEnabled() {
        return enabled;
    }

    public static void setEnabled(boolean value) {
        if (enabled != value) {
            enabled = value;
            tcuInit = null;
            reloadRequested = true;
            LOGGER.info("Dual ECU+TCU logging " + (value ? "enabled" : "disabled"));
        }
    }

    /** True once after the TCU init result or the mode changed. */
    public static boolean consumeReloadRequest() {
        final boolean r = reloadRequested;
        reloadRequested = false;
        return r;
    }

    public static void setModules(Collection<Module> moduleList) {
        modules = moduleList == null
                ? Collections.<Module>emptyList()
                : new ArrayList<Module>(moduleList);
    }

    public static Module findModule(String name) {
        for (Module m : modules) {
            if (m.getName().equalsIgnoreCase(name)) return m;
        }
        return null;
    }

    /**
     * The TCU module, if dual mode is active and the primary target is the
     * ECU; otherwise null (normal single-target behaviour).
     */
    public static Module tcuPartnerOf(Module primary) {
        if (!enabled || primary == null) return null;
        if (!"ECU".equalsIgnoreCase(primary.getName())) return null;
        return findModule("TCU");
    }

    /** True when dual mode is on and the TCU answered its init. */
    public static boolean isActiveFor(Module primary) {
        return tcuPartnerOf(primary) != null && tcuInit != null;
    }

    public static EcuInit getTcuInit() {
        return tcuInit;
    }

    public static void setTcuInit(EcuInit init) {
        final String oldId = tcuInit == null ? null : tcuInit.getEcuId();
        final String newId = init == null ? null : init.getEcuId();
        tcuInit = init;
        if (oldId == null ? newId != null : !oldId.equals(newId)) {
            reloadRequested = true;
        }
    }

    public static EcuInitCallback tcuInitCallback() {
        return new EcuInitCallback() {
            @Override
            public void callback(EcuInit init) {
                LOGGER.info("TCU ID = " + init.getEcuId());
                setTcuInit(init);
            }
        };
    }

    // ---- logger definition support -------------------------------------

    public static void registerTarget(String id, String target) {
        if (id == null) return;
        if (target == null) paramTargets.remove(id);
        else paramTargets.put(id, target.trim());
    }

    public static boolean isTcuTarget(String target) {
        return target != null && TCU_TARGET.equals(target.trim());
    }

    /**
     * The init response a parameter's support bits must be checked against.
     * Returns the normal (ECU) init unless dual mode is on and the parameter
     * is a TCU parameter.
     */
    public static EcuInit initFor(String target, EcuInit primaryInit) {
        if (dualForCurrentTarget() && isTcuTarget(target) && primaryInit != null) {
            return tcuInit;
        }
        return primaryInit;
    }

    /** In dual mode, drop TCU parameters if the TCU did not answer. */
    public static boolean excludeParameter(String target, EcuInit primaryInit) {
        return dualForCurrentTarget() && isTcuTarget(target)
                && primaryInit != null && tcuInit == null;
    }

    private static boolean dualForCurrentTarget() {
        if (!enabled) return false;
        try {
            return tcuPartnerOf(
                    SettingsManager.getSettings().getDestinationTarget()) != null;
        } catch (Exception e) {
            return false;
        }
    }

    public static boolean isTcuQuery(EcuQuery query) {
        return query != null && query.getLoggerData() != null
                && isTcuTarget(paramTargets.get(query.getLoggerData().getId()));
    }

    /** Splits queries into [0] = ECU queries, [1] = TCU queries. */
    public static List<List<EcuQuery>> split(Collection<EcuQuery> queries) {
        final List<EcuQuery> ecu = new ArrayList<EcuQuery>();
        final List<EcuQuery> tcu = new ArrayList<EcuQuery>();
        for (EcuQuery q : queries) {
            if (isTcuQuery(q)) tcu.add(q);
            else ecu.add(q);
        }
        final List<List<EcuQuery>> result = new ArrayList<List<EcuQuery>>(2);
        result.add(ecu);
        result.add(tcu);
        return result;
    }
}
