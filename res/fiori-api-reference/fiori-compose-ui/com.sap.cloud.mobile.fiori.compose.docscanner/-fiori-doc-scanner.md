//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.docscanner](index.md)/[FioriDocScanner](-fiori-doc-scanner.md)

# FioriDocScanner

[JVM]\

@Composable

fun [FioriDocScanner](-fiori-doc-scanner.md)(scanner: [IDocScanner](-i-doc-scanner/index.md) = MLKitDocScanner(), successListener: (List&lt;String&gt;) -&gt; Unit, failureListener: (String?) -&gt; Unit)

FioriDocScanner is an composable function that can be used to scan document and extract content of it.

The [scanner](-fiori-doc-scanner.md) can be used to specify different implements of [IDocScanner](-i-doc-scanner/index.md).

There will be a list of file urls called back in [successListener](-fiori-doc-scanner.md) when the [scanner](-fiori-doc-scanner.md) succeeded to extract contents from documents. Or an empty list when user canceled scanning.

The [failureListener](-fiori-doc-scanner.md) will be triggered when there are internal exceptions raised by the [scanner](-fiori-doc-scanner.md).
