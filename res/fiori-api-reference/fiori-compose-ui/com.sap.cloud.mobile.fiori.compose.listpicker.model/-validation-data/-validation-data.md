//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ValidationData](index.md)/[ValidationData](-validation-data.md)

# ValidationData

[JVM]\
constructor(enabled: Boolean = false, isError: Boolean = false, isSuccess: Boolean = false, message: CharSequence? = null, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = if (isError || isSuccess) {
        FioriIcon(
            resId = if (isError) {
                R.drawable.ic_sap_icon_status_circle_outlined
            } else {
                R.drawable.ic_sap_icon_accept
            }
        )
    } else {
        null
    })

#### Parameters

JVM

| | |
|---|---|
| enabled | whether validation is enabled or not. The default value is false. |
| isError | indicates an error state. The default value is false. |
| isSuccess | indicates a success state. The default value is false. |
| message | the validation message to be displayed. The default text is provided if none is supplied. |
| icon | the icon to be displayed for the error or success states. Default icons are provided if none are supplied. |
