//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.rating.ui](index.md)/[FioriRating](-fiori-rating.md)

# FioriRating

[JVM]\

@Composable

fun [FioriRating](-fiori-rating.md)(modifier: Modifier = FioriRatingDefaults.defaultRatingModifier(), enabled: Boolean = true, editable: Boolean = true, ratingConfiguration: [RatingConfiguration](../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md) = RatingConfiguration.Builder().build(), rating: [Rating](-rating/index.md) = Rating.ZERO, onRatingChanged: ([Rating](-rating/index.md)) -&gt; Unit, colors: [FioriRatingColors](-fiori-rating-colors/index.md) = FioriRatingDefaults.color(), labelStyle: [FioriRatingTypographies](-fiori-rating-typographies/index.md) = FioriRatingDefaults.typography())

Rating control to display the score assigned.

The [FioriRatingTestTags](-fiori-rating-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| |
|---|
| modifier |
| enabled | Enable or disable the rating control |
| editable | Enable or disable the rating control to be editable |
| ratingConfiguration | Configuration for the rating control |
| rating | The rating score to be displayed |
| onRatingChanged | Callback to be invoked when the rating is changed |
| colors | Colors to be applied to the control |
| labelStyle | Typography to be applied to the label of the control |

[JVM]\

@Composable

fun [FioriRating](-fiori-rating.md)(modifier: Modifier = FioriRatingDefaults.defaultRatingModifier(), rating: [Rating](-rating/index.md) = Rating.ZERO, label: String? = null, maxLines: Int = Int.MAX_VALUE, size: TextUnit = FioriRatingDefaults.defaultSize, ratingIcons: [RatingIcons](-rating-icons/index.md) = RatingIcons(), colors: [FioriRatingColors](-fiori-rating-colors/index.md) = FioriRatingDefaults.color(), labelStyle: [FioriRatingTypographies](-fiori-rating-typographies/index.md) = FioriRatingDefaults.typography())

Rating control to display the score assigned.

The [FioriRatingTestTags](-fiori-rating-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| |
|---|
| modifier |
| rating | The rating score to be displayed |
| label | The label to be displayed at the end of the control |
| maxLines | Number of max lines to be broken into of the rating control along with the label. |
| size | The size of the rating control and the font of the label. |
| ratingIcons | Icons to be displayed on rating control |
| colors | Colors to be applied to the control |
| labelStyle | Typography to be applied to the label of the control |
