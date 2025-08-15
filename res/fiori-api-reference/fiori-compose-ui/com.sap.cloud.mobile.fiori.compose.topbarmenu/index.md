//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.topbarmenu](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [ActionMeta](-action-meta/index.md) | [JVM]<br>data class [ActionMeta](-action-meta/index.md)(val text: String? = &quot;&quot;, val enabled: Boolean? = true, val image: ImageVector, val leadingIcon: ImageVector? = null, val trailingIcon: ImageVector? = null, val action: ([ActionMeta](-action-meta/index.md)) -&gt; Unit? = null, val colors: [TopBarMenuActionColors](-top-bar-menu-action-colors/index.md)? = null, val modifies: [TopBarMenuActionModifies](-top-bar-menu-action-modifies/index.md)? = null, val font: [FioriButtonFont](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null, val menuItemTextStyle: TextStyle? = null)<br>Data class for the actions of the AppTopBar or item of the DropdownMenu. |
| [TopBarMenuActionColors](-top-bar-menu-action-colors/index.md) | [JVM]<br>@Stable<br>interface [TopBarMenuActionColors](-top-bar-menu-action-colors/index.md) |
| [TopBarMenuActionModifies](-top-bar-menu-action-modifies/index.md) | [JVM]<br>@Stable<br>interface [TopBarMenuActionModifies](-top-bar-menu-action-modifies/index.md) |
| [TopBarMenuColors](-top-bar-menu-colors/index.md) | [JVM]<br>@Stable<br>interface [TopBarMenuColors](-top-bar-menu-colors/index.md) |
| [TopBarMenuDefaults](-top-bar-menu-defaults/index.md) | [JVM]<br>object [TopBarMenuDefaults](-top-bar-menu-defaults/index.md) |
| [TopBarMenuItemDefaults](-top-bar-menu-item-defaults/index.md) | [JVM]<br>object [TopBarMenuItemDefaults](-top-bar-menu-item-defaults/index.md) |
| [TopBarMenuModifies](-top-bar-menu-modifies/index.md) | [JVM]<br>@Stable<br>interface [TopBarMenuModifies](-top-bar-menu-modifies/index.md) |
| [TopBarMenuTestTags](-top-bar-menu-test-tags/index.md) | [JVM]<br>class [TopBarMenuTestTags](-top-bar-menu-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [TopBarMenuTestTags](-top-bar-menu-test-tags/index.md) to represents the test tags for [AutoTopBarMenu](-auto-top-bar-menu.md) or [TopBarMenu](-top-bar-menu.md). |
| [TopBarMenuTestTagsManager](-top-bar-menu-test-tags-manager/index.md) | [JVM]<br>class [TopBarMenuTestTagsManager](-top-bar-menu-test-tags-manager/index.md)(val tags: [TopBarMenuTestTags](-top-bar-menu-test-tags/index.md) = TopBarMenuTestTags.Builder().build())<br>Manages the test tags for the [AutoTopBarMenu](-auto-top-bar-menu.md) or [TopBarMenu](-top-bar-menu.md). |

## Functions

| Name | Summary |
|---|---|
| [AutoTopBarMenu](-auto-top-bar-menu.md) | [JVM]<br>@Composable<br>fun RowScope.[AutoTopBarMenu](-auto-top-bar-menu.md)(navigationBlock: @Composable() -&gt; Unit, titleBlock: @Composable() -&gt; Unit, moreBtnImg: ImageVector = Icons.Filled.MoreVert, actions: Array&lt;[ActionMeta](-action-meta/index.md)&gt; = arrayOf(), colors: [TopBarMenuColors](-top-bar-menu-colors/index.md) = TopBarMenuDefaults.colors(), modifies: [TopBarMenuModifies](-top-bar-menu-modifies/index.md) = TopBarMenuDefaults.modifies(), scrollState: ScrollState = rememberScrollState())<br>AutoTopBarMenu |
| [TopBarMenu](-top-bar-menu.md) | [JVM]<br>@Composable<br>fun RowScope.[TopBarMenu](-top-bar-menu.md)(limitWidthRatio: Float = 0.3f, moreBtnImg: ImageVector = Icons.Filled.MoreVert, colors: [TopBarMenuColors](-top-bar-menu-colors/index.md) = TopBarMenuDefaults.colors(), modifies: [TopBarMenuModifies](-top-bar-menu-modifies/index.md) = TopBarMenuDefaults.modifies(), actions: Array&lt;[ActionMeta](-action-meta/index.md)&gt; = arrayOf(), scrollState: ScrollState = rememberScrollState())<br>TopBarMenu |

## Properties

| Name | Summary |
|---|---|
| [LocalTopBarMenuTestTagsManager](-local-top-bar-menu-test-tags-manager.md) | [JVM]<br>val [LocalTopBarMenuTestTagsManager](-local-top-bar-menu-test-tags-manager.md): ProvidableCompositionLocal&lt;[TopBarMenuTestTagsManager](-top-bar-menu-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [TopBarMenuTestTagsManager](-top-bar-menu-test-tags-manager/index.md). |
