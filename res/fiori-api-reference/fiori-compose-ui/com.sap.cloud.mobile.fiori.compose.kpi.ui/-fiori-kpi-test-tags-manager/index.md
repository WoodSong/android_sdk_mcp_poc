//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.ui](../index.md)/[FioriKpiTestTagsManager](index.md)

# FioriKpiTestTagsManager

class [FioriKpiTestTagsManager](index.md)(val tags: [FioriKpiTestTags](../-fiori-kpi-test-tags/index.md) = FioriKpiTestTags.Builder().build())

Manages the test tags for the [FioriNumericKpi](../-fiori-numeric-kpi.md), [FioriProgressViewKpi](../-fiori-progress-view-kpi.md).

This class provides a centralized way to access and manage the test tags associated with the [FioriNumericKpi](../-fiori-numeric-kpi.md), [FioriProgressViewKpi](../-fiori-progress-view-kpi.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriKpiTestTags](../-fiori-kpi-test-tags/index.md) |
| [FioriKpiTestTags.Builder](../-fiori-kpi-test-tags/-builder/index.md) |
| [LocalFioriKpiTestTagsManager](../-local-fiori-kpi-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriKpiTestTagsManager](-fiori-kpi-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriKpiTestTags](../-fiori-kpi-test-tags/index.md) = FioriKpiTestTags.Builder().build())<br>Creates a [FioriKpiTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriKpiTestTags](../-fiori-kpi-test-tags/index.md)<br>An instance of [FioriKpiTestTags](../-fiori-kpi-test-tags/index.md) that holds the test tags for [FioriNumericKpi](../-fiori-numeric-kpi.md), [FioriProgressViewKpi](../-fiori-progress-view-kpi.md). By default, it is initialized using the [FioriKpiTestTags.Builder](../-fiori-kpi-test-tags/-builder/index.md). |
