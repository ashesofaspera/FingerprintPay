package com.surcumference.fingerprint;

import java.util.Locale;
import java.util.Map;
import java.util.HashMap;

/**
 * Created by Jason on 2017/9/17.
 */

public class Lang {

    private static int sLang;

    public static final int LANG_ZH_CN = 0;
    public static final int LANG_ZH_TW = 1;
    public static final int LANG_EN = 2;

    static {
        Locale locale = Locale.getDefault();
        if (locale.getLanguage().toLowerCase().contains("zh")) {
            String country = locale.getCountry().toLowerCase();
            if (country.contains("tw") || country.contains("hk")) {
                sLang = LANG_ZH_TW;
            } else {
                sLang = LANG_ZH_CN;
            }
        } else {
            sLang = LANG_EN;
        }
    }

    private static final Map<Integer, String> STRINGS = new HashMap<>(148);

    static {
        STRINGS.put(R.string.app_name, tr("指纹支付", "指纹支付", "Fingerprint Pay"));
        STRINGS.put(R.id.cancel, tr("取消", "取消", "Cancel"));
        STRINGS.put(R.id.ok, tr("确定", "确定", "OK"));
        STRINGS.put(R.id.fingerprint_verification, tr("请验证指纹", "請驗證指紋", "Fingerprint verification"));
        STRINGS.put(R.id.qq_payview_fingerprint_title, tr("请验证指纹", "請驗證指紋", "Verify fingerprint"));
        STRINGS.put(R.id.qq_payview_password_switch_text, tr("使用密码", "使用密碼", "Password"));
        STRINGS.put(R.id.qq_payview_fingerprint_switch_text, tr("使用指纹", "使用指紋", "Fingerprint"));
        STRINGS.put(R.id.toast_fingerprint_not_match, tr("指纹识别失败", "指紋識別失敗", "Fingerprint NOT MATCH"));
        STRINGS.put(R.id.toast_fingerprint_retry_ended, tr("多次尝试错误，请使用密码输入", "多次嘗試錯誤，請使用密碼輸入", "Too many incorrect verification attempts, switch to password verification"));
        STRINGS.put(R.id.toast_fingerprint_failed, tr("指纹验证未完成，请使用密码输入", "指紋驗證未完成，請使用密碼輸入", "Fingerprint verification did not complete, enter your password"));
        STRINGS.put(R.id.toast_fingerprint_unlock_reboot, tr("系统限制，重启后必须验证密码后才能使用指纹验证", "系統限制，重啟後必須驗證密碼後才能使用指紋驗證", "Reboot and enable fingerprint verification with your PIN"));
        STRINGS.put(R.id.toast_fingerprint_not_enable, tr("系统指纹功能未启用", "系統指紋功能未啟用", "Fingerprint verification has been closed by system"));
        STRINGS.put(R.id.toast_fingerprint_temporary_disabled, tr("指纹支付已临时禁用1分钟", "指紋支付已臨時禁用1分鐘", "Fingerprint payment has been temporarily disabled for 1 minute"));
        STRINGS.put(R.id.toast_password_auto_enter_fail, tr("Oops.. 输入失败了. 请手动输入密码", "Oops.. 輸入失敗了. 請手動輸入密碼", "Oops... auto input failure, switch to manual input"));
        STRINGS.put(R.id.toast_need_qq_7_2_5, tr("您的QQ版本过低, 不支持指纹功能, 请升级至7.2.5以上的版本", "您的QQ版本過低, 不支持指紋功能, 請升級至7.2.5以上的版本", "Your QQ version is too low, does not support the fingerprint function, please upgrade to version 7.2.5 and above"));
        STRINGS.put(R.id.message_version_not_supported, tr("当前应用版本%s(%s)与模块版本%s不兼容，请反馈问题\uD83D\uDC1B并使用兼容的模块版本", "當前應用版本%s(%s)與模塊版本%s不兼容，請反饋問題\uD83D\uDC1B並使用兼容的模塊版本", "The current application version %s(%s) is incompatible with module version %s. Please report this issue \uD83D\uDC1B and use a compatible module version."));
    }

    public static String getString(int res) {
        String value = STRINGS.get(res);
        return value == null ? "" : value;
    }

    private static String tr(String ...c) {
        return c[sLang];
    }
}
