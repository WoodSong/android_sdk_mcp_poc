//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.formatter](../index.md)/[CurrencyFormatter](index.md)

# CurrencyFormatter

class [CurrencyFormatter](index.md) : [Formatter](../-formatter/index.md)&lt;String, String&gt; 

Formatter for converting between numeric strings and localized currency strings.

Handles currency formatting/parsing using locale-specific rules and currency symbols. Automatically detects currency symbols and prevents duplicate formatting of preformatted values.

#### See also

| |
|---|
| [Formatter](../-formatter/index.md) |

#### Samples

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) |

## Functions

| Name | Summary |
|---|---|
| [format](format.md) | [JVM]<br>open override fun [format](format.md)(value: String): String?<br>Formats a numeric string into a localized currency string. |
| [parse](parse.md) | [JVM]<br>open override fun [parse](parse.md)(value: String): String?<br>Parses a localized currency string back to a numeric string. |

## Properties

| Name | Summary |
|---|---|
| [configure](configure.md) | [JVM]<br>val [configure](configure.md): (NumberFormat) -&gt; Unit? = null<br>optional callback to configure the NumberFormat. |
| [currencyCode](currency-code.md) | [JVM]<br>val [currencyCode](currency-code.md): String? = null<br>optional currency code. |
| [locale](locale.md) | [JVM]<br>val [locale](locale.md): ULocale? = null<br>optional locale for formatting rules (symbols, decimal separators, etc.). By default, the ULocale.getDefault was used if it is null . |
