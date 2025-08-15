//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.util](../index.md)/[SwipeAction](index.md)

# SwipeAction

class [SwipeAction](index.md)(val onSwipe: () -&gt; Unit, val icon: @Composable() -&gt; Unit, val background: Color, val weight: Double = 1.0, val isUndo: Boolean = false, val releaseTo: [ReleaseTo](../-release-to/index.md) = ReleaseTo.Extend)

Represents an action that can be shown in SwipeableActionsBox.

#### Parameters

JVM

| | |
|---|---|
| background | Color used as the background of SwipeableActionsBox while this action is visible. If this action is swiped, its background color is also used for drawing a ripple over the content for providing a visual feedback to the user. |
| weight | The proportional width to give to this element, as related to the total of all weighted siblings. SwipeableActionsBox will divide its horizontal space and distribute it to actions according to their weight. |
| isUndo | Determines the direction in which a ripple is drawn when this action is swiped. When false, the ripple grows from this action's position to consume the entire composable, and vice versa. This can be used for actions that can be toggled on and off. |

## Constructors

| | |
|---|---|
| [SwipeAction](-swipe-action.md) | [JVM]<br>constructor(onSwipe: () -&gt; Unit, icon: @Composable() -&gt; Unit, background: Color, weight: Double = 1.0, isUndo: Boolean = false, releaseTo: [ReleaseTo](../-release-to/index.md) = ReleaseTo.Extend) |

## Functions

| Name | Summary |
|---|---|
| [copy](copy.md) | [JVM]<br>fun [copy](copy.md)(onSwipe: () -&gt; Unit = this.onSwipe, icon: @Composable() -&gt; Unit = this.icon, background: Color = this.background, weight: Double = this.weight, isUndo: Boolean = this.isUndo): [SwipeAction](index.md) |

## Properties

| Name | Summary |
|---|---|
| [background](background.md) | [JVM]<br>val [background](background.md): Color |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): @Composable() -&gt; Unit |
| [isUndo](is-undo.md) | [JVM]<br>val [isUndo](is-undo.md): Boolean = false |
| [onSwipe](on-swipe.md) | [JVM]<br>val [onSwipe](on-swipe.md): () -&gt; Unit |
| [releaseTo](release-to.md) | [JVM]<br>val [releaseTo](release-to.md): [ReleaseTo](../-release-to/index.md) |
| [weight](weight.md) | [JVM]<br>val [weight](weight.md): Double = 1.0 |
