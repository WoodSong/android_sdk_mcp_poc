//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.pdfviewer.ui](index.md)/[FioriPDFViewer](-fiori-p-d-f-viewer.md)

# FioriPDFViewer

[JVM]\

@Composable

fun [FioriPDFViewer](-fiori-p-d-f-viewer.md)(modifier: Modifier = Modifier.fillMaxSize(), file: File, printer: [Printer](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/index.md) = Printer.rememberPrinter(), errorCallback: (String?) -&gt; Unit = {}, cancelCallback: () -&gt; Unit)

Scroller viewer to view PDF pages. Long pressing page to open preview scroller viewer.

#### Parameters

JVM

| |
|---|
| modifier |
| file | File object of PDF file in sandbox. Make sure you have the full access to this file and it can be opened by ParcelFileDescriptor |
| printer | The [Printer](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/index.md) used to allow developers to print the PDF document even if it is encrypted |
| errorCallback | The callback can be triggered on failed to parse the [file](-fiori-p-d-f-viewer.md) as PDF file |
| cancelCallback | When the document is encrypted, the callback can be triggered when user click the cancel button in the password-input screen. |

[JVM]\

@Composable

fun [FioriPDFViewer](-fiori-p-d-f-viewer.md)(modifier: Modifier = Modifier.fillMaxSize(), file: File, printer: [Printer](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/index.md) = Printer.rememberPrinter(), password: String? = null, decodedCallback: () -&gt; Unit = {}, errorCallback: (String?) -&gt; Unit = {}, invalidPasswordCallback: () -&gt; Unit = {})

Scroller viewer to view PDF pages. Long pressing page to open preview scroller viewer

#### Parameters

JVM

| |
|---|
| modifier |
| file | File object of PDF file in sandbox. Make sure you have the full access to this file and it can be opened by ParcelFileDescriptor |
| printer | Create the printer on your own using [Printer.rememberPrinter](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/-companion/remember-printer.md) if you want to leverage the printing function. Watch over [Printer.isPrinterReady](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/is-printer-ready.md) to make sure the printer is ready. |
| password | Password to decrypt the PDF [file](-fiori-p-d-f-viewer.md). Simply leave it null if [file](-fiori-p-d-f-viewer.md) is not encrypted. |
| decodedCallback | Callback that will be triggered when the [file](-fiori-p-d-f-viewer.md) is protected behind password and decrypted by [password](-fiori-p-d-f-viewer.md) successfully |
| errorCallback | The callback can be triggered on failed to parse the [file](-fiori-p-d-f-viewer.md) as PDF file |
| invalidPasswordCallback | Callback that will be triggered when the [password](-fiori-p-d-f-viewer.md) is incorrect to decrypt [file](-fiori-p-d-f-viewer.md) |
