//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentItem](index.md)/[FioriAttachmentItem](-fiori-attachment-item.md)

# FioriAttachmentItem

[JVM]\
constructor(id: String = UUID.randomUUID().toString(), file: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md), thumbnailHandler: [FioriAttachmentItemThumbnailHandler](../-fiori-attachment-item-thumbnail-handler/index.md) = DefaultFioriAttachmentItemThumbnailHandler(), primaryInfo: String = file.displayName(), secondaryInfo: String? = null, tertiaryInfo: String? = null, displayLoadingIndicator: Boolean = false, annotatedSecondaryInfo: [FioriAttachmentItemAnnotationInfo](../-fiori-attachment-item-annotation-info/index.md)? = null, enableDeleteAction: Boolean = true, deleteIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null)

[JVM]\
constructor(uri: Uri, id: String = UUID.randomUUID().toString())

---

### Deprecated

Use overload with file, thumbnailHandler, primaryInfo, secondaryInfo, tertiaryInfo and displayLoadingIndicator parameters

---
