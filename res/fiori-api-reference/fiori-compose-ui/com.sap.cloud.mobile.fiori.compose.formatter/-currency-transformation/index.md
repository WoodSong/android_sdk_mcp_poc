//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.formatter](../index.md)/[CurrencyTransformation](index.md)

# CurrencyTransformation

[JVM]\
class [CurrencyTransformation](index.md)(formatter: [CurrencyFormatter](../-currency-formatter/index.md) = CurrencyFormatter.Builder()
        .build(), onFinished: (Exception?) -&gt; Unit? = null) : VisualTransformation

Visual transformer that converts numeric strings into localized currency formats.

Applies rules defined by [CurrencyFormatter](../-currency-formatter/index.md) to:

- 
   Add locale-specific currency symbols (e.g., &quot;$&quot; for USD)
- 
   Insert grouping separators (e.g., commas for thousands)
- 
   Handle decimal formatting
- 
   Maintain cursor position during input

## Constructors

| | |
|---|---|
| [CurrencyTransformation](-currency-transformation.md) | [JVM]<br>constructor(formatter: [CurrencyFormatter](../-currency-formatter/index.md) = CurrencyFormatter.Builder()         .build(), onFinished: (Exception?) -&gt; Unit? = null) |

## Functions

| Name | Summary |
|---|---|
| [filter](filter.md) | [JVM]<br>open override fun [filter](filter.md)(text: AnnotatedString): TransformedText |
