//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.ui](../index.md)/[FioriKpiTestTags](index.md)

# FioriKpiTestTags

class [FioriKpiTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriKpiTestTags](index.md) to represents the test tags for a [FioriNumericKpi](../-fiori-numeric-kpi.md), [FioriProgressViewKpi](../-fiori-progress-view-kpi.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriKpiTestTags.TAG_LEADING_LABEL,
useUnmergedTree = FioriKpiTestTags.isUseUnmergedTree(FioriKpiTestTags::leadingLabelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriKpiTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.leadingLabelTag,
useUnmergedTree = FioriKpiTestTags.isUseUnmergedTree(FioriKpiTestTags::leadingLabelTag))
```

The default instance of [FioriKpiTestTags](index.md) was managed by [FioriKpiTestTagsManager](../-fiori-kpi-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriKpiTestTags](index.md), to the Composition Local context [LocalFioriKpiTestTagsManager](../-local-fiori-kpi-test-tags-manager.md) For example,

```kotlin
val newTags = FioriKpiTestTags.Builder().set(FioriKpiTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriKpiTestTagsManager provides FioriKpiTestTagsManager(newTags)) {
  // Composable Fiori Rating component
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriKpiTestTagsManager](../-fiori-kpi-test-tags-manager/index.md) |
| [LocalFioriKpiTestTagsManager](../-local-fiori-kpi-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriKpiTestTags](index.md)&gt; <br>Builder class for constructing [FioriKpiTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [iconTag](icon-tag.md) | [JVM]<br>val [iconTag](icon-tag.md): String<br>the test tag for an Icon component that represents the icon label for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_ICON](-companion/-t-a-g_-i-c-o-n.md) |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
| [progressIndicatorTag](progress-indicator-tag.md) | [JVM]<br>val [progressIndicatorTag](progress-indicator-tag.md): String<br>the test tag for a CircularProgressIndicator which has Modifier 'clearAndResetSemantic' that used internally for [FioriProgressViewKpi](../-fiori-progress-view-kpi.md). The default value is [TAG_PROGRESS_INDICATOR](-companion/-t-a-g_-p-r-o-g-r-e-s-s_-i-n-d-i-c-a-t-o-r.md). |
| [titleTag](title-tag.md) | [JVM]<br>val [titleTag](title-tag.md): String<br>the test tag for a Text component that represents the title for [FioriProgressViewKpi](../-fiori-progress-view-kpi.md). The default value is [TAG_TITLE](-companion/-t-a-g_-t-i-t-l-e.md). |
| [trendTag](trend-tag.md) | [JVM]<br>val [trendTag](trend-tag.md): String<br>the test tag for a Box component that represents the trend for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_TREND](-companion/-t-a-g_-t-r-e-n-d.md) |
| [valueBeforePrefixTag](value-before-prefix-tag.md) | [JVM]<br>val [valueBeforePrefixTag](value-before-prefix-tag.md): String<br>the test tag for a Text component that represents the string for the value possibly appearing before the prefix string for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_VALUE_BEFORE_PREFIX](-companion/-t-a-g_-v-a-l-u-e_-b-e-f-o-r-e_-p-r-e-f-i-x.md) |
| [valuePrefixTag](value-prefix-tag.md) | [JVM]<br>val [valuePrefixTag](value-prefix-tag.md): String<br>the test tag for a Text component that represents the prefix of value for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_VALUE_PREFIX](-companion/-t-a-g_-v-a-l-u-e_-p-r-e-f-i-x.md) |
| [valueSuffixTag](value-suffix-tag.md) | [JVM]<br>val [valueSuffixTag](value-suffix-tag.md): String<br>the test tag for a Text component that represents the suffix of value for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_VALUE_SUFFIX](-companion/-t-a-g_-v-a-l-u-e_-s-u-f-f-i-x.md) |
| [valueTag](value-tag.md) | [JVM]<br>val [valueTag](value-tag.md): String<br>the test tag for a Text component that represents the value for [FioriNumericKpi](../-fiori-numeric-kpi.md). The default value is [TAG_VALUE](-companion/-t-a-g_-v-a-l-u-e.md) |
