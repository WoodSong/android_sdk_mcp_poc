//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](../index.md)/[StepperProgressTestTags](index.md)

# StepperProgressTestTags

class [StepperProgressTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [StepperProgress](../-stepper-progress.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(StepperProgressTestTags.TAG_LABEL,
useUnmergedTree = StepperProgressTestTags.isUseUnmergedTree(StepperProgressTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = StepperProgressTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = StepperProgressTestTags.isUseUnmergedTree(StepperProgressTestTags::labelTag))
```

The default instance of [StepperProgressTestTags](index.md) was managed by [StepperProgressTestTagsManager](../-stepper-progress-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [StepperProgressTestTags](index.md), to the Composition Local context [LocalStepperProgressTestTagsManager](../-local-stepper-progress-test-tags-manager.md) For example,

```kotlin
val newTags = StepperProgressTestTags.Builder().set(StepperProgressTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalStepperProgressTestTagsManager provides StepperProgressTestTagsManager(newTags)) {
  // Composable Fiori Switch content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [StepperProgressTestTagsManager](../-stepper-progress-test-tags-manager/index.md) |
| [LocalStepperProgressTestTagsManager](../-local-stepper-progress-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[StepperProgressTestTags](index.md)&gt; <br>Builder class for constructing [StepperProgressTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [containerTag](container-tag.md) | [JVM]<br>val [containerTag](container-tag.md): String<br>the test tag for a Column component used internally as the container for vertical [StepperProgress](../-stepper-progress.md) or Row component as the container for horizontal [StepperProgress](../-stepper-progress.md). The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [leftHeaderTextTag](left-header-text-tag.md) | [JVM]<br>val [leftHeaderTextTag](left-header-text-tag.md): String<br>the test tag for a Text component that represents the left header for [StepProgressNode.NodeDirection.HORIZONTAL](../-step-progress-node/-node-direction/-h-o-r-i-z-o-n-t-a-l/index.md). The default value is [TAG_LEFT_HEADER](-companion/-t-a-g_-l-e-f-t_-h-e-a-d-e-r.md). |
| [rightButtonTags](right-button-tags.md) | [JVM]<br>val [rightButtonTags](right-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) which presents the button when 'rightButtonText' is NOT null for horizontal [StepperProgress](../-stepper-progress.md). The The default identifier was [ID_RIGHT_BUTTON](-companion/-i-d_-r-i-g-h-t_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [stepperNodeTag](stepper-node-tag.md) | [JVM]<br>val [stepperNodeTag](stepper-node-tag.md): String<br>a Canvas component that represents the stepper progress node for [StepperProgress](../-stepper-progress.md). The semantic node got with the tag has content description, focus state and click event. The default value is [TAG_NODE](-companion/-t-a-g_-n-o-d-e.md). An index starting from zero is appended to to the tag according to the count of [StepsNodeData](../-steps-node-data/index.md) in [StepList](../-step-list/index.md). For example, [TAG_NODE](-companion/-t-a-g_-n-o-d-e.md).plus(0) was the test tag for the first stepper progress node. |
