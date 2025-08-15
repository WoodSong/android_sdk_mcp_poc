//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.model](../index.md)/[FioriTextFieldIcon](index.md)/[FioriTextFieldIcon](-fiori-text-field-icon.md)

# FioriTextFieldIcon

[JVM]\
constructor(data: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), checked: Boolean = false, onValueChange: (Boolean) -&gt; Unit)

Construct the trailing icon data with image resource id for the fiori text field

With this constructor, the icon was be used as a toggle button

#### Parameters

JVM

| | |
|---|---|
| data | trailing icon data. |
| checked | represents the checked state when the icon was used as toggle button |
| onValueChange | the value change event for the checked state. |

[JVM]\
constructor(data: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), onClick: () -&gt; Unit? = null)

#### Parameters

JVM

| | |
|---|---|
| data | icon data. |
| onClick | an optional click event for the icon. |
