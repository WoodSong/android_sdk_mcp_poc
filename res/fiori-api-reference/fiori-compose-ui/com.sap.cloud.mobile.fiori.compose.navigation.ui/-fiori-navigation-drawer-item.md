//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriNavigationDrawerItem](-fiori-navigation-drawer-item.md)

# FioriNavigationDrawerItem

[JVM]\

@Composable

fun [FioriNavigationDrawerItem](-fiori-navigation-drawer-item.md)(label: @Composable() -&gt; Unit, selected: Boolean, onClick: () -&gt; Unit, modifier: Modifier = Modifier, unselectedIcon: @Composable() -&gt; Unit? = null, selectedIcon: @Composable() -&gt; Unit? = null, badge: @Composable() -&gt; Unit? = null, shape: Shape? = null, colors: NavigationDrawerItemColors = FioriDrawerDefaults.NavigationDrawerItemColors(), interactionSource: MutableInteractionSource = remember{ MutableInteractionSource() })

A Fiori composable wrapping the Material 3 NavigationDrawerItem. A few features include improvement for accessibility, ripple customization, and selected/unselected icon states.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| label | the label to be displayed |
| selected | a boolean indicating if this item is selected |
| onClick | a lambda function for when the item is clicked |
| modifier | optional Modifier |
| unselectedIcon | the unselected icon composable |
| selectedIcon | the selected icon composable |
| badge | the badge label composable |
| shape | the Shape of the item |
| colors | the  NavigationDrawerItemColors to apply to this item |
| interactionSource |
