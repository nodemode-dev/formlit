package ai.nodemode.formlit

import android.content.ContentResolver
import android.content.Context
import android.net.Uri
import android.provider.DocumentsContract
import android.provider.OpenableColumns
import android.webkit.MimeTypeMap
import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.io.InputStream
import java.io.OutputStream
import java.net.HttpURLConnection
import java.net.URL

object Files {
    private const val NAME_MAX = 120
    const val SIZE_MAX = 4L shl 30
    private val unsafe = Regex("[^A-Za-z0-9 ._()-]")
    private val kinds = listOf("image/", "video/")

    class TooLarge : Exception()

    fun home(context: Context): File = File(context.filesDir, "formlit").canonicalFile

    private fun inbox(context: Context): File = File(home(context), "Inbox").apply { mkdirs() }

    fun displayName(context: Context, uri: Uri): String? = runCatching {
        context.contentResolver.query(uri, arrayOf(OpenableColumns.DISPLAY_NAME), null, null, null)?.use { cursor ->
            if (cursor.moveToFirst()) cursor.getString(0) else null
        }
    }.getOrNull() ?: uri.lastPathSegment?.substringAfterLast('/')

    private fun copyCapped(input: InputStream, out: OutputStream): Boolean {
        val buffer = ByteArray(256 * 1024)
        var total = 0L
        while (true) {
            val n = input.read(buffer)
            if (n < 0) return true
            total += n
            if (total > SIZE_MAX) return false
            out.write(buffer, 0, n)
        }
    }

    private fun unique(folder: File, name: String): File {
        val stem = name.substringBeforeLast('.')
        val ext = name.substringAfterLast('.', "")
        var target = File(folder, name)
        var n = 2
        while (target.exists()) target = File(folder, if (ext.isEmpty()) "$stem ($n)" else "$stem ($n).$ext").also { n++ }
        return target
    }

    /** Copies one shared item into the inbox. content: addresses only; a copy past SIZE_MAX is removed and refused. */
    fun bringIn(context: Context, uri: Uri): File? {
        if (uri.scheme != ContentResolver.SCHEME_CONTENT) return null
        val type = context.contentResolver.getType(uri)?.lowercase().orEmpty()
        if (type.isNotEmpty() && kinds.none { type.startsWith(it) }) return null
        val given = displayName(context, uri)?.let { unsafe.replace(it, "_").trim('.', ' ') }.orEmpty().take(NAME_MAX)
        val ext = MimeTypeMap.getSingleton().getExtensionFromMimeType(type)
        val name = when {
            given.contains('.') -> given
            ext != null -> "${given.ifEmpty { "Shared" }}.$ext"
            else -> given.ifEmpty { "Shared" }
        }
        val target = unique(inbox(context), name)
        val kept = try {
            context.contentResolver.openInputStream(uri)?.use { input -> FileOutputStream(target).use { copyCapped(input, it) } }
        } catch (e: Exception) {
            null
        }
        if (kept != true) {
            target.delete()
            if (kept == false) throw TooLarge()
            return null
        }
        return target
    }

    /** Fetches a file the engine serves to this window (its session cookie goes along), for Android's save sheet. */
    fun fetch(context: Context, url: String, name: String, cookie: String?): File? = runCatching {
        val safe = unsafe.replace(name, "_").trim('.', ' ').take(NAME_MAX).ifEmpty { "download" }
        val folder = File(context.cacheDir, "outgoing").apply { mkdirs() }
        val target = File(folder, safe)
        val connection = URL(url).openConnection() as HttpURLConnection
        try {
            if (!cookie.isNullOrBlank()) connection.setRequestProperty("Cookie", cookie)
            connection.connectTimeout = 10_000
            connection.readTimeout = 120_000
            if (connection.responseCode != 200) return null
            val kept = connection.inputStream.use { input -> FileOutputStream(target).use { copyCapped(input, it) } }
            if (!kept) {
                target.delete()
                return null
            }
        } finally {
            connection.disconnect()
        }
        target
    }.getOrNull()

    fun mime(name: String): String =
        MimeTypeMap.getSingleton().getMimeTypeFromExtension(name.substringAfterLast('.', "").lowercase()) ?: "application/octet-stream"

    /** The files an export wrote, from the window's JSON list: only existing files inside the app's own storage. */
    fun exported(context: Context, list: String): List<File> {
        val root = context.filesDir.canonicalPath + File.separator
        val given = runCatching { org.json.JSONArray(list) }.getOrNull() ?: return emptyList()
        return (0 until given.length()).mapNotNull { i ->
            runCatching { File(given.getString(i)).canonicalFile }.getOrNull()?.takeIf { it.isFile && it.path.startsWith(root) }
        }.distinct()
    }

    /** A cache copy of an exported file for the save sheet, which removes its copy when it is done. */
    fun stage(context: Context, file: File): File? = runCatching {
        val target = File(File(context.cacheDir, "outgoing").apply { mkdirs() }, file.name)
        FileInputStream(file).use { input -> FileOutputStream(target).use { out -> if (!copyCapped(input, out)) return null } }
        target
    }.getOrNull()

    fun copyToTree(context: Context, files: List<File>, tree: Uri): Int {
        val parent = DocumentsContract.buildDocumentUriUsingTree(tree, DocumentsContract.getTreeDocumentId(tree))
        var count = 0
        for (file in files) {
            val ok = runCatching {
                val made = DocumentsContract.createDocument(context.contentResolver, parent, mime(file.name), file.name) ?: return@runCatching false
                copyOut(context, file, made)
            }.getOrDefault(false)
            if (ok) count++
        }
        return count
    }

    fun copyOut(context: Context, file: File, uri: Uri): Boolean = runCatching {
        context.contentResolver.openOutputStream(uri, "wt")?.use { out -> FileInputStream(file).use { it.copyTo(out) } } != null
    }.getOrDefault(false)
}
