# Button

The Fiori Compose UI provides several Button controls that use the Fiori Horizon theme, including Filled Button, Tonal Button, Text Button, Filled Icon Button, Tonal Icon Button and Standard Icon Button.

Filled Button, Tonal Button, and Text Button display a label on the button and may contain an optional leading or trailing icon.

Filled Icon Button, Tonal Icon Button, and Standard Icon Button display an icon on the button and may contain an optional label at the bottom of the icon.

## In-Place Progress Option

For all types of `FioriButton` instances, if additional options are provided as below, an in-place circular progress indicator will be displayed. For example, for `FioriFilledButton`, the in-place progress option can be enabled by adding the three parameters as shown below:

```kotlin
//Indicates whether the progress is active
inProgress : Boolean = false,
//Text to be displayed during in-place mode
progressContentDescription: String? = null,
//Text to be displayed during in progress mode
inProgressMessage: String? = null,
//Value of the progress between 0f and 1f  
progress: Float? = null,
````

```kotlin
var isInProgressEnabled by remember { mutableStateOf(false) }
var percentageValue by remember { mutableFloatStateOf(.0f) }
FioriFilledButton(
    buttonContent = FioriButtonContent(
        title = "Button",
        icon = FioriIcon(R.drawable.ic_sap_icon_accept),
        displayIconAtStart = false
    ),
    onClick = {},
    inProgress = isInProgressEnabled,
    progressContentDescription = "Downloading in progress",
    inProgressMessage = "Downloading..",
    progress = percentageValue
)
```

## Filled Button

Filled Button has a solid light blue container and `white` font color. Developers can display a label-only Filled Button by calling the `FioriFilledButton` `Composable` function with a title in the `buttonContent` argument:

```kotlin
FioriFilledButton(
    buttonContent = FioriButtonContent(
        title = "Button"
    ),
    onClick = {}
)
```

Label-only Filled Button:

![Label-Only Filled Button](images/button-filled-button-label-only.png)

Filled Button can have an optional leading or trailing icon. The icon is specified using `FioriButtonContent.icon` and the icon position is set by `FioriButtonContent.displayIconAtStart`:

```kotlin
FioriFilledButton(
    buttonContent = FioriButtonContent(
        title = "Button",
        icon = FioriIcon(R.drawable.ic_sap_icon_accept),
        displayIconAtStart = false
    ),
    onClick = {}
)
```

Filled Button with icon:

![Filled Button with icon](images/button-filled-button-icon.png)

## Tonal Button

Tonal Button has a solid light gray container and `black` font color. Developers can display a label-only Tonal Button by calling the `FioriTonalButton` `Composable` function with a title in the `buttonContent` argument:

```kotlin
FioriTonalButton(
    buttonContent = FioriButtonContent(
        title = "Button"
    ),
    onClick = {}
)
```

Label-only Tonal Button:

![Label-only Tonal Button](images/button-tonal-button-label-only.png)

Tonal Button can have an optional leading or trailing icon. The icon is specified using `FioriButtonContent.icon`, and the icon position is set using `FioriButtonContent.displayIconAtStart`:

```kotlin
FioriTonalButton(
    buttonContent = FioriButtonContent(
        title = "Button",
        icon = FioriIcon(R.drawable.ic_sap_icon_accept),
        displayIconAtStart = true
    ),
    onClick = {}
)
```

Tonal Button with icon:

![Tonal Button with Icon](images/button-tonal-button-icon.png)

Tonal Buttons can have a semantic type that defines the default colors of the container and font. There are three semantic types:

* Neutral - The default semantic type, which has a light gray container and the `black` font color.
* Negative - The Negative Tonal Button has a light pink container and the `red` font color.
* Tint - The Tint Tonal Button has a light blue container and the `blue` font color.

Use the `semanticType` argument to display a Tonal Button with semantic type:

```kotlin
FioriTonalButton(
    buttonContent = FioriButtonContent(
        title = "Button",
        icon = FioriIcon(R.drawable.ic_sap_icon_accept)
    ),
    semanticType = FioriButtonSemanticType.Negative,
    onClick = {},
)
```

![Negative Tonal Button](images/button-tonal-button-negative.png)

```kotlin
FioriTonalButton(
    buttonContent = FioriButtonContent(
        title = "Button",
        icon = FioriIcon(R.drawable.ic_sap_icon_accept)
    ),
    semanticType = FioriButtonSemanticType.Tint,
    onClick = {},
)
```

![Tint Tonal Button](images/button-tonal-button-tint.png)

## Text Button

Text Button has a transparent container and light blue font color. Developers can display a label-only Text Button by calling the `FioriTextButton` `Composable` function with a title in the `buttonContent` argument:

```kotlin
FioriTextButton(
    buttonContent = FioriButtonContent(
        title = "Button"
    ),
    onClick = {}
)
```

Label-only Text Button:

![Label-only Text Button](images/button-text-button-label-only.png)

Text Button can have an optional leading or trailing icon. The icon is specified using `FioriButtonContent.icon`, and icon position is set using `FioriButtonContent.displayIconAtStart`:

```kotlin
FioriTextButton(
    buttonContent = FioriButtonContent(
        title = "Button",
        icon = FioriIcon(R.drawable.ic_sap_icon_accept),
        displayIconAtStart = false
    ),
    onClick = {}
)
```

Text Button with icon:

![Text Button with Icon](images/button-text-button-icon.png)

Text Buttons can have a semantic type that defines the default font color. There are three semantic types:

* Tint - The default semantic type, which has the `light blue` font color.
* Neutral - The Neutral Text Button has the `black` font color.
* Negative - The Negative Text Button has the `red` font color.

Use the `semanticType` argument to display a Text Button with semantic type:

```kotlin
FioriTextButton(
    buttonContent = FioriButtonContent(
        title = "Button"
    ),
    semanticType = FioriButtonSemanticType.Negative,
    onClick = {},
)
```

![Negative Text Button](images/button-text-button-negative.png)

```kotlin
FioriTextButton(
    buttonContent = FioriButtonContent(
        title = "Button"
    ),
    semanticType = FioriButtonSemanticType.Neutral,
    onClick = {},
)
```

![Neutral Text Button](images/button-text-button-neutral.png)

## Filled Icon Button

Filled Icon Button has a solid light blue container and white icon color. Developers can display an icon-only Filled Icon Button by calling the `FioriFilledIconButton` `Composable` function with an icon argument:

```kotlin
FioriFilledIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    onClick = {}
)
```

Icon-only Filled Icon Button:

![Icon-only Filled Icon Button](images/button-filled-icon-button-icon-only.png)

Filled Icon Button can have an optional label. The label is specified using the `label` argument:

```kotlin
FioriFilledIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    onClick = {}
)
```

Filled Icon Button with label:

![Filled Icon Button with Label](images/button-filled-icon-button-label.png)

## Tonal Icon Button

Tonal Icon Button has a solid light gray container and `black` icon color. Developers can display an icon-only Tonal Icon Button by calling the `FioriTonalIconButton` `Composable` function with an icon argument:

```kotlin
FioriTonalIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    onClick = {}
)
```

Icon-only Tonal Icon Button:

![Icon-only Tonal Icon Button](images/button-tonal-icon-button-icon-only.png)

Tonal Icon Button can have an optional label. The label is specified using the `label` argument:

```kotlin
FioriTonalIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    onClick = {}
)
```

Tonal Icon Button with label:

![Tonal Icon Button with Label](images/button-tonal-icon-button-label.png)

The Tonal Icon button can have a semantic type that defines the default colors of the container and the icon. There are three semantic types:

* Neutral - The default semantic type, which has a light `gray` container and a `black` icon color.
* Negative - This semantic type has a light `pink` container and a `red` icon color.
* Tint - This semantic type has a light `blue` container and a `blue` icon color.

Use the `semanticType` argument to display a Tonal Icon button of a particular semantic type:

```kotlin
FioriTonalIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    semanticType = FioriButtonSemanticType.Negative,
    onClick = {}
)
```

![Negative Tonal Icon Button](images/button-tonal-icon-button-negative.png)

```kotlin
FioriTonalIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    semanticType = FioriButtonSemanticType.Tint,
    onClick = {}
)
```

![Tint Tonal Icon Button](images/button-tonal-icon-button-tint.png)

## Standard Icon Button

The Standard Icon button has a transparent container and `black` icon color. Developers can display an icon-only Standard Icon button by calling the `FioriStandardIconButton` composable function with an icon argument:

```kotlin
FioriStandardIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    onClick = {}
)
```

Icon-only Standard Icon Button:

![Icon-only Standard Icon Button](images/button-standard-icon-button-icon-only.png)

Standard Icon Button can have an optional label. The label is specified using the `label` argument:

```kotlin
FioriStandardIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    onClick = {}
)
```

Standard Icon Button with label:

![Standard Icon Button with Label](images/button-standard-icon-button-label.png)

The Standard Icon button can have a semantic type that defines the default icon color. There are three semantic types:

* Neutral - The default semantic type, which displays the icon and label in `black`.
* Tint - This semantic type displays the icon and label in `blue`.
* Negative - This semantic type displays the icon and label in `red`.

Use the `semanticType` argument to display a Standard Icon button of a particular semantic type:

```kotlin
FioriStandardIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    semanticType = FioriButtonSemanticType.Negative,
    onClick = {}
)
```

![Negative Standard Icon Button](images/button-standard-icon-button-negative.png)

```kotlin
FioriStandardIconButton(
    icon = FioriIcon(
        resId = R.drawable.ic_sap_icon_accept,
        contentDescription = "icon button"
    ),
    label = "Label",
    semanticType = FioriButtonSemanticType.Tint,
    onClick = {}
)
```

![Tint Standard Icon Button](images/button-standard-icon-button-tint.png)

## Floating Action Button

A Floating Action Button (FAB) is designed for the most common and important action item on a screen. FAB remains fixated on the screen when users scroll through the content.
There are 4 four types of FAB: default FAB, small FAB, large FAB, and extended FAB.
Users can call `FioriFloatActionButton` for the default type, `FioriSmallFloatActionButton` for the small type, `FioriLargeFloatActionButton` for the large type, and `FioriExtendedFloatActionButton` for the extended type.

![default Floating Action Button](images/button-fab-default.png)

Below is an example of how to use the default FAB type, as well as the small and large types, all of which share the same parameters.```

```kotlin
FioriFloatActionButton(
buttonContent = FabButtonItem(
    FioriIcon(resId = R.drawable.ic_sap_icon_email),
    tooltip = "email ",
    expandIcon = FioriIcon(resId = R.drawable.ic_cancel_white_24px),
    description = "email "
),
onSubFabClick = { id, item ->
    showToast(context, "button No   $id clicked ${item.tooltip}")
},
modifier = Modifier
    .align(Alignment.CenterEnd)
    .offset(x = (-16).dp),

onClick = {

    showToast(context = context, "email button clicked")
},
styles = FioriFloatActionButtonDefaults.styles(dragAble = true),
colors = if (fabStyle.value == 1) FioriFloatActionButtonDefaults.primaryColors()
else FioriFloatActionButtonDefaults.secondaryColors()
)
```

Extended Floating Action Button:

![Extended Floating Action Button](images/button-fab-extended.png)

Extended Floating Action Button can have an optional label or an optional icon. Compared to the other 3 types of FAB, extended FAB has an additional parameter `expanded`. FAB will only display the icon when `expanded` is set to false.

```kotlin
FioriExtendedFloatActionButton(
buttonContent = ExtendFabButtonItem(
    icon = FioriIcon(resId = R.drawable.ic_sap_icon_accept),
    label = "Accept",
    tooltip = "Accept",
    description = "Accept"
),
expanded = !expand,
modifier = Modifier
    .align(Alignment.CenterEnd)
    .offset(x = (-16).dp),
colors = if (fabStyle.value == 1) FioriExtendedFloatActionButtonDefaults.primaryColors()
else FioriExtendedFloatActionButtonDefaults.secondaryColors()
)
```

Sub FAB:

![Sub FAB button](images/button-fab-sub.png)

Every FAB type can define its sub-FAB by using the parameter `subFABs`.

```kotlin
FioriFloatActionButton(
buttonContent = FabButtonItem(
    FioriIcon(resId = R.drawable.ic_sap_icon_email),
    tooltip = "email ",
    expandIcon = FioriIcon(resId = R.drawable.ic_cancel_white_24px),
    description = "email "
),
subFABs = listOf(
    FabButtonItem(
        icon = FioriIcon(resId = R.drawable.ic_sap_icon_phone),
        tooltip = "phone",
        description = "phone "
    ),
    FabButtonItem(
        icon = FioriIcon(resId = R.drawable.ic_sap_icon_video),
        tooltip = "video",
        description = "video "
    ),
    FabButtonItem(
        icon = FioriIcon(resId = R.drawable.ic_sap_icon_email),
        tooltip = "email",
        description = "email "
    )
),
onSubFabClick = { id, item ->
    showToast(context, "button No   $id clicked ${item.tooltip}")
},
modifier = Modifier
    .align(Alignment.CenterEnd)
    .offset(x = (-16).dp),

onClick = {

    showToast(context = context, "email button clicked")
},
styles = FioriFloatActionButtonDefaults.styles(dragAble = true),
colors = if (fabStyle.value == 1) FioriFloatActionButtonDefaults.primaryColors()
else FioriFloatActionButtonDefaults.secondaryColors()
)
```

## Customizing Style

All the Fiori buttons support customizing the style using `colors`, `shape`, `styles`, or `textStyles` arguments.

For details, see:

* [`FioriFilledButtonDefault`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-filled-button-default/index.html)
* [`FioriTonalButtonDefault`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-tonal-button-default/index.html)
* [`FioriTextButtonDefault`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-default/index.html)
* [`FioriFilledIconButtonDefaults`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-filled-icon-button-defaults/index.html)
* [`FioriTonalIconButtonDefaults`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-tonal-icon-button-defaults/index.html)
* [`FioriStandardIconButtonDefaults`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button-defaults/index.html)
* [`FioriFloatActionButtonDefaults`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-float-action-button-defaults/index.html)
* [`FioriExtendedFloatActionButtonDefaults`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-extended-float-action-button-defaults/index.html)

## API Reference

See Package [`com.sap.cloud.mobile.fiori.compose.button.ui`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.button.ui/index.html).
