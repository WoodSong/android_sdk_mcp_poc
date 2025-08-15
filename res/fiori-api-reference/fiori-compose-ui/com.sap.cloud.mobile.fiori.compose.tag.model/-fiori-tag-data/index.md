//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.tag.model](../index.md)/[FioriTagData](index.md)

# FioriTagData

data class [FioriTagData](index.md)(var text: AnnotatedString, var color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified, var colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO) : Parcelable

Data content of the Fiori Tag.

#### Parameters

JVM

| | |
|---|---|
| text | The text to be displayed on the Fiori Tag. |
| color | The color pair defined for the tag, where the first color is for the label and the second color is for the background. |
| colorAccent | The preset color provided by the Fiori Horizon Theme. Use [TagColor.OUTLINE](../-tag-color/-o-u-t-l-i-n-e/index.md) to create an Outline Tag with a transparent background, or other [TagColor](../-tag-color/index.md) enums for a Filled Tag with a solid background. If the `color` parameter is provided, then `colorAccent` will be ignored. |

## Constructors

| | |
|---|---|
| [FioriTagData](-fiori-tag-data.md) | [JVM]<br>constructor(text: String, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)<br>Creates a [FioriTagData](index.md) with specified text and user-defined color.<br>constructor(parcel: Parcel)constructor(text: String, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified)<br>Creates a [FioriTagData](index.md) with specified text and user-defined color.<br>constructor(text: AnnotatedString, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified)<br>Creates a [FioriTagData](index.md) with specified text and user-defined color.<br>constructor(text: String, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)<br>Creates a [FioriTagData](index.md) with specified text and preset theme color.<br>constructor(text: AnnotatedString, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)<br>Creates a [FioriTagData](index.md) with specified text and preset theme color.<br>constructor(text: String)<br>Creates a [FioriTagData](index.md) with specified text.<br>constructor(text: AnnotatedString)<br>Creates a [FioriTagData](index.md) with specified text.<br>constructor(text: AnnotatedString, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriTagData](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [color](color.md) | [JVM]<br>var [color](color.md): Pair&lt;Color, Color&gt; |
| [colorAccent](color-accent.md) | [JVM]<br>var [colorAccent](color-accent.md): [TagColor](../-tag-color/index.md) |
| [stringText](string-text.md) | [JVM]<br>var [stringText](string-text.md): String |
| [text](text.md) | [JVM]<br>var [text](text.md): AnnotatedString |
