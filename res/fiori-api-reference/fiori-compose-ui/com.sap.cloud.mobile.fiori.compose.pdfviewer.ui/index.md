//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.pdfviewer.ui](index.md)

# Package-level declarations

## Functions

| Name | Summary |
|---|---|
| [FioriPDFViewer](-fiori-p-d-f-viewer.md) | [JVM]<br>@Composable<br>fun [FioriPDFViewer](-fiori-p-d-f-viewer.md)(modifier: Modifier = Modifier.fillMaxSize(), file: File, printer: [Printer](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/index.md) = Printer.rememberPrinter(), errorCallback: (String?) -&gt; Unit = {}, cancelCallback: () -&gt; Unit)<br>Scroller viewer to view PDF pages. Long pressing page to open preview scroller viewer.<br>[JVM]<br>@Composable<br>fun [FioriPDFViewer](-fiori-p-d-f-viewer.md)(modifier: Modifier = Modifier.fillMaxSize(), file: File, printer: [Printer](../com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox/-printer/index.md) = Printer.rememberPrinter(), password: String? = null, decodedCallback: () -&gt; Unit = {}, errorCallback: (String?) -&gt; Unit = {}, invalidPasswordCallback: () -&gt; Unit = {})<br>Scroller viewer to view PDF pages. Long pressing page to open preview scroller viewer |
| [isPDFEncrypted](is-p-d-f-encrypted.md) | [JVM]<br>fun [isPDFEncrypted](is-p-d-f-encrypted.md)(file: File): Boolean<br>Return whether the [file](is-p-d-f-encrypted.md) is encrypted. If the [file](is-p-d-f-encrypted.md) is not a valid PDF file, it will return false |
| [print](print.md) | [JVM]<br>fun [~~print~~](print.md)(context: Context, file: File, password: String? = null, decodedCallback: () -&gt; Unit = {}, invalidPasswordCallback: () -&gt; Unit = {})<br>Open printer to enable user print PDF document |

## Properties

| Name | Summary |
|---|---|
| [LocalBottomPadding](-local-bottom-padding.md) | [JVM]<br>val [LocalBottomPadding](-local-bottom-padding.md): ProvidableCompositionLocal&lt;Dp&gt;<br>The bottom padding to be applied to the preview screen and the index indicator |
| [LocalFioriPDFUriHandler](-local-fiori-p-d-f-uri-handler.md) | [JVM]<br>val [LocalFioriPDFUriHandler](-local-fiori-p-d-f-uri-handler.md): ProvidableCompositionLocal&lt;UriHandler?&gt;<br>The handler that handles those hyperlinks users click at |
| [LocalPDFPadding](-local-p-d-f-padding.md) | [JVM]<br>val [LocalPDFPadding](-local-p-d-f-padding.md): ProvidableCompositionLocal&lt;Dp&gt; |
| [LocalScrollbarWidth](-local-scrollbar-width.md) | [JVM]<br>val [LocalScrollbarWidth](-local-scrollbar-width.md): ProvidableCompositionLocal&lt;Dp&gt;<br>The width of the displayed scrollbar. The width of the real interactive area is twice the size. |
