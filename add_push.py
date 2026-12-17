# NanoGram: push bildirishnoma (FCM) qo'shadi. make_apk.py yaratgan android/ papkasini o'zgartiradi.
import os, sys

# >>> Firebase Console -> Project settings -> Your apps -> Android -> "App ID" ni shu yerga yozing
APP_ID = "1:939214320261:android:957b426cfaf94ed55c6fec"
API_KEY = "AIzaSyAC_BJ5U8zfG8GA7yX8FmKu7GsmZnpjmfM"
PROJECT_ID = "tele-x-c5d7f"
SENDER_ID = "939214320261"

PKG = 'app/src/main/java/com/lutfullo/nanogram/'


def rd(root, p):
    return open(os.path.join(root, p), encoding='utf-8').read()


def wr(root, p, s):
    full = os.path.join(root, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s)


def rep(s, old, new, name):
    if old not in s:
        sys.exit('add_push XATO: topilmadi -> ' + name)
    return s.replace(old, new, 1)


KT = r'''package com.lutfullo.nanogram

import android.app.Activity
import android.app.Application
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.net.Uri
import android.webkit.JavascriptInterface
import com.google.firebase.FirebaseApp
import com.google.firebase.FirebaseOptions
import com.google.firebase.messaging.FirebaseMessaging
import com.google.firebase.messaging.FirebaseMessagingService
import com.google.firebase.messaging.RemoteMessage

object NGPush {
    val history = HashMap<String, MutableList<NGMsg>>()
    val meta = HashMap<String, Array<String>>()
    val avatars = HashMap<String, android.graphics.Bitmap?>()

    fun circle(src: android.graphics.Bitmap): android.graphics.Bitmap {
        val n = 128
        val sc = android.graphics.Bitmap.createScaledBitmap(src, n, n, true)
        val o = android.graphics.Bitmap.createBitmap(n, n, android.graphics.Bitmap.Config.ARGB_8888)
        val cv = android.graphics.Canvas(o)
        val p = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG)
        cv.drawCircle(n / 2f, n / 2f, n / 2f, p)
        p.xfermode = android.graphics.PorterDuffXfermode(android.graphics.PorterDuff.Mode.SRC_IN)
        cv.drawBitmap(sc, 0f, 0f, p)
        return o
    }

    fun letterAvatar(name: String): android.graphics.Bitmap {
        val n = 128
        val o = android.graphics.Bitmap.createBitmap(n, n, android.graphics.Bitmap.Config.ARGB_8888)
        val cv = android.graphics.Canvas(o)
        val cols = intArrayOf(0xFF0A84FF.toInt(), 0xFF30B0C7.toInt(), 0xFF34C759.toInt(), 0xFFFF9F0A.toInt(), 0xFFFF375F.toInt(), 0xFFAF52DE.toInt(), 0xFF5E5CE6.toInt())
        val p = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG)
        p.color = cols[Math.abs(name.hashCode()) % cols.size]
        cv.drawCircle(n / 2f, n / 2f, n / 2f, p)
        p.color = android.graphics.Color.WHITE
        p.textSize = 64f
        p.textAlign = android.graphics.Paint.Align.CENTER
        p.isFakeBoldText = true
        val ch = (name.trim().firstOrNull() ?: 'N').uppercaseChar().toString()
        cv.drawText(ch, n / 2f, n / 2f + 22f, p)
        return o
    }

    fun avatar(photo: String, name: String): android.graphics.Bitmap {
        if (photo.startsWith("https://")) {
            try {
                val c = java.net.URL(photo).openConnection() as java.net.HttpURLConnection
                c.connectTimeout = 4000
                c.readTimeout = 4000
                val bmp = c.inputStream.use { android.graphics.BitmapFactory.decodeStream(it) }
                if (bmp != null) return circle(bmp)
            } catch (e: Exception) {}
        }
        return letterAvatar(name)
    }

    fun build(c: Context, ck: String, type: String, quiet: Boolean): Notification {
        val m = meta[ck] ?: arrayOf("NanoGram", "0", "")
        val name = m[0]
        val group = m[1] == "1"
        val from = m[2]
        val chan = if (type == "notif") "activity" else "messages"
        val launch = Intent(c, MainActivity::class.java)
        launch.flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP
        if (from.isNotEmpty()) launch.putExtra("ng_from", from)
        val pi = PendingIntent.getActivity(c, ck.hashCode(), launch, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val b = Notification.Builder(c, chan)
            .setSmallIcon(R.drawable.ic_stat)
            .setContentIntent(pi)
            .setAutoCancel(true)
            .setShowWhen(true)
            .setOnlyAlertOnce(quiet)
            .setCategory(if (type == "notif") Notification.CATEGORY_SOCIAL else Notification.CATEGORY_MESSAGE)
        val av = avatars[ck]
        if (av != null) b.setLargeIcon(av)
        val list = history[ck] ?: mutableListOf()
        val last = list.lastOrNull()
        b.setContentTitle(name)
        if (last != null) { b.setContentText(last.t); b.setWhen(last.ts) }
        if (type == "msg" || type == "gmsg") {
            val st = Notification.MessagingStyle("Siz")
            if (group) st.setConversationTitle(name)
            for (x in list) st.addMessage(x.t, x.ts, x.who as CharSequence?)
            b.setStyle(st).setGroup("ng_msgs")
            val ri = android.app.RemoteInput.Builder("ng_reply").setLabel("Javob yozing\u2026").build()
            val ri2 = Intent(c, NGReplyReceiver::class.java)
            ri2.putExtra("ck", ck)
            val fl = PendingIntent.FLAG_UPDATE_CURRENT or (if (Build.VERSION.SDK_INT >= 31) PendingIntent.FLAG_MUTABLE else 0)
            val rpi = PendingIntent.getBroadcast(c, ck.hashCode() + 7, ri2, fl)
            b.addAction(Notification.Action.Builder(android.graphics.drawable.Icon.createWithResource(c, R.drawable.ic_stat), "Javob berish", rpi)
                .addRemoteInput(ri).setAllowGeneratedReplies(true).build())
        } else {
            b.setStyle(Notification.BigTextStyle().bigText(last?.t ?: ""))
        }
        return b.build()
    }

    fun show(c: Context, ck: String, type: String, name: String, body: String, av: android.graphics.Bitmap?, ts: Long, from: String) {
        val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        channels(c)
        var who: String? = name
        var text = body
        if (type == "gmsg") {
            val i = body.indexOf(": ")
            if (i > 0) { who = body.substring(0, i); text = body.substring(i + 2) }
        }
        meta[ck] = arrayOf(name, if (type == "gmsg") "1" else "0", from)
        avatars[ck] = av
        val list = history.getOrPut(ck) { mutableListOf() }
        list.add(NGMsg(text, ts, who))
        while (list.size > 8) list.removeAt(0)
        nm.notify(ck.hashCode(), build(c, ck, type, false))
        if (type == "msg" || type == "gmsg") {
            val summary = Notification.Builder(c, "messages")
                .setSmallIcon(R.drawable.ic_stat)
                .setGroup("ng_msgs")
                .setGroupSummary(true)
                .setAutoCancel(true)
                .build()
            nm.notify(0, summary)
        }
    }

    fun quickSend(c: Context, ck: String, txt: String) {
        val h = android.os.Handler(android.os.Looper.getMainLooper())
        h.post {
            var fin = false
            val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            val type = if (ck.startsWith("g_")) "gmsg" else "msg"
            var wv: android.webkit.WebView? = null
            fun finish(ok: Boolean) {
                if (fin) return
                fin = true
                val list = history.getOrPut(ck) { mutableListOf() }
                if (ok) list.add(NGMsg(txt, System.currentTimeMillis(), null))
                else list.add(NGMsg("\u26A0\uFE0F Yuborilmadi. Ilovani ochib qayta yuboring.", System.currentTimeMillis(), "NanoGram"))
                try { nm.notify(ck.hashCode(), build(c, ck, type, true)) } catch (e: Exception) {}
                try { wv?.destroy() } catch (e: Exception) {}
                wv = null
            }
            try {
                val w = android.webkit.WebView(c)
                wv = w
                w.settings.javaScriptEnabled = true
                w.settings.domStorageEnabled = true
                w.settings.databaseEnabled = true
                w.addJavascriptInterface(NGQR { ok -> h.post { finish(ok) } }, "NGQR")
                w.webViewClient = object : android.webkit.WebViewClient() {
                    override fun onPageFinished(v: android.webkit.WebView?, u: String?) {
                        val q = org.json.JSONObject.quote(txt)
                        val k = org.json.JSONObject.quote(ck)
                        v?.evaluateJavascript("window._ngQuickReply&&_ngQuickReply(" + k + "," + q + ")", null)
                    }
                }
                w.loadUrl(MainActivity.URL)
                h.postDelayed({ finish(false) }, 30000)
            } catch (e: Exception) { finish(false) }
        }
    }
    @Volatile var pendingCall: String? = null

    fun channels(c: Context) {
        if (Build.VERSION.SDK_INT < 26) return
        val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        nm.createNotificationChannel(
            NotificationChannel("messages", "Xabarlar", NotificationManager.IMPORTANCE_HIGH))
        nm.createNotificationChannel(
            NotificationChannel("activity", "Faollik (obuna, layk, javob)", NotificationManager.IMPORTANCE_DEFAULT))
        val calls = NotificationChannel("calls", "Qo'ng'iroqlar", NotificationManager.IMPORTANCE_HIGH)
        calls.enableVibration(true)
        calls.vibrationPattern = longArrayOf(0, 600, 400, 600, 400, 600)
        calls.setSound(
            android.media.RingtoneManager.getDefaultUri(android.media.RingtoneManager.TYPE_RINGTONE),
            android.media.AudioAttributes.Builder()
                .setUsage(android.media.AudioAttributes.USAGE_NOTIFICATION_RINGTONE)
                .setContentType(android.media.AudioAttributes.CONTENT_TYPE_SONIFICATION).build())
        nm.createNotificationChannel(calls)
    }

    fun init(c: Context) {
        try {
            if (FirebaseApp.getApps(c).isEmpty()) {
                FirebaseApp.initializeApp(
                    c,
                    FirebaseOptions.Builder()
                        .setApplicationId("__APP_ID__")
                        .setApiKey("__API_KEY__")
                        .setProjectId("__PROJECT_ID__")
                        .setGcmSenderId("__SENDER_ID__")
                        .build()
                )
            }
        } catch (e: Exception) {}
    }
}

class NGApp : Application() {
    override fun onCreate() {
        super.onCreate()
        NGPush.init(this)
        NGPush.channels(this)
    }
}

class NGBridge(private val a: Activity) {
    private var asked = false

    @JavascriptInterface
    fun googleSignIn() {
        a.runOnUiThread {
            try {
                val o = com.google.android.gms.auth.api.signin.GoogleSignInOptions.Builder(com.google.android.gms.auth.api.signin.GoogleSignInOptions.DEFAULT_SIGN_IN)
                    .requestIdToken("939214320261-hpeep5rmljep94ka7k0odiop7h6u9c45.apps.googleusercontent.com")
                    .requestEmail().build()
                val c = com.google.android.gms.auth.api.signin.GoogleSignIn.getClient(a, o)
                c.signOut().addOnCompleteListener { a.startActivityForResult(c.signInIntent, 9010) }
            } catch (e: Exception) {
                (a as? MainActivity)?.googleDone("", "err")
            }
        }
    }

    @JavascriptInterface
    fun installApk(url: String, name: String) {
        if (!url.startsWith("https://github.com/lutfullossr-creator/NanoGram/releases/")) return
        val m = a as MainActivity
        a.runOnUiThread {
            if (Build.VERSION.SDK_INT >= 26 && !a.packageManager.canRequestPackageInstalls()) {
                try {
                    a.startActivity(Intent(android.provider.Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + a.packageName)))
                } catch (e: Exception) {}
                m.jsRun("window.ediDl&&ediDl('perm')")
                return@runOnUiThread
            }
            m.jsRun("window.ediDl&&ediDl('start')")
            Thread {
                try {
                    val f = java.io.File(a.cacheDir, "update.apk")
                    val c = java.net.URL(url).openConnection() as java.net.HttpURLConnection
                    c.connectTimeout = 15000
                    c.readTimeout = 30000
                    c.instanceFollowRedirects = true
                    val total = c.contentLengthLong
                    var got = 0L
                    var last = -1
                    c.inputStream.use { ins ->
                        f.outputStream().use { o ->
                            val b = ByteArray(32768)
                            while (true) {
                                val n = ins.read(b)
                                if (n < 0) break
                                o.write(b, 0, n)
                                got += n
                                if (total > 0) {
                                    val pc = (got * 100 / total).toInt()
                                    if (pc != last) { last = pc; m.jsRun("window.ediDl&&ediDl('p:" + pc + "')") }
                                }
                            }
                        }
                    }
                    if (f.length() < 100000) throw Exception("fayl kichik")
                    a.runOnUiThread {
                        try {
                            m.jsRun("window.ediDl&&ediDl('install')")
                            val i = Intent(Intent.ACTION_VIEW)
                            i.setDataAndType(Uri.parse("content://com.lutfullo.nanogram.apk/update.apk"), "application/vnd.android.package-archive")
                            i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
                            a.startActivity(i)
                        } catch (e: Exception) {
                            m.jsRun("window.ediDl&&ediDl('error:" + (e.message ?: "xato").replace("'", "").take(60) + "')")
                        }
                    }
                } catch (e: Exception) {
                    m.jsRun("window.ediDl&&ediDl('error:" + (e.message ?: "xato").replace("'", "").take(60) + "')")
                }
            }.start()
        }
    }

    @JavascriptInterface
    fun getToken(): String {
        val p = a.getSharedPreferences("ng", 0)
        if (!asked) {
            asked = true
            try {
                FirebaseMessaging.getInstance().token
                    .addOnSuccessListener { p.edit().putString("fcm", it).putString("fcm_err", "").apply() }
                    .addOnFailureListener { p.edit().putString("fcm_err", (it.message ?: "xato").take(120)).apply() }
            } catch (e: Exception) {}
        }
        return p.getString("fcm", "") ?: ""
    }

    @JavascriptInterface
    fun takeCall(): String { val v = NGPush.pendingCall ?: ""; NGPush.pendingCall = null; return v }

    @JavascriptInterface
    fun tokenError(): String = a.getSharedPreferences("ng", 0).getString("fcm_err", "") ?: ""

    @JavascriptInterface
    fun hasPermission(): Boolean =
        (a.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager).areNotificationsEnabled()

    @JavascriptInterface
    fun appVersion(): String = try {
        a.packageManager.getPackageInfo(a.packageName, 0).versionName ?: "?"
    } catch (e: Exception) { "?" }

    @JavascriptInterface
    fun openAppSettings() {
        a.runOnUiThread {
            try {
                val i = Intent(android.provider.Settings.ACTION_APP_NOTIFICATION_SETTINGS)
                i.putExtra(android.provider.Settings.EXTRA_APP_PACKAGE, a.packageName)
                a.startActivity(i)
            } catch (e: Exception) {}
        }
    }

    @JavascriptInterface
    fun requestNotifPermission() {
        if (Build.VERSION.SDK_INT >= 33 &&
            a.checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) {
            a.runOnUiThread {
                a.requestPermissions(arrayOf("android.permission.POST_NOTIFICATIONS"), 9004)
            }
        }
    }
}

class NGApkProvider : android.content.ContentProvider() {
    private fun f() = java.io.File(context!!.cacheDir, "update.apk")
    override fun onCreate() = true
    override fun query(u: Uri, p: Array<String>?, s: String?, a: Array<String>?, o: String?): android.database.Cursor? {
        val c = android.database.MatrixCursor(arrayOf("_display_name", "_size"))
        c.addRow(arrayOf<Any>("NanoGram.apk", f().length()))
        return c
    }
    override fun getType(u: Uri): String? = "application/vnd.android.package-archive"
    override fun insert(u: Uri, v: android.content.ContentValues?): Uri? = null
    override fun delete(u: Uri, s: String?, a: Array<String>?): Int = 0
    override fun update(u: Uri, v: android.content.ContentValues?, s: String?, a: Array<String>?): Int = 0
    override fun openFile(u: Uri, m: String): android.os.ParcelFileDescriptor? =
        android.os.ParcelFileDescriptor.open(f(), android.os.ParcelFileDescriptor.MODE_READ_ONLY)
}

class NGService : FirebaseMessagingService() {

    override fun onNewToken(token: String) {
        getSharedPreferences("ng", 0).edit().putString("fcm", token).apply()
    }

    override fun onMessageReceived(m: RemoteMessage) {
        val d = m.data
        val type = d["type"] ?: "msg"
        if (MainActivity.inForeground && type != "call") return
        val chatKey = d["chatKey"] ?: (type + (d["ts"] ?: "0"))
        val from = d["frm"] ?: ""
        val name = d["name"] ?: "NanoGram"
        val body = d["body"] ?: "Yangi xabar"
        val chan = when (type) { "call" -> "calls"; "notif" -> "activity"; else -> "messages" }

        val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        NGPush.channels(this)

        val launch = Intent(this, MainActivity::class.java)
        launch.flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP
        if (from.isNotEmpty()) launch.putExtra("ng_from", from)
        val pi = PendingIntent.getActivity(
            this, chatKey.hashCode(), launch,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        val b = Notification.Builder(this, chan)
            .setSmallIcon(R.drawable.ic_stat)
            .setContentTitle(name)
            .setContentText(body)
            .setContentIntent(pi)
            .setAutoCancel(true)
            .setCategory(
                when (type) { "call" -> Notification.CATEGORY_CALL; "notif" -> Notification.CATEGORY_SOCIAL; else -> Notification.CATEGORY_MESSAGE })

        if (type == "call") {
            val cid = (d["callId"] ?: "").replace("'", "")
            fun mk(act: String, rc: Int): PendingIntent {
                val i = Intent(this, MainActivity::class.java)
                i.flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP
                i.putExtra("ng_call", act)
                i.putExtra("ng_cid", cid)
                return PendingIntent.getActivity(this, chatKey.hashCode() + rc, i, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            }
            val opn = mk("open", 3)
            b.setContentIntent(opn)
            b.addAction(Notification.Action.Builder(android.graphics.drawable.Icon.createWithResource(this, R.drawable.ic_stat), "Javob berish", mk("answer", 1)).build())
            b.addAction(Notification.Action.Builder(android.graphics.drawable.Icon.createWithResource(this, R.drawable.ic_stat), "Rad etish", mk("decline", 2)).build())
            b.setOngoing(true)
            b.setAutoCancel(false)
            b.setTimeoutAfter(45000)
            b.setFullScreenIntent(opn, true)
            nm.notify(chatKey.hashCode(), b.build())
            return
        }

        val photo = d["photo"] ?: ""
        val av = NGPush.avatar(photo, name)
        NGPush.show(this, chatKey, type, name, body, av, d["ts"]?.toLongOrNull() ?: System.currentTimeMillis(), from)
    }
}

class NGMsg(val t: String, val ts: Long, val who: String?)

class NGQR(private val cb: (Boolean) -> Unit) {
    @JavascriptInterface
    fun done(ok: Boolean) { cb(ok) }
}

class NGReplyReceiver : android.content.BroadcastReceiver() {
    override fun onReceive(c: Context, i: Intent) {
        val ck = i.getStringExtra("ck") ?: return
        val txt = android.app.RemoteInput.getResultsFromIntent(i)?.getCharSequence("ng_reply")?.toString()?.trim() ?: return
        if (txt.isEmpty()) return
        NGPush.quickSend(c.applicationContext, ck, txt)
    }
}
'''

ICON = '''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFFFF"
        android:pathData="M20,2H4C2.9,2 2,2.9 2,4v18l4,-4h14c1.1,0 2,-0.9 2,-2V4C22,2.9 21.1,2 20,2z"/>
</vector>
'''


def run(root='android'):
    if 'XXXX' in APP_ID:
        print('add_push OGOHLANTIRISH: APP_ID yozilmagan, push qo\'shilmadi (APK oddiy quriladi)')
        return

    # 1) AndroidX (Firebase uchun majburiy)
    s = rd(root, 'gradle.properties')
    s = rep(s, 'android.useAndroidX=false', 'android.useAndroidX=true', 'gradle.properties')
    wr(root, 'gradle.properties', s)

    # 2) Firebase kutubxonasi
    s = rd(root, 'app/build.gradle.kts')
    s += '''
dependencies {
    implementation(platform("com.google.firebase:firebase-bom:33.1.0"))
    implementation("com.google.firebase:firebase-messaging")
    implementation("com.google.android.gms:play-services-auth:21.2.0")
}
'''
    wr(root, 'app/build.gradle.kts', s)

    # 3) Manifest
    p = 'app/src/main/AndroidManifest.xml'
    s = rd(root, p)
    s = rep(s, '<uses-permission android:name="android.permission.VIBRATE" />',
            '<uses-permission android:name="android.permission.VIBRATE" />\n'
            '    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />\n'
            '    <uses-permission android:name="android.permission.USE_FULL_SCREEN_INTENT" />\n'
            '    <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES" />', p)
    s = rep(s, '<application\n        android:label="NanoGram"',
            '<application\n        android:name=".NGApp"\n        android:label="NanoGram"', p)
    s = rep(s, '    </application>',
            '        <receiver android:name=".NGReplyReceiver" android:exported="false" />\n'
            '        <provider android:name=".NGApkProvider" android:authorities="com.lutfullo.nanogram.apk" android:exported="false" android:grantUriPermissions="true" />\n'
            '        <service android:name=".NGService" android:exported="false">\n'
            '            <intent-filter>\n'
            '                <action android:name="com.google.firebase.MESSAGING_EVENT" />\n'
            '            </intent-filter>\n'
            '        </service>\n    </application>', p)
    wr(root, p, s)

    # 4) Kotlin + ikonka
    kt = (KT.replace('__APP_ID__', APP_ID).replace('__API_KEY__', API_KEY)
            .replace('__PROJECT_ID__', PROJECT_ID).replace('__SENDER_ID__', SENDER_ID))
    wr(root, PKG + 'NGPush.kt', kt)
    wr(root, 'app/src/main/res/drawable/ic_stat.xml', ICON)

    # 5) MainActivity
    p = PKG + 'MainActivity.kt'
    s = rd(root, p)
    s = rep(s, 'const val RC_WEBPERM = 9003',
            'const val RC_WEBPERM = 9003\n        @Volatile var inForeground = false', p)
    s = rep(s, '    override fun onResume() {\n        super.onResume()\n',
            '    override fun onPause() {\n        inForeground = false\n        super.onPause()\n    }\n\n'
            '    override fun onResume() {\n        super.onResume()\n'
            '        inForeground = true\n'
            '        try {\n'
            '            if (android.os.Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != android.content.pm.PackageManager.PERMISSION_GRANTED) requestPermissions(arrayOf("android.permission.POST_NOTIFICATIONS"), 9004)\n'
            '        } catch (e: Exception) {}\n'
            '        try {\n'
            '            val nmx = getSystemService(Context.NOTIFICATION_SERVICE) as android.app.NotificationManager\n'
            '            for (sn in nmx.activeNotifications) { if (sn.notification.channelId != "ng_files") nmx.cancel(sn.tag, sn.id) }\n'
            '            NGPush.history.clear()\n'
            '        } catch (e: Exception) {}\n', p)
    s = rep(s, '        if (online()) w.loadUrl(URL) else loadOffline()\n',
            '        w.addJavascriptInterface(NGBridge(this), "NGNative")\n'
            '        intent?.getStringExtra("ng_call")?.let { NGPush.pendingCall = it + ":" + (intent?.getStringExtra("ng_cid") ?: "") }\n'
            '        val from = intent?.getStringExtra("ng_from")\n'
            '        val q = if (from != null) "?open=" + Uri.encode("{\\"chat\\":true,\\"from\\":\\"" + from.replace("\\"", "") + "\\"}") else ""\n'
            '        if (online()) w.loadUrl(URL + q) else loadOffline()\n', p)
    s = rep(s, '    override fun onActivityResult(',
            '    override fun onNewIntent(i: Intent?) {\n'
            '        super.onNewIntent(i)\n'
            '        val ca = i?.getStringExtra("ng_call")\n'
            '        if (ca != null) {\n'
            '            val cid = (i?.getStringExtra("ng_cid") ?: "").replace("\'", "")\n'
            '            NGPush.pendingCall = ca + ":" + cid\n'
            '            web?.evaluateJavascript("window._ngCallIntent&&_ngCallIntent(\'" + ca + "\',\'" + cid + "\')", null)\n'
            '            return\n'
            '        }\n'
            '        val f = i?.getStringExtra("ng_from") ?: return\n'
            '        web?.evaluateJavascript("window._ngOpen&&_ngOpen({chat:true,from:\'" + f.replace("\'", "") + "\'})", null)\n'
            '    }\n\n'
            '    override fun onActivityResult(', p)
    s = rep(s, '    override fun onNewIntent(',
            '    fun jsRun(s: String) { runOnUiThread { web?.evaluateJavascript(s, null) } }\n'
            '    fun googleDone(tk: String, er: String) {\n'
            '        web?.evaluateJavascript("window._ngGoogleResult&&_ngGoogleResult(\'" + tk + "\',\'" + er + "\')", null)\n'
            '    }\n\n'
            '    override fun onNewIntent(', p)
    s = rep(s, '        super.onActivityResult(rc, res, data)\n',
            '        super.onActivityResult(rc, res, data)\n'
            '        if (rc == 9010) {\n'
            '            var tk = ""\n'
            '            var er = ""\n'
            '            try {\n'
            '                val acc = com.google.android.gms.auth.api.signin.GoogleSignIn.getSignedInAccountFromIntent(data).getResult(com.google.android.gms.common.api.ApiException::class.java)\n'
            '                tk = acc.idToken ?: ""\n'
            '                if (tk == "") er = "notoken"\n'
            '            } catch (e: com.google.android.gms.common.api.ApiException) { er = "code" + e.statusCode }\n'
            '            catch (e: Exception) { er = "err" }\n'
            '            googleDone(tk, er)\n'
            '            return\n'
            '        }\n', p)
    wr(root, p, s)
    print('add_push: push qo\'shildi')
