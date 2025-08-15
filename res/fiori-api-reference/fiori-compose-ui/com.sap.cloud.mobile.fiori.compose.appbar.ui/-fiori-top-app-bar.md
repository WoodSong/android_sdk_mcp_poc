//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.ui](index.md)/[FioriTopAppBar](-fiori-top-app-bar.md)

# FioriTopAppBar

[JVM]\

@Composable

fun [~~FioriTopAppBar~~](-fiori-top-app-bar.md)(modifier: Modifier = Modifier, toolbarState: [FioriToolbarState](-fiori-toolbar-state/index.md), configuration: [FioriTopAppBarConfiguration](-fiori-top-app-bar-configuration/index.md) = FioriTopAppBarConfiguration(), leadingAction: [LeadingAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-leading-action/index.md)? = null, content: [FioriTopAppBarModel](../com.sap.cloud.mobile.fiori.compose.appbar.model/-fiori-top-app-bar-model/index.md) = FioriTopAppBarModel(), colors: [FioriTopAppBarColor](-fiori-top-app-bar-color/index.md) = FioriTopAppBarDefaults.color(), typography: [FioriTopAppBarTypography](-fiori-top-app-bar-typography/index.md) = FioriTopAppBarDefaults.typography(), actions: List&lt;[TopAppBarAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-top-app-bar-action/index.md)&gt;, extendedBar: @Composable() -&gt; Unit? = null)

@Composable

fun [~~FioriTopAppBar~~](-fiori-top-app-bar.md)(modifier: Modifier = Modifier, toolbarState: [FioriToolbarState](-fiori-toolbar-state/index.md), configuration: [FioriTopAppBarConfiguration](-fiori-top-app-bar-configuration/index.md) = FioriTopAppBarConfiguration(), leadingAction: [LeadingAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-leading-action/index.md)? = null, content: [FioriTopAppBarModel](../com.sap.cloud.mobile.fiori.compose.appbar.model/-fiori-top-app-bar-model/index.md) = FioriTopAppBarModel(), colors: [FioriTopAppBarColor](-fiori-top-app-bar-color/index.md) = FioriTopAppBarDefaults.color(), typography: [FioriTopAppBarTypography](-fiori-top-app-bar-typography/index.md) = FioriTopAppBarDefaults.typography(), vararg actions: [TopAppBarAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-top-app-bar-action/index.md), extendedBar: @Composable() -&gt; Unit? = null)

---

### Deprecated

Deprecated. Use standard M3 topbar instead. Build menu with TopBarMenu to build Fiori Style menus

---

TopApp bar that to be placed in [FioriScaffold](-fiori-scaffold.md).

The [FioriTopAppBarTestTags](-fiori-top-app-bar-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriTopAppBar](-fiori-top-app-bar.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| |
|---|
| modifier |
| toolbarState | state that to hold the toolbar mutable measure spec.     This state would be inspected by scaffold as well to monitor and     control the toolbar and scroller position. It is supposed generated     via [rememberFioriToolbarScaffoldState](remember-fiori-toolbar-scaffold-state.md) |
| configuration | [FioriTopAppBarConfiguration](-fiori-top-app-bar-configuration/index.md) that defines the     behavior of the topbar |
| leadingAction | [LeadingAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-leading-action/index.md) that will be interacted with     the top-left icon button |
| content | [FioriTopAppBarModel](../com.sap.cloud.mobile.fiori.compose.appbar.model/-fiori-top-app-bar-model/index.md) that used to define the display     content on topbar |
| colors |
| typography |
| actions | [TopAppBarAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-top-app-bar-action/index.md)s that to be applied to the menus. If size of actions is equal to or larger than 3, those overflowed actions will be merged in dropdown menu |
| extendedBar | the extended part appending to the primary top bar. This attribute is only valid if [FioriTopAppBarConfiguration.type](-fiori-top-app-bar-configuration/type.md) is not [TopAppBarType.SMALL](-top-app-bar-type/-s-m-a-l-l/index.md) If it is not set or set to null, the extended part will be implemented in default way |

[JVM]\

@Composable

fun [~~FioriTopAppBar~~](-fiori-top-app-bar.md)(modifier: Modifier = Modifier, toolbarState: [FioriToolbarState](-fiori-toolbar-state/index.md), configuration: [FioriTopAppBarConfiguration](-fiori-top-app-bar-configuration/index.md) = FioriTopAppBarConfiguration(), leadingAction: [LeadingAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-leading-action/index.md), content: [FioriTopAppBarModel](../com.sap.cloud.mobile.fiori.compose.appbar.model/-fiori-top-app-bar-model/index.md) = FioriTopAppBarModel(), colors: [FioriTopAppBarColor](-fiori-top-app-bar-color/index.md) = FioriTopAppBarDefaults.color(), typography: [FioriTopAppBarTypography](-fiori-top-app-bar-typography/index.md) = FioriTopAppBarDefaults.typography(), actions: @ComposableRowScope.() -&gt; Unit, extendedBar: @Composable() -&gt; Unit? = null)

---

### Deprecated

Deprecated. Use standard M3 topbar instead. Build menu with TopBarMenu to build Fiori Style menus

---

TopApp bar that to be placed in [FioriScaffold](-fiori-scaffold.md).

The [FioriTopAppBarTestTags](-fiori-top-app-bar-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriTopAppBar](-fiori-top-app-bar.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| |
|---|
| modifier |
| toolbarState | state that to hold the toolbar mutable measure spec.     This state would be inspected by scaffold as well to monitor and     control the toolbar and scroller position. It is supposed generated     via [rememberFioriToolbarScaffoldState](remember-fiori-toolbar-scaffold-state.md) |
| configuration | [FioriTopAppBarConfiguration](-fiori-top-app-bar-configuration/index.md) that defines the     behavior of the topbar |
| leadingAction | [LeadingAction](../com.sap.cloud.mobile.fiori.compose.appbar.model/-leading-action/index.md) that will be interacted with     the top-left icon button |
| content | [FioriTopAppBarModel](../com.sap.cloud.mobile.fiori.compose.appbar.model/-fiori-top-app-bar-model/index.md) that used to define the display     content on topbar |
| colors |
| typography |
| actions | Customized composable content to be placed at the trail of top bar. |
| extendedBar | the extended part appending to the primary top bar. This attribute is only valid if [FioriTopAppBarConfiguration.type](-fiori-top-app-bar-configuration/type.md) is not [TopAppBarType.SMALL](-top-app-bar-type/-s-m-a-l-l/index.md) If it is not set or set to null, the extended part will be implemented in default way |
