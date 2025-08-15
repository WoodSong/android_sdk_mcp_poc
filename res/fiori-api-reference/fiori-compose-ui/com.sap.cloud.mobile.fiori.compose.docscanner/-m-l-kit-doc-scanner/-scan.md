//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.docscanner](../index.md)/[MLKitDocScanner](index.md)/[Scan](-scan.md)

# Scan

[JVM]\

@Composable

open override fun [Scan](-scan.md)(successListener: (List&lt;String&gt;) -&gt; Unit, failureListener: (String?) -&gt; Unit)

#### Parameters

JVM

| | |
|---|---|
| successListener | Calling back a list of file urls when the user successfully scanned the document or an empty list when user canceled the scanning. |
| failureListener | Calls back on exception thrown by the scanner. |
