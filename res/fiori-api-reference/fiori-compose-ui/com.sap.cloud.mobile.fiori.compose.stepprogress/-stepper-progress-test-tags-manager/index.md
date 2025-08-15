//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](../index.md)/[StepperProgressTestTagsManager](index.md)

# StepperProgressTestTagsManager

class [StepperProgressTestTagsManager](index.md)(val tags: [StepperProgressTestTags](../-stepper-progress-test-tags/index.md) = StepperProgressTestTags.Builder().build())

Manages the test tags for the [StepperProgress](../-stepper-progress.md).

This class provides a centralized way to access and manage the test tags associated with the [StepperProgress](../-stepper-progress.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [StepperProgressTestTags](../-stepper-progress-test-tags/index.md) |
| [StepperProgressTestTags.Builder](../-stepper-progress-test-tags/-builder/index.md) |
| [LocalStepperProgressTestTagsManager](../-local-stepper-progress-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [StepperProgressTestTagsManager](-stepper-progress-test-tags-manager.md) | [JVM]<br>constructor(tags: [StepperProgressTestTags](../-stepper-progress-test-tags/index.md) = StepperProgressTestTags.Builder().build())<br>Creates a [StepperProgressTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [StepperProgressTestTags](../-stepper-progress-test-tags/index.md)<br>An instance of [StepperProgressTestTags](../-stepper-progress-test-tags/index.md) that holds the test tags for the [StepperProgress](../-stepper-progress.md). By default, it is initialized using the [StepperProgressTestTags.Builder](../-stepper-progress-test-tags/-builder/index.md). |
