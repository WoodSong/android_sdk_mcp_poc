//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.topbarmenu](index.md)/[TopBarMenu](-top-bar-menu.md)

# TopBarMenu

[JVM]\

@Composable

fun RowScope.[TopBarMenu](-top-bar-menu.md)(limitWidthRatio: Float = 0.3f, moreBtnImg: ImageVector = Icons.Filled.MoreVert, colors: [TopBarMenuColors](-top-bar-menu-colors/index.md) = TopBarMenuDefaults.colors(), modifies: [TopBarMenuModifies](-top-bar-menu-modifies/index.md) = TopBarMenuDefaults.modifies(), actions: Array&lt;[ActionMeta](-action-meta/index.md)&gt; = arrayOf(), scrollState: ScrollState = rememberScrollState())

TopBarMenu

#### Parameters

JVM

| | |
|---|---|
| limitWidthRatio | the limit ration for calculate width of TopBarMenu |
| moreBtnImg | the icon of |
| actions | the meta of actions or menuItem |
| colors | the colors config of components |
| modifies | the modifies config for components |
| scrollState | used by the menu's content for items vertical scrolling |
