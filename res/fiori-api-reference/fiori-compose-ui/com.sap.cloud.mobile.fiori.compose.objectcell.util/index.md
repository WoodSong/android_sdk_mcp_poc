//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.util](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [ReleaseTo](-release-to/index.md) | [JVM]<br>enum [ReleaseTo](-release-to/index.md) : Enum&lt;[ReleaseTo](-release-to/index.md)&gt; |
| [SwipeableActionsState](-swipeable-actions-state/index.md) | [JVM]<br>@Stable<br>class [SwipeableActionsState](-swipeable-actions-state/index.md)<br>The state of a SwipeableActionsBox. |
| [SwipeAction](-swipe-action/index.md) | [JVM]<br>class [SwipeAction](-swipe-action/index.md)(val onSwipe: () -&gt; Unit, val icon: @Composable() -&gt; Unit, val background: Color, val weight: Double = 1.0, val isUndo: Boolean = false, val releaseTo: [ReleaseTo](-release-to/index.md) = ReleaseTo.Extend)<br>Represents an action that can be shown in SwipeableActionsBox. |

## Functions

| Name | Summary |
|---|---|
| [rememberSwipeableActionsState](remember-swipeable-actions-state.md) | [JVM]<br>@Composable<br>fun [rememberSwipeableActionsState](remember-swipeable-actions-state.md)(): [SwipeableActionsState](-swipeable-actions-state/index.md) |
| [SwipeAction](-swipe-action.md) | [JVM]<br>fun [SwipeAction](-swipe-action.md)(onSwipe: () -&gt; Unit, icon: Painter, background: Color, weight: Double = 1.0, isUndo: Boolean = false, releaseTo: [ReleaseTo](-release-to/index.md) = ReleaseTo.Extend): [SwipeAction](-swipe-action/index.md)<br>See [SwipeAction](-swipe-action/index.md) for documentation. |
