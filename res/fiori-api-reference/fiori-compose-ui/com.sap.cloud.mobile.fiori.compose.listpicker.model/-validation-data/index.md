//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ValidationData](index.md)

# ValidationData

data class [ValidationData](index.md)(val enabled: Boolean = false, val isError: Boolean = false, val isSuccess: Boolean = false, val message: CharSequence? = null, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = if (isError || isSuccess) {
        FioriIcon(
            resId = if (isError) {
                R.drawable.ic_sap_icon_status_circle_outlined
            } else {
                R.drawable.ic_sap_icon_accept
            }
        )
    } else {
        null
    }) : Parcelable

Data class for the List Picker validation.

#### Parameters

JVM

| | |
|---|---|
| enabled | whether validation is enabled or not. The default value is false. |
| isError | indicates an error state. The default value is false. |
| isSuccess | indicates a success state. The default value is false. |
| message | the validation message to be displayed. The default text is provided if none is supplied. |
| icon | the icon to be displayed for the error or success states. Default icons are provided if none are supplied. |

## Constructors

| | |
|---|---|
| [ValidationData](-validation-data.md) | [JVM]<br>constructor(enabled: Boolean = false, isError: Boolean = false, isSuccess: Boolean = false, message: CharSequence? = null, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = if (isError || isSuccess) {         FioriIcon(             resId = if (isError) {                 R.drawable.ic_sap_icon_status_circle_outlined             } else {                 R.drawable.ic_sap_icon_accept             }         )     } else {         null     }) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = false |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? |
| [isError](is-error.md) | [JVM]<br>val [isError](is-error.md): Boolean = false |
| [isSuccess](is-success.md) | [JVM]<br>val [isSuccess](is-success.md): Boolean = false |
| [message](message.md) | [JVM]<br>val [message](message.md): CharSequence? = null |
