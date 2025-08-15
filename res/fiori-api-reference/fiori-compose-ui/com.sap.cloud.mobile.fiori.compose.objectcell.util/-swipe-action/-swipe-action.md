//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.util](../index.md)/[SwipeAction](index.md)/[SwipeAction](-swipe-action.md)

# SwipeAction

[JVM]\
constructor(onSwipe: () -&gt; Unit, icon: @Composable() -&gt; Unit, background: Color, weight: Double = 1.0, isUndo: Boolean = false, releaseTo: [ReleaseTo](../-release-to/index.md) = ReleaseTo.Extend)

#### Parameters

JVM

| | |
|---|---|
| background | Color used as the background of SwipeableActionsBox while this action is visible. If this action is swiped, its background color is also used for drawing a ripple over the content for providing a visual feedback to the user. |
| weight | The proportional width to give to this element, as related to the total of all weighted siblings. SwipeableActionsBox will divide its horizontal space and distribute it to actions according to their weight. |
| isUndo | Determines the direction in which a ripple is drawn when this action is swiped. When false, the ripple grows from this action's position to consume the entire composable, and vice versa. This can be used for actions that can be toggled on and off. |
