//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.ui](../index.md)/[FioriStepperTestTags](index.md)

# FioriStepperTestTags

[JVM]\
class [FioriStepperTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

Represents test tags for Fiori Stepper components.

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriStepperTestTags](index.md)&gt; <br>Builder for [FioriStepperTestTags](index.md) |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [errorIconTag](error-icon-tag.md) | [JVM]<br>val [errorIconTag](error-icon-tag.md): String<br>the test tag for a Icon component that represents the error icon. The default value is [TAG_ERROR_ICON](-companion/-t-a-g_-e-r-r-o-r_-i-c-o-n.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [textFieldTags](text-field-tags.md) | [JVM]<br>val [textFieldTags](text-field-tags.md): [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md)<br>a [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md) used for the embedded fiori text field .See [FioriTextFieldDefaults.styles](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-defaults/styles.md). The The default identifier was [ID_STEPPER_TEXT_FIELD](-companion/-i-d_-s-t-e-p-p-e-r_-t-e-x-t_-f-i-e-l-d.md) for this [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md) |
