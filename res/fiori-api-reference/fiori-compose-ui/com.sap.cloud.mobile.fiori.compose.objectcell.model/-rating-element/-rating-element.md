//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[RatingElement](index.md)/[RatingElement](-rating-element.md)

# RatingElement

[JVM]\
constructor(label: String? = null, ratingIcons: [RatingIcons](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating-icons/index.md) = RatingIcons(), rating: [Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md) = Rating.ZERO, editable: Boolean = false, ratingConfiguration: [RatingConfiguration](../../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md)? = null, onRatingChanged: ([Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md)) -&gt; Unit = { _ -&gt; })

#### Parameters

JVM

| | |
|---|---|
| label | the text label associated with the rating. |
| ratingIcons | the icons used for displaying the rating, default is an empty [RatingIcons](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating-icons/index.md). |
| rating | the current rating value, default is [Rating.ZERO](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/-z-e-r-o/index.md). |
| editable | indicates whether the rating can be edited, default is false. |
| ratingConfiguration | rating configuration of Rating |
| onRatingChanged | rating change |
