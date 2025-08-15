//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentItemAnnotationInfo](index.md)

# FioriAttachmentItemAnnotationInfo

data class [FioriAttachmentItemAnnotationInfo](index.md)(val annotatedString: AnnotatedString, var displayOnlyInEditMode: Boolean = true, var displayInViewListLayout: Boolean = false, var displayInViewGridLayout: Boolean = false) : Parcelable

The model class was used by [FioriAttachmentItem](../-fiori-attachment-item/index.md) to present the information with the AnnotatedString.

It give you the chance to customize the information of [FioriAttachmentItem](../-fiori-attachment-item/index.md) with the AnnotatedString in edit mode or list and grid view layout.

By default, the provided annotated string will be displayed in edit mode only. If you want to display it in view mode with list or grid layout, you can set the [displayOnlyInEditMode](display-only-in-edit-mode.md) to false and set the [displayInViewListLayout](display-in-view-list-layout.md) or [displayInViewGridLayout](display-in-view-grid-layout.md) to true.

#### Parameters

JVM

| | |
|---|---|
| annotatedString | the annotated string for the information |
| displayOnlyInEditMode | the flag to control the display of the annotated string in edit mode. |
| displayInViewListLayout | the flag to control the display of the annotated string in list view layout. It will be ignored if [displayOnlyInEditMode](display-only-in-edit-mode.md) is true |
| displayInViewGridLayout | the flag to control the display of the annotated string in grid view layout. It will be ignored if [displayOnlyInEditMode](display-only-in-edit-mode.md) is true |

## Constructors

| | |
|---|---|
| [FioriAttachmentItemAnnotationInfo](-fiori-attachment-item-annotation-info.md) | [JVM]<br>constructor(annotatedString: AnnotatedString, displayOnlyInEditMode: Boolean = true, displayInViewListLayout: Boolean = false, displayInViewGridLayout: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [annotatedString](annotated-string.md) | [JVM]<br>val [annotatedString](annotated-string.md): AnnotatedString |
| [displayInViewGridLayout](display-in-view-grid-layout.md) | [JVM]<br>var [displayInViewGridLayout](display-in-view-grid-layout.md): Boolean |
| [displayInViewListLayout](display-in-view-list-layout.md) | [JVM]<br>var [displayInViewListLayout](display-in-view-list-layout.md): Boolean |
| [displayOnlyInEditMode](display-only-in-edit-mode.md) | [JVM]<br>var [displayOnlyInEditMode](display-only-in-edit-mode.md): Boolean |
