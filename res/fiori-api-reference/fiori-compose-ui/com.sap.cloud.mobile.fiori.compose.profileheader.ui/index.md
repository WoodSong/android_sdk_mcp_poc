//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.profileheader.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) | [JVM]<br>interface [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) |
| [FioriProfileHeaderDefaults](-fiori-profile-header-defaults/index.md) | [JVM]<br>object [FioriProfileHeaderDefaults](-fiori-profile-header-defaults/index.md) |
| [FioriProfileHeaderTestTags](-fiori-profile-header-test-tags/index.md) | [JVM]<br>class [FioriProfileHeaderTestTags](-fiori-profile-header-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a FioriProfileHeader. |
| [FioriProfileHeaderTestTagsManager](-fiori-profile-header-test-tags-manager/index.md) | [JVM]<br>class [FioriProfileHeaderTestTagsManager](-fiori-profile-header-test-tags-manager/index.md)(val tags: [FioriProfileHeaderTestTags](-fiori-profile-header-test-tags/index.md) = FioriProfileHeaderTestTags.Builder().build())<br>Manages the test tags for the Fiori Profile Header component. |
| [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) | [JVM]<br>interface [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) |

## Functions

| Name | Summary |
|---|---|
| [CharacterAvatar](-character-avatar.md) | [JVM]<br>@Composable<br>fun [CharacterAvatar](-character-avatar.md)(capital: Char, backgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccentBackground9, textColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, fontSize: TextUnit = 20.sp): [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md)<br>Create avatar using the given [capital](-character-avatar.md) |
| [FioriProfileHeader](-fiori-profile-header.md) | [JVM]<br>@Composable<br>fun [FioriProfileHeader](-fiori-profile-header.md)(modifier: Modifier = Modifier, avatar: [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md) = FioriProfileHeaderDefaults.defaultAvatar, content: [FioriProfileContent](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-content/index.md) = FioriProfileContent(), maxLinesForName: Int = 1, colors: [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) = FioriProfileHeaderDefaults.color(), fonts: [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) = FioriProfileHeaderDefaults.typography(), profileAction: @Composable() -&gt; Unit)<br>@Composable<br>fun [FioriProfileHeader](-fiori-profile-header.md)(modifier: Modifier = Modifier, avatar: [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md) = FioriProfileHeaderDefaults.defaultAvatar, content: [FioriProfileContent](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-content/index.md) = FioriProfileContent(), maxLinesForName: Int = 1, contactActions: List&lt;[FioriProfileContactAction](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-contact-action/index.md)&gt; = listOf(), colors: [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) = FioriProfileHeaderDefaults.color(), fonts: [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) = FioriProfileHeaderDefaults.typography())<br>Fiori ProfileHeader |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriProfileHeaderTestTagsManager](-local-fiori-profile-header-test-tags-manager.md) | [JVM]<br>val [LocalFioriProfileHeaderTestTagsManager](-local-fiori-profile-header-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriProfileHeaderTestTagsManager](-fiori-profile-header-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriProfileHeaderTestTagsManager](-fiori-profile-header-test-tags-manager/index.md). |
