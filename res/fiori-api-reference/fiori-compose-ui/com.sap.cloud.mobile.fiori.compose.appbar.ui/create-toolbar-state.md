//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.ui](index.md)/[createToolbarState](create-toolbar-state.md)

# createToolbarState

[JVM]\

@Composable

fun [createToolbarState](create-toolbar-state.md)(vararg keys: Any?, initial: Int = Int.MAX_VALUE, animationType: [AnimationType](-animation-type/index.md) = AnimationType.FADING): MutableState&lt;[FioriToolbarState](-fiori-toolbar-state/index.md)&gt;

create the mutable toolbar state which will be remembered as savable

#### Return

#### Parameters

JVM

| | |
|---|---|
| keys | A set of inputs such that, when any of them have changed, will cause the state to reset and init to be rerun |
| initial | the initial parameter for the creation of toolbar construction |
