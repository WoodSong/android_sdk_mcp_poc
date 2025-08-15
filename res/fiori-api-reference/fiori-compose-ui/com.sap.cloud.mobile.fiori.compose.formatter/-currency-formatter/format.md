//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.formatter](../index.md)/[CurrencyFormatter](index.md)/[format](format.md)

# format

[JVM]\
open override fun [format](format.md)(value: String): String?

Formats a numeric string into a localized currency string.

- 
   Returns empty string directly for empty input (not null)
- 
   Returns null when formatter is uninitialized
- 
   Prevents duplicate formatting by detecting preformatted values (e.g. during screen rotation)
- 
   Converts valid numeric strings to BigDecimal before applying currency formatting

#### Return

Formatted currency string (e.g. &quot;$1,234.56&quot;), or null on error

#### Parameters

JVM

| | |
|---|---|
| value | Numeric string to format (e.g. &quot;1234.56&quot;) |
