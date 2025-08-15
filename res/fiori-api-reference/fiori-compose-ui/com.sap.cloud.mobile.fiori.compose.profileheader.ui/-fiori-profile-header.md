//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.profileheader.ui](index.md)/[FioriProfileHeader](-fiori-profile-header.md)

# FioriProfileHeader

[JVM]\

@Composable

fun [FioriProfileHeader](-fiori-profile-header.md)(modifier: Modifier = Modifier, avatar: [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md) = FioriProfileHeaderDefaults.defaultAvatar, content: [FioriProfileContent](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-content/index.md) = FioriProfileContent(), maxLinesForName: Int = 1, contactActions: List&lt;[FioriProfileContactAction](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-contact-action/index.md)&gt; = listOf(), colors: [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) = FioriProfileHeaderDefaults.color(), fonts: [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) = FioriProfileHeaderDefaults.typography())

Fiori ProfileHeader

The [FioriProfileHeaderTestTags](-fiori-profile-header-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier of the very outside composable container of profile header |
| avatar | [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md) to be applied to profile header. |
| content | [FioriProfileContent](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-content/index.md) |
| maxLinesForName | MaxLines for name . When it is greater than 2, it will be decreased to 2 internally |
| contactActions | List of [FioriProfileContactAction](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-contact-action/index.md) to be displayed at the bottom of the profile header. There can be at most 5 actions in the list. Actions, indices of which are equal or larger than 5, will be ignored |
| colors | [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) |
| fonts | [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) |

[JVM]\

@Composable

fun [FioriProfileHeader](-fiori-profile-header.md)(modifier: Modifier = Modifier, avatar: [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md) = FioriProfileHeaderDefaults.defaultAvatar, content: [FioriProfileContent](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-content/index.md) = FioriProfileContent(), maxLinesForName: Int = 1, colors: [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) = FioriProfileHeaderDefaults.color(), fonts: [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) = FioriProfileHeaderDefaults.typography(), profileAction: @Composable() -&gt; Unit)

Fiori ProfileHeader

The [FioriProfileHeaderTestTags](-fiori-profile-header-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier of the very outside composable container of profile header |
| avatar | [FioriImageResource](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-resource/index.md) to be applied to profile header. |
| content | [FioriProfileContent](../com.sap.cloud.mobile.fiori.compose.profileheader.model/-fiori-profile-content/index.md) |
| maxLinesForName | MaxLines for name . When it is greater than 2, it will be decreased to 2 internally |
| colors | [FioriProfileHeaderColor](-fiori-profile-header-color/index.md) |
| fonts | [FioriProfileHeaderTypography](-fiori-profile-header-typography/index.md) |
| profileAction | Customized composable to be displayed at the bottom of the profile header. |
