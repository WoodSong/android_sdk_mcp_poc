//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](../index.md)/[FioriMultiSortTestTags](index.md)

# FioriMultiSortTestTags

class [FioriMultiSortTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriMultiSortTestTags](index.md) to represents the test tags for a [FioriMultiSort](../-fiori-multi-sort.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriMultiSortTestTags.TAG_LABEL,
useUnmergedTree = FioriMultiSortTestTags.isUseUnmergedTree(FioriMultiSortTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriMultiSortTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriMultiSortTestTags.isUseUnmergedTree(FioriMultiSortTestTags::labelTag))
```

The default instance of [FioriMultiSortTestTags](index.md) was managed by [FioriMultiSortTestTagsManager](../-fiori-multi-sort-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriMultiSortTestTags](index.md), to the Composition Local context [LocalFioriMultiSortTestTagsManager](../-local-fiori-multi-sort-test-tags-manager.md) For example,

```kotlin
val newTags = FioriMultiSortTestTags.Builder().set(FioriMultiSortTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriMultiSortTestTagsManager provides FioriMultiSortTestTagsManager(newTags)) {
  // Composable Fiori Multi Sort component
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriMultiSortTestTagsManager](../-fiori-multi-sort-test-tags-manager/index.md) |
| [LocalFioriMultiSortTestTagsManager](../-local-fiori-multi-sort-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriMultiSortTestTags](index.md)&gt; <br>Builder class for constructing [FioriMultiSortTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [containerTags](container-tags.md) | [JVM]<br>val [containerTags](container-tags.md): String<br>the test tag for a Column component that represents the container of [FioriMultiSort](../-fiori-multi-sort.md) to contains the label, helper text and sort criteria. The column's semantic node was set with 'mergeDescendants=true'. The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). It will be ignored if you pass the test tag via the Modifier for [FioriMultiSort](../-fiori-multi-sort.md). |
| [criteriaContainerTag](criteria-container-tag.md) | [JVM]<br>val [criteriaContainerTag](criteria-container-tag.md): String<br>the test tag for a LazyColumn component that contains all sort criteria. The default value is [TAG_CRITERIA_CONTAINER](-companion/-t-a-g_-c-r-i-t-e-r-i-a_-c-o-n-t-a-i-n-e-r.md). |
| [criterionDragHandlerTag](criterion-drag-handler-tag.md) | [JVM]<br>val [criterionDragHandlerTag](criterion-drag-handler-tag.md): String<br>the test tag for an Icon component that display an icon and detect the press to allow drag and drop to move this criterion. The default value is [TAG_CRITERION_DRAG_HANDLER](-companion/-t-a-g_-c-r-i-t-e-r-i-o-n_-d-r-a-g_-h-a-n-d-l-e-r.md). An index starting from zero will be appended to this tag to uniquely identify each presented sort criteria based on the provided data by [FioriMultiSortValue.sortCriteria](../-fiori-multi-sort-value/sort-criteria.md). |
| [criterionLabelTag](criterion-label-tag.md) | [JVM]<br>val [criterionLabelTag](criterion-label-tag.md): String<br>the test tag for a Text component that represents the criterion's label. The default value is [TAG_CRITERION_LABEL](-companion/-t-a-g_-c-r-i-t-e-r-i-o-n_-l-a-b-e-l.md). An index starting from zero will be appended to this tag to uniquely identify each presented sort criteria based on the provided data by [FioriMultiSortValue.sortCriteria](../-fiori-multi-sort-value/sort-criteria.md). |
| [criterionOrderContainerTag](criterion-order-container-tag.md) | [JVM]<br>val [criterionOrderContainerTag](criterion-order-container-tag.md): String<br>the test tag for a Box component used as container to display the criterion's order label. The Box is clickable for the criterion's order label changes by. It is only available when the criterion was selected. The default value is [TAG_CRITERION_ORDER_CONTAINER](-companion/-t-a-g_-c-r-i-t-e-r-i-o-n_-o-r-d-e-r_-c-o-n-t-a-i-n-e-r.md). An index starting from zero will be appended to this tag to uniquely identify each presented sort criteria based on the provided data by [FioriMultiSortValue.sortCriteria](../-fiori-multi-sort-value/sort-criteria.md). |
| [criterionOrderLabelTag](criterion-order-label-tag.md) | [JVM]<br>val [criterionOrderLabelTag](criterion-order-label-tag.md): String<br>the test tag for a Text component that represents the criterion's order label. The default value is [TAG_CRITERION_ORDER_LABEL](-companion/-t-a-g_-c-r-i-t-e-r-i-o-n_-o-r-d-e-r_-l-a-b-e-l.md). An index starting from zero will be appended to this tag to uniquely identify each presented sort criteria based on the provided data by [FioriMultiSortValue.sortCriteria](../-fiori-multi-sort-value/sort-criteria.md). |
| [criterionRowTag](criterion-row-tag.md) | [JVM]<br>val [criterionRowTag](criterion-row-tag.md): String<br>the test tag for a Surface component used as the container for each sort criterion displayed. The Surface is toggleable for this criterion selection or un-selection. The default value is [TAG_CRITERION_ROW](-companion/-t-a-g_-c-r-i-t-e-r-i-o-n_-r-o-w.md). An index starting from zero will be appended to this tag to uniquely identify each presented sort criteria based on the provided data by [FioriMultiSortValue.sortCriteria](../-fiori-multi-sort-value/sort-criteria.md). |
| [criterionSelectorTag](criterion-selector-tag.md) | [JVM]<br>val [criterionSelectorTag](criterion-selector-tag.md): String<br>the test tag for a Checkbox component that represents the selection state of the criterion. The semantic node has 'stateDescription' with 'Checked' or 'Not Checked' value. The node The default value is [TAG_CRITERION_SELECTOR](-companion/-t-a-g_-c-r-i-t-e-r-i-o-n_-s-e-l-e-c-t-o-r.md). An index starting from zero will be appended to this tag to uniquely identify each presented sort criteria based on the provided data by [FioriMultiSortValue.sortCriteria](../-fiori-multi-sort-value/sort-criteria.md). |
| [errorMessageTag](error-message-tag.md) | [JVM]<br>val [errorMessageTag](error-message-tag.md): String<br>the test tag for a Text component that represents the error message text, if the component is in error state with 'isError' was true' and non-empty 'errorMessage'. The default value is [TAG_ERROR_MSG](-companion/-t-a-g_-e-r-r-o-r_-m-s-g.md). |
| [helperTextTag](helper-text-tag.md) | [JVM]<br>val [helperTextTag](helper-text-tag.md): String<br>the test tag for a Text component that represents helper text, if 'helperText' for the component is non-empty. The default value is [TAG_HELPER_TEXT](-companion/-t-a-g_-h-e-l-p-e-r_-t-e-x-t.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label of [FioriMultiSort](../-fiori-multi-sort.md). The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
