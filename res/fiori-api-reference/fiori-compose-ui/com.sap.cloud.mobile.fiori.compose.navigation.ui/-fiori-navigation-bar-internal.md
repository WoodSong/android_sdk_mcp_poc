//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriNavigationBarInternal](-fiori-navigation-bar-internal.md)

# FioriNavigationBarInternal

[JVM]\

@Composable

fun [FioriNavigationBarInternal](-fiori-navigation-bar-internal.md)(modifier: Modifier = Modifier, containerColor: Color = FioriNavigationDefaults.navigationContainerColor(), contentColor: Color = FioriNavigationDefaults.navigationContentColor(), content: @ComposableRowScope.() -&gt; Unit)

Fiori navigation bar with content slot. Wraps Material 3 NavigationBar.

The [FioriNavigationBarTestTags](-fiori-navigation-bar-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be applied to the navigation bar. |
| content | Destinations inside the navigation bar. This should contain multiple NavigationBarItems. |
