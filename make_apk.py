#!/usr/bin/env python3
# NanoGram APK loyihasini android/ papkasida yaratadi (GitHub Actions ishlatadi).
import base64, glob, os, shutil, sys

ROOT = 'android'
F = {}

ICON_B64 = """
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
"""

F['settings.gradle.kts'] = r"""pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.PREFER_SETTINGS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "NanoGram"
include(":app")
"""

F['build.gradle.kts'] = r"""plugins {
    id("com.android.application") version "8.5.2" apply false
    id("org.jetbrains.kotlin.android") version "1.9.24" apply false
}
"""

F['gradle.properties'] = r"""org.gradle.jvmargs=-Xmx2g -Dfile.encoding=UTF-8
android.useAndroidX=false
android.nonTransitiveRClass=true
kotlin.code.style=official
"""

F['app/build.gradle.kts'] = r"""plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

val runNum = (System.getenv("RUN_NUM") ?: "1").toInt()

android {
    namespace = "com.lutfullo.nanogram"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.lutfullo.nanogram"
        minSdk = 26
        targetSdk = 34
        versionCode = runNum
        versionName = "1.0." + runNum
    }

    signingConfigs {
        getByName("debug") {
            val ks = rootProject.file("nanogram.keystore")
            val pw = System.getenv("NG_KS_PASS")
            if (ks.exists() && !pw.isNullOrEmpty()) {
                storeFile = ks
                storePassword = pw
                keyAlias = System.getenv("NG_KS_ALIAS") ?: "edi"
                keyPassword = pw
                storeType = "pkcs12"
            }
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}
"""

F['app/src/main/AndroidManifest.xml'] = r"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_DATA_SYNC" />
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" android:maxSdkVersion="28" />
    <uses-permission android:name="android.permission.VIBRATE" />

    <uses-feature android:name="android.hardware.camera" android:required="false" />
    <uses-feature android:name="android.hardware.microphone" android:required="false" />

    <application
        android:label="NanoGram"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher"
        android:allowBackup="false"
        android:usesCleartextTraffic="false"
        android:hardwareAccelerated="true"
        android:theme="@android:style/Theme.DeviceDefault.NoActionBar">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTask"
            android:windowSoftInputMode="adjustResize"
            android:configChanges="orientation|screenSize|keyboardHidden|smallestScreenSize|screenLayout|uiMode|density|keyboard|navigation">
        </activity>
        <service android:name=".NGDlService" android:exported="false" android:foregroundServiceType="dataSync" />
        <service android:name=".NGUpdateJob" android:exported="false" android:permission="android.permission.BIND_JOB_SERVICE" />
<!--ICON_ALIASES-->
    </application>
</manifest>
"""

F['app/src/main/java/com/lutfullo/nanogram/NGDl.kt'] = r"""package com.lutfullo.nanogram

import android.app.DownloadManager
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import android.os.Build
import android.os.Environment
import android.provider.MediaStore
import android.util.Base64
import android.webkit.CookieManager
import android.webkit.MimeTypeMap
import org.json.JSONObject
import java.io.File
import java.io.OutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.util.concurrent.ConcurrentHashMap

// Ilova ichida yuklash: Yuklashlar/NanoGram papkasiga saqlaydi, bildirishnomada logo + progress ko'rsatadi.
// Yuborish (serverga yuklash) progressini ham bildirishnomada ko'rsatadi.
object NGDl {
    const val CH = "ng_files"
    private val cancelled = ConcurrentHashMap<String, Boolean>()
    private var logoBmp: Bitmap? = null

    private fun nid(id: String): Int = 100000 + ((id.hashCode() and 0x7fffffff) % 800000)

    private fun channel(c: Context) {
        if (Build.VERSION.SDK_INT < 26) return
        val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        run {
            val ch = NotificationChannel(CH, NGL.t(c, "ch_dl"), NotificationManager.IMPORTANCE_LOW)
            ch.setShowBadge(false)
            nm.createNotificationChannel(ch)
        }
    }

    private fun logo(c: Context): Bitmap? {
        val ic = NGL.icon(c)
        if (ic != null) return ic
        if (logoBmp == null) {
            try { logoBmp = BitmapFactory.decodeResource(c.resources, c.applicationInfo.icon) } catch (e: Throwable) {}
        }
        return logoBmp
    }

    private fun fmt(b: Long): String {
        if (b < 1024L) return b.toString() + " B"
        if (b < 1048576L) return String.format("%.1f KB", b / 1024.0)
        return String.format("%.1f MB", b / 1048576.0)
    }

    private fun post(c: Context, id: String, title: String, text: String, pct: Int, mode: String, open: PendingIntent?, timeout: Long) {
        try {
            channel(c)
            val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            val b = Notification.Builder(c, CH)
                .setSmallIcon(R.drawable.ic_ngdl)
                .setContentTitle(title)
                .setContentText(text)
                .setOnlyAlertOnce(true)
                .setCategory(Notification.CATEGORY_PROGRESS)
            val lg = logo(c)
            if (lg != null) b.setLargeIcon(lg)
            if (mode == "run") {
                b.setOngoing(true)
                b.setTimeoutAfter(900000L)
                if (pct < 0) b.setProgress(0, 0, true) else b.setProgress(100, pct, false)
            } else {
                b.setOngoing(false)
                b.setAutoCancel(true)
                if (timeout > 0L) b.setTimeoutAfter(timeout)
            }
            val launch = Intent(c, MainActivity::class.java)
            launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
            val pi = open ?: PendingIntent.getActivity(c, 0, launch, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            b.setContentIntent(pi)
            nm.notify(nid(id), b.build())
        } catch (e: Throwable) {}
    }

    private fun clearNotif(c: Context, id: String) {
        try { (c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager).cancel(nid(id)) } catch (e: Throwable) {}
    }

    private fun cleanName(n0: String): String {
        var n = n0.trim().map { ch -> if (ch.code < 32 || "\\/:*?\"<>|".indexOf(ch) >= 0) '_' else ch }.joinToString("")
        if (n.isEmpty()) n = "NanoGram_" + System.currentTimeMillis()
        if (n.length > 100) {
            val dot = n.lastIndexOf('.')
            n = if (dot > 0 && n.length - dot <= 8) n.substring(0, 90) + n.substring(dot) else n.substring(0, 100)
        }
        return n
    }

    private fun fixExt(n: String, mime: String): String {
        val dot = n.lastIndexOf('.')
        if (dot > 0 && n.length - dot <= 6) return n
        val ext = MimeTypeMap.getSingleton().getExtensionFromMimeType(mime) ?: return n
        return n + "." + ext
    }

    private fun pickMime(m0: String, ct: String?, name: String): String {
        if (m0.isNotBlank() && m0 != "application/octet-stream") return m0
        val c = (ct ?: "").substringBefore(';').trim()
        if (c.isNotEmpty() && c != "application/octet-stream" && c != "binary/octet-stream") return c
        val ext = name.substringAfterLast('.', "").lowercase()
        return MimeTypeMap.getSingleton().getMimeTypeFromExtension(ext) ?: "application/octet-stream"
    }

    private fun save(c: Context, name: String, mime: String, writer: (OutputStream) -> Unit): Uri {
        if (Build.VERSION.SDK_INT >= 29) {
            val rs = c.contentResolver
            val cv = ContentValues()
            cv.put(MediaStore.Downloads.DISPLAY_NAME, name)
            cv.put(MediaStore.Downloads.MIME_TYPE, mime)
            cv.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/NanoGram")
            cv.put(MediaStore.Downloads.IS_PENDING, 1)
            val uri = rs.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, cv) ?: throw Exception("saqlab bo'lmadi")
            try {
                val os = rs.openOutputStream(uri) ?: throw Exception("fayl ochilmadi")
                os.use { writer(it) }
                val done = ContentValues()
                done.put(MediaStore.Downloads.IS_PENDING, 0)
                rs.update(uri, done, null, null)
            } catch (t: Throwable) {
                try { rs.delete(uri, null, null) } catch (e: Throwable) {}
                throw t
            }
            return uri
        }
        val dir = File(Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS), "NanoGram")
        dir.mkdirs()
        var f = File(dir, name)
        var i = 1
        val dot = name.lastIndexOf('.')
        while (f.exists()) {
            val nn = if (dot > 0) name.substring(0, dot) + " (" + i + ")" + name.substring(dot) else name + " (" + i + ")"
            f = File(dir, nn)
            i++
        }
        try {
            f.outputStream().use { writer(it) }
        } catch (t: Throwable) {
            try { f.delete() } catch (e: Throwable) {}
            throw t
        }
        return try {
            val dm = c.getSystemService(Context.DOWNLOAD_SERVICE) as DownloadManager
            val did = dm.addCompletedDownload(f.name, "NanoGram", true, mime, f.absolutePath, f.length(), false)
            dm.getUriForDownloadedFile(did) ?: Uri.fromFile(f)
        } catch (e: Throwable) {
            Uri.fromFile(f)
        }
    }

    private fun openIntent(uri: Uri, mime: String): Intent {
        val i = Intent(Intent.ACTION_VIEW)
        i.setDataAndType(uri, mime)
        i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
        return i
    }

    private fun finish(c: Context, id: String, fname: String, uri: Uri, mime: String, emit: (JSONObject) -> Unit) {
        val pi = PendingIntent.getActivity(c, nid(id), openIntent(uri, mime), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        post(c, id, fname, NGL.t(c, "dl_done"), 100, "done", pi, 0L)
        emit(JSONObject().put("id", id).put("s", "done").put("name", fname).put("uri", uri.toString()).put("mime", mime))
    }

    private fun fail(c: Context, id: String, name: String, e: Throwable, emit: (JSONObject) -> Unit) {
        val msg = (e.message ?: "xato").take(60)
        post(c, id, name, NGL.t(c, "fail") + msg, 0, "fail", null, 20000L)
        emit(JSONObject().put("id", id).put("s", "error").put("err", msg))
    }

    private fun isOnline(c: Context): Boolean {
        return try {
            val cm = c.getSystemService(Context.CONNECTIVITY_SERVICE) as android.net.ConnectivityManager
            val n = cm.activeNetworkInfo
            n != null && n.isConnected
        } catch (e: Throwable) { true }
    }

    // Fayl to'liq tushguncha yuklaydi. Internet uzilsa kutadi va Range bilan qolgan joyidan davom ettiradi.
    private fun pull(c: Context, id: String, url: String, ua: String, part: File, title: String, emit: (JSONObject) -> Unit): String {
        var ct = ""
        var total = -1L
        var etag: String? = null
        var lastOk = System.currentTimeMillis()
        var attempt = 0
        var lastPct = -2
        var lastT = 0L
        while (true) {
            if (cancelled.containsKey(id)) throw InterruptedException("cancel")
            val have0 = if (part.exists()) part.length() else 0L
            val pc0 = if (total > 0L) (have0 * 100L / total).toInt() else -1
            if (!isOnline(c)) {
                if (System.currentTimeMillis() - lastOk > 12L * 3600000L) throw Exception("internet yo'q")
                post(c, id, title, NGL.t(c, "wait_net"), pc0, "run", null, 0L)
                emit(JSONObject().put("id", id).put("s", "wait").put("p", pc0))
                Thread.sleep(2000)
                continue
            }
            var conn: HttpURLConnection? = null
            try {
                var have = have0
                val cn = URL(url).openConnection() as HttpURLConnection
                conn = cn
                cn.connectTimeout = 15000
                cn.readTimeout = 25000
                cn.instanceFollowRedirects = true
                if (ua.isNotEmpty()) cn.setRequestProperty("User-Agent", ua)
                val ck = try { CookieManager.getInstance().getCookie(url) } catch (e: Throwable) { null }
                if (!ck.isNullOrEmpty()) cn.setRequestProperty("Cookie", ck)
                if (have > 0L) {
                    cn.setRequestProperty("Range", "bytes=" + have + "-")
                    if (etag != null) cn.setRequestProperty("If-Range", etag)
                }
                val code = cn.responseCode
                if (code == 416) {
                    val t = cn.getHeaderField("Content-Range")?.substringAfterLast('/')?.toLongOrNull()
                    if (t != null && t == have && have > 0L) return ct
                    part.delete()
                    continue
                }
                if (code == 200 && have > 0L) { part.delete(); have = 0L }
                else if (code != 200 && code != 206) {
                    if (code >= 500 || code == 429 || code == 408) throw java.io.IOException("HTTP " + code)
                    throw Exception("HTTP " + code)
                }
                if (code == 200) {
                    total = cn.contentLengthLong
                    etag = cn.getHeaderField("ETag")
                } else {
                    val t = cn.getHeaderField("Content-Range")?.substringAfterLast('/')?.toLongOrNull()
                    if (t != null) total = t
                }
                if (ct.isEmpty()) ct = cn.contentType ?: ""
                var got = have
                java.io.FileOutputStream(part, code == 206).use { out ->
                    cn.inputStream.use { ins ->
                        val buf = ByteArray(32768)
                        while (true) {
                            if (cancelled.containsKey(id)) throw InterruptedException("cancel")
                            val n = ins.read(buf)
                            if (n < 0) break
                            out.write(buf, 0, n)
                            got += n
                            lastOk = System.currentTimeMillis()
                            attempt = 0
                            val now = lastOk
                            val pct = if (total > 0L) (got * 100L / total).toInt() else -1
                            if (now - lastT > 250L && (pct != lastPct || total <= 0L)) {
                                lastT = now
                                lastPct = pct
                                emit(JSONObject().put("id", id).put("s", "p").put("p", pct).put("got", got).put("total", total))
                                val txt = if (pct >= 0) (NGL.t(c, "dl_run") + " ") + pct + "%" else (NGL.t(c, "dl_run") + " ") + fmt(got)
                                post(c, id, title, txt, pct, "run", null, 0L)
                            }
                        }
                    }
                }
                if (total > 0L && part.length() < total) throw java.io.IOException("uzildi")
                return ct
            } catch (e: InterruptedException) {
                throw e
            } catch (e: java.io.IOException) {
                attempt++
                if (System.currentTimeMillis() - lastOk > 12L * 3600000L) throw e
                val pc = if (total > 0L && part.exists()) (part.length() * 100L / total).toInt() else -1
                post(c, id, title, NGL.t(c, "net_lost"), pc, "run", null, 0L)
                emit(JSONObject().put("id", id).put("s", "wait").put("p", pc))
                Thread.sleep(minOf(1500L * attempt, 8000L))
            } finally {
                try { conn?.disconnect() } catch (e: Throwable) {}
            }
        }
    }

    private fun partFile(c: Context, url: String): File {
        val d = File(c.cacheDir, "ngdl")
        d.mkdirs()
        return File(d, Integer.toHexString(url.hashCode()) + "_" + url.length + ".part")
    }

    fun download(c: Context, id: String, url: String, name0: String, mime0: String, ua: String, emit: (JSONObject) -> Unit) {
        cancelled.remove(id)
        NGDlService.hold(c)
        Thread {
            val name = cleanName(name0)
            emit(JSONObject().put("id", id).put("s", "start").put("name", name))
            post(c, id, name, NGL.t(c, "dl_run"), -1, "run", null, 0L)
            val part = partFile(c, url)
            try {
                val ct = pull(c, id, url, ua, part, name, emit)
                val mime = pickMime(mime0, ct, name)
                val fname = fixExt(name, mime)
                post(c, id, fname, NGL.t(c, "saving"), 100, "run", null, 0L)
                val uri = save(c, fname, mime) { out -> part.inputStream().use { it.copyTo(out) } }
                part.delete()
                finish(c, id, fname, uri, mime, emit)
            } catch (e: InterruptedException) {
                part.delete()
                clearNotif(c, id)
                emit(JSONObject().put("id", id).put("s", "cancel"))
            } catch (e: Throwable) {
                fail(c, id, name, e, emit)
            } finally {
                cancelled.remove(id)
                NGDlService.release(c)
            }
        }.start()
    }

    // Ilova yangilanishi (APK): yuklaydi (davom ettirib), bildirishnoma + progress, keyin o'rnatishni ochadi
    private val apkBusy = java.util.concurrent.atomic.AtomicBoolean(false)
    @Volatile private var apkJs: ((String) -> Unit)? = null
    @Volatile private var apkP = -1
    fun apkRunning(): Boolean = apkBusy.get()

    private class NewerApk(val tag: String, val url: String) : Exception("newer")

    private fun verNum(s: String): Long {
        val n = Regex("\\d+").findAll(s).map { it.value.toLong() }.toList()
        return ((n.getOrElse(0) { 0L }) * 1000L + n.getOrElse(1) { 0L }) * 1000L + n.getOrElse(2) { 0L }
    }

    // GitHub'dagi eng so'nggi reliz: (tag, apk url) yoki null
    private fun latestApk(): Pair<String, String>? {
        var cn: HttpURLConnection? = null
        return try {
            cn = URL("https://api.github.com/repos/lutfullossr-creator/NanoGram/releases/latest").openConnection() as HttpURLConnection
            cn.connectTimeout = 10000
            cn.readTimeout = 10000
            cn.setRequestProperty("Accept", "application/vnd.github+json")
            cn.setRequestProperty("User-Agent", "NanoGram")
            if (cn.responseCode != 200) return null
            val j = JSONObject(cn.inputStream.bufferedReader().readText())
            val tag = j.optString("tag_name", "")
            val as0 = j.optJSONArray("assets")
            var u = ""
            if (as0 != null) for (k in 0 until as0.length()) {
                val a = as0.getJSONObject(k)
                if (a.optString("name").endsWith(".apk")) { u = a.optString("browser_download_url"); break }
            }
            if (tag.isEmpty() || u.isEmpty()) null else Pair(tag, u)
        } catch (e: Throwable) { null } finally { try { cn?.disconnect() } catch (e: Throwable) {} }
    }

    fun apk(c: Context, url: String, js0: ((String) -> Unit)?) {
        if (js0 != null) apkJs = js0
        // Allaqachon yuklanyapti: ikkinchi yuklashni boshlamaymiz, faqat holatni ko'rsatamiz
        if (!apkBusy.compareAndSet(false, true)) {
            try { js0?.invoke("start"); if (apkP >= 0) js0?.invoke("p:" + apkP) } catch (e: Throwable) {}
            return
        }
        val js: (String) -> Unit = { m -> try { apkJs?.invoke(m) } catch (e: Throwable) {} }
        val id = "apk"
        cancelled.remove(id)
        apkP = -1
        NGDlService.hold(c)
        js("start")
        Thread {
            val title = NGL.t(c, "upd_title")
            post(c, id, title, NGL.t(c, "dl_run"), -1, "run", null, 0L)
            val part = File(c.cacheDir, "update.apk.part")
            val dest = File(c.cacheDir, "update.apk")
            val sp = c.getSharedPreferences("ng", 0)
            val newer = java.util.concurrent.atomic.AtomicReference<Pair<String, String>?>(null)
            try {
                // Eng so'nggi versiyani tanlaymiz (1.51 so'ralgan bo'lsa-yu 1.52 chiqqan bo'lsa, 1.52 yuklanadi)
                var tUrl = url
                var tTag = Regex("/download/([^/]+)/").find(url)?.groupValues?.get(1) ?: ""
                val l0 = latestApk()
                if (l0 != null && verNum(l0.first) >= verNum(tTag)) { tUrl = l0.second; tTag = l0.first }
                // Boshqa versiyaning yarim fayli bo'lsa, o'chiramiz
                if (sp.getString("apk_tag", "") != tTag) part.delete()
                sp.edit().putString("apk_tag", tTag).apply()
                // Yuklash paytida yangi versiya chiqsa sezish uchun fon tekshiruvi
                val watcher = Thread {
                    try {
                        while (apkBusy.get()) {
                            Thread.sleep(20000L)
                            val l = latestApk()
                            if (l != null && verNum(l.first) > verNum(tTag)) { newer.set(l); break }
                        }
                    } catch (e: Throwable) {}
                }
                watcher.isDaemon = true
                watcher.start()
                var guard = 0
                while (true) {
                    try {
                        pull(c, id, tUrl, "", part, title) { o ->
                            if (o.optString("s") == "p" && o.optInt("p", -1) >= 0) { apkP = o.optInt("p"); js("p:" + o.optInt("p")) }
                            val nw = newer.get()
                            if (nw != null) throw NewerApk(nw.first, nw.second)
                        }
                        val nw2 = newer.get()
                        if (nw2 != null && guard < 5) throw NewerApk(nw2.first, nw2.second)
                        break
                    } catch (e: NewerApk) {
                        guard++
                        newer.set(null)
                        part.delete()
                        tUrl = e.url
                        tTag = e.tag
                        sp.edit().putString("apk_tag", tTag).apply()
                        apkP = -1
                        js("start")
                        post(c, id, title, NGL.t(c, "dl_run"), -1, "run", null, 0L)
                        if (!watcher.isAlive) {
                            val w2 = Thread {
                                try {
                                    while (apkBusy.get()) {
                                        Thread.sleep(20000L)
                                        val l = latestApk()
                                        if (l != null && verNum(l.first) > verNum(tTag)) { newer.set(l); break }
                                    }
                                } catch (x: Throwable) {}
                            }
                            w2.isDaemon = true
                            w2.start()
                        }
                    }
                }
                if (part.length() < 100000L) throw Exception("fayl kichik")
                // APK to'liq yuklanganini tekshiramiz (uzilgan/buzilgan fayl "paket yaroqsiz" xatosini beradi)
                val okZip = try {
                    java.util.zip.ZipFile(part).use { z ->
                        val en = z.entries()
                        var n = 0
                        while (en.hasMoreElements()) { en.nextElement(); n++ }
                        n > 10
                    }
                } catch (t: Throwable) { false }
                if (!okZip) { part.delete(); throw Exception("fayl to'liq yuklanmadi, qayta urinib ko'ring") }
                dest.delete()
                part.renameTo(dest)
                val i = Intent(Intent.ACTION_VIEW)
                i.setDataAndType(Uri.parse("content://com.lutfullo.nanogram.apk/update.apk"), "application/vnd.android.package-archive")
                i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
                val pi = PendingIntent.getActivity(c, nid(id), i, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
                post(c, id, title, NGL.t(c, "inst_done"), 100, "done", pi, 0L)
                js("install")
                try { c.startActivity(i) } catch (e: Throwable) {}
            } catch (e: InterruptedException) {
                part.delete()
                clearNotif(c, id)
            } catch (e: Throwable) {
                val msg = (e.message ?: "xato").replace("'", "").take(60)
                post(c, id, title, NGL.t(c, "fail") + msg, 0, "fail", null, 20000L)
                js("error:" + msg)
            } finally {
                cancelled.remove(id)
                apkBusy.set(false)
                NGDlService.release(c)
            }
        }.start()
    }

    fun downloadData(c: Context, id: String, dataUrl: String, name0: String, mime0: String, emit: (JSONObject) -> Unit) {
        Thread {
            val name = cleanName(name0)
            emit(JSONObject().put("id", id).put("s", "start").put("name", name))
            post(c, id, name, NGL.t(c, "saving"), -1, "run", null, 0L)
            try {
                val comma = dataUrl.indexOf(',')
                if (!dataUrl.startsWith("data:") || comma < 0) throw Exception("fayl noto'g'ri")
                val head = dataUrl.substring(5, comma)
                val body = dataUrl.substring(comma + 1)
                val bytes = if (head.contains(";base64")) Base64.decode(body, Base64.DEFAULT) else Uri.decode(body).toByteArray()
                val mime = pickMime(mime0, head.substringBefore(';'), name)
                val fname = fixExt(name, mime)
                val uri = save(c, fname, mime) { out -> out.write(bytes) }
                finish(c, id, fname, uri, mime, emit)
            } catch (e: Throwable) {
                fail(c, id, name, e, emit)
            }
        }.start()
    }

    fun cancel(id: String) { cancelled[id] = true }

    fun open(c: Context, uri: String, mime: String): Boolean {
        return try {
            c.startActivity(openIntent(Uri.parse(uri), if (mime.isEmpty()) "*/*" else mime))
            true
        } catch (e: Throwable) {
            false
        }
    }

    // Yuborish (serverga yuklash) progressi: JS dan chaqiriladi
    private val upActive = ConcurrentHashMap<String, Boolean>()

    fun upload(c: Context, id: String, title: String, text: String, pct: Int, state: String) {
        if (state == "run") {
            if (upActive.putIfAbsent(id, true) == null) NGDlService.hold(c)
        } else if (upActive.remove(id) != null) NGDlService.release(c)
        when (state) {
            "run" -> post(c, id, title, NGL.x(c, text), pct, "run", null, 0L)
            "done" -> post(c, id, title, NGL.x(c, text), 100, "done", null, 4000L)
            else -> post(c, id, title, NGL.x(c, text), 0, "fail", null, 8000L)
        }
    }
}
"""

F['app/src/main/res/drawable/ic_ngdl.xml'] = r"""<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFFFF"
        android:pathData="M19,9h-4V3H9v6H5l7,7 7,-7zM5,18v2h14v-2H5z"/>
</vector>
"""

F['app/src/main/java/com/lutfullo/nanogram/NGNet.kt'] = r"""package com.lutfullo.nanogram

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.app.job.JobInfo
import android.app.job.JobParameters
import android.app.job.JobScheduler
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.net.Uri
import android.os.Build
import android.os.IBinder
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

// Yuklash/yuborish paytida jarayon o'chib qolmasligi uchun oldingi fon xizmati (ko'rinmas, past ahamiyatli bildirishnoma bilan)
class NGDlService : Service() {
    companion object {
        private var n = 0
        @Synchronized fun hold(c: Context) {
            n++
            if (n == 1) {
                try {
                    val i = Intent(c, NGDlService::class.java)
                    if (Build.VERSION.SDK_INT >= 26) c.startForegroundService(i) else c.startService(i)
                } catch (e: Throwable) {}
            }
        }
        @Synchronized fun release(c: Context) {
            n--
            if (n <= 0) {
                n = 0
                try { c.stopService(Intent(c, NGDlService::class.java)) } catch (e: Throwable) {}
            }
        }
    }

    override fun onBind(i: Intent?): IBinder? = null

    override fun onStartCommand(i: Intent?, f: Int, s: Int): Int {
        try {
            if (Build.VERSION.SDK_INT >= 26) {
                val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
                if (nm.getNotificationChannel("ng_svc") == null) {
                    val ch = NotificationChannel("ng_svc", NGL.t(this, "ch_svc"), NotificationManager.IMPORTANCE_MIN)
                    ch.setShowBadge(false)
                    nm.createNotificationChannel(ch)
                }
            }
            val b = if (Build.VERSION.SDK_INT >= 26) Notification.Builder(this, "ng_svc") else Notification.Builder(this)
            val nt = b.setSmallIcon(R.drawable.ic_ngdl).setContentTitle("NanoGram").setContentText(NGL.t(this, "files_run")).setOngoing(true).build()
            if (Build.VERSION.SDK_INT >= 29) startForeground(99991, nt, ServiceInfo.FOREGROUND_SERVICE_TYPE_DATA_SYNC) else startForeground(99991, nt)
        } catch (e: Throwable) {
            stopSelf()
        }
        return START_NOT_STICKY
    }
}

// Yangi APK (GitHub Release) chiqqanini fonda tekshiradi va bildirishnoma ko'rsatadi
object NGUpdate {
    private const val REPO = "lutfullossr-creator/NanoGram"
    const val CH = "ng_upd"

    fun schedule(c: Context) {
        try {
            val js = c.getSystemService(Context.JOB_SCHEDULER_SERVICE) as JobScheduler
            if (js.getPendingJob(7001) != null) return
            val b = JobInfo.Builder(7001, ComponentName(c, NGUpdateJob::class.java))
                .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
                .setPeriodic(15 * 60 * 1000L)
            try { b.setPersisted(true) } catch (e: Throwable) {}
            js.schedule(b.build())
        } catch (e: Throwable) {}
    }

    private fun ver(s: String): Long {
        val n = Regex("\\d+").findAll(s).map { it.value.toLong() }.toList()
        return ((n.getOrElse(0) { 0L }) * 1000L + n.getOrElse(1) { 0L }) * 1000L + n.getOrElse(2) { 0L }
    }

    fun check(c: Context) {
        val cur = try { c.packageManager.getPackageInfo(c.packageName, 0).versionName ?: "" } catch (e: Throwable) { "" }
        if (cur.isEmpty()) return
        val cn = URL("https://api.github.com/repos/" + REPO + "/releases/latest").openConnection() as HttpURLConnection
        cn.connectTimeout = 15000
        cn.readTimeout = 20000
        cn.setRequestProperty("Accept", "application/vnd.github+json")
        cn.setRequestProperty("User-Agent", "NanoGram")
        try {
            if (cn.responseCode != 200) return
            val j = JSONObject(cn.inputStream.bufferedReader().readText())
            val tag = j.optString("tag_name", "")
            var url = ""
            val as0 = j.optJSONArray("assets")
            if (as0 != null) {
                for (k in 0 until as0.length()) {
                    val a = as0.getJSONObject(k)
                    if (a.optString("name").endsWith(".apk")) { url = a.optString("browser_download_url"); break }
                }
            }
            if (tag.isEmpty() || url.isEmpty() || ver(tag) <= ver(cur)) return
            val p = c.getSharedPreferences("ng", 0)
            if (p.getString("upd_notified", "") == tag) return
            p.edit().putString("upd_notified", tag).apply()
            show(c, tag, url)
        } finally {
            cn.disconnect()
        }
    }

    private fun show(c: Context, tag: String, url: String) {
        val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (Build.VERSION.SDK_INT >= 26) {
            val ch = NotificationChannel(CH, NGL.t(c, "ch_upd"), NotificationManager.IMPORTANCE_HIGH)
            nm.createNotificationChannel(ch)
        }
        val i = Intent(c, MainActivity::class.java)
        i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
        i.putExtra("ng_upd", url)
        val pi = PendingIntent.getActivity(c, 7002, i, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val b = if (Build.VERSION.SDK_INT >= 26) Notification.Builder(c, CH) else Notification.Builder(c)
        b.setSmallIcon(R.drawable.ic_ngdl)
            .setContentTitle(NGL.t(c, "upd_new") + tag)
            .setLargeIcon(NGL.icon(c))
            .setContentText(NGL.t(c, "upd_text"))
            .setContentIntent(pi)
            .setAutoCancel(true)
        try { nm.notify(7002, b.build()) } catch (e: Throwable) {}
    }

    // Bildirishnomadan ochilganda: yuklab olib o'rnatishni boshlaydi
    fun consume(a: MainActivity) {
        val u = a.intent?.getStringExtra("ng_upd") ?: return
        a.intent?.removeExtra("ng_upd")
        if (!u.startsWith("https://github.com/" + REPO + "/releases/")) return
        if (Build.VERSION.SDK_INT >= 26 && !a.packageManager.canRequestPackageInstalls()) {
            try { a.startActivity(Intent(android.provider.Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + a.packageName))) } catch (e: Throwable) {}
            return
        }
        NGDl.apk(a.applicationContext, u, null)
    }
}

class NGUpdateJob : android.app.job.JobService() {
    override fun onStartJob(p: JobParameters?): Boolean {
        Thread {
            try { NGUpdate.check(applicationContext) } catch (e: Throwable) {}
            try { jobFinished(p, false) } catch (e: Throwable) {}
        }.start()
        return true
    }
    override fun onStopJob(p: JobParameters?): Boolean = false
}

object NGL {
    private val T = hashMapOf(
        "dl_run" to arrayOf("Yuklab olinmoqda\u2026", "Downloading\u2026", "\u0417\u0430\u0433\u0440\u0443\u0437\u043a\u0430\u2026"),
        "dl_done" to arrayOf("Yuklab olindi \u00B7 ochish uchun bosing", "Downloaded \u00B7 tap to open", "\u0417\u0430\u0433\u0440\u0443\u0436\u0435\u043d\u043e \u00B7 \u043d\u0430\u0436\u043c\u0438\u0442\u0435, \u0447\u0442\u043e\u0431\u044b \u043e\u0442\u043a\u0440\u044b\u0442\u044c"),
        "inst_done" to arrayOf("Yuklandi \u00B7 o'rnatish uchun bosing", "Downloaded \u00B7 tap to install", "\u0417\u0430\u0433\u0440\u0443\u0436\u0435\u043d\u043e \u00B7 \u043d\u0430\u0436\u043c\u0438\u0442\u0435 \u0434\u043b\u044f \u0443\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0438"),
        "fail" to arrayOf("Yuklab bo'lmadi: ", "Download failed: ", "\u041d\u0435 \u0443\u0434\u0430\u043b\u043e\u0441\u044c \u0437\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c: "),
        "wait_net" to arrayOf("Internet kutilmoqda\u2026 qaytgach davom etadi", "Waiting for internet\u2026 will resume", "\u041e\u0436\u0438\u0434\u0430\u043d\u0438\u0435 \u0438\u043d\u0442\u0435\u0440\u043d\u0435\u0442\u0430\u2026 \u0437\u0430\u0433\u0440\u0443\u0437\u043a\u0430 \u043f\u0440\u043e\u0434\u043e\u043b\u0436\u0438\u0442\u0441\u044f"),
        "net_lost" to arrayOf("Internet uzildi \u2014 davom ettirilmoqda\u2026", "Connection lost \u2014 resuming\u2026", "\u0421\u043e\u0435\u0434\u0438\u043d\u0435\u043d\u0438\u0435 \u043f\u043e\u0442\u0435\u0440\u044f\u043d\u043e \u2014 \u0432\u043e\u0437\u043e\u0431\u043d\u043e\u0432\u043b\u0435\u043d\u0438\u0435\u2026"),
        "saving" to arrayOf("Saqlanmoqda\u2026", "Saving\u2026", "\u0421\u043e\u0445\u0440\u0430\u043d\u0435\u043d\u0438\u0435\u2026"),
        "upd_title" to arrayOf("NanoGram yangilanishi", "NanoGram update", "\u041e\u0431\u043d\u043e\u0432\u043b\u0435\u043d\u0438\u0435 NanoGram"),
        "upd_new" to arrayOf("NanoGram yangilandi \u2014 ", "NanoGram updated \u2014 ", "NanoGram \u043e\u0431\u043d\u043e\u0432\u043b\u0451\u043d \u2014 "),
        "upd_text" to arrayOf("Yangi versiya tayyor. Yangilash uchun bosing.", "A new version is ready. Tap to update.", "\u041d\u043e\u0432\u0430\u044f \u0432\u0435\u0440\u0441\u0438\u044f \u0433\u043e\u0442\u043e\u0432\u0430. \u041d\u0430\u0436\u043c\u0438\u0442\u0435 \u0434\u043b\u044f \u043e\u0431\u043d\u043e\u0432\u043b\u0435\u043d\u0438\u044f."),
        "files_run" to arrayOf("Fayllar yuklanmoqda\u2026", "Transferring files\u2026", "\u041f\u0435\u0440\u0435\u0434\u0430\u0447\u0430 \u0444\u0430\u0439\u043b\u043e\u0432\u2026"),
        "ch_dl" to arrayOf("Yuklash va yuborish", "Downloads & uploads", "\u0417\u0430\u0433\u0440\u0443\u0437\u043a\u0438 \u0438 \u043e\u0442\u043f\u0440\u0430\u0432\u043a\u0430"),
        "ch_upd" to arrayOf("Yangilanishlar", "Updates", "\u041e\u0431\u043d\u043e\u0432\u043b\u0435\u043d\u0438\u044f"),
        "ch_svc" to arrayOf("Fon jarayoni", "Background task", "\u0424\u043e\u043d\u043e\u0432\u0430\u044f \u0437\u0430\u0434\u0430\u0447\u0430"),
        "ch_msg" to arrayOf("Xabarlar", "Messages", "\u0421\u043e\u043e\u0431\u0449\u0435\u043d\u0438\u044f"),
        "ch_act" to arrayOf("Faollik (obuna, layk, javob)", "Activity (follows, likes, replies)", "\u0410\u043a\u0442\u0438\u0432\u043d\u043e\u0441\u0442\u044c (\u043f\u043e\u0434\u043f\u0438\u0441\u043a\u0438, \u043b\u0430\u0439\u043a\u0438, \u043e\u0442\u0432\u0435\u0442\u044b)"),
        "ch_call" to arrayOf("Qo'ng'iroqlar", "Calls", "\u0417\u0432\u043e\u043d\u043a\u0438"),
        "reply_hint" to arrayOf("Javob yozing\u2026", "Type a reply\u2026", "\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043e\u0442\u0432\u0435\u0442\u2026"),
        "reply" to arrayOf("Javob berish", "Reply", "\u041e\u0442\u0432\u0435\u0442\u0438\u0442\u044c"),
        "you" to arrayOf("Siz", "You", "\u0412\u044b"),
        "answer" to arrayOf("Javob berish", "Answer", "\u041f\u0440\u0438\u043d\u044f\u0442\u044c"),
        "decline" to arrayOf("Rad etish", "Decline", "\u041e\u0442\u043a\u043b\u043e\u043d\u0438\u0442\u044c"),
        "new_msg" to arrayOf("Yangi xabar", "New message", "\u041d\u043e\u0432\u043e\u0435 \u0441\u043e\u043e\u0431\u0449\u0435\u043d\u0438\u0435"),
        "sending" to arrayOf("Yuborilmoqda", "Sending", "\u041e\u0442\u043f\u0440\u0430\u0432\u043a\u0430"),
        "sent" to arrayOf("Yuborildi", "Sent", "\u041e\u0442\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u043e"),
        "notsent" to arrayOf("Yuborilmadi", "Not sent", "\u041d\u0435 \u043e\u0442\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u043e")
    )

    fun lang(c: Context): Int {
        var l = ""
        try { l = c.getSharedPreferences("ng", 0).getString("lang", "") ?: "" } catch (e: Throwable) {}
        if (l.isEmpty()) l = try { java.util.Locale.getDefault().language } catch (e: Throwable) { "uz" }
        return when (l) { "en" -> 1; "ru" -> 2; else -> 0 }
    }

    fun t(c: Context, k: String): String = T[k]?.get(lang(c)) ?: k

    // JS yuborgan o'zbekcha holat matnini ilova tiliga o'giradi
    fun x(c: Context, s: String): String {
        if (lang(c) == 0) return s
        val m = arrayOf("Yuborilmoqda" to "sending", "Yuborildi" to "sent", "Yuborilmadi" to "notsent")
        for (p in m) if (s.startsWith(p.first)) return t(c, p.second) + s.substring(p.first.length)
        return s
    }

    // Tanlangan ilova ikonkasi (launcher alias): bildirishnoma logosi ilova logosi bilan bir xil
    fun icon(c: Context): android.graphics.Bitmap? {
        try {
            val pm = c.packageManager
            val pk = c.packageName
            var cur = 0
            var i = 0
            while (i < 40) {
                if (c.resources.getIdentifier("ic_alias" + i, "mipmap", pk) == 0) break
                val st = pm.getComponentEnabledSetting(android.content.ComponentName(pk, "com.lutfullo.nanogram.Icon" + i))
                if (st == android.content.pm.PackageManager.COMPONENT_ENABLED_STATE_ENABLED) { cur = i; break }
                i++
            }
            val id = c.resources.getIdentifier("ic_alias" + cur, "mipmap", pk)
            val rid = if (id != 0) id else c.applicationInfo.icon
            val bm = android.graphics.BitmapFactory.decodeResource(c.resources, rid) ?: return null
            return android.graphics.Bitmap.createScaledBitmap(bm, 128, 128, true)
        } catch (e: Throwable) { return null }
    }
}
"""

F['app/src/main/java/com/lutfullo/nanogram/NGMediaCache.kt'] = r"""package com.lutfullo.nanogram

import android.content.Context
import android.net.Uri
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.io.InputStream
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest
import java.util.concurrent.ConcurrentHashMap

/** Cloudinary fayllari (video/rasm/ovoz) uchun diskdagi kesh: oflayn rejimda eski media ochilib turadi. */
object NGMediaCache {
    private const val MAX_TOTAL = 400L * 1024 * 1024
    private const val MAX_FILE = 30L * 1024 * 1024
    private var dir: File? = null
    private val busy = ConcurrentHashMap<String, Boolean>()
    // fon yuklash: bitta navbat (sekin tarmoqda chat qotib qolmasligi uchun)
    private val ex = java.util.concurrent.Executors.newSingleThreadExecutor()

    fun init(c: Context) {
        try {
            val d = File(c.filesDir, "ngmedia")
            d.mkdirs()
            dir = d
            Thread { trim() }.start()
        } catch (e: Exception) {}
    }

    private fun key(u: String): String =
        MessageDigest.getInstance("SHA-1").digest(u.toByteArray()).joinToString("") { "%02x".format(it) }

    private fun eligible(u: Uri): Boolean = u.scheme == "https" && (u.host ?: "").endsWith("res.cloudinary.com")

    private fun baseHeaders(): HashMap<String, String> {
        val h = HashMap<String, String>()
        h["Access-Control-Allow-Origin"] = "*"
        h["Cache-Control"] = "max-age=31536000"
        return h
    }

    // Ilovaning o'zi (index.html), Firebase skriptlari va shriftlar telefon xotirasida saqlanadi: ilova darhol ochiladi
    private fun staticKind(r: WebResourceRequest): String? {
        val u = r.url
        if (u.scheme != "https") return null
        val h = u.host ?: return null
        val p = u.path ?: ""
        if (h == "nanogram.pages.dev" && r.isForMainFrame && (p == "/" || p == "/index.html" || p.isEmpty())) return "doc"
        if (h == "www.gstatic.com" && p.startsWith("/firebasejs/")) return "imm"
        if (h == "fonts.gstatic.com") return "imm"
        if (h == "fonts.googleapis.com") return "css"
        return null
    }

    private fun handleStatic(r: WebResourceRequest, ua: String, kind: String, d: File): WebResourceResponse? {
        val u = r.url.toString()
        val k = "s_" + key(if (kind == "doc") "doc:" + (r.url.host ?: "") else u)
        val f = File(d, "$k.bin")
        val m = File(d, "$k.m")
        try {
            if (f.exists() && m.exists() && f.length() > 0) {
                val mt = m.readText().trim()
                if (mt.isNotEmpty()) {
                    val age = System.currentTimeMillis() - f.lastModified()
                    if ((kind == "doc" && age > 60000L) || (kind == "css" && age > 7L * 86400000L)) bg(if (kind == "doc") "https://" + (r.url.host ?: "") + "/" else u, k, d, ua)
                    return serve(f, mt, null)
                }
            }
            return fetchTee(if (kind == "doc") "https://" + (r.url.host ?: "") + "/" else u, k, d, ua)
        } catch (e: Exception) {}
        return null
    }

    private fun enc(mime: String): String? =
        if (mime.startsWith("text/") || mime.contains("javascript") || mime.contains("json")) "utf-8" else null

    fun handle(r: WebResourceRequest, ua: String): WebResourceResponse? {
        val d = dir ?: return null
        if (r.method != "GET") return null
        val kind = staticKind(r)
        if (kind != null) return handleStatic(r, ua, kind, d)
        if (!eligible(r.url)) return null
        val url = r.url.toString()
        val k = key(url)
        val f = File(d, "$k.bin")
        val m = File(d, "$k.m")
        val range = r.requestHeaders["Range"] ?: r.requestHeaders["range"]
        val acc = r.requestHeaders["Accept"] ?: r.requestHeaders["accept"] ?: ""
        // Faqat <img> va <video>/<audio> so'rovlari; fetch/XHR (JS keshi ishlatadi) tegilmaydi
        if (range == null && !acc.startsWith("image/")) return null
        try {
            if (f.exists() && m.exists() && f.length() > 0) {
                val mt = m.readText().trim()
                if (mt.isNotEmpty()) {
                    f.setLastModified(System.currentTimeMillis())
                    return serve(f, mt, range)
                }
            }
            if (range == null) return fetchTee(url, k, d, ua)
            if ((range ?: "").startsWith("bytes=0-")) bg(url, k, d, ua)
        } catch (e: Exception) {}
        return null
    }

    private class Limit(private val i: InputStream, private var left: Long) : InputStream() {
        override fun read(): Int {
            if (left <= 0) return -1
            val x = i.read()
            if (x >= 0) left--
            return x
        }
        override fun read(b: ByteArray, off: Int, len: Int): Int {
            if (left <= 0) return -1
            val n = i.read(b, off, minOf(len.toLong(), left).toInt())
            if (n > 0) left -= n
            return n
        }
        override fun close() { i.close() }
    }

    private fun skipFully(i: InputStream, n: Long) {
        var left = n
        while (left > 0) {
            val s = i.skip(left)
            if (s <= 0) break
            left -= s
        }
    }

    private fun serve(f: File, mime: String, range: String?): WebResourceResponse {
        val len = f.length()
        val h = baseHeaders()
        h["Accept-Ranges"] = "bytes"
        if (range != null && range.startsWith("bytes=")) {
            val p = range.substring(6).split(",")[0].trim().split("-")
            val a = p.getOrNull(0)?.toLongOrNull()
            val b = p.getOrNull(1)?.toLongOrNull()
            val s: Long
            val e: Long
            if (a == null) {
                s = maxOf(0L, len - (b ?: 0L))
                e = len - 1
            } else {
                s = a
                e = if (b == null || b >= len) len - 1 else b
            }
            if (s >= len || s > e) {
                h["Content-Range"] = "bytes */$len"
                return WebResourceResponse(mime, enc(mime), 416, "Range Not Satisfiable", h, java.io.ByteArrayInputStream(ByteArray(0)))
            }
            val ins = FileInputStream(f)
            skipFully(ins, s)
            h["Content-Range"] = "bytes $s-$e/$len"
            h["Content-Length"] = (e - s + 1).toString()
            return WebResourceResponse(mime, enc(mime), 206, "Partial Content", h, Limit(ins, e - s + 1))
        }
        h["Content-Length"] = len.toString()
        return WebResourceResponse(mime, enc(mime), 200, "OK", h, FileInputStream(f))
    }

    private fun open(url: String, ua: String): HttpURLConnection {
        val c = URL(url).openConnection() as HttpURLConnection
        c.connectTimeout = 15000
        c.readTimeout = 30000
        c.instanceFollowRedirects = true
        if (ua.isNotEmpty()) c.setRequestProperty("User-Agent", ua)
        c.connect()
        return c
    }

    private fun commit(tmp: File, f: File, m: File, mime: String) {
        if (mime == "text/html" && f.name.startsWith("s_") && tmp.length() < 100000L) { tmp.delete(); return }
        try {
            val mt = File(m.parentFile, m.name + ".t" + System.nanoTime())
            mt.writeText(mime)
            if (!mt.renameTo(m)) { mt.delete(); tmp.delete(); return }
            if (!tmp.renameTo(f)) tmp.delete()
        } catch (e: Exception) {
            tmp.delete()
        }
        Thread { trim() }.start()
    }

    private fun fetchTee(url: String, k: String, d: File, ua: String): WebResourceResponse? {
        val c = open(url, ua)
        if (c.responseCode != 200) { c.disconnect(); return null }
        val mime = (c.contentType ?: "application/octet-stream").substringBefore(";").trim()
        val total = c.contentLengthLong
        val ins = c.inputStream
        val h = baseHeaders()
        if (total > MAX_FILE) return WebResourceResponse(mime, enc(mime), 200, "OK", h, ins)
        val tmp = File(d, "$k.tmp" + System.nanoTime())
        val out = FileOutputStream(tmp)
        val f = File(d, "$k.bin")
        val m = File(d, "$k.m")
        val tee = object : InputStream() {
            var written = 0L
            var dead = false
            var done = false
            private fun abandon() {
                if (!dead) { dead = true; try { out.close() } catch (e: Exception) {}; tmp.delete() }
            }
            private fun finish() {
                if (dead || done) return
                done = true
                try { out.close() } catch (e: Exception) { dead = true; tmp.delete(); return }
                if (total < 0 || written == total) commit(tmp, f, m, mime) else tmp.delete()
            }
            override fun read(): Int {
                val b = ByteArray(1)
                val n = read(b, 0, 1)
                return if (n <= 0) -1 else (b[0].toInt() and 0xff)
            }
            override fun read(b: ByteArray, off: Int, len: Int): Int {
                val n = try { ins.read(b, off, len) } catch (e: Exception) { abandon(); throw e }
                if (n > 0) {
                    if (!dead) {
                        try {
                            out.write(b, off, n)
                            written += n
                            if (written > MAX_FILE) abandon()
                        } catch (e: Exception) { abandon() }
                    }
                } else if (n < 0) finish()
                return n
            }
            override fun close() {
                if (!done) abandon()
                try { ins.close() } catch (e: Exception) {}
                try { c.disconnect() } catch (e: Exception) {}
            }
        }
        return WebResourceResponse(mime, enc(mime), 200, "OK", h, tee)
    }

    private fun bg(url: String, k: String, d: File, ua: String) {
        if (busy.size > 6 || busy.putIfAbsent(k, true) != null) return
        ex.execute {
            val tmp = File(d, "$k.tmp" + System.nanoTime())
            var ok = false
            try {
                val c = open(url, ua)
                if (c.responseCode == 200 && c.contentLengthLong <= MAX_FILE) {
                    val mime = (c.contentType ?: "application/octet-stream").substringBefore(";").trim()
                    val total = c.contentLengthLong
                    var written = 0L
                    c.inputStream.use { i ->
                        FileOutputStream(tmp).use { o ->
                            val buf = ByteArray(16384)
                            while (true) {
                                val n = i.read(buf)
                                if (n < 0) break
                                o.write(buf, 0, n)
                                written += n
                                if (written > MAX_FILE) throw java.io.IOException("big")
                            }
                        }
                    }
                    if (total < 0 || written == total) {
                        commit(tmp, File(d, "$k.bin"), File(d, "$k.m"), mime)
                        ok = true
                    }
                }
                c.disconnect()
            } catch (e: Exception) {
            } finally {
                if (!ok) tmp.delete()
                busy.remove(k)
            }
        }
    }

    @Synchronized
    private fun trim() {
        val d = dir ?: return
        val all = d.listFiles() ?: return
        val now = System.currentTimeMillis()
        all.filter { it.name.contains(".tmp") && now - it.lastModified() > 3600000L && !busy.containsKey(it.name.substringBefore(".tmp")) }
            .forEach { it.delete() }
        val bins = all.filter { it.name.endsWith(".bin") && !it.name.startsWith("s_") }.sortedBy { it.lastModified() }
        var total = bins.sumOf { it.length() }
        if (total <= MAX_TOTAL) return
        for (b in bins) {
            if (total <= MAX_TOTAL * 85 / 100) break
            total -= b.length()
            b.delete()
            File(d, b.name.removeSuffix(".bin") + ".m").delete()
        }
    }
}
"""

F['app/src/main/java/com/lutfullo/nanogram/MainActivity.kt'] = r"""package com.lutfullo.nanogram

import android.Manifest
import android.app.Activity
import android.app.AlertDialog
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.content.res.Configuration
import android.graphics.Bitmap
import android.graphics.Color
import android.net.ConnectivityManager
import android.net.Uri
import android.os.Bundle
import android.webkit.CookieManager
import android.webkit.JavascriptInterface
import android.webkit.JsPromptResult
import android.webkit.JsResult
import android.webkit.PermissionRequest
import android.webkit.ValueCallback
import android.webkit.WebChromeClient
import android.webkit.WebResourceError
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.EditText

class MainActivity : Activity() {
    companion object {
        const val URL = "https://nanogram.pages.dev/"
        const val HOST = "nanogram.pages.dev"
        const val RC_FILE = 9001
        const val RC_WEBPERM = 9003
        const val NICONS = __NICONS__
    }

    private fun systemDark(): Boolean {
        return (resources.configuration.uiMode and Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES
    }

    private fun currentIcon(): Int {
        for (k in 0 until NICONS) {
            val st = packageManager.getComponentEnabledSetting(ComponentName(this, "com.lutfullo.nanogram.Icon" + k))
            if (st == PackageManager.COMPONENT_ENABLED_STATE_ENABLED) return k
            if (st == PackageManager.COMPONENT_ENABLED_STATE_DEFAULT && k == 0) return 0
        }
        return 0
    }

    private fun setLauncherIcon(i: Int) {
        if (i < 0 || i >= NICONS) return
        try {
            val pm = packageManager
            // avval yangisini yoqamiz, keyin boshqalarini o'chiramiz (hech qachon 0 ta ikonka qolmasin)
            if (pm.getComponentEnabledSetting(ComponentName(this, "com.lutfullo.nanogram.Icon" + i)) != PackageManager.COMPONENT_ENABLED_STATE_ENABLED) {
                pm.setComponentEnabledSetting(ComponentName(this, "com.lutfullo.nanogram.Icon" + i), PackageManager.COMPONENT_ENABLED_STATE_ENABLED, PackageManager.DONT_KILL_APP)
            }
            for (k in 0 until NICONS) {
                if (k == i) continue
                val cn = ComponentName(this, "com.lutfullo.nanogram.Icon" + k)
                if (pm.getComponentEnabledSetting(cn) != PackageManager.COMPONENT_ENABLED_STATE_DISABLED || (k == 0 && pm.getComponentEnabledSetting(cn) == PackageManager.COMPONENT_ENABLED_STATE_DEFAULT)) {
                    pm.setComponentEnabledSetting(cn, PackageManager.COMPONENT_ENABLED_STATE_DISABLED, PackageManager.DONT_KILL_APP)
                }
            }
        } catch (e: Exception) {}
    }

    private var ua = ""

    private fun dlEmit(o: org.json.JSONObject) {
        runOnUiThread { try { web?.evaluateJavascript("window.ngDlEvent&&ngDlEvent(" + o.toString() + ")", null) } catch (e: Exception) {} }
    }

    private fun needStorage(): Boolean {
        if (android.os.Build.VERSION.SDK_INT < 29 && checkSelfPermission(Manifest.permission.WRITE_EXTERNAL_STORAGE) != PackageManager.PERMISSION_GRANTED) {
            runOnUiThread { try { requestPermissions(arrayOf(Manifest.permission.WRITE_EXTERNAL_STORAGE), 9005) } catch (e: Exception) {} }
            return true
        }
        return false
    }

    fun startDl(id: String, url: String, name: String, mime: String) {
        if (needStorage()) { dlEmit(org.json.JSONObject().put("id", id).put("s", "error").put("err", "perm")); return }
        NGDl.download(applicationContext, id, url, name, mime, ua) { dlEmit(it) }
    }

    inner class Bridge {
        @JavascriptInterface fun download(id: String, url: String, name: String, mime: String) { startDl(id, url, name, mime) }
        @JavascriptInterface fun downloadData(id: String, dataUrl: String, name: String, mime: String) {
            if (needStorage()) { dlEmit(org.json.JSONObject().put("id", id).put("s", "error").put("err", "perm")); return }
            NGDl.downloadData(applicationContext, id, dataUrl, name, mime) { dlEmit(it) }
        }
        @JavascriptInterface fun dlCancel(id: String) { NGDl.cancel(id) }
        @JavascriptInterface fun dlOpen(uri: String, mime: String): Boolean = NGDl.open(applicationContext, uri, mime)
        @JavascriptInterface fun progress(id: String, title: String, text: String, pct: Int, state: String) { NGDl.upload(applicationContext, id, title, text, pct, state) }
        @JavascriptInterface fun setIcon(i: Int) { runOnUiThread { setLauncherIcon(i) } }
        @JavascriptInterface fun getIcon(): Int = currentIcon()
        @JavascriptInterface fun isDark(): Boolean = systemDark()
    }

    override fun onConfigurationChanged(c: Configuration) {
        super.onConfigurationChanged(c)
        try { web?.evaluateJavascript("window.dispatchEvent(new Event('ng-sys-theme'))", null) } catch (e: Exception) {}
    }

    private var web: WebView? = null
    private var fileCb: ValueCallback<Array<Uri>>? = null
    private var pendingWeb: PermissionRequest? = null

    private fun online(): Boolean {
        return try {
            val cm = getSystemService(Context.CONNECTIVITY_SERVICE) as ConnectivityManager
            cm.activeNetworkInfo?.isConnected == true
        } catch (e: Exception) { true }
    }

    private fun handleWebPerm(r: PermissionRequest) {
        val need = mutableListOf<String>()
        for (res in r.resources) {
            if (res == PermissionRequest.RESOURCE_VIDEO_CAPTURE) need.add(Manifest.permission.CAMERA)
            if (res == PermissionRequest.RESOURCE_AUDIO_CAPTURE) need.add(Manifest.permission.RECORD_AUDIO)
        }
        val miss = need.filter { checkSelfPermission(it) != PackageManager.PERMISSION_GRANTED }
        if (miss.isEmpty()) { r.grant(r.resources); return }
        pendingWeb?.deny()
        pendingWeb = r
        requestPermissions(miss.toTypedArray(), RC_WEBPERM)
    }

    override fun onRequestPermissionsResult(rc: Int, perms: Array<out String>, res: IntArray) {
        super.onRequestPermissionsResult(rc, perms, res)
        if (rc == RC_WEBPERM) {
            val r = pendingWeb
            pendingWeb = null
            if (r != null) {
                if (res.isNotEmpty() && res.all { it == PackageManager.PERMISSION_GRANTED }) r.grant(r.resources) else r.deny()
            }
        }
    }

    override fun onCreate(b: Bundle?) {
        super.onCreate(b)
        val bg0 = Color.parseColor(if (systemDark()) "#050a14" else "#f0f4f8")
        window.statusBarColor = bg0
        window.navigationBarColor = bg0
        try { NGMediaCache.init(applicationContext) } catch (e: Exception) {}
        NGUpdate.schedule(applicationContext)
        Thread { try { NGUpdate.check(applicationContext) } catch (e: Throwable) {} }.start()
        val w = WebView(this)
        web = w
        setContentView(w)
        w.setBackgroundColor(bg0)
        val s = w.settings
        s.javaScriptEnabled = true
        s.domStorageEnabled = true
        s.databaseEnabled = true
        s.mediaPlaybackRequiresUserGesture = false
        s.javaScriptCanOpenWindowsAutomatically = true
        s.setSupportMultipleWindows(false)
        s.textZoom = 100
        ua = s.userAgentString ?: ""
        s.cacheMode = if (online()) WebSettings.LOAD_DEFAULT else WebSettings.LOAD_CACHE_ELSE_NETWORK
        w.addJavascriptInterface(Bridge(), "NanoNative")
        CookieManager.getInstance().setAcceptCookie(true)
        CookieManager.getInstance().setAcceptThirdPartyCookies(w, true)

        // Yuklashlar brauzerga o'tmaydi: ilova ichida yuklanadi (logo + progress + bildirishnoma)
        w.setDownloadListener { url, _, cd, mime, _ ->
            val nm = try { android.webkit.URLUtil.guessFileName(url, cd, mime) } catch (e: Exception) { "NanoGram_file" }
            if (url.startsWith("blob:") || url.startsWith("data:")) {
                web?.evaluateJavascript("window.ngDownload&&ngDownload(" + org.json.JSONObject.quote(url) + "," + org.json.JSONObject.quote(nm) + "," + org.json.JSONObject.quote(mime ?: "") + ")", null)
            } else if (url.startsWith("http")) {
                startDl("d" + System.nanoTime(), url, nm, mime ?: "")
            }
        }

        w.webViewClient = object : WebViewClient() {
            override fun shouldInterceptRequest(v: WebView?, r: WebResourceRequest?): WebResourceResponse? {
                if (r == null) return null
                return try { NGMediaCache.handle(r, ua) } catch (e: Exception) { null }
            }

            override fun shouldOverrideUrlLoading(v: WebView?, r: WebResourceRequest?): Boolean {
                val u = r?.url ?: return true
                val sch = u.scheme ?: ""
                if ((sch == "https" || sch == "http") && u.host == HOST) return false
                if (sch == "file" || sch == "blob" || sch == "data") return false
                if ((sch == "https" || sch == "http") && (u.host ?: "").endsWith("res.cloudinary.com")) {
                    // Cloudinary fayllari (video/rasm/fayl) brauzerda emas, ilova ichida yuklanadi
                    startDl("d" + System.nanoTime(), u.toString(), android.webkit.URLUtil.guessFileName(u.toString(), null, null), "")
                    return true
                }
                if (sch == "http" || sch == "https" || sch == "tel" || sch == "mailto") {
                    try { startActivity(Intent(Intent.ACTION_VIEW, u)) } catch (e: Exception) {}
                }
                return true
            }

            override fun onReceivedError(v: WebView?, r: WebResourceRequest?, e: WebResourceError?) {
                if (r != null && r.isForMainFrame && v != null && !offlineMode) {
                    v.post { loadOffline() }
                }
            }
        }

        w.webChromeClient = object : WebChromeClient() {
            override fun onPermissionRequest(request: PermissionRequest?) {
                if (request == null) return
                runOnUiThread { handleWebPerm(request) }
            }

            override fun onShowFileChooser(v: WebView?, cb: ValueCallback<Array<Uri>>?, p: FileChooserParams?): Boolean {
                if (cb == null || p == null) return false
                fileCb?.onReceiveValue(null)
                fileCb = cb
                return try {
                    startActivityForResult(p.createIntent(), RC_FILE)
                    true
                } catch (e: Exception) {
                    fileCb = null
                    false
                }
            }

            override fun onJsAlert(v: WebView?, url: String?, message: String?, r: JsResult?): Boolean {
                if (r == null) return false
                AlertDialog.Builder(this@MainActivity).setMessage(message)
                    .setPositiveButton("OK") { _, _ -> r.confirm() }
                    .setOnCancelListener { r.cancel() }.show()
                return true
            }

            override fun onJsConfirm(v: WebView?, url: String?, message: String?, r: JsResult?): Boolean {
                if (r == null) return false
                AlertDialog.Builder(this@MainActivity).setMessage(message)
                    .setPositiveButton("OK") { _, _ -> r.confirm() }
                    .setNegativeButton("Bekor") { _, _ -> r.cancel() }
                    .setOnCancelListener { r.cancel() }.show()
                return true
            }

            override fun onJsPrompt(v: WebView?, url: String?, message: String?, def: String?, r: JsPromptResult?): Boolean {
                if (r == null) return false
                val et = EditText(this@MainActivity)
                et.setText(def ?: "")
                AlertDialog.Builder(this@MainActivity).setMessage(message).setView(et)
                    .setPositiveButton("OK") { _, _ -> r.confirm(et.text.toString()) }
                    .setNegativeButton("Bekor") { _, _ -> r.cancel() }
                    .setOnCancelListener { r.cancel() }.show()
                return true
            }
        }

        if (online()) w.loadUrl(URL) else loadOffline()
    }

    // Oflayn: ilova nusxasini sayt manzili (origin) bilan yuklaymiz, shunda sessiya va saqlangan ma'lumotlar yo'qolmaydi
    private var offlineMode = false

    private fun loadOffline() {
        val w = web ?: return
        offlineMode = true
        try {
            val h = assets.open("index.html").bufferedReader().use { it.readText() }
            w.loadDataWithBaseURL(URL, h, "text/html", "utf-8", URL)
        } catch (e: Exception) {
            w.loadUrl("file:///android_asset/index.html")
        }
    }

    override fun onResume() {
        super.onResume()
        NGUpdate.consume(this)
        val w = web ?: return
        if (offlineMode && online()) {
            offlineMode = false
            w.loadUrl(URL)
        }
    }

    override fun onActivityResult(rc: Int, res: Int, data: Intent?) {
        super.onActivityResult(rc, res, data)
        if (rc == RC_FILE) {
            fileCb?.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(res, data))
            fileCb = null
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        val w = web
        if (w != null && w.canGoBack()) w.goBack() else super.onBackPressed()
    }
}
"""


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)


def pick(patterns, exact):
    if os.path.exists(exact):
        return exact
    for p in patterns:
        m = sorted(glob.glob(p))
        if m:
            return m[0]
    return None


def main():
    if os.path.isdir(ROOT):
        shutil.rmtree(ROOT)
    for p, c in F.items():
        write(p, c)

    icon_dir = os.path.join(ROOT, 'app/src/main/res/mipmap-xxxhdpi')
    os.makedirs(icon_dir, exist_ok=True)
    with open(os.path.join(icon_dir, 'ic_launcher.png'), 'wb') as f:
        f.write(base64.b64decode(''.join(ICON_B64.split())))

    html = pick(['index*.html'], 'index.html')
    if not html:
        sys.exit('XATO: index.html topilmadi')
    # --- ilova ikonkalari (NG-ICON): index.html ichidagi ICONS massividan har biri uchun launcher alias ---
    import re
    htxt = open(html, encoding='utf-8').read()
    k = htxt.find("KEY='ng_icon")
    st = htxt.rfind('var ICONS=[', 0, k) if k >= 0 else -1
    en = htxt.find('],NAMES=', st) if st >= 0 else -1
    uris = re.findall(r'"data:image/(\w+);base64,([A-Za-z0-9+/=]+)"', htxt[st:en]) if en > 0 else []
    names = []
    for i, (typ, b64) in enumerate(uris):
        ext = 'jpg' if typ == 'jpeg' else typ
        with open(os.path.join(icon_dir, 'ic_alias%d.%s' % (i, ext)), 'wb') as f:
            f.write(base64.b64decode(b64))
        names.append('ic_alias%d' % i)
    if not names:
        names = ['ic_launcher']
    n = len(names)
    al = ''
    for i, nm in enumerate(names):
        al += ('        <activity-alias android:name=".Icon%d" android:targetActivity=".MainActivity" android:label="NanoGram" '
               'android:icon="@mipmap/%s" android:roundIcon="@mipmap/%s" android:enabled="%s" android:exported="true">\n'
               '            <intent-filter>\n                <action android:name="android.intent.action.MAIN" />\n'
               '                <category android:name="android.intent.category.LAUNCHER" />\n            </intent-filter>\n'
               '        </activity-alias>\n') % (i, nm, nm, 'true' if i == 0 else 'false')
    mf = os.path.join(ROOT, 'app/src/main/AndroidManifest.xml')
    t = open(mf, encoding='utf-8').read().replace('<!--ICON_ALIASES-->', al)
    # ilovaning asosiy ikonkasi (o'rnatish oynasi, sozlamalar) ham default ikonka bo'lsin
    t = t.replace('android:icon="@mipmap/ic_launcher"', 'android:icon="@mipmap/%s"' % names[0])
    t = t.replace('android:roundIcon="@mipmap/ic_launcher"', 'android:roundIcon="@mipmap/%s"' % names[0])
    open(mf, 'w', encoding='utf-8').write(t)
    kt = os.path.join(ROOT, 'app/src/main/java/com/lutfullo/nanogram/MainActivity.kt')
    t = open(kt, encoding='utf-8').read().replace('__NICONS__', str(n))
    open(kt, 'w', encoding='utf-8').write(t)
    print('Ikonka aliaslari:', n)

    os.makedirs(os.path.join(ROOT, 'app/src/main/assets'), exist_ok=True)
    shutil.copy(html, os.path.join(ROOT, 'app/src/main/assets/index.html'))

    ks = pick(['nanogram*.keystore', 'edi*.keystore'], 'nanogram.keystore')
    if ks:
        shutil.copy(ks, os.path.join(ROOT, 'nanogram.keystore'))
        print('Keystore:', ks)
    else:
        print('OGOHLANTIRISH: keystore yoq, debug kalit ishlatiladi (yangilash uchun eski ilovani ochirish kerak boladi)')
    print('Tayyor:', len(F), 'fayl +', html)


if __name__ == '__main__':
    main()
    import add_push
    add_push.run()
