//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [Action](-action/index.md) | [JVM]<br>data class [Action](-action/index.md)(val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), var onClickWithIndex: (Int?, [CellCommonData](-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, var enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))<br>Represents an action that can be performed within an ObjectCell, defined by an icon and an action. |
| [AttributeIcons](-attribute-icons/index.md) | [JVM]<br>data class [AttributeIcons](-attribute-icons/index.md)(val iconsList: List&lt;[FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)&gt;? = listOf()) : Parcelable<br>A data class representing a list of icons that describe attributes for an ObjectCell. |
| [AttributeType](-attribute-type/index.md) | [JVM]<br>enum [AttributeType](-attribute-type/index.md) : Enum&lt;[AttributeType](-attribute-type/index.md)&gt; |
| [CardIcon](-card-icon/index.md) | [JVM]<br>data class [CardIcon](-card-icon/index.md)(val iconType: [IconType](-icon-type/index.md), val resId: Int? = null, val url: String? = null, val drawable: Drawable? = null, val bitmap: Bitmap? = null, val tint: Color? = null, val contentDescription: String? = &quot;&quot;, val painterBuilder: @Composable() -&gt; Painter? = null) |
| [CellCommonData](-cell-common-data/index.md) | [JVM]<br>interface [CellCommonData](-cell-common-data/index.md) |
| [CellType](-cell-type/index.md) | [JVM]<br>enum [CellType](-cell-type/index.md) : Enum&lt;[CellType](-cell-type/index.md)&gt; |
| [FioriCollectionViewData](-fiori-collection-view-data/index.md) | [JVM]<br>class [FioriCollectionViewData](-fiori-collection-view-data/index.md) |
| [FioriContactCellData](-fiori-contact-cell-data/index.md) | [JVM]<br>data class [FioriContactCellData](-fiori-contact-cell-data/index.md) : [CellCommonData](-cell-common-data/index.md) |
| [FioriObjectCellData](-fiori-object-cell-data/index.md) | [JVM]<br>data class [FioriObjectCellData](-fiori-object-cell-data/index.md) : [CellCommonData](-cell-common-data/index.md), Parcelable |
| [FioriObjectCellStatusData](-fiori-object-cell-status-data/index.md) | [JVM]<br>data class [FioriObjectCellStatusData](-fiori-object-cell-status-data/index.md)(val label: String? = null, val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val type: [FioriObjectCellStatusType](-fiori-object-cell-status-type/index.md) = FioriObjectCellStatusType.Neutral, val isIconAtStart: Boolean = true) : Parcelable<br>Data content of [FioriObjectCellData](-fiori-object-cell-data/index.md) status. |
| [FioriObjectCellStatusType](-fiori-object-cell-status-type/index.md) | [JVM]<br>enum [FioriObjectCellStatusType](-fiori-object-cell-status-type/index.md) : Enum&lt;[FioriObjectCellStatusType](-fiori-object-cell-status-type/index.md)&gt; <br>Represents the ObjectCell status type: Neutral, Positive, Critical, or Negative. |
| [FioriStatusInfoLabelDataInOC](-fiori-status-info-label-data-in-o-c/index.md) | [JVM]<br>data class [FioriStatusInfoLabelDataInOC](-fiori-status-info-label-data-in-o-c/index.md)(val items: List&lt;[FioriLabelItemData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md)&gt;, val hasSeparator: Boolean = false, val separator: String? = null)<br>A data class representing the status information labels within an ObjectCell. It can display labels either in a row or column format, with optional separators in the row format. |
| [FooterButton](-footer-button/index.md) | [JVM]<br>class [FooterButton](-footer-button/index.md)(val label: String, val onClick: () -&gt; Unit) |
| [IconStackElement](-icon-stack-element/index.md) | [JVM]<br>data class [IconStackElement](-icon-stack-element/index.md)(val iconType: [IconStackType](-icon-stack-type/index.md), val text: String? = null, val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null) : Parcelable<br>Represents an element in a stack of icons. This can either be a text element or an icon element. |
| [IconStackType](-icon-stack-type/index.md) | [JVM]<br>enum [IconStackType](-icon-stack-type/index.md) : Enum&lt;[IconStackType](-icon-stack-type/index.md)&gt; <br>Enum for Icon Stack type |
| [IconType](-icon-type/index.md) | [JVM]<br>enum [IconType](-icon-type/index.md) : Enum&lt;[IconType](-icon-type/index.md)&gt; |
| [LabelButton](-label-button/index.md) | [JVM]<br>data class [LabelButton](-label-button/index.md)(val label: String, var onClickWithIndex: (Int?, [CellCommonData](-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, var semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, var enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))<br>Represents a button with a label that can trigger an action within an ObjectCell. |
| [MenuItem](-menu-item/index.md) | [JVM]<br>data class [MenuItem](-menu-item/index.md)(val text: String, val textColor: Color? = null, val icon: [CardIcon](-card-icon/index.md)? = null, val action: () -&gt; Unit, val enabled: Boolean = true) |
| [ObjectCellProgressData](-object-cell-progress-data/index.md) | [JVM]<br>data class [ObjectCellProgressData](-object-cell-progress-data/index.md)(var progress: MutableState&lt;Float&gt;? = null, var progressType: MutableState&lt;[ProgressType](-progress-type/index.md)&gt;? = null, var isIndeterminate: MutableState&lt;Boolean&gt;? = null, var progressDescription: MutableState&lt;String&gt;? = null, var isInProgress: MutableState&lt;Boolean&gt;? = null, var progressState: MutableState&lt;[FioriProgressIndicatorState.ProgressState](../com.sap.cloud.mobile.fiori.compose.progressindicator/-fiori-progress-indicator-state/-progress-state/index.md)&gt; = mutableStateOf(FioriProgressIndicatorState.ProgressState.STATE_INDETERMINATE))<br>Progress data for ObjectCell |
| [ProgressType](-progress-type/index.md) | [JVM]<br>enum [ProgressType](-progress-type/index.md) : Enum&lt;[ProgressType](-progress-type/index.md)&gt; |
| [RatingElement](-rating-element/index.md) | [JVM]<br>data class [RatingElement](-rating-element/index.md)(val label: String? = null, val ratingIcons: [RatingIcons](../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating-icons/index.md) = RatingIcons(), val rating: [Rating](../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md) = Rating.ZERO, val editable: Boolean = false, val ratingConfiguration: [RatingConfiguration](../com.sap.cloud.mobile.fiori.compose.rating.model/-rating-configuration/index.md)? = null, var onRatingChanged: ([Rating](../com.sap.cloud.mobile.fiori.compose.rating.ui/-rating/index.md)) -&gt; Unit = { _ -&gt; }) : Parcelable<br>Represents an element in a rating component, containing a label and a set of rating icons. |
| [SharedData](-shared-data/index.md) | [JVM]<br>class [SharedData](-shared-data/index.md) |

## Functions

| Name | Summary |
|---|---|
| [rememberObjectCellProgressData](remember-object-cell-progress-data.md) | [JVM]<br>@Composable<br>fun [rememberObjectCellProgressData](remember-object-cell-progress-data.md)(v: [ObjectCellProgressData](-object-cell-progress-data/index.md), progressType: [ProgressType](-progress-type/index.md) = ProgressType.CIRCULAR): [ObjectCellProgressData](-object-cell-progress-data/index.md)<br>Remember the ObjectCellProgressData. This function should be called from composable to make the remember work for recompose |

## Properties

| Name | Summary |
|---|---|
| [sharedData](shared-data.md) | [JVM]<br>val [sharedData](shared-data.md): [SharedData](-shared-data/index.md) |
