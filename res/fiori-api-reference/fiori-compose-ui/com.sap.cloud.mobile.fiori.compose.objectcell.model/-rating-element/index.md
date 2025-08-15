//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[RatingElement](index.md)

# RatingElement

data class [RatingElement](index.md)(val label: String? = null, val ratingIcons: [RatingIcons](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating-icons/index.md) = RatingIcons(), val rating: [Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md) = Rating.ZERO, val editable: Boolean = false, val ratingConfiguration: [RatingConfiguration](../../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md)? = null, var onRatingChanged: ([Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md)) -&gt; Unit = { _ -&gt; }) : Parcelable

Represents an element in a rating component, containing a label and a set of rating icons.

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

## Constructors

| | |
|---|---|
| [RatingElement](-rating-element.md) | [JVM]<br>constructor(label: String? = null, ratingIcons: [RatingIcons](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating-icons/index.md) = RatingIcons(), rating: [Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md) = Rating.ZERO, editable: Boolean = false, ratingConfiguration: [RatingConfiguration](../../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md)? = null, onRatingChanged: ([Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md)) -&gt; Unit = { _ -&gt; }) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [editable](editable.md) | [JVM]<br>val [editable](editable.md): Boolean = false |
| [label](label.md) | [JVM]<br>val [label](label.md): String? = null |
| [onRatingChanged](on-rating-changed.md) | [JVM]<br>var [onRatingChanged](on-rating-changed.md): ([Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md)) -&gt; Unit |
| [rating](rating.md) | [JVM]<br>val [rating](rating.md): [Rating](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md) |
| [ratingConfiguration](rating-configuration.md) | [JVM]<br>val [ratingConfiguration](rating-configuration.md): [RatingConfiguration](../../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md)? = null |
| [ratingIcons](rating-icons.md) | [JVM]<br>val [ratingIcons](rating-icons.md): [RatingIcons](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating-icons/index.md) |
