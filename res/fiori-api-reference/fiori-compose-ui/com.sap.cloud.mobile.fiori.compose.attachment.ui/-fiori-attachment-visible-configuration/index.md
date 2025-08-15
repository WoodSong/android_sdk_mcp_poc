//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentVisibleConfiguration](index.md)

# FioriAttachmentVisibleConfiguration

data class [FioriAttachmentVisibleConfiguration](index.md)(var visibleCount: Int, var expandLabel: String? = null, var collapseLabel: String? = null, var onButtonClicked: () -&gt; Unit? = null)

Data model class for visible configuration of attachments for the [FioriAttachment](../-fiori-attachment.md).

Initialize a data of [FioriAttachmentVisibleConfiguration](index.md) with 'visibleCount' to control the visible attachment items for [FioriAttachment](../-fiori-attachment.md).

All attachments will be displayed if there is no configuration for the [FioriAttachment](../-fiori-attachment.md). However, you can initialize the configuration with the count of visible attachments and set it to [FioriAttachment](../-fiori-attachment.md) by property 'visibleConfiguration'. The control will show the specified number of items.

Additionally, a button labeled 'See All ($Count)' by default will appear at the bottom of the attachment control when the number of attachments exceeds the specified visible count. Clicking this button will expand the list or grid to display all attachments. Simultaneously, the button label will change to 'Show Less', which can be used to collapse the list or grid.

However, it is allowed to override the default behavior by setting the 'expandLabel', 'collapseLabel' properties and 'onButtonClicked' callback. E,g, you might can set 'expandLabel' as 'Show All' and popup a dialog in 'onButtonClicked' to show all attach

#### Parameters

JVM

| | |
|---|---|
| visibleCount | indicates the number of items to be displayed. |
| expandLabel | optional label for the button which was displayed at the bottom of control. |
| collapseLabel |
| onButtonClicked | optional callback when the button was clicked. You should implement the callback to handle the your logic. |

## Constructors

| | |
|---|---|
| [FioriAttachmentVisibleConfiguration](-fiori-attachment-visible-configuration.md) | [JVM]<br>constructor(visibleCount: Int, expandLabel: String? = null, collapseLabel: String? = null, onButtonClicked: () -&gt; Unit? = null) |

## Properties

| Name | Summary |
|---|---|
| [collapseLabel](collapse-label.md) | [JVM]<br>var [collapseLabel](collapse-label.md): String? |
| [expandLabel](expand-label.md) | [JVM]<br>var [expandLabel](expand-label.md): String? |
| [onButtonClicked](on-button-clicked.md) | [JVM]<br>var [onButtonClicked](on-button-clicked.md): () -&gt; Unit? |
| [visibleCount](visible-count.md) | [JVM]<br>var [visibleCount](visible-count.md): Int |
