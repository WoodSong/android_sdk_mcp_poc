//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriPermanentNavigationDrawer](-fiori-permanent-navigation-drawer.md)

# FioriPermanentNavigationDrawer

[JVM]\

@Composable

fun [FioriPermanentNavigationDrawer](-fiori-permanent-navigation-drawer.md)(scrollState: ScrollState, modifier: Modifier = Modifier, profileHeader: @Composable() -&gt; Unit? = null, headlineText: @Composable() -&gt; Unit? = null, drawerContent: @Composable() -&gt; Unit? = null, colors: [FioriNavigationDrawerColors](-fiori-navigation-drawer-colors/index.md) = FioriDrawerDefaults.colors(), styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles(), content: @Composable() -&gt; Unit)

An out of the box permanent NavigationDrawer used for bigger screens. Wraps the Material 3 PermanentNavigationDrawer. This NavigationDrawer is not collapsible.

#### Parameters

JVM

| | |
|---|---|
| scrollState | the current scroll state of the NavigationDrawer |
| modifier | optional Modifier |
| profileHeader | a composable to be displayed in the upper part of the drawer |
| headlineText | a composable to be displayed in the upper part of the drawer below the Profile Header |
| drawerContent | a composable displaying all [FioriNavigationDrawerItem](-fiori-navigation-drawer-item.md)s, [SectionHeader](-section-header.md)s, and Dividers |
| colors | colors for the NavigationDrawer |
| styles | styles for the NavigationDrawer |
| content | app content (not contained in the NavigationDrawer) |

#### See also

| | |
|---|---|
| [FioriDismissibleNavigationDrawer](-fiori-dismissible-navigation-drawer.md) | for a collapsible drawer.<br>The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
