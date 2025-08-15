//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.pdfviewer.ui](index.md)/[print](print.md)

# print

[JVM]\
fun [~~print~~](print.md)(context: Context, file: File, password: String? = null, decodedCallback: () -&gt; Unit = {}, invalidPasswordCallback: () -&gt; Unit = {})

---

### Deprecated

Use printer assigned to PDFViewer to print the document.

---

Open printer to enable user print PDF document

#### Parameters

JVM

| | |
|---|---|
| context | Context Application context used to open print service |
| file | PDF file object |
| password | Password to decrypt the PDF file. Setting it to null implies the file will be opened without password. |
| decodedCallback | Once the PDF file is successfully decrypted with [password](print.md), the callback will be triggered. |
| invalidPasswordCallback | If the [password](print.md) is not correct, this callback will be triggered. |
