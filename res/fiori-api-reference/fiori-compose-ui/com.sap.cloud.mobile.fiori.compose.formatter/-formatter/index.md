//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.formatter](../index.md)/[Formatter](index.md)

# Formatter

interface [Formatter](index.md)&lt;[T](index.md), [R](index.md)&gt; : Serializable

Interface for value formatting and parsing.

#### Parameters

JVM

| | |
|---|---|
| T | Type of the raw value. |
| R | Type of the formatted value. |

#### Inheritors

| |
|---|
| [CurrencyFormatter](../-currency-formatter/index.md) |

## Functions

| Name | Summary |
|---|---|
| [format](format.md) | [JVM]<br>abstract fun [format](format.md)(value: [T](index.md)): [R](index.md)?<br>Converts a value to its formatted representation. |
| [parse](parse.md) | [JVM]<br>abstract fun [parse](parse.md)(value: [R](index.md)): [T](index.md)?<br>Parses a formatted value back to its raw representation. |
