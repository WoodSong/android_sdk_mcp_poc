//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.topbarmenu](index.md)/[AutoTopBarMenu](-auto-top-bar-menu.md)

# AutoTopBarMenu

[JVM]\

@Composable

fun RowScope.[AutoTopBarMenu](-auto-top-bar-menu.md)(navigationBlock: @Composable() -&gt; Unit, titleBlock: @Composable() -&gt; Unit, moreBtnImg: ImageVector = Icons.Filled.MoreVert, actions: Array&lt;[ActionMeta](-action-meta/index.md)&gt; = arrayOf(), colors: [TopBarMenuColors](-top-bar-menu-colors/index.md) = TopBarMenuDefaults.colors(), modifies: [TopBarMenuModifies](-top-bar-menu-modifies/index.md) = TopBarMenuDefaults.modifies(), scrollState: ScrollState = rememberScrollState())

AutoTopBarMenu

#### Parameters

JVM

| | |
|---|---|
| navigationBlock | the component block of navigation on AppTopBar |
| titleBlock | the component block of title on AppTopBar |
| moreBtnImg | the icon of action to show DropdownMenu |
| actions | the meta of actions or menuItem |
| colors | the colors config of components |
| modifies | the modifies config for components |
| scrollState | used by the menu's content for items vertical scrolling |
