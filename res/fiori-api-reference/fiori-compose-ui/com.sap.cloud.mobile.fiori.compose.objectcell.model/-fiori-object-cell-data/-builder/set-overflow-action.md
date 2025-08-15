//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriObjectCellData](../index.md)/[Builder](index.md)/[setOverflowAction](set-overflow-action.md)

# setOverflowAction

[JVM]\
fun [setOverflowAction](set-overflow-action.md)(menuItems: List&lt;[FioriMenuItem](../../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md)&gt;?, action: ([FioriMenuItem](../../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit): [FioriObjectCellData.Builder](index.md)

Set the overflow actions for the cell.

#### Parameters

JVM

| | |
|---|---|
| menuItems | A list of `FioriMenuItem` representing the overflow menu items. |
| action | Callback invoked when a menu item is selected.<br>-     **menuItem**: The selected `FioriMenuItem`. -     **index**: The index of the selected item in the list, or `null` if not applicable. |
