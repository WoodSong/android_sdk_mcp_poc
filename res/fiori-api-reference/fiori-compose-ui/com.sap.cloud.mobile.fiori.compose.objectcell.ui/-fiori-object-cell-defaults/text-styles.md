//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriObjectCellDefaults](index.md)/[textStyles](text-styles.md)

# textStyles

[JVM]\

@Composable

fun [textStyles](text-styles.md)(headlineTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, headlineIsReadTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, subheadlineTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, footnoteTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceCaption.copy(
            fontSize = 14.sp
        ), descriptionTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1.copy(
            fontSize = 14.sp
        ), tagStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2, iconStackTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontSize = 16.sp
        ), statusTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2, avatarTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontSize = 18.sp,

            ), avatarStackTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontSize = 10.sp
        ), avatarDisplayNumberAvatarStackStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontSize = 10.sp,
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2
        ), ratingLabelStyle: [FioriRatingTypographies](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-fiori-rating-typographies/index.md) = FioriRatingDefaults.typography(), kpiTextStyles: [FioriNumericKpiTextStyles](../../com.sap.cloud.mobile.fiori.compose.kpi.ui/-fiori-numeric-kpi-text-styles/index.md) = FioriNumericKpiDefaults.textStyles(size = FioriNumericKpiSize.SMALL)): [FioriObjectCellTextStyles](../-fiori-object-cell-text-styles/index.md)

Creates a [FioriObjectCellTextStyles](../-fiori-object-cell-text-styles/index.md) that represents the different text style .

#### Parameters

JVM

| | |
|---|---|
| headlineTextStyle | the headline text style |
| headlineIsReadTextStyle | the headline text style after read |
| subheadlineTextStyle | the subheadline text style |
| footnoteTextStyle | the footnote text style |
| descriptionTextStyle | the description style |
| tagStyle | -     Text style in tag |
| iconStackTextStyle | -     helper text text style |
| statusTextStyle | the status text style |
| avatarTextStyle | the text style in avatar |
| avatarStackTextStyle | the text style in avatar stack |
| avatarDisplayNumberAvatarStackStyle | the text style in avatar stack display number |
| ratingLabelStyle | The typography settings for ratings. |
| kpiTextStyles | The typography settings for Key Performance Indicators (KPIs). |
