//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](../index.md)/[FioriCalendarTestTags](index.md)

# FioriCalendarTestTags

class [FioriCalendarTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriCalendar](../-fiori-calendar.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the header semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriCalendarTestTags.TAG_HEADER,
useUnmergedTree = FioriCalendarTestTags.isUseUnmergedTree(FioriCalendarTestTags::headerTag))

// It is recommended to use this why to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriCalendarTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.headerTag,
useUnmergedTree = FioriCalendarTestTags.isUseUnmergedTree(FioriCalendarTestTags::headerTag))
```

If you are using a drawable resource for an icon or image display, the drawable resource ID can be found using the property [DrawableId](../../com.sap.cloud.mobile.fiori.compose.common/-drawable-id.md) in the configuration of the semantic node identified by the related test tag. For example,

```kotlin
fun SemanticsNodeInteraction.assertDrawableIdEquals(
    drawableResId: Int
): SemanticsNodeInteraction = assert(hasDrawableIdExactly(drawableResId))

fun hasDrawableIdExactly(drawableResId: Int): SemanticsMatcher {
    return SemanticsMatcher("miss the expected drawableId exactly $drawableResId") { node ->
        val actualDrawableId = node.config.getOrNull(DrawableId)
        actualDrawableId == drawableResId
    }
}

composeTestRule.onNodeWithTag(TAG_LEGEND_ICON, isUseUnmergedTree(FioriCalendarTestTags::legendIconTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriCalendarTestTags](index.md) was managed by [FioriCalendarTestTagsManager](../-fiori-calendar-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriCalendarTestTags](index.md), to the Composition Local context [LocalFioriCalendarTestTagsManager](../-local-fiori-calendar-test-tags-manager.md) For example,

```kotlin
val newTags = FioriCalendarTestTags.Builder().set(FioriCalendarTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriCalendarTestTagsManager provides FioriCalendarTestTagsManager(newTags)) {
  // Composable Fiori Calendar here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriCalendarTestTagsManager](../-fiori-calendar-test-tags-manager/index.md) |
| [LocalFioriCalendarTestTagsManager](../-local-fiori-calendar-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriCalendarTestTags](index.md)&gt; <br>Builder class for constructing [FioriCalendarTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [dateAlternateLabelTag](date-alternate-label-tag.md) | [JVM]<br>val [dateAlternateLabelTag](date-alternate-label-tag.md): String<br>the test tag for a Text component that represents the alternate date label in above Row which has [dateLabelsRowTag](date-labels-row-tag.md) as test tag. There have multiple nodes find with this tag. |
| [dateLabelContainerTag](date-label-container-tag.md) | [JVM]<br>val [dateLabelContainerTag](date-label-container-tag.md): String<br>the test tag for a clickable Surface component used internally to display the Text for a date label. The default value is [TAG_DATE_LABEL_CONTAINER](-companion/-t-a-g_-d-a-t-e_-l-a-b-e-l_-c-o-n-t-a-i-n-e-r.md). There have multiple nodes find with this tag. |
| [dateLabelsRowTag](date-labels-row-tag.md) | [JVM]<br>val [dateLabelsRowTag](date-labels-row-tag.md): String<br>the test tag for a Row component used internally to represent the labels for date. The default value is [TAG_DATE_LABELS_ROW](-companion/-t-a-g_-d-a-t-e_-l-a-b-e-l-s_-r-o-w.md). There have multiple nodes find with this tag when the [FioriCalendarState.type](../-fiori-calendar-state/type.md) is [ViewType.MONTH](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-m-o-n-t-h/index.md) for [FioriCalendar](../-fiori-calendar.md). |
| [dateLabelTag](date-label-tag.md) | [JVM]<br>val [dateLabelTag](date-label-tag.md): String<br>the test tag for a Text component that represents the date label in above Row which has [dateLabelsRowTag](date-labels-row-tag.md) as test tag. The default value is [TAG_DATE_LABEL](-companion/-t-a-g_-d-a-t-e_-l-a-b-e-l.md). There have multiple nodes find with this tag. |
| [expandableDragHandlerTag](expandable-drag-handler-tag.md) | [JVM]<br>val [expandableDragHandlerTag](expandable-drag-handler-tag.md): String<br>the test tag for a Surface component that is allowed to collapse/expand the month view when [FioriCalendarState.viewType](../-fiori-calendar-state/view-type.md) is [ViewType.EXPANDABLE](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-e-x-p-a-n-d-a-b-l-e/index.md) and [FioriCalendarState.showExpandableDragHandle](../-fiori-calendar-state/show-expandable-drag-handle.md) was true. The default value is [TAG_EXPANDABLE_DRAG_HANDLER](-companion/-t-a-g_-e-x-p-a-n-d-a-b-l-e_-d-r-a-g_-h-a-n-d-l-e-r.md). |
| [headerSubtitleTag](header-subtitle-tag.md) | [JVM]<br>val [headerSubtitleTag](header-subtitle-tag.md): String<br>the test tag for a Text component that represents the header subtitle displayed in above top app bar. The default value is [TAG_HEADER_SUBTITLE](-companion/-t-a-g_-h-e-a-d-e-r_-s-u-b-t-i-t-l-e.md). |
| [headerTag](header-tag.md) | [JVM]<br>val [headerTag](header-tag.md): String<br>the test tag for a CenterAlignedTopAppBar, MediumTopAppBar or TopAppBar component that represents the header according to different value of [HeaderType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-header-type/index.md) in [FioriCalendarHeader](../-fiori-calendar-header.md). The default value is [TAG_HEADER](-companion/-t-a-g_-h-e-a-d-e-r.md). |
| [headerTitleTag](header-title-tag.md) | [JVM]<br>val [headerTitleTag](header-title-tag.md): String<br>the test tag for a Text component that represents the header title displayed in above top app bar. The default value is [TAG_HEADER_TITLE](-companion/-t-a-g_-h-e-a-d-e-r_-t-i-t-l-e.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [legendIconTag](legend-icon-tag.md) | [JVM]<br>val [legendIconTag](legend-icon-tag.md): String<br>the test tag for an Icon component that represents the status icon for a calendar legend. The default value is [TAG_LEGEND_ICON](-companion/-t-a-g_-l-e-g-e-n-d_-i-c-o-n.md). There might have multiple nodes find with this tag. |
| [legendLabelTag](legend-label-tag.md) | [JVM]<br>val [legendLabelTag](legend-label-tag.md): String<br>the test tag for a Text component that represents the calendar legend label. The default value is [TAG_LEGEND_LABEL](-companion/-t-a-g_-l-e-g-e-n-d_-l-a-b-e-l.md). There might have multiple nodes find with this tag according to the [FioriCalendarData.legendData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/legend-data.md) for [FioriCalendar](../-fiori-calendar.md). |
| [monthContainerTag](month-container-tag.md) | [JVM]<br>val [monthContainerTag](month-container-tag.md): String<br>the test tag for a Column component used internally in above LazyRow to display all calendar date when the [FioriCalendarState.type](../-fiori-calendar-state/type.md) is [ViewType.MONTH](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-m-o-n-t-h/index.md) for [FioriCalendar](../-fiori-calendar.md). The default value is [TAG_MONTH_CONTAINER](-companion/-t-a-g_-m-o-n-t-h_-c-o-n-t-a-i-n-e-r.md). |
| [monthlyOverviewContainerTag](monthly-overview-container-tag.md) | [JVM]<br>val [monthlyOverviewContainerTag](monthly-overview-container-tag.md): String<br>the test tag for a LazyRow component used internally as a container to display all calendar date. The default value is [TAG_MONTHLY_OVERVIEW_CONTAINER](-companion/-t-a-g_-m-o-n-t-h-l-y_-o-v-e-r-v-i-e-w_-c-o-n-t-a-i-n-e-r.md). |
| [toNextButtonTags](to-next-button-tags.md) | [JVM]<br>val [toNextButtonTags](to-next-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for the icon button used as navigation button to navigate to next day. By default, the value of [ID_TO_NEXT_BUTTON](-companion/-i-d_-t-o_-n-e-x-t_-b-u-t-t-o-n.md) was the identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [toPreviousButtonTags](to-previous-button-tags.md) | [JVM]<br>val [toPreviousButtonTags](to-previous-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for the icon button used as navigation button to navigate to previous day. By default, the value of [ID_TO_PREVIOUS_BUTTON](-companion/-i-d_-t-o_-p-r-e-v-i-o-u-s_-b-u-t-t-o-n.md) was the identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [toTodayButtonTags](to-today-button-tags.md) | [JVM]<br>val [toTodayButtonTags](to-today-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for the icon button used as navigation button to navigate to today. By default, the value of [ID_TO_TODAY_BUTTON](-companion/-i-d_-t-o_-t-o-d-a-y_-b-u-t-t-o-n.md) was the identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [weekLabelsRowTag](week-labels-row-tag.md) | [JVM]<br>val [weekLabelsRowTag](week-labels-row-tag.md): String<br>the test tag for a Row component used internally to represent the labels for week. The default value is [TAG_WEEK_LABELS_ROW](-companion/-t-a-g_-w-e-e-k_-l-a-b-e-l-s_-r-o-w.md). |
| [weekLabelTag](week-label-tag.md) | [JVM]<br>val [weekLabelTag](week-label-tag.md): String<br>the test tag for a Text component that represents the week text in above Row which has [weekLabelsRowTag](week-labels-row-tag.md) as test tag. An index starting from zero will be appended to uniquely identify each cell according to week data. The default value is [TAG_WEEK_LABEL](-companion/-t-a-g_-w-e-e-k_-l-a-b-e-l.md). |
