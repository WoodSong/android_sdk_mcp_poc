//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerTopAppBar](-list-picker-top-app-bar.md)

# ListPickerTopAppBar

[JVM]\

@Composable

fun [ListPickerTopAppBar](-list-picker-top-app-bar.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, scrollBehavior: TopAppBarScrollBehavior = TopAppBarDefaults.pinnedScrollBehavior(), elevation: Dp = 0.dp, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), title: @Composable() -&gt; Unit = {
        ListPickerTopAppBarTitle(state = state, textStyles = textStyles, colors = colors)
    }, navigationIcon: @Composable() -&gt; Unit = {
        ListPickerTopAppBarNavigationIcon(state = state, colors = colors)
    }, actions: @ComposableRowScope.() -&gt; Unit = {
        ListPickerTopAppBarResetAction(state = state, colors = colors)
        ListPickerTopAppBarSearchAction(state = state, colors = colors)
    })

The TopAppBar used in the List Picker.

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the Top App Bar. |
| scrollBehavior | the scrolling behavior to be applied to the Top App Bar. |
| elevation | the elevation to be applied to the Top App Bar. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| title | the title to be applied to the Top App Bar. |
| navigationIcon | the navigation icon to be applied to the Top App Bar. |
| actions | the actions to be applied to the Top App Bar. |
