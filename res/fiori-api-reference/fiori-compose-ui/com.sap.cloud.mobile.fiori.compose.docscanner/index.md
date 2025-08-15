//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.docscanner](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [IDocScanner](-i-doc-scanner/index.md) | [JVM]<br>interface [IDocScanner](-i-doc-scanner/index.md) |
| [MLKitDocScanner](-m-l-kit-doc-scanner/index.md) | [JVM]<br>class [MLKitDocScanner](-m-l-kit-doc-scanner/index.md) : [IDocScanner](-i-doc-scanner/index.md)<br>This is a Document Scanner implement based on the [MLKit solution](https://developers.google.com/ml-kit/vision/doc-scanner/android). |

## Functions

| Name | Summary |
|---|---|
| [FioriDocScanner](-fiori-doc-scanner.md) | [JVM]<br>@Composable<br>fun [FioriDocScanner](-fiori-doc-scanner.md)(scanner: [IDocScanner](-i-doc-scanner/index.md) = MLKitDocScanner(), successListener: (List&lt;String&gt;) -&gt; Unit, failureListener: (String?) -&gt; Unit)<br>FioriDocScanner is an composable function that can be used to scan document and extract content of it. |
| [getActivity](get-activity.md) | [JVM]<br>fun Context.[getActivity](get-activity.md)(): ComponentActivity? |
