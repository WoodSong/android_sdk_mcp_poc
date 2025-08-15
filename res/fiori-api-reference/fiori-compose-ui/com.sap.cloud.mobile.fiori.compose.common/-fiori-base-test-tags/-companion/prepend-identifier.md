//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../../index.md)/[FioriBaseTestTags](../index.md)/[Companion](index.md)/[prependIdentifier](prepend-identifier.md)

# prependIdentifier

[JVM]\
fun [prependIdentifier](prepend-identifier.md)(identifier: String?, value: String): String

Prepends the given value with a non-empty identifier as a prefix, followed by an underscore.

If the identifier is not found or is empty, the original value is returned unchanged.

#### Return

The value with the identifier prefix prepended, or the original value if no valid identifier is found.

#### Parameters

JVM

| | |
|---|---|
| identifier | the optional string as identifier |
| value | The value to which the identifier prefix will be prepended. |
