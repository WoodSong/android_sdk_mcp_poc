//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriBaseTestTags](index.md)

# FioriBaseTestTags

open class [FioriBaseTestTags](index.md)(val identifier: String? = null)

The class [FioriBaseTestTags](index.md) serves as the parent for all subclasses that encapsulate test tags within various Fiori Compose UI components.

Those test tags were especially useful for UI tests with frameworks like Jetpack Compose Testing. However, if you need any test framework to treat the test tags as resource IDs, you must locate the root composable function in your Test App UI and enable test tags by setting the 'testTagsAsResourceId' property. By default, the Fiori Components will not set this option. For example:

```kotlin
// The onCreate method of MainActivity in your test App
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    setContent {
        YourTheme {
            Surface(
                modifier = Modifier.fillMaxSize().semantics {
                    testTagsAsResourceId = true
                }
            ) {
                TestAppScreen()
            }
        }
    }
}
```

Essentially, each Fiori composable UI control should have its own concrete class derived from [FioriBaseTestTags](index.md).

The concrete class of [FioriBaseTestTags](index.md) should have a private constructor, and all properties should be immutable and of either string-type or [FioriBaseTestTags](index.md) type if there are nested Fiori Compose UI components.

The concrete class of [FioriTestTagsBuilder](../-fiori-test-tags-builder/index.md) in the concrete class of [FioriBaseTestTags](index.md) take the responsibility to build an instance of [FioriBaseTestTags](index.md).

There is an optional string-type property called [identifier](identifier.md) in [FioriBaseTestTags](index.md). This property is used to identify all test tags within the [FioriBaseTestTags](index.md). When the identifier is non-empty, it is prefixed to all test tags, followed by an underscore, except for the FioriBaseTestTags-type property values.

The concrete class of [FioriBaseTestTags](index.md) can have an immutable property of the [FioriBaseTestTags](index.md) type. However, the [identifier](identifier.md) value in the parent [FioriBaseTestTags](index.md) will not affect the child [FioriBaseTestTags](index.md).

In the special case where your Fiori Compose UI component uses dynamic test tags, such as displaying an icon whose resource ID is provided by the consumer, you may use the resource ID as the test tag for the icon. In that case, you can prepend the identifier set by the consumer using the method [FioriBaseTestTags.prependIdentifier](-companion/prepend-identifier.md). This is helpful if the consumer displays multiple Fiori Compose UI components and wants to distinguish all UI elements by their identified test tags.

Example usage:

```kotlin
class FooTestTags private constructor(
identifier: String?,
val labelTag: String
): FioriBaseTestTags(identifier = identifier) {

     companion object {
        const val TAG_LABEL = "foo_label" // Define default test tag for label
     }

     class Builder: FioriTestTagsBuilder<FooTestTags>(FooTestTags::class) {
         override fun build(): FioriFooTableTestTags {
            // any property which was the FioriBaseTestTags-type, You can try to retrieve the possible customized value via method 'getTestTags'
            // Fo example, Your FooTestTags has a property, childTestTags, was a FioriBaseTestTags-type
            // val childTestTags = getTestTags(FooTestTags::childTestTags)

            return FooTestTags(
                identifier = getIdentifier(),
                labelTag = prependValue(FooTestTags::labelTag, TAG_LABEL)
               // Assume the childTestTags property was another concrete class of FioriBaseTestTags, ChildFooTestTags
               // childTestTags = fooTestTags?.let {
               //     it as ChildFooTestTags
               // } ?: ChildFooTestTags.Builder().build()
            )
        }
     }
}
```

#### Inheritors

| |
|---|
| [FioriTopAppBarTestTags](../../com.sap.cloud.mobile.fiori.compose.appbar.ui/-fiori-top-app-bar-test-tags/index.md) |
| [FioriAttachmentTestTags](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-test-tags/index.md) |
| [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) |
| [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md) |
| [FioriBannerTestTags](../../com.sap.cloud.mobile.fiori.compose.banner/-fiori-banner-test-tags/index.md) |
| [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) |
| [FioriCalendarTestTags](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar-test-tags/index.md) |
| [FioriChipTestTags](../../com.sap.cloud.mobile.fiori.compose.chip.ui/-fiori-chip-test-tags/index.md) |
| [FioriHeaderTestTags](../-fiori-header-test-tags/index.md) |
| [FioriDataTableTestTags](../../com.sap.cloud.mobile.fiori.compose.datatable.ui/-fiori-data-table-test-tags/index.md) |
| [DatePickerTestTags](../../com.sap.cloud.mobile.fiori.compose.datepicker.ui/-date-picker-test-tags/index.md) |
| [DateTimePickerFormCellTestTags](../../com.sap.cloud.mobile.fiori.compose.datepicker.ui/-date-time-picker-form-cell-test-tags/index.md) |
| [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md) |
| [FioriDropdownMenuTestTags](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-dropdown-menu-test-tags/index.md) |
| [FioriIllustratedMessageTestTags](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message-test-tags/index.md) |
| [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md) |
| [FioriKeyValueCellTestTags](../../com.sap.cloud.mobile.fiori.compose.keyvaluecell.ui/-fiori-key-value-cell-test-tags/index.md) |
| [FioriKpiTestTags](../../com.sap.cloud.mobile.fiori.compose.kpi.ui/-fiori-kpi-test-tags/index.md) |
| [FioriStatusInfoLabelTestTags](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-status-info-label-test-tags/index.md) |
| [ListPickerTestTags](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker-test-tags/index.md) |
| [ListPickerSectionHeaderTestTags](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker-section-header-test-tags/index.md) |
| [FioriNavigationBarTestTags](../../com.sap.cloud.mobile.fiori.compose.navigation.ui/-fiori-navigation-bar-test-tags/index.md) |
| [FioriNavigationDrawerTestTags](../../com.sap.cloud.mobile.fiori.compose.navigation.ui/-fiori-navigation-drawer-test-tags/index.md) |
| [FioriNavigationRailTestTags](../../com.sap.cloud.mobile.fiori.compose.navigation.ui/-fiori-navigation-rail-test-tags/index.md) |
| [FioriCollectionViewTestTags](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-collection-view-test-tags/index.md) |
| [FioriObjectCellTestTags](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-test-tags/index.md) |
| [FioriObjectHeaderTestTags](../../com.sap.cloud.mobile.fiori.compose.objectheader.ui/-fiori-object-header-test-tags/index.md) |
| [IconLabelTestTags](../../com.sap.cloud.mobile.fiori.compose.objectheader.ui/-icon-label-test-tags/index.md) |
| [FioriPrivacyNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.privacy/-fiori-privacy-notice-test-tags/index.md) |
| [FioriProfileHeaderTestTags](../../com.sap.cloud.mobile.fiori.compose.profileheader.ui/-fiori-profile-header-test-tags/index.md) |
| [FioriProgressIndicatorTestTags](../../com.sap.cloud.mobile.fiori.compose.progressindicator/-fiori-progress-indicator-test-tags/index.md) |
| [FioriRatingTestTags](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-fiori-rating-test-tags/index.md) |
| [SectionHeaderFooterTestTags](../../com.sap.cloud.mobile.fiori.compose.section/-section-header-footer-test-tags/index.md) |
| [SignatureCaptureTestTags](../../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-test-tags/index.md) |
| [FioriSliderTestTags](../../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-test-tags/index.md) |
| [FioriFilterBarTestTags](../../com.sap.cloud.mobile.fiori.compose.sort.ui/-fiori-filter-bar-test-tags/index.md) |
| [FioriMultiSortTestTags](../../com.sap.cloud.mobile.fiori.compose.sort.ui/-fiori-multi-sort-test-tags/index.md) |
| [FioriSortFilterDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.sort.ui/-fiori-sort-filter-dialog-test-tags/index.md) |
| [FioriStepperTestTags](../../com.sap.cloud.mobile.fiori.compose.stepper.ui/-fiori-stepper-test-tags/index.md) |
| [StepperProgressTestTags](../../com.sap.cloud.mobile.fiori.compose.stepprogress/-stepper-progress-test-tags/index.md) |
| [FioriSwitchTestTags](../../com.sap.cloud.mobile.fiori.compose.switch.ui/-fiori-switch-test-tags/index.md) |
| [FioriTagsRowTestTags](../../com.sap.cloud.mobile.fiori.compose.tag.ui/-fiori-tags-row-test-tags/index.md) |
| [FioriTextFieldTestTags](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-test-tags/index.md) |
| [TopBarMenuTestTags](../../com.sap.cloud.mobile.fiori.compose.topbarmenu/-top-bar-menu-test-tags/index.md) |

## Constructors

| | |
|---|---|
| [FioriBaseTestTags](-fiori-base-test-tags.md) | [JVM]<br>constructor(identifier: String? = null) |

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](identifier.md) | [JVM]<br>open val [identifier](identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
