//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ExitDialogData](index.md)

# ExitDialogData

data class [ExitDialogData](index.md)(val showDialog: Boolean = true, val title: CharSequence? = null, val message: CharSequence? = null, val confirmButtonText: CharSequence? = null, val dismissButtonText: CharSequence? = null) : Parcelable

Data class for the Exit dialog.

#### Parameters

JVM

| | |
|---|---|
| showDialog | whether to show the Exit dialog or not. The default value is true. |
| title | the title of the Exit dialog. The default text is provided if none is supplied. |
| message | the message of the Exit dialog. The default text is provided if none is supplied. |
| confirmButtonText | the text of the Confirm button of the Exit dialog. The default text is provided if none is supplied. |
| dismissButtonText | the text of the dismiss button of the exit dialog. Default text is provided if none is supplied |

## Constructors

| | |
|---|---|
| [ExitDialogData](-exit-dialog-data.md) | [JVM]<br>constructor(showDialog: Boolean = true, title: CharSequence? = null, message: CharSequence? = null, confirmButtonText: CharSequence? = null, dismissButtonText: CharSequence? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [confirmButtonText](confirm-button-text.md) | [JVM]<br>val [confirmButtonText](confirm-button-text.md): CharSequence? = null |
| [dismissButtonText](dismiss-button-text.md) | [JVM]<br>val [dismissButtonText](dismiss-button-text.md): CharSequence? = null |
| [message](message.md) | [JVM]<br>val [message](message.md): CharSequence? = null |
| [showDialog](show-dialog.md) | [JVM]<br>val [showDialog](show-dialog.md): Boolean = true |
| [title](title.md) | [JVM]<br>val [title](title.md): CharSequence? = null |
