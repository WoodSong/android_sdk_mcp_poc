//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](../index.md)/[ListPickerSectionHeaderTestTags](index.md)

# ListPickerSectionHeaderTestTags

class [ListPickerSectionHeaderTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [ListPickerSectionHeaderTestTags](index.md) to represents the test tags for a [ListPickerSectionHeader](../-list-picker-section-header.md) component.

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(ListPickerSectionHeaderTestTags.TAG_LABEL,
useUnmergedTree = ListPickerSectionHeaderTestTags.isUseUnmergedTree(ListPickerSectionHeaderTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = ListPickerSectionHeaderTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = ListPickerSectionHeaderTestTags.isUseUnmergedTree(ListPickerSectionHeaderTestTags::labelTag))
```

The default instance of [ListPickerSectionHeaderTestTags](index.md) was managed by [ListPickerSectionHeaderTestTagsManager](../-list-picker-section-header-test-tags-manager/index.md). You can initialize a new instance of [ListPickerSectionHeaderTestTags](index.md) with [ListPickerSectionHeaderTestTagsManager](../-list-picker-section-header-test-tags-manager/index.md). For example,

```kotlin
val newTags = ListPickerSectionHeaderTestTags.Builder().set(ListPickerSectionHeaderTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalListPickerSectionHeaderTestTagsManager provides ListPickerSectionHeaderTestTagsManager(newTags)) {
  // Composable Fiori component content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [ListPickerSectionHeaderTestTagsManager](../-list-picker-section-header-test-tags-manager/index.md) |
| [LocalListPickerSectionHeaderTestTagsManager](../-local-list-picker-section-header-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[ListPickerSectionHeaderTestTags](index.md)&gt; <br>Builder class for constructing [ListPickerSectionHeaderTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>The test tag for the label text component. See Text. The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
| [sectionButtonTags](section-button-tags.md) | [JVM]<br>val [sectionButtonTags](section-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>The instance of [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for the section header. By default, the non-identifier of the [ListPickerSectionHeaderTestTags](index.md) will used as the identifier of the button. |
