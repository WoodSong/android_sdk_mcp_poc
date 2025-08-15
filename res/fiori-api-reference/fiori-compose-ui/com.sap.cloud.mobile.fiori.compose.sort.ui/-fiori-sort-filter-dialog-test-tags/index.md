//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](../index.md)/[FioriSortFilterDialogTestTags](index.md)

# FioriSortFilterDialogTestTags

class [FioriSortFilterDialogTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriSortFilterDialogTestTags](index.md) to represents the test tags for a [FioriSortFilterDialog](../-fiori-sort-filter-dialog.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the dialog semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriSortFilterDialogTestTags.TAG_DIALOG,
useUnmergedTree = FioriSortFilterDialogTestTags.isUseUnmergedTree(FioriSortFilterDialogTestTags::dialogTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriSortFilterDialogTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.dialogTag,
useUnmergedTree = FioriSortFilterDialogTestTags.isUseUnmergedTree(FioriSortFilterDialogTestTags::dialogTag))
```

The default instance of [FioriSortFilterDialogTestTags](index.md) was managed by [FioriSortFilterDialogTestTagsManager](../-fiori-sort-filter-dialog-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriSortFilterDialogTestTags](index.md), to the Composition Local context [LocalFioriSortFilterDialogTestTagsManager](../-local-fiori-sort-filter-dialog-test-tags-manager.md) For example,

```kotlin
val newTags = FioriSortFilterDialogTestTags.Builder().set(FioriSortFilterDialogTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriSortFilterDialogTestTagsManager provides FioriSortFilterDialogTestTagsManager(newTags)) {
  // Composable Fiori sort filter dialog here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriSortFilterDialogTestTagsManager](../-fiori-sort-filter-dialog-test-tags-manager/index.md) |
| [LocalFioriSortFilterDialogTestTagsManager](../-local-fiori-sort-filter-dialog-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriSortFilterDialogTestTags](index.md)&gt; <br>Builder class for constructing [FioriSortFilterDialogTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [chipFilterIdentifier](chip-filter-identifier.md) | [JVM]<br>val [chipFilterIdentifier](chip-filter-identifier.md): String<br>the default identifier for a [FioriChipTestTags](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip-test-tags/index.md) used for the chip filters. During runtime, an index starting from zero is appended to to the identifier, [ID_FILTER_CHIP](-companion/-i-d_-f-i-l-t-e-r_-c-h-i-p.md), resulting in the creation of an instance of [FioriChipTestTags](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip-test-tags/index.md) which for chip filter content presented in the sort filter dialog. This [FioriSortFilterDialogTestTags](index.md) will NOT keep the created instance at runtime. However, you still can use the resulting test tags to find the node for testing. For example: ID_FILTER_CHIP.plus(0).plus(&quot;_&quot;).plus(FioriChipTestTags.TAG_LABEL) was the test tag for label of [FioriChip](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip.md) used as the first chip filter. |
| [dialogTag](dialog-tag.md) | [JVM]<br>val [dialogTag](dialog-tag.md): String<br>the test tag for a Surface component used internally as container of dialog content for a Dialog. The default value is [TAG_FILTER_DIALOG](-companion/-t-a-g_-f-i-l-t-e-r_-d-i-a-l-o-g.md). This tag will be ignored if you set test tag for the modifier of [FioriSortFilterDialog](../-fiori-sort-filter-dialog.md). |
| [discardConfirmDialogTags](discard-confirm-dialog-tags.md) | [JVM]<br>val [discardConfirmDialogTags](discard-confirm-dialog-tags.md): [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md)<br>a [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md) for a FioriAlertDialog used internally as the discard confirm dialog. By default, the value [ID_DISCARD_DIALOG](-companion/-i-d_-d-i-s-c-a-r-d_-d-i-a-l-o-g.md) was the identifier for this [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md). |
| [dismissButtonTags](dismiss-button-tags.md) | [JVM]<br>val [dismissButtonTags](dismiss-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for the dismiss button in the top app bar of the dialog. By default, the value [ID_DISMISS_DIALOG](-companion/-i-d_-d-i-s-m-i-s-s_-d-i-a-l-o-g.md) was the identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [footerButtonTags](footer-button-tags.md) | [JVM]<br>val [footerButtonTags](footer-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for a [FioriFilledButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-filled-button.md) used as the primary button for a [PersistentFooter](../../com.sap.cloud.mobile.fiori.compose.footer/-persistent-footer.md) component used internally. By default, the value [ID_FOOTER](-companion/-i-d_-f-o-o-t-e-r.md) was the identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [listPickerFilterIdentifier](list-picker-filter-identifier.md) | [JVM]<br>val [listPickerFilterIdentifier](list-picker-filter-identifier.md): String<br>the default identifier for a [ListPickerTestTags](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker-test-tags/index.md) used for the list picker filters. During runtime, an index starting from zero is appended to to the identifier, [ID_FILTER_LIST_PICKER](-companion/-i-d_-f-i-l-t-e-r_-l-i-s-t_-p-i-c-k-e-r.md), resulting in the creation of an instance of [ListPickerTestTags](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker-test-tags/index.md) which for list picker filter content presented in the sort filter dialog. This [FioriSortFilterDialogTestTags](index.md) will NOT keep the created instance at runtime. However, you still can use the resulting test tags to find the node for testing. For example: ID_FILTER_LIST_PICKER.plus(0).plus(&quot;_&quot;).plus(ListPickerTestTags.TAG_LABEL) was the test tag for label of [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) used as the first list picker filter. |
| [resetButtonTags](reset-button-tags.md) | [JVM]<br>val [resetButtonTags](reset-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for the reset button in the top app bar of the dialog. By default, the value [ID_RESET](-companion/-i-d_-r-e-s-e-t.md) was the identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [sliderFilterIdentifier](slider-filter-identifier.md) | [JVM]<br>val [sliderFilterIdentifier](slider-filter-identifier.md): String<br>the default identifier for a [FioriSliderTestTags](../../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-test-tags/index.md) used for the slider filters. During runtime, an index starting from zero is appended to to the identifier, [ID_FILTER_SLIDER](-companion/-i-d_-f-i-l-t-e-r_-s-l-i-d-e-r.md), resulting in the creation of an instance of [FioriSliderTestTags](../../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-test-tags/index.md) which for slider filter content presented in the sort filter dialog. This [FioriSortFilterDialogTestTags](index.md) will NOT keep the created instance at runtime. However, you still can use the resulting test tags to find the node for testing. For example: ID_FILTER_SLIDER.plus(0).plus(&quot;_&quot;).plus(FioriSliderTestTags.TAG_LABEL) was the test tag for label of Fiori Slider component used as the first slider filter. |
| [sortCriteriaTags](sort-criteria-tags.md) | [JVM]<br>val [sortCriteriaTags](sort-criteria-tags.md): [FioriChipTestTags](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip-test-tags/index.md)<br>a [FioriChipTestTags](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip-test-tags/index.md) for the sor criteria. By default, the value of [ID_SORT_CRITERIA](-companion/-i-d_-s-o-r-t_-c-r-i-t-e-r-i-a.md) was the identifier for this [FioriChipTestTags](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip-test-tags/index.md). |
| [subtitleTag](subtitle-tag.md) | [JVM]<br>val [subtitleTag](subtitle-tag.md): String<br>the test tag for the subtitle of the dialog. The default value is [TAG_SUBTITLE](-companion/-t-a-g_-s-u-b-t-i-t-l-e.md). |
| [switchFilterIdentifier](switch-filter-identifier.md) | [JVM]<br>val [switchFilterIdentifier](switch-filter-identifier.md): String<br>the default identifier for a [FioriSwitchTestTags](../../com.sap.cloud.mobile.fiori.compose.switch.ui/-fiori-switch-test-tags/index.md) used for the switch filters. During runtime, an index starting from zero is appended to to the identifier, [ID_FILTER_SWITCH](-companion/-i-d_-f-i-l-t-e-r_-s-w-i-t-c-h.md), resulting in the creation of an instance of [FioriSwitchTestTags](../../com.sap.cloud.mobile.fiori.compose.switch.ui/-fiori-switch-test-tags/index.md) which for switch filter content presented in the sort filter dialog. This [FioriSortFilterDialogTestTags](index.md) will NOT keep the created instance at runtime. However, you still can use the resulting test tags to find the node for testing. For example: ID_FILTER_SWITCH.plus(0).plus(&quot;_&quot;).plus(FioriSwitchTestTags.TAG_LABEL) was the test tag for label of [FioriSwitch](../../com.sap.cloud.mobile.fiori.compose.switch.ui/-fiori-switch.md) used as the first switch filter. |
| [titleTag](title-tag.md) | [JVM]<br>val [titleTag](title-tag.md): String<br>the test tag for the title of the dialog. The default value is [TAG_TITLE](-companion/-t-a-g_-t-i-t-l-e.md). |
| [topAppBarTestTags](top-app-bar-test-tags.md) | [JVM]<br>val [~~topAppBarTestTags~~](top-app-bar-test-tags.md): [FioriTopAppBarTestTags](../../com.sap.cloud.mobile.fiori.compose.appbar.ui/-fiori-top-app-bar-test-tags/index.md) |
