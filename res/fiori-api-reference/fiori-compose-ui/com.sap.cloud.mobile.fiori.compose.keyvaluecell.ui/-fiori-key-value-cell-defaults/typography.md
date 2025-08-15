//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.keyvaluecell.ui](../index.md)/[FioriKeyValueCellDefaults](index.md)/[typography](typography.md)

# typography

[JVM]\

@Composable

fun [typography](typography.md)(keyStyle: TextStyle? = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2
            .copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2,
            ), valueStyle: TextStyle? = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1
            .copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1,
                lineHeight = valueLineHeight
            )): [FioriKeyValueCellTypography](../-fiori-key-value-cell-typography/index.md)

Compose the default typography for Key-Value Cell

#### Return

Composed [FioriKeyValueCellTypography](../-fiori-key-value-cell-typography/index.md) to be applied to     Key-Value Cell

#### Parameters

JVM

| | |
|---|---|
| keyStyle | assign to [FioriKeyValueCellTypography.keyStyle()](../-fiori-key-value-cell-typography/index.md)     Default value will be returned if assigning null here |
| valueStyle | assign to [FioriKeyValueCellTypography.valueStyle()](../-fiori-key-value-cell-typography/index.md)     Default value will be returned if assigning null here |
