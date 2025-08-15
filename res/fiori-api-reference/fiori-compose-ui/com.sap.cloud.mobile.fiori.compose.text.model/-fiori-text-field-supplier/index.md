//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.model](../index.md)/[FioriTextFieldSupplier](index.md)

# FioriTextFieldSupplier

data class [FioriTextFieldSupplier](index.md)(var errorTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, var cancelTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, var passwordVisibilityTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, var passwordVisibilityOffTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, var helperText: @Composable() -&gt; Unit? = null)

Data class that supplies the content for fiori text field with custom data from application.

#### Parameters

JVM

| | |
|---|---|
| errorTrailingIcon | the optional [FioriTextFieldIcon](../-fiori-text-field-icon/index.md) pointing to a image which present the error state in the text field. Only the resId and bmp was used for customization |
| cancelTrailingIcon | the optional [FioriTextFieldIcon](../-fiori-text-field-icon/index.md) pointing to the image which can be used to clear the input inside the text field. Only the resId, bmp and imageDesc was used for customization |
| passwordVisibilityTrailingIcon | the optional [FioriTextFieldIcon](../-fiori-text-field-icon/index.md) pointing to the image presented in password text field and to make password was visible as plain text by click event. Only the resId, bmp and imageDesc was used for customization |
| passwordVisibilityOffTrailingIcon | the optional [FioriTextFieldIcon](../-fiori-text-field-icon/index.md) pointing to the image presented in password text field and to make password was visible as cypher text by click event. Only the resId, bmp and imageDesc was used for customization |
| helperText | the optional composable helper text to be displayed |

## Constructors

| | |
|---|---|
| [FioriTextFieldSupplier](-fiori-text-field-supplier.md) | [JVM]<br>constructor(errorTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, cancelTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, passwordVisibilityTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, passwordVisibilityOffTrailingIcon: [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? = null, helperText: @Composable() -&gt; Unit? = null) |

## Properties

| Name | Summary |
|---|---|
| [cancelTrailingIcon](cancel-trailing-icon.md) | [JVM]<br>var [cancelTrailingIcon](cancel-trailing-icon.md): [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? |
| [errorTrailingIcon](error-trailing-icon.md) | [JVM]<br>var [errorTrailingIcon](error-trailing-icon.md): [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? |
| [helperText](helper-text.md) | [JVM]<br>var [helperText](helper-text.md): @Composable() -&gt; Unit? |
| [passwordVisibilityOffTrailingIcon](password-visibility-off-trailing-icon.md) | [JVM]<br>var [passwordVisibilityOffTrailingIcon](password-visibility-off-trailing-icon.md): [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? |
| [passwordVisibilityTrailingIcon](password-visibility-trailing-icon.md) | [JVM]<br>var [passwordVisibilityTrailingIcon](password-visibility-trailing-icon.md): [FioriTextFieldIcon](../-fiori-text-field-icon/index.md)? |
