//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](../index.md)/[DateTimePickerFormCellTestTags](index.md)

# DateTimePickerFormCellTestTags

class [DateTimePickerFormCellTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represent the test tags for a [DateTimePickerFormCell](../-date-time-picker-form-cell.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(DateTimePickerFormCellTestTags.TAG_LABEL,
useUnmergedTree = DateTimePickerFormCellTestTags.isUseUnmergedTree(DateTimePickerFormCellTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = DateTimePickerFormCellTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = DateTimePickerFormCellTestTags.isUseUnmergedTree(DateTimePickerFormCellTestTags::labelTag))
```

The default instance of [DateTimePickerFormCellTestTags](index.md) was managed by [DateTimePickerFormCellTestTagsManager](../-date-time-picker-form-cell-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [DateTimePickerFormCellTestTags](index.md), to the Composition Local context [LocalDateTimePickerFormCellTestTagsManager](../-local-date-time-picker-form-cell-test-tags-manager.md). For example,

```kotlin
val newTags = DateTimePickerFormCellTestTags.Builder().set(DateTimePickerFormCellTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalDateTimePickerFormCellTestTagsManager provides DateTimePickerFormCellTestTagsManager(newTags)) {
  // Composable here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [DateTimePickerFormCellTestTagsManager](../-date-time-picker-form-cell-test-tags-manager/index.md) |
| [LocalDateTimePickerFormCellTestTagsManager](../-local-date-time-picker-form-cell-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[DateTimePickerFormCellTestTags](index.md)&gt; <br>Builder class for constructing [DateTimePickerFormCellTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [cancelButtonTags](cancel-button-tags.md) | [JVM]<br>val [cancelButtonTags](cancel-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the cancel button on bottom to cancel the picker without selecting the time. The default identifier was [ID_CANCEL_BUTTON](-companion/-i-d_-c-a-n-c-e-l_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [dateValueTag](date-value-tag.md) | [JVM]<br>val [dateValueTag](date-value-tag.md): String<br>the test tag for a Text component that represents the date value text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_DATE_VALUE](-companion/-t-a-g_-d-a-t-e_-v-a-l-u-e.md). |
| [errorTag](error-tag.md) | [JVM]<br>val [errorTag](error-tag.md): String<br>the test tag for a Text component that represents the error text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_ERROR](-companion/-t-a-g_-e-r-r-o-r.md). |
| [helperTag](helper-tag.md) | [JVM]<br>val [helperTag](helper-tag.md): String<br>the test tag for a Text component that represents the helper text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_HELPER](-companion/-t-a-g_-h-e-l-p-e-r.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [inputToggleButtonTags](input-toggle-button-tags.md) | [JVM]<br>val [inputToggleButtonTags](input-toggle-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriStandardIconButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) as the toggle button to switch different picker input style. The default identifier was [ID_INPUT_TOGGLE_BUTTON](-companion/-i-d_-i-n-p-u-t_-t-o-g-g-l-e_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
| [okButtonTags](ok-button-tags.md) | [JVM]<br>val [okButtonTags](ok-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the OK button on bottom to confirm the selected time. The default identifier was [ID_OK_BUTTON](-companion/-i-d_-o-k_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [timeInputTag](time-input-tag.md) | [JVM]<br>val [timeInputTag](time-input-tag.md): String<br>the test tag for the [DateTimePickerFormCell](../-date-time-picker-form-cell.md) time input. The default value is [TAG_TIME_INPUT](-companion/-t-a-g_-t-i-m-e_-i-n-p-u-t.md). |
| [timePickerTag](time-picker-tag.md) | [JVM]<br>val [timePickerTag](time-picker-tag.md): String<br>the test tag for the [DateTimePickerFormCell](../-date-time-picker-form-cell.md) time picker. The default value is [TAG_TIME_PICKER](-companion/-t-a-g_-t-i-m-e_-p-i-c-k-e-r.md). |
| [timeSupportTag](time-support-tag.md) | [JVM]<br>val [timeSupportTag](time-support-tag.md): String<br>the test tag for a Text component that represents the time picker support text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_TIME_SUPPORT](-companion/-t-a-g_-t-i-m-e_-s-u-p-p-o-r-t.md). |
| [timeValueTag](time-value-tag.md) | [JVM]<br>val [timeValueTag](time-value-tag.md): String<br>the test tag for a Text component that represents the time value text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_TIME_VALUE](-companion/-t-a-g_-t-i-m-e_-v-a-l-u-e.md). |
| [valueTag](value-tag.md) | [JVM]<br>val [valueTag](value-tag.md): String<br>the test tag for a Text component that represents the value text for [DateTimePickerFormCell](../-date-time-picker-form-cell.md). The default value is [TAG_VALUE](-companion/-t-a-g_-v-a-l-u-e.md). |
