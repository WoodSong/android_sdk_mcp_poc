//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.skeleton](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriSkeletonAnimation](-fiori-skeleton-animation/index.md) | [JVM]<br>class [FioriSkeletonAnimation](-fiori-skeleton-animation/index.md)<br>This class implements the animation logic for the skeleton |
| [FioriSkeletonDefaultColors](-fiori-skeleton-default-colors/index.md) | [JVM]<br>class [FioriSkeletonDefaultColors](-fiori-skeleton-default-colors/index.md)(val defaultSurfaceColor: Color, val defaultBandColor: Color, val iconColor: Color)<br>Default Color class |
| [FioriSkeletonDefaults](-fiori-skeleton-defaults/index.md) | [JVM]<br>object [FioriSkeletonDefaults](-fiori-skeleton-defaults/index.md)<br>Object to hold the default values for Skeleton loading |
| [MobileCardPlaceHolderSize](-mobile-card-place-holder-size/index.md) | [JVM]<br>enum [MobileCardPlaceHolderSize](-mobile-card-place-holder-size/index.md) : Enum&lt;[MobileCardPlaceHolderSize](-mobile-card-place-holder-size/index.md)&gt; |
| [SkeletonLoading](-skeleton-loading/index.md) | [JVM]<br>open class [SkeletonLoading](-skeleton-loading/index.md)(isLoading: Boolean = false)<br>Interface/Class that can be extended to provide the customized data loading logic |

## Functions

| Name | Summary |
|---|---|
| [fioriSkeletonGrayedAvatarAnimated](fiori-skeleton-grayed-avatar-animated.md) | [JVM]<br>fun Modifier.[fioriSkeletonGrayedAvatarAnimated](fiori-skeleton-grayed-avatar-animated.md)(enabled: Boolean = true, @DrawableResid: Int = R.drawable.ic_sap_icon_horizontal_combination_chart, iconSize: Dp = Dp.Unspecified): Modifier |
| [fioriSkeletonGrayedChartAnimated](fiori-skeleton-grayed-chart-animated.md) | [JVM]<br>fun Modifier.[fioriSkeletonGrayedChartAnimated](fiori-skeleton-grayed-chart-animated.md)(enabled: Boolean = true, @DrawableResid: Int = R.drawable.ic_sap_icon_horizontal_combination_chart): Modifier |
| [fioriSkeletonGrayedSquareAnimated](fiori-skeleton-grayed-square-animated.md) | [JVM]<br>fun Modifier.[fioriSkeletonGrayedSquareAnimated](fiori-skeleton-grayed-square-animated.md)(enabled: Boolean = true, colorSurface: Color = Color.Unspecified, colorBand: Color = Color.Unspecified): Modifier |
| [fioriSkeletonGrayedTextAnimated](fiori-skeleton-grayed-text-animated.md) | [JVM]<br>fun Modifier.[fioriSkeletonGrayedTextAnimated](fiori-skeleton-grayed-text-animated.md)(enabled: Boolean = true, lineCount: Int = 1): Modifier |
| [PlacePlaceHolder](-place-place-holder.md) | [JVM]<br>@Composable<br>fun [PlacePlaceHolder](-place-place-holder.md)(placeholder: @Composable() -&gt; Unit, content: @Composable() -&gt; Unit? = null)<br>This function will allow to put a place holder to your existing content |
| [WaProgressPlaceHolderLarge](-wa-progress-place-holder-large.md) | [JVM]<br>@Composable<br>fun [WaProgressPlaceHolderLarge](-wa-progress-place-holder-large.md)(styles: [FioriTextFieldStyles](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-styles/index.md)) |

## Properties

| Name | Summary |
|---|---|
| [dataTablePlaceHolder](data-table-place-holder.md) | [JVM]<br>val [dataTablePlaceHolder](data-table-place-holder.md): () -&gt; Unit<br>Placeholder for data table |
| [genericPlaceHolder](generic-place-holder.md) | [JVM]<br>val [genericPlaceHolder](generic-place-holder.md): () -&gt; Unit<br>This property gives a closure formed GenericPlaceHolder |
| [kpiNumericPlaceHolderLarge](kpi-numeric-place-holder-large.md) | [JVM]<br>val [kpiNumericPlaceHolderLarge](kpi-numeric-place-holder-large.md): () -&gt; Unit<br>Placeholder for small KPI Indicator |
| [kpiNumericPlaceHolderSmall](kpi-numeric-place-holder-small.md) | [JVM]<br>val [kpiNumericPlaceHolderSmall](kpi-numeric-place-holder-small.md): () -&gt; Unit<br>Placeholder for small Numeric KPI |
| [kpiProgressPlaceHolderLarge](kpi-progress-place-holder-large.md) | [JVM]<br>val [kpiProgressPlaceHolderLarge](kpi-progress-place-holder-large.md): () -&gt; Unit<br>Placeholder for large KPI progress |
| [kpiProgressPlaceHolderSmall](kpi-progress-place-holder-small.md) | [JVM]<br>val [kpiProgressPlaceHolderSmall](kpi-progress-place-holder-small.md): () -&gt; Unit<br>Placeholder for small KPI progress |
| [LocalSkeletonLoading](-local-skeleton-loading.md) | [JVM]<br>val [LocalSkeletonLoading](-local-skeleton-loading.md): ProvidableCompositionLocal&lt;[SkeletonLoading](-skeleton-loading/index.md)&gt;<br>Provider for composition location interface |
| [mobileCardPlaceHolderLarge](mobile-card-place-holder-large.md) | [JVM]<br>val [mobileCardPlaceHolderLarge](mobile-card-place-holder-large.md): () -&gt; Unit |
| [mobileCardPlaceHolderMedium](mobile-card-place-holder-medium.md) | [JVM]<br>val [mobileCardPlaceHolderMedium](mobile-card-place-holder-medium.md): () -&gt; Unit |
| [mobileCardPlaceHolderSmall](mobile-card-place-holder-small.md) | [JVM]<br>val [mobileCardPlaceHolderSmall](mobile-card-place-holder-small.md): () -&gt; Unit |
| [objectCardPlaceHolder](object-card-place-holder.md) | [JVM]<br>val [objectCardPlaceHolder](object-card-place-holder.md): () -&gt; Unit<br>This property gives a closure formed ObjectCardPlaceHolder |
| [objectCellPlaceHolder](object-cell-place-holder.md) | [JVM]<br>val [objectCellPlaceHolder](object-cell-place-holder.md): () -&gt; Unit<br>This property gives a closure formed ObjectCardPlaceHolder |
| [objectHeaderPlaceHolder](object-header-place-holder.md) | [JVM]<br>val [objectHeaderPlaceHolder](object-header-place-holder.md): () -&gt; Unit<br>This property gives a closure formed ObjectHeaderPlaceHolder |
