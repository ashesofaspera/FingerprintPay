# base64 app/proguard-rules.pro
-keep class com.hjq.toast.** {*;}

# 忽略三星指纹识别SDK相关的缺失类
-dontwarn com.samsung.android.fingerprint.**
-dontwarn com.samsung.android.sdk.pass.**

-keepclassmembers class
com.surcumference.fingerprint.plugin.xposed.WeChatPlugin,
com.surcumference.fingerprint.plugin.xposed.AlipayPlugin,
com.surcumference.fingerprint.plugin.xposed.QQPlugin,
com.surcumference.fingerprint.plugin.xposed.TaobaoPlugin,
com.surcumference.fingerprint.plugin.xposed.UnionPayPlugin {
    <init>(...);
}

-dontwarn android.os.ServiceManager
-keep class com.surcumference.fingerprint.runtime.worker.RuntimeWorkerMain { public static void main(java.lang.String[]); }
-keep class com.surcumference.fingerprint.runtime.bridge.SystemBootstrap { public static void start(java.lang.String); }

# The root worker loads this catalogue without optional application or Xposed classes.
-keep,allowobfuscation class com.surcumference.fingerprint.bridge.BuildConfig { *; }

# 提高优化等级
-optimizationpasses 11
-optimizations !code/simplification/arithmetic,!code/simplification/cast,!field/*,!class/merging/*
-optimizations !method/inlining/*
-optimizations !code/allocation/variable

# 启用激进优化
-dontusemixedcaseclassnames
-dontskipnonpubliclibraryclasses

-keep class com.surcumference.fingerprint.sensor.SensorDefaults { public static void main(java.lang.String[]); }
