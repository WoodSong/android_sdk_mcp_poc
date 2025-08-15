//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentItem](index.md)

# FioriAttachmentItem

open class [FioriAttachmentItem](index.md) : Parcelable

the model class was used by [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) to present an attachment.

The attachment item will be displayed in list or grid view mode in [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) with pre-defined style. However, the attachment item can be customized by providing the primaryInfo, secondaryInfo, annotatedSecondaryInfo and tertiaryInfo.

By default, the 'displayName' of [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md), as the primary information, will be will always be displayed in a text box that spans a maximum of two lines.

The optional secondary and tertiary information will be displayed if is not empty. To customize the maximum number of lines for the secondary information in list layout, see [FioriAttachmentDefaults.styles](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-defaults/styles.md). To set the 'subheadlineDisplayLineMaxNumber' property when initialize the 'listItemObjectCellStyles' by [FioriObjectCellDefaults.styles](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-defaults/styles.md) Additional, for grid layout, the maximum number of lines for the secondary and tertiary information can be set by 'gridItemSecondaryInfoMaxLines' and 'gridItemTertiaryInfoMaxLines' parameter of method [FioriAttachmentDefaults.styles](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-defaults/styles.md).

The 'deleteIcon' was used to customized the delete icon for an individual item. By default, the delete icon specified in 'deleteActionIcon' by [FioriAttachmentDefaults.styles](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-defaults/styles.md) will be used for all attachments.

#### Parameters

JVM

| | |
|---|---|
| id | string UUID for this item |
| uri | uri of the attached resources |
| file | a concrete model class of [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md) which should provide the information for a file resources. E,g, the name, size, date for a file. Here is default concrete class. See [DefaultFioriAttachmentItemFile](../-default-fiori-attachment-item-file/index.md) |
| primaryInfo | the primary information for an attachment item will always be displayed, whether in list or grid view mode. |
| secondaryInfo | the optional secondary information will be displayed if is not empty for an attachment item in list or gird view mode. It will be ignored if [annotatedSecondaryInfo](annotated-secondary-info.md) is not null and displayed. |
| tertiaryInfo | the optional tertiary information will be displayed if is not empty for an attachment item in list or gird view mode. |
| displayLoadingIndicator | this will be utilized to control the visibility of the loading indicator for an attachment item in the list view mode. |
| annotatedSecondaryInfo | the optional secondary information provided with [FioriAttachmentItemAnnotationInfo](../-fiori-attachment-item-annotation-info/index.md). |
| enableDeleteAction | this will be used to control the activation of the delete button for an attachment item in the list view mode. |
| deleteIcon | the optional icon for the delete button for an attachment item in the list edit mode. |

## Constructors

| | |
|---|---|
| [FioriAttachmentItem](-fiori-attachment-item.md) | [JVM]<br>constructor(id: String = UUID.randomUUID().toString(), file: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md), thumbnailHandler: [FioriAttachmentItemThumbnailHandler](../-fiori-attachment-item-thumbnail-handler/index.md) = DefaultFioriAttachmentItemThumbnailHandler(), primaryInfo: String = file.displayName(), secondaryInfo: String? = null, tertiaryInfo: String? = null, displayLoadingIndicator: Boolean = false, annotatedSecondaryInfo: [FioriAttachmentItemAnnotationInfo](../-fiori-attachment-item-annotation-info/index.md)? = null, enableDeleteAction: Boolean = true, deleteIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null)constructor(uri: Uri, id: String = UUID.randomUUID().toString()) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [getFileName](get-file-name.md) | [JVM]<br>fun [~~getFileName~~](get-file-name.md)(context: Context, withExtension: Boolean = true): String<br>Get the file name of the attachment item |
| [getMimeType](get-mime-type.md) | [JVM]<br>fun [~~getMimeType~~](get-mime-type.md)(context: Context): String?<br>Gets the mimetype of the attachment item |
| [getThumbnailIcon](get-thumbnail-icon.md) | [JVM]<br>@Composable<br>open fun [~~getThumbnailIcon~~](get-thumbnail-icon.md)(context: Context): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)?<br>Gets the icon for attachment item's thumbnail presented in [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) |
| [getThumbnailIconContentDescription](get-thumbnail-icon-content-description.md) | [JVM]<br>@Composable<br>open fun [~~getThumbnailIconContentDescription~~](get-thumbnail-icon-content-description.md)(context: Context): String<br>Gets the content description of the icon for attachment item's thumbnail presented in [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) |
| [scaleGridThumbnailIcon](scale-grid-thumbnail-icon.md) | [JVM]<br>open fun [~~scaleGridThumbnailIcon~~](scale-grid-thumbnail-icon.md)(context: Context): Boolean<br>If using a box to wrapping the attachment item thumbnail icon with good display size in grid layout. |
| [updateDisplayLoadingIndicator](update-display-loading-indicator.md) | [JVM]<br>fun [updateDisplayLoadingIndicator](update-display-loading-indicator.md)(displayLoadingIndicator: Boolean)<br>Update the display state of the loading indicator for the attachment item |
| [updateEnableDeleteAction](update-enable-delete-action.md) | [JVM]<br>fun [updateEnableDeleteAction](update-enable-delete-action.md)(enable: Boolean)<br>Update the enable delete button's state to enable to disable it |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [annotatedSecondaryInfo](annotated-secondary-info.md) | [JVM]<br>var [annotatedSecondaryInfo](annotated-secondary-info.md): [FioriAttachmentItemAnnotationInfo](../-fiori-attachment-item-annotation-info/index.md)? |
| [deleteIcon](delete-icon.md) | [JVM]<br>var [deleteIcon](delete-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? |
| [file](file.md) | [JVM]<br>val [file](file.md): [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md) |
| [id](id.md) | [JVM]<br>val [id](id.md): String |
| [primaryInfo](primary-info.md) | [JVM]<br>var [primaryInfo](primary-info.md): String |
| [secondaryInfo](secondary-info.md) | [JVM]<br>var [secondaryInfo](secondary-info.md): String? |
| [tertiaryInfo](tertiary-info.md) | [JVM]<br>var [tertiaryInfo](tertiary-info.md): String? |
| [thumbnailHandler](thumbnail-handler.md) | [JVM]<br>val [thumbnailHandler](thumbnail-handler.md): [FioriAttachmentItemThumbnailHandler](../-fiori-attachment-item-thumbnail-handler/index.md) |
| [uri](uri.md) | [JVM]<br>val [uri](uri.md): Uri |
