//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](../index.md)/[FioriFilterBarTestTagsBinding](index.md)

# FioriFilterBarTestTagsBinding

[JVM]\
class [FioriFilterBarTestTagsBinding](index.md)(val bindings: MutableMap&lt;KProperty1&lt;[FioriFilterBarTestTags](../-fiori-filter-bar-test-tags/index.md), String&gt;, KProperty1&lt;[FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md), Any&gt;&gt; = mutableMapOf(), var prefixTag: Boolean = true, var isLowercase: Boolean = true, var replaceSpecialCharacter: Boolean = true, var specialCharacters: MutableList&lt;String&gt; = mutableListOf(&quot; &quot;))

Manages the binding information for test tags with component data for the [FioriFilterFeedbackBar](../-fiori-filter-feedback-bar.md).

The class provide the binding information for test tags used in [FioriFilterFeedbackBar](../-fiori-filter-feedback-bar.md). For example, if you want to use value of [FioriFilterChipData.id](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/id.md) as the test tag for a FilterChip which use [FioriFilterBarTestTags.filterChipTag](../-fiori-filter-bar-test-tags/filter-chip-tag.md) as default test tag. you can provide it in [FioriFilterBarTestTagsBinding](index.md)

```kotlin
CompositionLocalProvider(
   LocalFioriFilterBarTestTagsBinding provides FioriFilterBarTestTagsBinding().apply {
     bindingMaps[FioriFilterBarTestTags::filterChipTag] = FioriFilterChipData::id
     prefixTag = false // without any prefix
    }
   ) {
     // FeedBackBar component
 }
```

At this time, four test tag properties, [FioriFilterBarTestTags.filterChipTag](../-fiori-filter-bar-test-tags/filter-chip-tag.md), [FioriFilterBarTestTags.filterChipLabelTag](../-fiori-filter-bar-test-tags/filter-chip-label-tag.md), [FioriFilterBarTestTags.filterChipLeadingIconTag](../-fiori-filter-bar-test-tags/filter-chip-trailing-icon-tag.md) support this binding.

## Constructors

| | |
|---|---|
| [FioriFilterBarTestTagsBinding](-fiori-filter-bar-test-tags-binding.md) | [JVM]<br>constructor(bindings: MutableMap&lt;KProperty1&lt;[FioriFilterBarTestTags](../-fiori-filter-bar-test-tags/index.md), String&gt;, KProperty1&lt;[FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md), Any&gt;&gt; = mutableMapOf(), prefixTag: Boolean = true, isLowercase: Boolean = true, replaceSpecialCharacter: Boolean = true, specialCharacters: MutableList&lt;String&gt; = mutableListOf(&quot; &quot;)) |

## Properties

| Name | Summary |
|---|---|
| [bindings](bindings.md) | [JVM]<br>val [bindings](bindings.md): MutableMap&lt;KProperty1&lt;[FioriFilterBarTestTags](../-fiori-filter-bar-test-tags/index.md), String&gt;, KProperty1&lt;[FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md), Any&gt;&gt;<br>mutable map to mapping the property of [FioriFilterBarTestTags](../-fiori-filter-bar-test-tags/index.md) with [FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md). During runtime, the related value of the mapped property for [FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md) will be used as the test tag for the mapped property in [FioriFilterBarTestTags](../-fiori-filter-bar-test-tags/index.md). For property of [FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md), use primitive data types whenever possible for binding. |
| [isLowercase](is-lowercase.md) | [JVM]<br>var [isLowercase](is-lowercase.md): Boolean<br>indicate if use lowercase binding property value of [FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md) for bind test tag. The default value is true. |
| [prefixTag](prefix-tag.md) | [JVM]<br>var [prefixTag](prefix-tag.md): Boolean<br>indicate if to use the test tag from [FioriFilterBarTestTags](../-fiori-filter-bar-test-tags/index.md) as prefix for bind test tag. The default value is true. |
| [replaceSpecialCharacter](replace-special-character.md) | [JVM]<br>var [replaceSpecialCharacter](replace-special-character.md): Boolean<br>indicate if replace the possible special characters in binding property value for [FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md) with underscore &quot;_&quot;. The default value is true. |
| [specialCharacters](special-characters.md) | [JVM]<br>var [specialCharacters](special-characters.md): MutableList&lt;String&gt;<br>mutable lists to list all special characters in binding property value for [FioriFilterChipData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-data/index.md). If [replaceSpecialCharacter](replace-special-character.md) was true, all special characters will replaced with &quot;_&quot;. By default, the space &quot; &quot; was a special character. |
