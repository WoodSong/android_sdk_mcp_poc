//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.ui](index.md)/[FioriObjectHeader](-fiori-object-header.md)

# FioriObjectHeader

[JVM]\

@Composable

fun [FioriObjectHeader](-fiori-object-header.md)(modifier: Modifier = Modifier, primaryPage: [FioriObjectHeaderData](../com.sap.cloud.mobile.fiori.compose.objectheader.model/-fiori-object-header-data/index.md), detailPage: @Composable() -&gt; Unit? = null, statusLayout: [FioriObjectHeaderStatusLayout](../com.sap.cloud.mobile.fiori.compose.objectheader.model/-fiori-object-header-status-layout/index.md) = FioriObjectHeaderStatusLayout.Inline, tagShape: Shape = RoundedCornerShape(TAG_CORNER_SIZE), colors: [FioriObjectHeaderColors](-fiori-object-header-colors/index.md) = FioriObjectHeaderDefaults.colors(), textStyles: [FioriObjectHeaderTextStyles](-fiori-object-header-text-styles/index.md) = FioriObjectHeaderDefaults.textStyles(), styles: [FioriObjectHeaderStyles](-fiori-object-header-styles/index.md) = FioriObjectHeaderDefaults.styles(), maxTagNum: Int = 3)

The object header provides a quick view of the most important or most frequently-used information about one instance of an object. It is visually separated from the content area below. As the object header provides the first glimpse of the object on the screen, the information it contains should be clear and concise.

**Structure**

The object header contains one or two pages. The primary page is comprised of several pieces of information about the object:

- 
   Detail Image: An image helps the user to visually identify the object.
- 
   Title: The object name and title provide key information and are always required.
- 
   Subtitle: A subtitle that provides key information of the object.
- 
   Tags: A flow row contains several tags. The tags row will wrap its content if the tags exceed the maximum width of the space.
- 
   Accessory: The accessory information on the top right corner that contains an KPI and a label.
- 
   Status / SubStatus: The status and sub-status label/icon demonstrates the current status of the object. There are 4 types of status, each with a unique color displayed: Neutral, Positive, Critical, Negative. See [FioriObjectHeaderStatusType](../com.sap.cloud.mobile.fiori.compose.objectheader.model/-fiori-object-header-status-type/index.md).
- 
   LabelItems: Short text of relevant attributes. The LabelItems will be displayed in flow rows, separated by a middle dot (·).
- 
   Description: A paragraph to describe the object in details. The paragraph should only be used when it provides the user with valuable information.

The secondary page is detail page, where you can put a customized composable UI, like chart or diagram.

The [FioriObjectHeaderTestTags](-fiori-object-header-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to apply to this ObjectHeader. |
| primaryPage | The content of first page in this ObjectHeader. See [FioriObjectHeaderData](../com.sap.cloud.mobile.fiori.compose.objectheader.model/-fiori-object-header-data/index.md). |
| detailPage | A composable of second page in this ObjectHeader. |
| statusLayout | Specify the Status & SubStatus layout. See [FioriObjectHeaderStatusLayout](../com.sap.cloud.mobile.fiori.compose.objectheader.model/-fiori-object-header-status-layout/index.md). |
| tagShape | the shape of tags. |
| colors | Customized colors used in parts of this ObjectHeader. Use [FioriObjectHeaderDefaults.colors](-fiori-object-header-defaults/colors.md) to create customized colors. |
| textStyles | Customized text styles used in parts of this ObjectHeader. Use [FioriObjectHeaderDefaults.textStyles](-fiori-object-header-defaults/text-styles.md) to create customized text styles. |
| styles | Customized styles used in parts of this ObjectHeader. Use [FioriObjectHeaderDefaults.styles](-fiori-object-header-defaults/styles.md) to create customized styles. |
| maxTagNum | the maximum number of tags. By default shows 3 tags on the object header. |
