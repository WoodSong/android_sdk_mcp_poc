//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](../index.md)/[DatePickerTestTags](index.md)

# DatePickerTestTags

class [DatePickerTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [DatePicker](../-date-picker.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(DatePickerTestTags.TAG_BAR,
useUnmergedTree = DatePickerTestTags.isUseUnmergedTree(DatePickerTestTags::barTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = DatePickerTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.barTag,
useUnmergedTree = DatePickerTestTags.isUseUnmergedTree(DatePickerTestTags::barTag))
```

The default instance of [DatePickerTestTags](index.md) was managed by [DatePickerTestTagsManager](../-date-picker-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [DatePickerTestTags](index.md), to the Composition Local context [LocalDatePickerTestTagsManager](../-local-date-picker-test-tags-manager.md) For example,

```kotlin
val newTags = DatePickerTestTags.Builder().set(DatePickerTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalDatePickerTestTagsManager provides DatePickerTestTagsManager(newTags)) {
  // Composable Fiori Navigation bar here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [DatePickerTestTagsManager](../-date-picker-test-tags-manager/index.md) |
| [LocalDatePickerTestTagsManager](../-local-date-picker-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[DatePickerTestTags](index.md)&gt; <br>Builder class for constructing [DatePickerTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [bottomRowTag](bottom-row-tag.md) | [JVM]<br>val [bottomRowTag](bottom-row-tag.md): String<br>the test tag for a Row component that represents bottom row which has 'isTraversalGroup' with true semantic property. The default value is [TAG_BOTTOM_ROW](-companion/-t-a-g_-b-o-t-t-o-m_-r-o-w.md). |
| [calendarTestTags](calendar-test-tags.md) | [JVM]<br>val [calendarTestTags](calendar-test-tags.md): [FioriCalendarTestTags](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar-test-tags/index.md)<br>a [FioriCalendarTestTags](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar-test-tags/index.md) used for a [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) to allow user choose date when the device is NOT the WindowHeightSizeClass.Compact and 'useInput' was false for [DatePicker](../-date-picker.md) . The default identifier was [ID_CALENDAR](-companion/-i-d_-c-a-l-e-n-d-a-r.md) for this [FioriCalendarTestTags](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar-test-tags/index.md). There are multiple semantic nodes with this tag when the 'useRange' is true for [DatePicker](../-date-picker.md). So, the method 'onAllNodesWithTag' should be used to find semantic node. |
| [cancelButtonTags](cancel-button-tags.md) | [JVM]<br>val [cancelButtonTags](cancel-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the cancel button on bottom to cancel the picker without input date. The default identifier was [ID_CANCEL_BUTTON](-companion/-i-d_-c-a-n-c-e-l_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [clearButtonTags](clear-button-tags.md) | [JVM]<br>val [clearButtonTags](clear-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the clear button on bottom to clear picker input. The default identifier was [ID_CLEAR_BUTTON](-companion/-i-d_-c-l-e-a-r_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [closeButtonTags](close-button-tags.md) | [JVM]<br>val [closeButtonTags](close-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriStandardIconButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) as the close button to close picker. This button is only available when the [ViewType.SCROLL](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-s-c-r-o-l-l/index.md) was used for the [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) in [FioriDatePickerState](../-fiori-date-picker-state/index.md). The default identifier was [ID_CLOSE_BUTTON](-companion/-i-d_-c-l-o-s-e_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [endInputFieldTags](end-input-field-tags.md) | [JVM]<br>val [endInputFieldTags](end-input-field-tags.md): [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md)<br>a [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md) used for a [FioriSimpleTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) to allow user edit and input the end date value. This [FioriSimpleTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) is only available when when the [ViewType.SCROLL](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-s-c-r-o-l-l/index.md) was used and 'useRangeSelection' was true for the [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) and 'useInput' was true for [DatePicker](../-date-picker.md). The default identifier was [ID_END_INPUT_FIELD](-companion/-i-d_-e-n-d_-i-n-p-u-t_-f-i-e-l-d.md) for this [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md). |
| [headerTextTag](header-text-tag.md) | [JVM]<br>val [headerTextTag](header-text-tag.md): String<br>the test tag for a Text component that represents the header text for [DatePicker](../-date-picker.md). The default value is [TAG_HEADER_TEXT](-companion/-t-a-g_-h-e-a-d-e-r_-t-e-x-t.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [inputToggleButtonTags](input-toggle-button-tags.md) | [JVM]<br>val [inputToggleButtonTags](input-toggle-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriStandardIconButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) as the toggle button to switch different picker input style. The default identifier was [ID_INPUT_TOGGLE_BUTTON](-companion/-i-d_-i-n-p-u-t_-t-o-g-g-l-e_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [okButtonTags](ok-button-tags.md) | [JVM]<br>val [okButtonTags](ok-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the ok button on bottom to close the picker with input date. The default identifier was [ID_OK_BUTTON](-companion/-i-d_-o-k_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [pickerTag](picker-tag.md) | [JVM]<br>val [pickerTag](picker-tag.md): String<br>the test tag for a Card component used internally as the container to display all content for [DatePicker](../-date-picker.md). The default value is [TAG_PICKER](-companion/-t-a-g_-p-i-c-k-e-r.md). |
| [startInputFieldTags](start-input-field-tags.md) | [JVM]<br>val [startInputFieldTags](start-input-field-tags.md): [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md)<br>a [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md) used for a [FioriSimpleTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) to allow user edit and input the date value or start date value. The default identifier was [ID_START_INPUT_FIELD](-companion/-i-d_-s-t-a-r-t_-i-n-p-u-t_-f-i-e-l-d.md) for this [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md). |
| [supportTextTag](support-text-tag.md) | [JVM]<br>val [supportTextTag](support-text-tag.md): String<br>the test tag for a Text component that represents the header support text for [DatePicker](../-date-picker.md). The default value is [TAG_SUPPORT_TEXT](-companion/-t-a-g_-s-u-p-p-o-r-t_-t-e-x-t.md). |
| [yearLabelTag](year-label-tag.md) | [JVM]<br>val [yearLabelTag](year-label-tag.md): String<br>the test tag for a Text component that represents the available year for [DatePicker](../-date-picker.md). The default value is [TAG_YEAR_LABEL](-companion/-t-a-g_-y-e-a-r_-l-a-b-e-l.md). There are multiple semantic nodes with this tag. So, the method 'onAllNodesWithTag' should be used to find semantic node. |
| [yearMenuButtonTestTags](year-menu-button-test-tags.md) | [JVM]<br>val [yearMenuButtonTestTags](year-menu-button-test-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriStandardIconButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) as the icon button for [DatePicker](../-date-picker.md) to open/close the year selection screen. The default identifier was [ID_YEAR_MENU_BUTTON](-companion/-i-d_-y-e-a-r_-m-e-n-u_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [yearMenuLabelTag](year-menu-label-tag.md) | [JVM]<br>val [yearMenuLabelTag](year-menu-label-tag.md): String<br>the test tag for a Text component that represents the current selected year for [DatePicker](../-date-picker.md). The default value is [TAG_YEAR_MENU_LABEL](-companion/-t-a-g_-y-e-a-r_-m-e-n-u_-l-a-b-e-l.md). |
| [yearMenuTag](year-menu-tag.md) | [JVM]<br>val [yearMenuTag](year-menu-tag.md): String<br>the test tag for a Row component used internally as the container to display the current year for [DatePicker](../-date-picker.md). This Row is clickable to open screen for year selection. The default value is [TAG_YEAR_MENU](-companion/-t-a-g_-y-e-a-r_-m-e-n-u.md). |
| [yearSelectorTag](year-selector-tag.md) | [JVM]<br>val [yearSelectorTag](year-selector-tag.md): String<br>the test tag for a LazyColumn component used internally as the container to display all available year for selection. The default value is [TAG_YEAR_SELECTOR](-companion/-t-a-g_-y-e-a-r_-s-e-l-e-c-t-o-r.md). |
