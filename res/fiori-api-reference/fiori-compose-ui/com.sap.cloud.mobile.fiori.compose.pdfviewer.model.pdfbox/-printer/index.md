//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.pdfviewer.model.pdfbox](../index.md)/[Printer](index.md)

# Printer

[JVM]\
class [Printer](index.md)

Developer can use this state holder to call print function to print the PDF file, even if it is encrypted.

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Functions

| Name | Summary |
|---|---|
| [print](print.md) | [JVM]<br>fun [print](print.md)(context: Context): Boolean<br>When [isPrinterReady](is-printer-ready.md) is true, print the PDF file. Even if it is encrypted. Returns false when it fail to call system printer. |

## Properties

| Name | Summary |
|---|---|
| [isPrinterReady](is-printer-ready.md) | [JVM]<br>var [isPrinterReady](is-printer-ready.md): Boolean |
