# Card System

A card is container for a few short, related pieces of information. It serves as an entry point or preview to more detailed information.

Applications can place various components within a card from a set of UI elements. Specific card types (e.g. list card, object card) do not exist anymore. Instead of having fixed card types we provide best practices and examples on how to create common card types with the new card concept.

The new card system has an adaptive layout with a flexible width and height due to the many different device sizes, resolutions, and layouts of Android devices.

The content displayed in a card is independent of the form factor (a specific card from a mobile app shows the same type and amount of content as in the tablet app, for example).

The new cards are optimized for list/staggered and carousel grid layouts, which support all device sizes and modes (portrait and landscape). All cards grid layouts can be calculated based on a “1 x 1 card” size. The formula to calculate card size can be found below in the grid layout section of this document.

## Card Anatomy

Card contents are grouped into blocks. The card height is determined by the content in the card. The card width is determined by the type of grid layout that the card is placed in as well as the device type/orientation.

![Card Block Alignments](images/card-block-alignments.png)

An example of a card can be found in the demo application, which looks like this:

![Card Demo](images/mobile-card-demo.png)

## Card Header

The card header is the primary block of the card and contains the most important information. To ensure a consistent information architecture across the different card sizes, the UI elements are grouped into three blocks: Media, Main Header, and Extended Header.

Examples of card header:

| ![Card Header](images/card-header.png) | ![Card Header Without Media](images/card-header-no-media.png) |
|:--------------------------------------:|:-------------------------------------------------------------:|

## Card Body

The body is the middle area of a card, which can be utilized to provide additional context on the card, in addition to the header content. This area helps users find more specific details related to the card and can provide enough information at times to prompt the user to take action.

While the body section is flexible, you should aim to increase comprehensibility for users by only including the most important additional details. If the user needs to filter through list items or complete a complex task, we recommend including more functionality and information on the details page that follows after the user taps the container. The body section can have its own touch points or join the header container (outside of the overflow) to be a single touch point.

![Card Body Block Alignments](images/card-body-block-alignments.png)

The height of the UI element determines the height of the row inside the body. There can be as many rows as needed, until the maximum height of the card is reached. The UI elements themselves don’t have padding. The padding is derived from the outer body block.

The types of UI elements currently supported include:

- Divider
- Object Cell
- Data Table
- Key Value Cell
- Description
- Status and Info Labels
- Header
- Avatar Row
- Media (image only)
- Numeric KPI
- Progress View KPI
- Extra Spacing

An example of a card with only the body section is shown here. It contains a progress view KPI, a data table, a key value cell and a description.
![Card With Body Only](images/card-body-only.png)

More examples of cards with different types of UI elements in the body section:

| ![Card-Job Posting](images/card-job-posting.png) | ![Card-Contacts](images/card-contacts.png) | ![Card-Company Profile](images/card-company-profile.png) |
|:------------------------------------------------------:|:------------------------------------------------:|:-----------------------------------------------:|

## Card Footer

The footer is the bottom area of a card used for relevant or routine actions, such as "Approve" or "Submit." It supports up to two action buttons, which can be styled as text or symbol buttons. Additional actions can be included in an overflow menu.

To increase comprehensibility for users, we recommend the use of text buttons, as this makes it immediately clear what action will be performed after tap.

Examples of cards with footers:

| ![Card-Marriott Hotel](images/card-marriott-hotel.png) | ![Card-Open Orders](images/card-open-orders.png) | ![Card-Leave Request](images/card-leave-request-approval.png) |
|:------------------------------------------------------:|:------------------------------------------------:|:-------------------------------------------------------------:|

## Card Grids

Currently two types of card grid layouts are supported:

- List/Staggered Grid
- Carousel Grid

Depending on the type of card grid, the card width is calculated using the `WindowSizeClass` of the form factor.

### List/Staggered Grid

This grid layout displays a group of cards in a vertically-stacked list layout or a vertically-staggered layout, depending on the `WindowSizeClass`. On a `Compact` screen, (such as a phone in portrait mode), it will be a list. The list will transform automatically when the phone is turned to landscape mode or when the grid is being displayed on a folder device or a tablet that has a `WindowSizeClass` of `Medium` or `Expanded`.

List or Staggered Grid on a Phone:

| ![List Grid on a Phone](images/card-list-grid.png) | ![Staggered Grid on a Phone in Landscape Mode](images/card-staggered-grid-phone.png) |
|:--------------------------------------------------:|:------------------------------------------------------------------------------------:|

Staggered Grid on a Tablet:

![Staggered Grid on a Tablet](images/card-staggered-grid.png)

### Carousel Grid

This grid layout will display a group of cards in a horizontally scrollable carousel layout. The cards inside the carousel can either all have the same height as the tallest card inside the group or have varied heights. If all the cards have the same height, extra space is added between the body and the footer sections for shorter cards.

Multiple Carousel Grids on a Tablet:

![Carousel Grid on a Tablet](images/card-carousel-grid.png)

## How to Create a Card

To create a card, call the `FioriMobileCard` function as follows:

```kotlin
    FioriMobileCard(
        mobileCardData = mobileCardData,
        width = mobileCardDimensions.largeCardWidth,
        minHeight = mobileCardDimensions.minHeight,
    )
```

`FioriMobileCard` is a composable function with the following signature:

```kotlin
@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun FioriMobileCard(
    mobileCardData: MobileCardData,
    modifier: Modifier = Modifier,
    colors: MobileCardColors = MobileCardDefaults.colors(),
    textStyles: MobileCardTextStyles = MobileCardDefaults.textStyles(),
    styles: MobileCardStyles = MobileCardDefaults.styles(),
    borderColors: MobileCardBorderColors = MobileCardDefaults.borderColors(),
    width: Dp = 0.dp,
    minHeight: Dp = 0.dp,
    maxHeight: Dp = 0.dp,
    inSameHeightCarousel: Boolean = false,
    placeHolderSize: MobileCardPlaceHolderSize = MobileCardPlaceHolderSize.Medium,
) {
    ...
}
```

In the parameters, the `MobileCardData` is a comprehensive data class that defines the content and layout of a card. It provides almost all the necessary APIs to build a card.

```kotlin
@Parcelize
data class MobileCardData(
    val mainHeader: @RawValue MobileCardMainHeaderData? = null,
    val mediaHeader: @RawValue MobileCardMediaHeaderData? = null,
    val extendedHeader: @RawValue MobileCardExtendedHeaderData? = null,
    val body: @RawValue MobileCardBodyData? = null,
    val footer: @RawValue MobileCardFooterData? = null,
    val interactions: @RawValue MobileCardInteractionData = MobileCardInteractionData(),
    val state: @RawValue MobileCardStateData? = null,
    val style: MobileCardStyle = MobileCardStyle.ELEVATED
): Parcelable
```

All the parameters, except for `interactions`, are optional. A card can include any combination of the following five sections:

- Header
    - Media header
    - Main header
    - Extended header
- Body
- Footer

An optional `state` parameter is used to define the empty state or error state of the card, if required.

The default `interactions` is not `null`, but sets the card to be non-clickable. It should be overridden if you need to make the card clickable and add click event handlers.

The default `style` is `ELEVATED`, which is the default card style. The other card style is `OUTLINED`, which is a card with an outline.

### Adding a Main Header and/or Media Header

If a card has a Main Header, in the `mobileCardData` object, set the `mainHeader` with an object of `MobileCardMainHeaderData`.

```kotlin
data class MobileCardMainHeaderData(
    val thumbnail: MobileCardHeaderThumbnail? = null,
    val title: String? = null,
    val titleOnMediaHeader: Boolean = false,
    val subtitle: String? = null,
    val action: MobileCardHeaderAction? = null,
    val counter: String? = null,
    val statusInfoLabels: FioriStatusInfoLabelData? = null,
    val titleMarkdownData: MarkdownData = MarkdownData(),
    val subtitleMarkdownData: MarkdownData = MarkdownData(),
    val counterColor: FioriSemanticColors? = null,
    val statusInfoLabelsBgColor: Color? = null,
    val customComposableInSlot1: (@Composable () -> Unit)? = null,
    val customComposableInSlot2: (@Composable () -> Unit)? = null,
    val rightAccessory: MobileCardMainHeaderRightAccessory? = null
)

data class MobileCardMainHeaderRightAccessory(
  val horizontalAlignment:Alignment.Horizontal = Alignment.End,
  val verticalAlignment:Alignment.Vertical = Alignment.Top,
  val slot1: MobileCardMainHeaderRightAccessoryType = MobileCardMainHeaderRightAccessoryType.NONE,
  val slot2: MobileCardMainHeaderRightAccessoryType = MobileCardMainHeaderRightAccessoryType.NONE,
)

enum class MobileCardMainHeaderRightAccessoryType {
  ACTION, COUNTER, CUSTOM, NONE
}
```

If a card has a Media Header, in the `mobileCardData` object, set the `mediaHeader` with an object of `MobileCardMediaHeaderData`.

In the main header, to the left of the title, users can add either a thumbnail or a vertical status info label. The thumbnail can be an icon, image, or avatar, set with a `MobileCardHeaderThumbnail` object. For the status info label, use a `FioriStatusInfoLabelData` object. The background color of the label can be customized with the `statusInfoLabelsBgColor` parameter.

To the right of the title, there are two vertically-stacked slots known as right accessories. These slots can display a counter, an action button, and/or a custom composable. You can set the action button using a `MobileCardHeaderAction` object. If both slots are empty, the title stretches to the right edge of the card. The `rightAccessory` parameter controls which UI elements appear in the right accessory and how they're displayed.

In the main header, you can set the title and subtitle using a `MarkdownData` object. This lets you apply markdown syntax to the text. You can set the counter with a string and use an optional `counterColor` parameter to apply different semantic colors.

```kotlin
data class MobileCardMediaHeaderData(
    val mediaType: MobileCardMediaType = MobileCardMediaType.IMAGE,
    val image: CardImage? = null,
    val titleColorOption: MobileCardMediaTitleColor = MobileCardMediaTitleColor.T1,
    val titleColor: Color? = null,
)
```

Note that if the title is displayed on the Media Header, you have to set the `titleOnMediaHeader` flag to `true` inside the `MobileCardMainHeaderData` object. And, when there is only a Media Header with a title on it and there is no Main Header in the card layout, you still have to create the `MobileCardMainHeaderData` object for the `mainHeader` parameter because the `title` is technically considered a property of a Main Header.

### Adding an Extended Header

If a card has an extended header, in the `mobileCardData` object, set the `extendedHeader` with an object of `MobileCardExtendedHeaderData`.

```kotlin
data class MobileCardExtendedHeaderData(
    val rows: List<MobileCardExtendedHeaderRowData> = listOf(),
    val numericKpi: FioriNumericKpiData? = null,
    val customComposable: (@Composable () -> Unit)? = null,
    val rightAccessory: MobileCardExtendedHeaderRightAccessory? = null
)

data class MobileCardExtendedHeaderRowData(
    val items: List<ExtendedHeaderItem> = listOf(),
    val nowrap: Boolean = true,
    val maxLines: Int = 2
)

data class ExtendedHeaderItem(
    val type: ExtendedHeaderItemType,
    val rating: ExtendedHeaderRating? = null,
    val tags: List<FioriTagData>? = null,
    val labels: FioriStatusInfoLabelData? = null,
    val description: MobileCardDescription? = null
)

data class MobileCardExtendedHeaderRightAccessory(
  val horizontalAlignment:Alignment.Horizontal = Alignment.End,
  val verticalAlignment:Alignment.Vertical = Alignment.Bottom,
  val slot: MobileCardExtendedHeaderRightAccessoryType = MobileCardExtendedHeaderRightAccessoryType.NONE,
)

enum class MobileCardExtendedHeaderRightAccessoryType {
  NUMERIC_KPI, CUSTOM, NONE
}
```

An Extended Header can have up to three rows, with or without the right accessory. Each row displays only one `ExtendedHeaderItem`, even if a `List<ExtendedHeaderItem>` is provided.

In the right accessory, users can add numeric KPIs or custom composables. To change the alignment of the right accessory, adjust the `horizontalAlignment` and `verticalAlignment` parameters. The default horizontal alignment is `Alignment.End`, while the default vertical alignment is `Alignment.Bottom`.

### Adding a Body Section

If a card has a body section, in the `mobileCardData` object, set the `body` with an object of `MobileCardBodyData`.

```kotlin
data class MobileCardBodyData (
    val rows: List<MobileCardBodyRowData> = listOf(),
)

data class MobileCardBodyRowData (
    val bodyElementType: MobileCardBodyElementType = MobileCardBodyElementType.Spacer,
    val numOfSpacings: Int = 1,
    val cardCellData: List<FioriCardCellData>? = null,
    val dataTable: FioriDataTableData? = null,
    val keyValueCell: MobileCardKeyValueCellData? = null,
    val description: MobileCardDescription? = null,
    val labels: FioriStatusInfoLabelData? = null,
    val header: String? = null,
    val avatarRow: FioriAvatarConstruct? = null,
    val mediaImage: CardImage? = null,
    val progressKpi: MobileCardProgressViewKpiData? = null,
    val numericKpi: FioriNumericKpiData? = null,
    val calendarData: MobileCardCalendarData? = null,
    val customComposable: @Composable (RowScope.() -> Unit)? = null,
    val alignment: Alignment.Horizontal = Alignment.Start
)
```

The body section can have multiple rows. Currently, each row can have one type of UI element. The default horizontal `alignment` is `Alignment.Start`, which can be overridden.

### Adding a Footer

If a card has a footer, in the `mobileCardData` object, set the `footer` with an object of `MobileCardFooterData`.

```kotlin
data class MobileCardFooterData(
    val buttonType: MobileCardFooterButtonType = MobileCardFooterButtonType.TEXT,
    val firstButton: MobileCardFooterButton,
    val secondButton: MobileCardFooterButton? = null,
    val oppositeLayout: Boolean = true,
    val overflowIconButton: CardIcon? = null,
    val overflowMenu: CardOverflowMenu? = null
)
```

The footer can contain one or two buttons, which must be either Text buttons or Icon buttons. Additionally, the footer can include an overflow menu.

### Setting Interaction Mode and Actions

If a card is clickable, in the `mobileCardData` object, set the `interactions` with an object of `MobileCardInteractionData`.

```kotlin
data class MobileCardInteractionData(
    val interactionMode: MobileCardInteractionMode = MobileCardInteractionMode.CARD_CONTAINER,
    val cardClickable: Boolean = false,
    val onCardClick: (() -> Unit)? = { },
    val headerBodyClickable: Boolean = false,
    val onHeaderBodyClick: (() -> Unit)? = null,
    val headerClickable: Boolean = false,
    val onHeaderClick: (() -> Unit)? = null,
    val bodyClickable: Boolean = false,
    val onBodyClick: (() -> Unit)? = null
)

enum class MobileCardInteractionMode{
    CARD_CONTAINER, COMBINED_HB_FOOTER_SPLIT, HEADER_BODY_FOOTER_SPLIT, HEADER_BODY_SPLIT
}
```

There are four interaction modes supported in a card:

- `CARD_CONTAINER`: the touch target is the entire card.
- `COMBINED_HB_FOOTER_SPLIT`: the touch targets are split into header/body and footer.
- `HEADER_BODY_FOOTER_SPLIT`: the touch targets are split into header, body, and footer separately.
- `HEADER_BODY_SPLIT`: the touch targets are split into header and body (when there is no footer in a card).

For each interaction mode, the touch target can be either clickable or non-clickable. A separate click event handler can be set to each touch target. By default, the interaction mode is `CARD_CONTAINER` and the card is non-clickable.

### Setting a State for a Card

When a card needs to display an empty state or error state, a `MobileCardStateData` object can be set for the `state` parameter.

```kotlin
data class MobileCardStateData(
    val title: String,
    val illustratedMessageData: FioriIllustratedMessageData? = null,
    val description: String? = null,
    val image: CardImage? = null,
    val buttonContent: FioriButtonContent? = null,
    var buttonOnClick: (() -> Unit)? = null,
    val displayMode: MobileCardStateDisplayMode = MobileCardStateDisplayMode.BODY
)

enum class MobileCardStateDisplayMode {
    BODY, HEADER_BODY, BODY_FOOTER, ENTIRE_CARD
}
```

## Creating a List/Staggered Card Grid

Usually, cards are created inside a grid layout. The most common grid layout is a list or staggered grid. To create a list or staggered card grid, call the `MobileCardListStaggeredGrid` composable function, like so:

```kotlin
Column(
  modifier = Modifier.fillMaxWidth()
) {
  MobileCardListStaggeredGrid(
    windowSizeClass = windowSizeClass,
    cardList = cardList
  )
}

@Composable
fun MobileCardListStaggeredGrid(
  windowSizeClass: WindowSizeClass,
  cardList: List<MobileCardData>,
  modifier: Modifier = Modifier,
  placeHolderSize: MobileCardPlaceHolderSize = MobileCardPlaceHolderSize.Medium,
) {
    ...
}
```

The function will take care of the calculation of the card dimensions based on the `windowSizeClass` parameter the application passed in. It will automatically display the cards in a vertically scrollable list when the `WindowSizeClass` is `Compact`. And for `Medium` and `Large` `WindowSizeClass`, they will be displayed in a vertical-staggered grid layout.

## Creating a Carousel Card Grid

Cards can also be displayed in a horizontally scrollable carousel grid. Call the `MobileCardCarouselGrid` composable function as follows:

```kotlin
Column(
  modifier = Modifier
    .fillMaxWidth()
    .verticalScroll(rememberScrollState())
) {
  MobileCardCarouselGrid(
    windowSizeClass = windowSizeClass,
    cardList = cardList1,
    useSameHeight = true,
  )

  MobileCardCarouselGrid(
    windowSizeClass = windowSizeClass,
    cardList = cardList2,
    useSameHeight = false,
  )

  MobileCardCarouselGrid(
    windowSizeClass = windowSizeClass,
    cardList = cardList3,
    useSameHeight = true,
    placeHolderSize = MobileCardPlaceHolderSize.Small,
  )
}

@Composable
fun MobileCardCarouselGrid(
  windowSizeClass: WindowSizeClass,
  cardList: List<MobileCardData>,
  modifier: Modifier = Modifier,
  cardWidth: MobileCardWidth = MobileCardWidth.LARGE,
  useSameHeight: Boolean = true,
  verticalAlignment: Alignment.Vertical = Alignment.Top,
  placeHolderSize: MobileCardPlaceHolderSize = MobileCardPlaceHolderSize.Medium,
) {
    ...
}

enum class MobileCardWidth{
  BASIC, LARGE
}
```

By default, the card width inside a carousel grid is set to be LARGE. And the `useSameHight` flag is set to true.

### Card Width Calculation

In the preceding section, you see an enum class defined to represent the type of a card's width. There are two types of card's width:

- Basic: refers to the width of a Basic Card.
- Large: refers to the width of a Large Card.

So what is a Basic Card? And what is a Large Card?

Dynamic grid layout depends on the window class size. The screen width is split into a different number of columns depending on the different window class sizes.

![Grid Specs](images/card-grid-specs.png)

### In List/Staggered Grid

![List Grid Card Width](images/card-list-grid-width-calculation.png)

### In Carousel Grid

![Carousel Grid Card Width](images/card-carousel-grid-width-calculation.png)
