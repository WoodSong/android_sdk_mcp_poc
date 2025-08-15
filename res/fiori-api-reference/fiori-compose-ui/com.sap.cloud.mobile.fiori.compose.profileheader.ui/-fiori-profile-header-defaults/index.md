//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.profileheader.ui](../index.md)/[FioriProfileHeaderDefaults](index.md)

# FioriProfileHeaderDefaults

[JVM]\
object [FioriProfileHeaderDefaults](index.md)

## Functions

| Name | Summary |
|---|---|
| [color](color.md) | [JVM]<br>@Composable<br>fun [color](color.md)(nameColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, titleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, descriptionColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, iconTint: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2): [FioriProfileHeaderColor](../-fiori-profile-header-color/index.md) |
| [typography](typography.md) | [JVM]<br>@Composable<br>fun [typography](typography.md)(nameStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2.copy(             fontWeight = FontWeight.Bold         ), titleStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2.copy(             lineHeight = 24.sp         ), descriptionStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2.copy(             lineHeight = 24.sp         )): [FioriProfileHeaderTypography](../-fiori-profile-header-typography/index.md) |

## Properties

| Name | Summary |
|---|---|
| [defaultAvatar](default-avatar.md) | [JVM]<br>@get:Composable<br>val [defaultAvatar](default-avatar.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)<br>Default avatar to be displayed on profile header |
| [LocalShadowElevation](-local-shadow-elevation.md) | [JVM]<br>val [LocalShadowElevation](-local-shadow-elevation.md): ProvidableCompositionLocal&lt;Dp&gt;<br>Shadow elevation to be applied to the FioriProfileHeader |
