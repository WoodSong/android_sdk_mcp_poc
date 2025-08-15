//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.ui](index.md)/[FioriScaffold](-fiori-scaffold.md)

# FioriScaffold

[JVM]\

@Composable

fun [FioriScaffold](-fiori-scaffold.md)(modifier: Modifier = Modifier.fillMaxSize(), state: [FioriScaffoldState](-fiori-scaffold-state/index.md), topBar: @Composable() -&gt; Unit, footer: @ComposableBoxScope.() -&gt; Unit = {}, scrollStrategy: [FioriScrollStrategy](-fiori-scroll-strategy/index.md) = FioriScrollStrategy.Floating, snackBarHost: @Composable() -&gt; Unit = {}, body: @Composable() -&gt; Unit)

Scaffold that to hold the topbar and the scroller. Body can be any content that is vertical SCROLLABLE

#### Parameters

JVM

| |
|---|
| modifier |
| state | scaffold state that to hold the toolbar state and the mutable scaffold measure spec. This state is supposed to be generated via [rememberFioriToolbarScaffoldState](remember-fiori-toolbar-scaffold-state.md) |
| topBar | [FioriTopAppBar](-fiori-top-app-bar.md) to be placed here. |
| footer | The footer that lays at the bottom of the scaffold |
| scrollStrategy | Different [FioriScrollStrategy](-fiori-scroll-strategy/index.md) can lead to different scrolling behavior |
| snackBarHost | component to host SnackBar |
| body | Any vertical scrollable composable content |

[JVM]\

@Composable

fun [~~FioriScaffold~~](-fiori-scaffold.md)(modifier: Modifier = Modifier.fillMaxSize(), state: [FioriScaffoldState](-fiori-scaffold-state/index.md), topBar: @Composable() -&gt; Unit, scrollStrategy: [FioriScrollStrategy](-fiori-scroll-strategy/index.md) = FioriScrollStrategy.Floating, body: @Composable() -&gt; Unit)

---

### Deprecated

Deprecated. Use standard M3 topbar instead. Build menu with TopBarMenu to build Fiori Style menus

---

Scaffold that to hold the topbar and the scroller. Body can be any content that is vertical SCROLLABLE

#### Parameters

JVM

| |
|---|
| modifier |
| state | scaffold state that to hold the toolbar state and the mutable scaffold measure spec. This state is supposed to be generated via [rememberFioriToolbarScaffoldState](remember-fiori-toolbar-scaffold-state.md) |
| topBar | [FioriTopAppBar](-fiori-top-app-bar.md) to be placed here. |
| scrollStrategy | Different [FioriScrollStrategy](-fiori-scroll-strategy/index.md) can lead to different scrolling behavior |
| body | Any vertical scrollable composable content |
