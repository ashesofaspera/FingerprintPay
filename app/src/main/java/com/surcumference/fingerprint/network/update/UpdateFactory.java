package com.surcumference.fingerprint.network.update;

import android.content.Context;
import com.hjq.toast.Toaster;
import com.surcumference.fingerprint.bean.PluginType;

public class UpdateFactory {
    public static void doUpdateCheck(Context context) {}
    public static void doUpdateCheck(Context context, boolean quite, boolean dontSkip) {
        if (!quite) Toaster.showLong("Online updates disabled; install manually.");
    }
    public static void doUpdateCheck(Context context, boolean quite, boolean dontSkip, PluginType type) {
        doUpdateCheck(context, quite, dontSkip);
    }
    public static void doUpdateCheck(Context context, boolean quite, boolean dontSkip, PluginType type, String localVersion) {
        doUpdateCheck(context, quite, dontSkip);
    }
    public static void lazyUpdateWhenActivityAlive() {}
}
