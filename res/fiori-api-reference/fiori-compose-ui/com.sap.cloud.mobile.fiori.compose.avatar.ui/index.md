//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriAvatarColors](-fiori-avatar-colors/index.md) | [JVM]<br>@Stable<br>interface [FioriAvatarColors](-fiori-avatar-colors/index.md)<br>Represents the colors used by a [FioriAvatar](-fiori-avatar.md)and its parts in different states See [FioriAvatarDefaults.colors](-fiori-avatar-defaults/colors.md) for the default implementation that follows Material specifications. |
| [FioriAvatarDefaults](-fiori-avatar-defaults/index.md) | [JVM]<br>object [FioriAvatarDefaults](-fiori-avatar-defaults/index.md) |
| [FioriAvatarStyles](-fiori-avatar-styles/index.md) | [JVM]<br>@Stable<br>interface [FioriAvatarStyles](-fiori-avatar-styles/index.md) |
| [FioriAvatarSystemTestTags](-fiori-avatar-system-test-tags/index.md) | [JVM]<br>class [FioriAvatarSystemTestTags](-fiori-avatar-system-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriAvatarSystemTestTags](-fiori-avatar-system-test-tags/index.md) to represents the test tags for a [FioriAvatarSystem](-fiori-avatar-system.md). |
| [FioriAvatarSystemTestTagsManager](-fiori-avatar-system-test-tags-manager/index.md) | [JVM]<br>class [FioriAvatarSystemTestTagsManager](-fiori-avatar-system-test-tags-manager/index.md)(val tags: [FioriAvatarSystemTestTags](-fiori-avatar-system-test-tags/index.md) = FioriAvatarSystemTestTags.Builder().build())<br>Manages the test tags for the [FioriAvatarSystem](-fiori-avatar-system.md). |
| [FioriAvatarTestTags](-fiori-avatar-test-tags/index.md) | [JVM]<br>class [FioriAvatarTestTags](-fiori-avatar-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriAvatarTestTags](-fiori-avatar-test-tags/index.md) to represents the test tags for a [FioriAvatar](-fiori-avatar.md). |
| [FioriAvatarTestTagsManager](-fiori-avatar-test-tags-manager/index.md) | [JVM]<br>class [FioriAvatarTestTagsManager](-fiori-avatar-test-tags-manager/index.md)(val tags: [FioriAvatarTestTags](-fiori-avatar-test-tags/index.md) = FioriAvatarTestTags.Builder().build())<br>Manages the test tags for the [FioriAvatar](-fiori-avatar.md). |
| [FioriAvatarTextStyles](-fiori-avatar-text-styles/index.md) | [JVM]<br>@Stable<br>interface [FioriAvatarTextStyles](-fiori-avatar-text-styles/index.md)<br>Represents the text style used by a [FioriAvatar](-fiori-avatar.md) and its parts in different states See AvatarDefaults.textStyles() for the default implementation that follows Material specifications. |

## Functions

| Name | Summary |
|---|---|
| [FioriAvatar](-fiori-avatar.md) | [JVM]<br>@Composable<br>fun [FioriAvatar](-fiori-avatar.md)(avatarData: [FioriAvatarData](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md), modifier: Modifier, size: Dp? = null, hasBorder: Boolean, colors: [FioriAvatarColors](-fiori-avatar-colors/index.md) = FioriAvatarDefaults.colors(), textStyles: [FioriAvatarTextStyles](-fiori-avatar-text-styles/index.md) = FioriAvatarDefaults.textStyles(), styles: [FioriAvatarStyles](-fiori-avatar-styles/index.md) = FioriAvatarDefaults.styles())<br>The composable function for drawing the Avatar. |
| [FioriAvatarSystem](-fiori-avatar-system.md) | [JVM]<br>@Composable<br>fun [FioriAvatarSystem](-fiori-avatar-system.md)(content: [FioriAvatarConstruct](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md), modifier: Modifier = Modifier, innerModifier: Modifier = modifier, colors: [FioriAvatarColors](-fiori-avatar-colors/index.md) = FioriAvatarDefaults.colors(), textStyles: [FioriAvatarTextStyles](-fiori-avatar-text-styles/index.md) = FioriAvatarDefaults.textStyles(), styles: [FioriAvatarStyles](-fiori-avatar-styles/index.md) = FioriAvatarDefaults.styles())<br>The function to build the Avatar area, including different Avatar type:Single,Double,Group, Badge |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriAvatarSystemTestTagsManager](-local-fiori-avatar-system-test-tags-manager.md) | [JVM]<br>val [LocalFioriAvatarSystemTestTagsManager](-local-fiori-avatar-system-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriAvatarSystemTestTagsManager](-fiori-avatar-system-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriAvatarSystemTestTagsManager](-fiori-avatar-system-test-tags-manager/index.md). |
| [LocalFioriAvatarTestTagsManager](-local-fiori-avatar-test-tags-manager.md) | [JVM]<br>val [LocalFioriAvatarTestTagsManager](-local-fiori-avatar-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriAvatarTestTagsManager](-fiori-avatar-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriAvatarTestTagsManager](-fiori-avatar-test-tags-manager/index.md). |
