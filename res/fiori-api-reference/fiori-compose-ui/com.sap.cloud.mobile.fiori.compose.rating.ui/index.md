//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.rating.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriRatingColors](-fiori-rating-colors/index.md) | [JVM]<br>interface [FioriRatingColors](-fiori-rating-colors/index.md) |
| [FioriRatingDefaults](-fiori-rating-defaults/index.md) | [JVM]<br>object [FioriRatingDefaults](-fiori-rating-defaults/index.md) |
| [FioriRatingTestTags](-fiori-rating-test-tags/index.md) | [JVM]<br>class [FioriRatingTestTags](-fiori-rating-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriRatingTestTags](-fiori-rating-test-tags/index.md) to represents the test tags for a [FioriRating](-fiori-rating.md). |
| [FioriRatingTestTagsManager](-fiori-rating-test-tags-manager/index.md) | [JVM]<br>class [FioriRatingTestTagsManager](-fiori-rating-test-tags-manager/index.md)(val tags: [FioriRatingTestTags](-fiori-rating-test-tags/index.md) = FioriRatingTestTags.Builder().build())<br>Manages the test tags for the [FioriRating](-fiori-rating.md). |
| [FioriRatingTypographies](-fiori-rating-typographies/index.md) | [JVM]<br>interface [FioriRatingTypographies](-fiori-rating-typographies/index.md) |
| [Rating](-rating/index.md) | [JVM]<br>enum [Rating](-rating/index.md) : Enum&lt;[Rating](-rating/index.md)&gt; <br>Score for the rating control. ONE stands for one filled star , ONE_HALF stands for one filled star on one half-star The rest of the enumeration follow the same rule |
| [RatingIcons](-rating-icons/index.md) | [JVM]<br>class [RatingIcons](-rating-icons/index.md)(val emptyIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_unfavorite), val halfIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_star_half), val filledIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_favorite))<br>Customized icons to be displayed on rating control |

## Functions

| Name | Summary |
|---|---|
| [accentColor](accent-color.md) | [JVM]<br>@Composable<br>fun [accentColor](accent-color.md)(): Color<br>Alternative accent tint for rating icons |
| [FioriRating](-fiori-rating.md) | [JVM]<br>@Composable<br>fun [FioriRating](-fiori-rating.md)(modifier: Modifier = FioriRatingDefaults.defaultRatingModifier(), rating: [Rating](-rating/index.md) = Rating.ZERO, label: String? = null, maxLines: Int = Int.MAX_VALUE, size: TextUnit = FioriRatingDefaults.defaultSize, ratingIcons: [RatingIcons](-rating-icons/index.md) = RatingIcons(), colors: [FioriRatingColors](-fiori-rating-colors/index.md) = FioriRatingDefaults.color(), labelStyle: [FioriRatingTypographies](-fiori-rating-typographies/index.md) = FioriRatingDefaults.typography())<br>@Composable<br>fun [FioriRating](-fiori-rating.md)(modifier: Modifier = FioriRatingDefaults.defaultRatingModifier(), enabled: Boolean = true, editable: Boolean = true, ratingConfiguration: [RatingConfiguration](../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md) = RatingConfiguration.Builder().build(), rating: [Rating](-rating/index.md) = Rating.ZERO, onRatingChanged: ([Rating](-rating/index.md)) -&gt; Unit, colors: [FioriRatingColors](-fiori-rating-colors/index.md) = FioriRatingDefaults.color(), labelStyle: [FioriRatingTypographies](-fiori-rating-typographies/index.md) = FioriRatingDefaults.typography())<br>Rating control to display the score assigned. |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriRatingTestTagsManager](-local-fiori-rating-test-tags-manager.md) | [JVM]<br>val [LocalFioriRatingTestTagsManager](-local-fiori-rating-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriRatingTestTagsManager](-fiori-rating-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriRatingTestTagsManager](-fiori-rating-test-tags-manager/index.md). |
