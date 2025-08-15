//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriNavigationBarItem](-fiori-navigation-bar-item.md)

# FioriNavigationBarItem

[JVM]\

@Composable

fun RowScope.[FioriNavigationBarItem](-fiori-navigation-bar-item.md)(selected: Boolean, onClick: () -&gt; Unit, icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), modifier: Modifier = Modifier, hasBadge: Boolean = false, badgeText: String? = null, isSmallBadge: Boolean = false, enabled: Boolean = true, label: String? = null, alwaysShowLabel: Boolean = true, neverShowLabel: Boolean = false, colors: [FioriNavigationItemColors](-fiori-navigation-item-colors/index.md) = FioriNavigationItemDefaults.colors(
        selectedIconColor = FioriNavigationDefaults.navigationSelectedItemColor(),
        unselectedIconColor = FioriNavigationDefaults.navigationContentColor(),
        selectedTextColor = FioriNavigationDefaults.navigationSelectedItemColor(),
        unselectedTextColor = FioriNavigationDefaults.navigationContentColor(),
        indicatorColor = FioriNavigationDefaults.navigationIndicatorColor()
    ))

Fiori navigation bar item with icon and label content slots, based on Material 3 implementation of NavigationBarItem.

The [FioriNavigationBarTestTags](-fiori-navigation-bar-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| selected | Whether this item is selected. |
| onClick | The callback to be invoked when this item is selected. |
| icon | The item icon content. |
| modifier | Modifier to be applied to this item. |
| hasBadge | : whether or not to show a badge. |
| badgeText | : a String to be shown on the badge. |
| isSmallBadge | : whether or not to only show a small dot for the badge without the badge text. |
| enabled | controls the enabled state of this item. When `false`, this item will not be clickable and will appear disabled to accessibility services. |
| label | The item text label content. |
| alwaysShowLabel | Whether to always show the label for this item. If false, the label will only be shown when this item is selected. |
| neverShowLabel | Whether to never show labels for this item. If true, the label will never be shown. |
