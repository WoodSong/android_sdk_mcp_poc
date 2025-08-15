//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.formatter](../index.md)/[CurrencyFormatter](index.md)/[parse](parse.md)

# parse

[JVM]\
open override fun [parse](parse.md)(value: String): String?

Parses a localized currency string back to a numeric string.

- 
   Returns empty string directly for empty input (not null)
- 
   Returns null when formatter is uninitialized
- 
   Detects formatted currency values for proper reverse parsing
- 
   Preserves original value for unformatted numeric strings (passthrough)

#### Return

Parsed numeric string (e.g. &quot;1234.56&quot;), or original value on passthrough

#### Parameters

JVM

| | |
|---|---|
| value | Currency string to parse (e.g. &quot;$1,234.56&quot;) |
