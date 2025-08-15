//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [DrawerItemType](-drawer-item-type/index.md) | [JVM]<br>enum [DrawerItemType](-drawer-item-type/index.md) : Enum&lt;[DrawerItemType](-drawer-item-type/index.md)&gt; |
| [FioriDrawerData](-fiori-drawer-data/index.md) | [JVM]<br>data class [FioriDrawerData](-fiori-drawer-data/index.md)(val navigationItems: List&lt;[FioriDrawerItemData](-fiori-drawer-item-data/index.md)&gt;, val headline: String? = null, val profileHeaderData: [FioriDrawerProfileHeaderData](-fiori-drawer-profile-header-data/index.md)? = null) |
| [FioriDrawerItemData](-fiori-drawer-item-data/index.md) | [JVM]<br>data class [FioriDrawerItemData](-fiori-drawer-item-data/index.md)(val type: [DrawerItemType](-drawer-item-type/index.md), val destination: [FioriNavigationItemData](-fiori-navigation-item-data/index.md)? = null, val sectionHeaderText: String? = null) |
| [FioriDrawerProfileHeaderData](-fiori-drawer-profile-header-data/index.md) | [JVM]<br>data class [FioriDrawerProfileHeaderData](-fiori-drawer-profile-header-data/index.md)(val profileAvatar: [ImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-image-thumbnail/index.md), val nameText: String? = null, val detailsText: String? = null) |
| [FioriNavigationBarData](-fiori-navigation-bar-data/index.md) | [JVM]<br>data class [FioriNavigationBarData](-fiori-navigation-bar-data/index.md)(val navigationItems: List&lt;[FioriNavigationItemData](-fiori-navigation-item-data/index.md)&gt;, val labelVisibility: [LabelVisibility](-label-visibility/index.md) = LabelVisibility.LABELED) |
| [FioriNavigationItemData](-fiori-navigation-item-data/index.md) | [JVM]<br>data class [FioriNavigationItemData](-fiori-navigation-item-data/index.md)(val selectedIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), val unselectedIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), val label: String, var onClick: () -&gt; Unit, var selected: Boolean = false, val hasBadge: Boolean = false, val badgeText: String? = null, val isSmallBadge: Boolean = false) |
| [FioriNavigationRailData](-fiori-navigation-rail-data/index.md) | [JVM]<br>data class [FioriNavigationRailData](-fiori-navigation-rail-data/index.md)(val navigationItems: List&lt;[FioriNavigationItemData](-fiori-navigation-item-data/index.md)&gt;, val navigationRailHeader: [FioriNavigationRailHeader](-fiori-navigation-rail-header/index.md)? = null, val labelVisibility: [LabelVisibility](-label-visibility/index.md) = LabelVisibility.SELECTED) |
| [FioriNavigationRailHeader](-fiori-navigation-rail-header/index.md) | [JVM]<br>data class [FioriNavigationRailHeader](-fiori-navigation-rail-header/index.md)(val headerType: [HeaderType](-header-type/index.md) = HeaderType.PROFILE, val profileAlignment: [HeaderProfileAlignment](-header-profile-alignment/index.md) = HeaderProfileAlignment.TOP, val profileInitial: String? = null, val profileAvatar: [ImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-image-thumbnail/index.md)? = null, val floatingActionButton: @ComposableColumnScope.() -&gt; Unit = {}) |
| [HeaderProfileAlignment](-header-profile-alignment/index.md) | [JVM]<br>enum [HeaderProfileAlignment](-header-profile-alignment/index.md) : Enum&lt;[HeaderProfileAlignment](-header-profile-alignment/index.md)&gt; |
| [HeaderType](-header-type/index.md) | [JVM]<br>enum [HeaderType](-header-type/index.md) : Enum&lt;[HeaderType](-header-type/index.md)&gt; |
| [LabelVisibility](-label-visibility/index.md) | [JVM]<br>enum [LabelVisibility](-label-visibility/index.md) : Enum&lt;[LabelVisibility](-label-visibility/index.md)&gt; |
