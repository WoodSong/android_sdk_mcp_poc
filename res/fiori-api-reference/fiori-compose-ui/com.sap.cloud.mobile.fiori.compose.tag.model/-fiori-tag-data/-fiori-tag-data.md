//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.tag.model](../index.md)/[FioriTagData](index.md)/[FioriTagData](-fiori-tag-data.md)

# FioriTagData

[JVM]\
constructor(text: String, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)

constructor(text: String, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified)

constructor(text: AnnotatedString, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified)

Creates a [FioriTagData](index.md) with specified text and user-defined color.

#### Parameters

JVM

| | |
|---|---|
| text | The text to be displayed on the Fiori Tag. |
| color | The color pair defined for the tag, where the first color is for the label and the second color is for the background. |

[JVM]\
constructor(parcel: Parcel)

[JVM]\
constructor(text: String, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)

constructor(text: AnnotatedString, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)

Creates a [FioriTagData](index.md) with specified text and preset theme color.

#### Parameters

JVM

| | |
|---|---|
| text | The text to be displayed on the Fiori Tag. |
| colorAccent | The preset color provided by the Fiori Horizon Theme. Use [TagColor.OUTLINE](../-tag-color/-o-u-t-l-i-n-e/index.md) to create an Outline Tag with a transparent background, or other [TagColor](../-tag-color/index.md) enums for a Filled Tag with a solid background. |

[JVM]\
constructor(text: String)

constructor(text: AnnotatedString)

Creates a [FioriTagData](index.md) with specified text.

#### Parameters

JVM

| | |
|---|---|
| text | The text to be displayed on the Fiori Tag. |

[JVM]\
constructor(text: AnnotatedString, color: Pair&lt;Color, Color&gt; = Color.Unspecified to Color.Unspecified, colorAccent: [TagColor](../-tag-color/index.md) = TagColor.MANGO)

#### Parameters

JVM

| | |
|---|---|
| text | The text to be displayed on the Fiori Tag. |
| color | The color pair defined for the tag, where the first color is for the label and the second color is for the background. |
| colorAccent | The preset color provided by the Fiori Horizon Theme. Use [TagColor.OUTLINE](../-tag-color/-o-u-t-l-i-n-e/index.md) to create an Outline Tag with a transparent background, or other [TagColor](../-tag-color/index.md) enums for a Filled Tag with a solid background. If the `color` parameter is provided, then `colorAccent` will be ignored. |
