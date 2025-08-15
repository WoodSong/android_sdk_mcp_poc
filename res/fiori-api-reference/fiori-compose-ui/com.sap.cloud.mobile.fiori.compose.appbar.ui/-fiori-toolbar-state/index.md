//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.ui](../index.md)/[FioriToolbarState](index.md)

# FioriToolbarState

class [FioriToolbarState](index.md)(initial: Int = Int.MAX_VALUE, animationType: [AnimationType](../-animation-type/index.md) = AnimationType.FADING) : ScrollableState

Toolbar state that to manage the measure spec of toolbar

The philosophy of the collapsing toolbar is mainly to consume the scrolling event and apply it to the top bar. [primaryOffsetY](primary-offset-y.md) and [extendedOffsetY](extended-offset-y.md) is assigned dynamically to control the relative postion of primary top bar and extend top bar (if exists). If one is about to customize his/her own toolbar, the toolbarState need to be handled carefully.

#### Parameters

JVM

| | |
|---|---|
| initial | the initial height of the whole toolbar |
| animationType | the type of the transition animation of the title on scrolling the body assembled in the scaffold |

## Constructors

| | |
|---|---|
| [FioriToolbarState](-fiori-toolbar-state.md) | [JVM]<br>constructor(initial: Int = Int.MAX_VALUE, animationType: [AnimationType](../-animation-type/index.md) = AnimationType.FADING) |

## Functions

| Name | Summary |
|---|---|
| [dispatchRawDelta](dispatch-raw-delta.md) | [JVM]<br>open override fun [dispatchRawDelta](dispatch-raw-delta.md)(delta: Float): Float |
| [scroll](scroll.md) | [JVM]<br>open suspend override fun [scroll](scroll.md)(scrollPriority: MutatePriority, block: suspend ScrollScope.() -&gt; Unit) |
| [toString](to-string.md) | [JVM]<br>open override fun [toString](to-string.md)(): String |

## Properties

| Name | Summary |
|---|---|
| [animationSpec](animation-spec.md) | [JVM]<br>var [animationSpec](animation-spec.md): SplineBasedFloatDecayAnimationSpec?<br>[animationSpec](animation-spec.md) is used to calculate the final target scroller offset of fling gesture. It should be initialized with density on composing composable |
| [animationType](animation-type.md) | [JVM]<br>var [animationType](animation-type.md): [AnimationType](../-animation-type/index.md) |
| [canScrollBackward](index.md#1572213453%2FProperties%2F1885615859) | [JVM]<br>open val [canScrollBackward](index.md#1572213453%2FProperties%2F1885615859): Boolean |
| [canScrollForward](index.md#-957700955%2FProperties%2F1885615859) | [JVM]<br>open val [canScrollForward](index.md#-957700955%2FProperties%2F1885615859): Boolean |
| [extendedOffsetY](extended-offset-y.md) | [JVM]<br>var [extendedOffsetY](extended-offset-y.md): Float<br>[extendedOffsetY](extended-offset-y.md) indicates the relative postion of extended top bar to the [FioriScaffold](../-fiori-scaffold.md). It will never be larger than zero and less than -[maxExtendedHeight](max-extended-height.md). height will shift correspondingly on setting it |
| [fadingProgress](fading-progress.md) | [JVM]<br>var [fadingProgress](fading-progress.md): Float<br>Fading progress varies from -1.0 when the extended bar is collapsed to 1.0 when the extended bar is fully extended |
| [height](height.md) | [JVM]<br>var [height](height.md): Int<br>height indicates current height of the toolbar. It will shift correspondingly on changing [primaryOffsetY](primary-offset-y.md) and [extendedOffsetY](extended-offset-y.md) |
| [isScrollInProgress](is-scroll-in-progress.md) | [JVM]<br>open override val [isScrollInProgress](is-scroll-in-progress.md): Boolean |
| [lastScrolledBackward](index.md#-548480600%2FProperties%2F1885615859) | [JVM]<br>open val [lastScrolledBackward](index.md#-548480600%2FProperties%2F1885615859): Boolean |
| [lastScrolledForward](index.md#1744836202%2FProperties%2F1885615859) | [JVM]<br>open val [lastScrolledForward](index.md#1744836202%2FProperties%2F1885615859): Boolean |
| [maxExtendedHeight](max-extended-height.md) | [JVM]<br>var [maxExtendedHeight](max-extended-height.md): Float<br>[maxExtendedHeight](max-extended-height.md) indicates the maximum height of the extended part (if exists) of the toolbar. |
| [maxHeight](max-height.md) | [JVM]<br>var [maxHeight](max-height.md): Int<br>[maxHeight](max-height.md) indicates the maximum height of the collapsing toolbar. The toolbar may expand its height to [maxHeight](max-height.md) but not larger. This size is determined by the largest child. |
| [maxPrimaryHeight](max-primary-height.md) | [JVM]<br>var [maxPrimaryHeight](max-primary-height.md): Float<br>[maxPrimaryHeight](max-primary-height.md) indicates the maximum height of the primary part (on which there are menus and contextual action button) of the toolbar. |
| [minHeight](min-height.md) | [JVM]<br>var [minHeight](min-height.md): Int<br>[minHeight](min-height.md) indicates the minimum height of the collapsing toolbar. The toolbar may collapse its height to [minHeight](min-height.md) but not smaller. This size is determined by the smallest child. |
| [primaryOffsetY](primary-offset-y.md) | [JVM]<br>var [primaryOffsetY](primary-offset-y.md): Float<br>[primaryOffsetY](primary-offset-y.md) indicates the relative postion of primary top bar to the [FioriScaffold](../-fiori-scaffold.md). It will never be larger than zero and less than -[maxPrimaryHeight](max-primary-height.md). height will shift correspondingly on setting it |
