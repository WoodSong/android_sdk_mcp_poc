//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer](../index.md)/[FioriNativeFileViewerActivity](index.md)

# FioriNativeFileViewerActivity

[JVM]\
open class [FioriNativeFileViewerActivity](index.md) : ComponentActivity

Note that you should not try to create an intent using this class directly, as the full path of this class may not be found. This is because the full path will be {Your Application Package Name}/com.sap.cloud.mobile.fiori.compose.nativefileviewer.FioriNativeFileViewerActivity.

Using an extended class in your project can resolve this issue.

## Constructors

| | |
|---|---|
| [FioriNativeFileViewerActivity](-fiori-native-file-viewer-activity.md) | [JVM]<br>constructor() |

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Functions

| Name | Summary |
|---|---|
| [addContentView](index.md#-505172292%2FFunctions%2F1885615859) | [JVM]<br>open override fun [addContentView](index.md#-505172292%2FFunctions%2F1885615859)(view: View?, params: ViewGroup.LayoutParams?) |
| [addMenuProvider](index.md#611431305%2FFunctions%2F1885615859) | [JVM]<br>open override fun [addMenuProvider](index.md#611431305%2FFunctions%2F1885615859)(provider: MenuProvider)<br>open override fun [addMenuProvider](index.md#-2078314118%2FFunctions%2F1885615859)(provider: MenuProvider, owner: LifecycleOwner)<br>open override fun [addMenuProvider](index.md#1125675585%2FFunctions%2F1885615859)(provider: MenuProvider, owner: LifecycleOwner, state: Lifecycle.State) |
| [addOnConfigurationChangedListener](index.md#1581793821%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnConfigurationChangedListener](index.md#1581793821%2FFunctions%2F1885615859)(listener: Consumer&lt;Configuration&gt;) |
| [addOnContextAvailableListener](index.md#1898328035%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnContextAvailableListener](index.md#1898328035%2FFunctions%2F1885615859)(listener: OnContextAvailableListener) |
| [addOnMultiWindowModeChangedListener](index.md#-1199833290%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnMultiWindowModeChangedListener](index.md#-1199833290%2FFunctions%2F1885615859)(listener: Consumer&lt;MultiWindowModeChangedInfo&gt;) |
| [addOnNewIntentListener](index.md#94061289%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnNewIntentListener](index.md#94061289%2FFunctions%2F1885615859)(listener: Consumer&lt;Intent&gt;) |
| [addOnPictureInPictureModeChangedListener](index.md#892913762%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnPictureInPictureModeChangedListener](index.md#892913762%2FFunctions%2F1885615859)(listener: Consumer&lt;PictureInPictureModeChangedInfo&gt;) |
| [addOnTrimMemoryListener](index.md#-94317946%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnTrimMemoryListener](index.md#-94317946%2FFunctions%2F1885615859)(listener: Consumer&lt;Int&gt;) |
| [addOnUserLeaveHintListener](index.md#-1186416953%2FFunctions%2F1885615859) | [JVM]<br>override fun [addOnUserLeaveHintListener](index.md#-1186416953%2FFunctions%2F1885615859)(listener: Runnable) |
| [applyOverrideConfiguration](index.md#1950433422%2FFunctions%2F1885615859) | [JVM]<br>open fun [applyOverrideConfiguration](index.md#1950433422%2FFunctions%2F1885615859)(p0: Configuration) |
| [bindIsolatedService](index.md#926130332%2FFunctions%2F1885615859) | [JVM]<br>open fun [bindIsolatedService](index.md#926130332%2FFunctions%2F1885615859)(p0: Intent, p1: Context.BindServiceFlags, p2: String, p3: Executor, p4: ServiceConnection): Boolean<br>open override fun [bindIsolatedService](index.md#-936523269%2FFunctions%2F1885615859)(p0: Intent, p1: Int, p2: String, p3: Executor, p4: ServiceConnection): Boolean |
| [bindService](index.md#446529550%2FFunctions%2F1885615859) | [JVM]<br>open override fun [bindService](index.md#446529550%2FFunctions%2F1885615859)(p0: Intent, p1: ServiceConnection, p2: Context.BindServiceFlags): Boolean<br>open override fun [bindService](index.md#2022335150%2FFunctions%2F1885615859)(p0: Intent, p1: ServiceConnection, p2: Int): Boolean<br>open override fun [bindService](index.md#1220120143%2FFunctions%2F1885615859)(p0: Intent, p1: Context.BindServiceFlags, p2: Executor, p3: ServiceConnection): Boolean<br>open override fun [bindService](index.md#-764880913%2FFunctions%2F1885615859)(p0: Intent, p1: Int, p2: Executor, p3: ServiceConnection): Boolean |
| [bindServiceAsUser](index.md#-158488848%2FFunctions%2F1885615859) | [JVM]<br>open override fun [bindServiceAsUser](index.md#-158488848%2FFunctions%2F1885615859)(p0: Intent, p1: ServiceConnection, p2: Context.BindServiceFlags, p3: UserHandle): Boolean<br>open override fun [bindServiceAsUser](index.md#-365950384%2FFunctions%2F1885615859)(p0: Intent, p1: ServiceConnection, p2: Int, p3: UserHandle): Boolean |
| [checkCallingOrSelfPermission](index.md#-315710025%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkCallingOrSelfPermission](index.md#-315710025%2FFunctions%2F1885615859)(p0: String): Int |
| [checkCallingOrSelfUriPermission](index.md#832829402%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkCallingOrSelfUriPermission](index.md#832829402%2FFunctions%2F1885615859)(p0: Uri, p1: Int): Int |
| [checkCallingOrSelfUriPermissions](index.md#-1013919811%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkCallingOrSelfUriPermissions](index.md#-1013919811%2FFunctions%2F1885615859)(p0: MutableList&lt;Uri&gt;, p1: Int): IntArray |
| [checkCallingPermission](index.md#893466952%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkCallingPermission](index.md#893466952%2FFunctions%2F1885615859)(p0: String): Int |
| [checkCallingUriPermission](index.md#1348946283%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkCallingUriPermission](index.md#1348946283%2FFunctions%2F1885615859)(p0: Uri, p1: Int): Int |
| [checkCallingUriPermissions](index.md#1966715980%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkCallingUriPermissions](index.md#1966715980%2FFunctions%2F1885615859)(p0: MutableList&lt;Uri&gt;, p1: Int): IntArray |
| [checkContentUriPermissionFull](index.md#-618837711%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkContentUriPermissionFull](index.md#-618837711%2FFunctions%2F1885615859)(p0: Uri, p1: Int, p2: Int, p3: Int): Int |
| [checkPermission](index.md#-1698615512%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkPermission](index.md#-1698615512%2FFunctions%2F1885615859)(p0: String, p1: Int, p2: Int): Int |
| [checkSelfPermission](index.md#1389999028%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkSelfPermission](index.md#1389999028%2FFunctions%2F1885615859)(p0: String): Int |
| [checkUriPermission](index.md#2104701707%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkUriPermission](index.md#2104701707%2FFunctions%2F1885615859)(p0: Uri, p1: Int, p2: Int, p3: Int): Int<br>open override fun [checkUriPermission](index.md#1290765996%2FFunctions%2F1885615859)(p0: Uri?, p1: String?, p2: String?, p3: Int, p4: Int, p5: Int): Int |
| [checkUriPermissions](index.md#-1934262484%2FFunctions%2F1885615859) | [JVM]<br>open override fun [checkUriPermissions](index.md#-1934262484%2FFunctions%2F1885615859)(p0: MutableList&lt;Uri&gt;, p1: Int, p2: Int, p3: Int): IntArray |
| [clearOverrideActivityTransition](index.md#1689858961%2FFunctions%2F1885615859) | [JVM]<br>open fun [clearOverrideActivityTransition](index.md#1689858961%2FFunctions%2F1885615859)(p0: Int) |
| [clearWallpaper](index.md#-1564108334%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~clearWallpaper~~](index.md#-1564108334%2FFunctions%2F1885615859)() |
| [closeContextMenu](index.md#1442022420%2FFunctions%2F1885615859) | [JVM]<br>open fun [closeContextMenu](index.md#1442022420%2FFunctions%2F1885615859)() |
| [closeOptionsMenu](index.md#-1235587707%2FFunctions%2F1885615859) | [JVM]<br>open fun [closeOptionsMenu](index.md#-1235587707%2FFunctions%2F1885615859)() |
| [createAttributionContext](index.md#1250560058%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createAttributionContext](index.md#1250560058%2FFunctions%2F1885615859)(p0: String?): Context |
| [createConfigurationContext](index.md#-1154826084%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createConfigurationContext](index.md#-1154826084%2FFunctions%2F1885615859)(p0: Configuration): Context |
| [createContext](index.md#1358229057%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createContext](index.md#1358229057%2FFunctions%2F1885615859)(p0: ContextParams): Context |
| [createContextForSplit](index.md#1654585621%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createContextForSplit](index.md#1654585621%2FFunctions%2F1885615859)(p0: String): Context |
| [createDeviceContext](index.md#-1549365964%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createDeviceContext](index.md#-1549365964%2FFunctions%2F1885615859)(p0: Int): Context |
| [createDeviceProtectedStorageContext](index.md#-2131343837%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createDeviceProtectedStorageContext](index.md#-2131343837%2FFunctions%2F1885615859)(): Context |
| [createDisplayContext](index.md#-296982170%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createDisplayContext](index.md#-296982170%2FFunctions%2F1885615859)(p0: Display): Context |
| [createPackageContext](index.md#212314043%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createPackageContext](index.md#212314043%2FFunctions%2F1885615859)(p0: String, p1: Int): Context |
| [createPendingResult](index.md#-286030396%2FFunctions%2F1885615859) | [JVM]<br>open fun [createPendingResult](index.md#-286030396%2FFunctions%2F1885615859)(p0: Int, p1: Intent, p2: Int): PendingIntent |
| [createWindowContext](index.md#-1685281025%2FFunctions%2F1885615859) | [JVM]<br>open override fun [createWindowContext](index.md#-1685281025%2FFunctions%2F1885615859)(p0: Int, p1: Bundle?): Context<br>open override fun [createWindowContext](index.md#291506760%2FFunctions%2F1885615859)(p0: Display, p1: Int, p2: Bundle?): Context |
| [databaseList](index.md#-2015717810%2FFunctions%2F1885615859) | [JVM]<br>open override fun [databaseList](index.md#-2015717810%2FFunctions%2F1885615859)(): Array&lt;String&gt; |
| [deleteDatabase](index.md#1521633731%2FFunctions%2F1885615859) | [JVM]<br>open override fun [deleteDatabase](index.md#1521633731%2FFunctions%2F1885615859)(p0: String): Boolean |
| [deleteFile](index.md#-1794089596%2FFunctions%2F1885615859) | [JVM]<br>open override fun [deleteFile](index.md#-1794089596%2FFunctions%2F1885615859)(p0: String): Boolean |
| [deleteSharedPreferences](index.md#-1249690503%2FFunctions%2F1885615859) | [JVM]<br>open override fun [deleteSharedPreferences](index.md#-1249690503%2FFunctions%2F1885615859)(p0: String): Boolean |
| [dismissDialog](index.md#-115118948%2FFunctions%2F1885615859) | [JVM]<br>fun [~~dismissDialog~~](index.md#-115118948%2FFunctions%2F1885615859)(p0: Int) |
| [dismissKeyboardShortcutsHelper](index.md#-819509184%2FFunctions%2F1885615859) | [JVM]<br>fun [dismissKeyboardShortcutsHelper](index.md#-819509184%2FFunctions%2F1885615859)() |
| [dispatchGenericMotionEvent](index.md#-1136387127%2FFunctions%2F1885615859) | [JVM]<br>open override fun [dispatchGenericMotionEvent](index.md#-1136387127%2FFunctions%2F1885615859)(p0: MotionEvent): Boolean |
| [dispatchKeyEvent](index.md#-586174768%2FFunctions%2F1885615859) | [JVM]<br>open override fun [dispatchKeyEvent](index.md#-586174768%2FFunctions%2F1885615859)(event: KeyEvent): Boolean |
| [dispatchKeyShortcutEvent](index.md#564099754%2FFunctions%2F1885615859) | [JVM]<br>open override fun [dispatchKeyShortcutEvent](index.md#564099754%2FFunctions%2F1885615859)(event: KeyEvent): Boolean |
| [dispatchPopulateAccessibilityEvent](index.md#-636023982%2FFunctions%2F1885615859) | [JVM]<br>open override fun [dispatchPopulateAccessibilityEvent](index.md#-636023982%2FFunctions%2F1885615859)(p0: AccessibilityEvent): Boolean |
| [dispatchTouchEvent](index.md#1308980251%2FFunctions%2F1885615859) | [JVM]<br>open override fun [dispatchTouchEvent](index.md#1308980251%2FFunctions%2F1885615859)(p0: MotionEvent): Boolean |
| [dispatchTrackballEvent](index.md#-639240474%2FFunctions%2F1885615859) | [JVM]<br>open override fun [dispatchTrackballEvent](index.md#-639240474%2FFunctions%2F1885615859)(p0: MotionEvent): Boolean |
| [dump](index.md#309058198%2FFunctions%2F1885615859) | [JVM]<br>open fun [dump](index.md#309058198%2FFunctions%2F1885615859)(p0: String, p1: FileDescriptor?, p2: PrintWriter, p3: Array&lt;String&gt;?) |
| [enforceCallingOrSelfPermission](index.md#-373876383%2FFunctions%2F1885615859) | [JVM]<br>open override fun [enforceCallingOrSelfPermission](index.md#-373876383%2FFunctions%2F1885615859)(p0: String, p1: String?) |
| [enforceCallingOrSelfUriPermission](index.md#1996391077%2FFunctions%2F1885615859) | [JVM]<br>open override fun [enforceCallingOrSelfUriPermission](index.md#1996391077%2FFunctions%2F1885615859)(p0: Uri, p1: Int, p2: String) |
| [enforceCallingPermission](index.md#577330480%2FFunctions%2F1885615859) | [JVM]<br>open override fun [enforceCallingPermission](index.md#577330480%2FFunctions%2F1885615859)(p0: String, p1: String?) |
| [enforceCallingUriPermission](index.md#370165494%2FFunctions%2F1885615859) | [JVM]<br>open override fun [enforceCallingUriPermission](index.md#370165494%2FFunctions%2F1885615859)(p0: Uri, p1: Int, p2: String) |
| [enforcePermission](index.md#-1911070116%2FFunctions%2F1885615859) | [JVM]<br>open override fun [enforcePermission](index.md#-1911070116%2FFunctions%2F1885615859)(p0: String, p1: Int, p2: Int, p3: String?) |
| [enforceUriPermission](index.md#-2129139702%2FFunctions%2F1885615859) | [JVM]<br>open override fun [enforceUriPermission](index.md#-2129139702%2FFunctions%2F1885615859)(p0: Uri, p1: Int, p2: Int, p3: Int, p4: String)<br>open override fun [enforceUriPermission](index.md#355973580%2FFunctions%2F1885615859)(p0: Uri?, p1: String?, p2: String?, p3: Int, p4: Int, p5: Int, p6: String?) |
| [enterPictureInPictureMode](index.md#-1210453766%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~enterPictureInPictureMode~~](index.md#-1210453766%2FFunctions%2F1885615859)()<br>open fun [enterPictureInPictureMode](index.md#-248336243%2FFunctions%2F1885615859)(p0: PictureInPictureParams): Boolean |
| [fileList](index.md#1346241261%2FFunctions%2F1885615859) | [JVM]<br>open override fun [fileList](index.md#1346241261%2FFunctions%2F1885615859)(): Array&lt;String&gt; |
| [findViewById](index.md#-1318620520%2FFunctions%2F1885615859) | [JVM]<br>open fun &lt;[T](index.md#-1318620520%2FFunctions%2F1885615859) : View&gt; [findViewById](index.md#-1318620520%2FFunctions%2F1885615859)(p0: Int): [T](index.md#-1318620520%2FFunctions%2F1885615859) |
| [finish](index.md#1048858871%2FFunctions%2F1885615859) | [JVM]<br>open fun [finish](index.md#1048858871%2FFunctions%2F1885615859)() |
| [finishActivity](index.md#-1038546362%2FFunctions%2F1885615859) | [JVM]<br>open fun [finishActivity](index.md#-1038546362%2FFunctions%2F1885615859)(p0: Int) |
| [finishActivityFromChild](index.md#921929624%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~finishActivityFromChild~~](index.md#921929624%2FFunctions%2F1885615859)(p0: Activity, p1: Int) |
| [finishAffinity](index.md#-635508049%2FFunctions%2F1885615859) | [JVM]<br>open fun [finishAffinity](index.md#-635508049%2FFunctions%2F1885615859)() |
| [finishAfterTransition](index.md#-1828020174%2FFunctions%2F1885615859) | [JVM]<br>open fun [finishAfterTransition](index.md#-1828020174%2FFunctions%2F1885615859)() |
| [finishAndRemoveTask](index.md#96995203%2FFunctions%2F1885615859) | [JVM]<br>open fun [finishAndRemoveTask](index.md#96995203%2FFunctions%2F1885615859)() |
| [finishFromChild](index.md#-765143882%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~finishFromChild~~](index.md#-765143882%2FFunctions%2F1885615859)(p0: Activity) |
| [getActionBar](index.md#-2108225789%2FFunctions%2F1885615859) | [JVM]<br>open fun [getActionBar](index.md#-2108225789%2FFunctions%2F1885615859)(): ActionBar? |
| [getActivity](../../com.sap.cloud.mobile.fiori.compose.docscanner/get-activity.md) | [JVM]<br>fun Context.[getActivity](../../com.sap.cloud.mobile.fiori.compose.docscanner/get-activity.md)(): ComponentActivity? |
| [getApplication](index.md#1526237776%2FFunctions%2F1885615859) | [JVM]<br>fun [getApplication](index.md#1526237776%2FFunctions%2F1885615859)(): Application |
| [getApplicationContext](index.md#720574270%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getApplicationContext](index.md#720574270%2FFunctions%2F1885615859)(): Context |
| [getApplicationInfo](index.md#875309695%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getApplicationInfo](index.md#875309695%2FFunctions%2F1885615859)(): ApplicationInfo |
| [getAssets](index.md#-1028304091%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getAssets](index.md#-1028304091%2FFunctions%2F1885615859)(): AssetManager |
| [getAttributionSource](index.md#745115299%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getAttributionSource](index.md#745115299%2FFunctions%2F1885615859)(): AttributionSource |
| [getAttributionTag](index.md#-2059689374%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getAttributionTag](index.md#-2059689374%2FFunctions%2F1885615859)(): String? |
| [getBaseContext](index.md#1836627711%2FFunctions%2F1885615859) | [JVM]<br>open fun [getBaseContext](index.md#1836627711%2FFunctions%2F1885615859)(): Context |
| [getCacheDir](index.md#-803358382%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCacheDir](index.md#-803358382%2FFunctions%2F1885615859)(): File |
| [getCaller](index.md#-2117334321%2FFunctions%2F1885615859) | [JVM]<br>open fun [getCaller](index.md#-2117334321%2FFunctions%2F1885615859)(): ComponentCaller? |
| [getCallingActivity](index.md#-2093832307%2FFunctions%2F1885615859) | [JVM]<br>open fun [getCallingActivity](index.md#-2093832307%2FFunctions%2F1885615859)(): ComponentName? |
| [getCallingPackage](index.md#-1745389992%2FFunctions%2F1885615859) | [JVM]<br>open fun [getCallingPackage](index.md#-1745389992%2FFunctions%2F1885615859)(): String? |
| [getChangingConfigurations](index.md#-1601610448%2FFunctions%2F1885615859) | [JVM]<br>open fun [getChangingConfigurations](index.md#-1601610448%2FFunctions%2F1885615859)(): Int |
| [getClassLoader](index.md#1242041746%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getClassLoader](index.md#1242041746%2FFunctions%2F1885615859)(): ClassLoader |
| [getCodeCacheDir](index.md#1138511077%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCodeCacheDir](index.md#1138511077%2FFunctions%2F1885615859)(): File |
| [getColor](index.md#1612713529%2FFunctions%2F1885615859) | [JVM]<br>fun [getColor](index.md#1612713529%2FFunctions%2F1885615859)(p0: Int): Int |
| [getColorStateList](index.md#49622702%2FFunctions%2F1885615859) | [JVM]<br>fun [getColorStateList](index.md#49622702%2FFunctions%2F1885615859)(p0: Int): ColorStateList |
| [getComponentName](index.md#-1710268232%2FFunctions%2F1885615859) | [JVM]<br>open fun [getComponentName](index.md#-1710268232%2FFunctions%2F1885615859)(): ComponentName |
| [getContentResolver](index.md#-1924753378%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getContentResolver](index.md#-1924753378%2FFunctions%2F1885615859)(): ContentResolver |
| [getContentScene](index.md#261968391%2FFunctions%2F1885615859) | [JVM]<br>open fun [getContentScene](index.md#261968391%2FFunctions%2F1885615859)(): Scene |
| [getContentTransitionManager](index.md#1914863227%2FFunctions%2F1885615859) | [JVM]<br>open fun [getContentTransitionManager](index.md#1914863227%2FFunctions%2F1885615859)(): TransitionManager |
| [getCurrentCaller](index.md#-1469026564%2FFunctions%2F1885615859) | [JVM]<br>open fun [getCurrentCaller](index.md#-1469026564%2FFunctions%2F1885615859)(): ComponentCaller |
| [getCurrentFocus](index.md#-1699869637%2FFunctions%2F1885615859) | [JVM]<br>open fun [getCurrentFocus](index.md#-1699869637%2FFunctions%2F1885615859)(): View? |
| [getDatabasePath](index.md#1182335943%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDatabasePath](index.md#1182335943%2FFunctions%2F1885615859)(p0: String): File |
| [getDataDir](index.md#666732474%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDataDir](index.md#666732474%2FFunctions%2F1885615859)(): File |
| [getDeviceId](index.md#1895269292%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDeviceId](index.md#1895269292%2FFunctions%2F1885615859)(): Int |
| [getDir](index.md#264472777%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDir](index.md#264472777%2FFunctions%2F1885615859)(p0: String, p1: Int): File |
| [getDisplay](index.md#488073307%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDisplay](index.md#488073307%2FFunctions%2F1885615859)(): Display |
| [getDrawable](index.md#-953197380%2FFunctions%2F1885615859) | [JVM]<br>fun [getDrawable](index.md#-953197380%2FFunctions%2F1885615859)(p0: Int): Drawable? |
| [getExternalCacheDir](index.md#544398023%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getExternalCacheDir](index.md#544398023%2FFunctions%2F1885615859)(): File? |
| [getExternalCacheDirs](index.md#1262724320%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getExternalCacheDirs](index.md#1262724320%2FFunctions%2F1885615859)(): Array&lt;File&gt; |
| [getExternalFilesDir](index.md#-1987272293%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getExternalFilesDir](index.md#-1987272293%2FFunctions%2F1885615859)(p0: String?): File? |
| [getExternalFilesDirs](index.md#-2070683431%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getExternalFilesDirs](index.md#-2070683431%2FFunctions%2F1885615859)(p0: String): Array&lt;File&gt; |
| [getExternalMediaDirs](index.md#1078368190%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getExternalMediaDirs](index.md#1078368190%2FFunctions%2F1885615859)(): Array&lt;File&gt; |
| [getExtraData](index.md#1645840591%2FFunctions%2F1885615859) | [JVM]<br>open fun &lt;[T](index.md#1645840591%2FFunctions%2F1885615859) : ComponentActivity.ExtraData&gt; [~~getExtraData~~](index.md#1645840591%2FFunctions%2F1885615859)(extraDataClass: Class&lt;[T](index.md#1645840591%2FFunctions%2F1885615859)&gt;): [T](index.md#1645840591%2FFunctions%2F1885615859)? |
| [getFilesDir](index.md#-2018610489%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getFilesDir](index.md#-2018610489%2FFunctions%2F1885615859)(): File |
| [getFileStreamPath](index.md#-1523976920%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getFileStreamPath](index.md#-1523976920%2FFunctions%2F1885615859)(p0: String): File |
| [getFragmentManager](index.md#1444016003%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~getFragmentManager~~](index.md#1444016003%2FFunctions%2F1885615859)(): FragmentManager |
| [getInitialCaller](index.md#1833589713%2FFunctions%2F1885615859) | [JVM]<br>open fun [getInitialCaller](index.md#1833589713%2FFunctions%2F1885615859)(): ComponentCaller |
| [getIntent](index.md#-1000759074%2FFunctions%2F1885615859) | [JVM]<br>open fun [getIntent](index.md#-1000759074%2FFunctions%2F1885615859)(): Intent |
| [getLastNonConfigurationInstance](index.md#-977658074%2FFunctions%2F1885615859) | [JVM]<br>open fun [getLastNonConfigurationInstance](index.md#-977658074%2FFunctions%2F1885615859)(): Any? |
| [getLaunchedFromPackage](index.md#1686929302%2FFunctions%2F1885615859) | [JVM]<br>open fun [getLaunchedFromPackage](index.md#1686929302%2FFunctions%2F1885615859)(): String? |
| [getLaunchedFromUid](index.md#1232516684%2FFunctions%2F1885615859) | [JVM]<br>open fun [getLaunchedFromUid](index.md#1232516684%2FFunctions%2F1885615859)(): Int |
| [getLayoutInflater](index.md#-755744763%2FFunctions%2F1885615859) | [JVM]<br>open fun [getLayoutInflater](index.md#-755744763%2FFunctions%2F1885615859)(): LayoutInflater |
| [getLoaderManager](index.md#2145988102%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~getLoaderManager~~](index.md#2145988102%2FFunctions%2F1885615859)(): LoaderManager |
| [getLocalClassName](index.md#-376937214%2FFunctions%2F1885615859) | [JVM]<br>open fun [getLocalClassName](index.md#-376937214%2FFunctions%2F1885615859)(): String |
| [getMainExecutor](index.md#1205639281%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getMainExecutor](index.md#1205639281%2FFunctions%2F1885615859)(): Executor |
| [getMainLooper](index.md#400244339%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getMainLooper](index.md#400244339%2FFunctions%2F1885615859)(): Looper |
| [getMaxNumPictureInPictureActions](index.md#-1704478464%2FFunctions%2F1885615859) | [JVM]<br>open fun [getMaxNumPictureInPictureActions](index.md#-1704478464%2FFunctions%2F1885615859)(): Int |
| [getMediaController](index.md#-1703977600%2FFunctions%2F1885615859) | [JVM]<br>fun [getMediaController](index.md#-1703977600%2FFunctions%2F1885615859)(): MediaController |
| [getMenuInflater](index.md#-1926517840%2FFunctions%2F1885615859) | [JVM]<br>open fun [getMenuInflater](index.md#-1926517840%2FFunctions%2F1885615859)(): MenuInflater |
| [getNoBackupFilesDir](index.md#1811406884%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getNoBackupFilesDir](index.md#1811406884%2FFunctions%2F1885615859)(): File |
| [getObbDir](index.md#252787007%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getObbDir](index.md#252787007%2FFunctions%2F1885615859)(): File |
| [getObbDirs](index.md#812717416%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getObbDirs](index.md#812717416%2FFunctions%2F1885615859)(): Array&lt;File&gt; |
| [getOnBackInvokedDispatcher](index.md#-1524217389%2FFunctions%2F1885615859) | [JVM]<br>open fun [getOnBackInvokedDispatcher](index.md#-1524217389%2FFunctions%2F1885615859)(): OnBackInvokedDispatcher |
| [getOpPackageName](index.md#-814243443%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getOpPackageName](index.md#-814243443%2FFunctions%2F1885615859)(): String |
| [getPackageCodePath](index.md#-1681869883%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPackageCodePath](index.md#-1681869883%2FFunctions%2F1885615859)(): String |
| [getPackageManager](index.md#224992758%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPackageManager](index.md#224992758%2FFunctions%2F1885615859)(): PackageManager |
| [getPackageName](index.md#-1158183924%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPackageName](index.md#-1158183924%2FFunctions%2F1885615859)(): String |
| [getPackageResourcePath](index.md#512700484%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPackageResourcePath](index.md#512700484%2FFunctions%2F1885615859)(): String |
| [getParams](index.md#-417920553%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getParams](index.md#-417920553%2FFunctions%2F1885615859)(): ContextParams? |
| [getParent](index.md#-78472560%2FFunctions%2F1885615859) | [JVM]<br>fun [~~getParent~~](index.md#-78472560%2FFunctions%2F1885615859)(): Activity |
| [getParentActivityIntent](index.md#1492932869%2FFunctions%2F1885615859) | [JVM]<br>open fun [getParentActivityIntent](index.md#1492932869%2FFunctions%2F1885615859)(): Intent? |
| [getPreferences](index.md#-427727546%2FFunctions%2F1885615859) | [JVM]<br>open fun [getPreferences](index.md#-427727546%2FFunctions%2F1885615859)(p0: Int): SharedPreferences |
| [getReferrer](index.md#-581473925%2FFunctions%2F1885615859) | [JVM]<br>open fun [getReferrer](index.md#-581473925%2FFunctions%2F1885615859)(): Uri? |
| [getRequestedOrientation](index.md#1038606840%2FFunctions%2F1885615859) | [JVM]<br>open fun [getRequestedOrientation](index.md#1038606840%2FFunctions%2F1885615859)(): Int |
| [getResources](index.md#801963981%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getResources](index.md#801963981%2FFunctions%2F1885615859)(): Resources |
| [getSearchEvent](index.md#-630770%2FFunctions%2F1885615859) | [JVM]<br>fun [getSearchEvent](index.md#-630770%2FFunctions%2F1885615859)(): SearchEvent |
| [getSharedPreferences](index.md#1470789827%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getSharedPreferences](index.md#1470789827%2FFunctions%2F1885615859)(p0: String, p1: Int): SharedPreferences |
| [getSplashScreen](index.md#-382132249%2FFunctions%2F1885615859) | [JVM]<br>fun [getSplashScreen](index.md#-382132249%2FFunctions%2F1885615859)(): SplashScreen |
| [getString](index.md#-1083071447%2FFunctions%2F1885615859) | [JVM]<br>fun [getString](index.md#-1083071447%2FFunctions%2F1885615859)(p0: Int): String<br>fun [getString](index.md#1906424039%2FFunctions%2F1885615859)(p0: Int, vararg p1: Any): String |
| [getSystemService](index.md#1869678890%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getSystemService](index.md#1869678890%2FFunctions%2F1885615859)(p0: String): Any<br>fun &lt;[T](index.md#-1033418729%2FFunctions%2F1885615859) : Any&gt; [getSystemService](index.md#-1033418729%2FFunctions%2F1885615859)(p0: Class&lt;[T](index.md#-1033418729%2FFunctions%2F1885615859)&gt;): [T](index.md#-1033418729%2FFunctions%2F1885615859) |
| [getSystemServiceName](index.md#-1607307550%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getSystemServiceName](index.md#-1607307550%2FFunctions%2F1885615859)(p0: Class&lt;*&gt;): String? |
| [getTaskId](index.md#-1226887558%2FFunctions%2F1885615859) | [JVM]<br>open fun [getTaskId](index.md#-1226887558%2FFunctions%2F1885615859)(): Int |
| [getText](index.md#-1417941683%2FFunctions%2F1885615859) | [JVM]<br>fun [getText](index.md#-1417941683%2FFunctions%2F1885615859)(p0: Int): CharSequence |
| [getTheme](index.md#945814313%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getTheme](index.md#945814313%2FFunctions%2F1885615859)(): Resources.Theme |
| [getTitle](index.md#671976584%2FFunctions%2F1885615859) | [JVM]<br>fun [getTitle](index.md#671976584%2FFunctions%2F1885615859)(): CharSequence |
| [getTitleColor](index.md#-815012881%2FFunctions%2F1885615859) | [JVM]<br>fun [getTitleColor](index.md#-815012881%2FFunctions%2F1885615859)(): Int |
| [getVoiceInteractor](index.md#819156245%2FFunctions%2F1885615859) | [JVM]<br>open fun [getVoiceInteractor](index.md#819156245%2FFunctions%2F1885615859)(): VoiceInteractor |
| [getVolumeControlStream](index.md#714135997%2FFunctions%2F1885615859) | [JVM]<br>fun [getVolumeControlStream](index.md#714135997%2FFunctions%2F1885615859)(): Int |
| [getWallpaper](index.md#-721579237%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~getWallpaper~~](index.md#-721579237%2FFunctions%2F1885615859)(): Drawable |
| [getWallpaperDesiredMinimumHeight](index.md#-662155776%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~getWallpaperDesiredMinimumHeight~~](index.md#-662155776%2FFunctions%2F1885615859)(): Int |
| [getWallpaperDesiredMinimumWidth](index.md#295343597%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~getWallpaperDesiredMinimumWidth~~](index.md#295343597%2FFunctions%2F1885615859)(): Int |
| [getWindow](index.md#1004659210%2FFunctions%2F1885615859) | [JVM]<br>open fun [getWindow](index.md#1004659210%2FFunctions%2F1885615859)(): Window |
| [getWindowManager](index.md#-130996765%2FFunctions%2F1885615859) | [JVM]<br>open fun [getWindowManager](index.md#-130996765%2FFunctions%2F1885615859)(): WindowManager |
| [grantUriPermission](index.md#715282874%2FFunctions%2F1885615859) | [JVM]<br>open override fun [grantUriPermission](index.md#715282874%2FFunctions%2F1885615859)(p0: String, p1: Uri, p2: Int) |
| [hasWindowFocus](index.md#-27928292%2FFunctions%2F1885615859) | [JVM]<br>open fun [hasWindowFocus](index.md#-27928292%2FFunctions%2F1885615859)(): Boolean |
| [initializeViewTreeOwners](index.md#1060146220%2FFunctions%2F1885615859) | [JVM]<br>open fun [initializeViewTreeOwners](index.md#1060146220%2FFunctions%2F1885615859)() |
| [invalidateMenu](index.md#-594312987%2FFunctions%2F1885615859) | [JVM]<br>open override fun [invalidateMenu](index.md#-594312987%2FFunctions%2F1885615859)() |
| [invalidateOptionsMenu](index.md#-1233339634%2FFunctions%2F1885615859) | [JVM]<br>open fun [invalidateOptionsMenu](index.md#-1233339634%2FFunctions%2F1885615859)() |
| [isActivityTransitionRunning](index.md#1073823551%2FFunctions%2F1885615859) | [JVM]<br>open fun [isActivityTransitionRunning](index.md#1073823551%2FFunctions%2F1885615859)(): Boolean |
| [isChangingConfigurations](index.md#1931207062%2FFunctions%2F1885615859) | [JVM]<br>open fun [isChangingConfigurations](index.md#1931207062%2FFunctions%2F1885615859)(): Boolean |
| [isChild](index.md#1947658526%2FFunctions%2F1885615859) | [JVM]<br>fun [~~isChild~~](index.md#1947658526%2FFunctions%2F1885615859)(): Boolean |
| [isDestroyed](index.md#-423188415%2FFunctions%2F1885615859) | [JVM]<br>open fun [isDestroyed](index.md#-423188415%2FFunctions%2F1885615859)(): Boolean |
| [isDeviceProtectedStorage](index.md#1565618010%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isDeviceProtectedStorage](index.md#1565618010%2FFunctions%2F1885615859)(): Boolean |
| [isFinishing](index.md#-1522152277%2FFunctions%2F1885615859) | [JVM]<br>open fun [isFinishing](index.md#-1522152277%2FFunctions%2F1885615859)(): Boolean |
| [isImmersive](index.md#80260575%2FFunctions%2F1885615859) | [JVM]<br>open fun [isImmersive](index.md#80260575%2FFunctions%2F1885615859)(): Boolean |
| [isInMultiWindowMode](index.md#49252659%2FFunctions%2F1885615859) | [JVM]<br>open fun [isInMultiWindowMode](index.md#49252659%2FFunctions%2F1885615859)(): Boolean |
| [isInPictureInPictureMode](index.md#-1297157635%2FFunctions%2F1885615859) | [JVM]<br>open fun [isInPictureInPictureMode](index.md#-1297157635%2FFunctions%2F1885615859)(): Boolean |
| [isLaunchedFromBubble](index.md#386928344%2FFunctions%2F1885615859) | [JVM]<br>open fun [isLaunchedFromBubble](index.md#386928344%2FFunctions%2F1885615859)(): Boolean |
| [isLocalVoiceInteractionSupported](index.md#-1903895843%2FFunctions%2F1885615859) | [JVM]<br>open fun [isLocalVoiceInteractionSupported](index.md#-1903895843%2FFunctions%2F1885615859)(): Boolean |
| [isRestricted](index.md#-1776278686%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isRestricted](index.md#-1776278686%2FFunctions%2F1885615859)(): Boolean |
| [isTaskRoot](index.md#2027112825%2FFunctions%2F1885615859) | [JVM]<br>open fun [isTaskRoot](index.md#2027112825%2FFunctions%2F1885615859)(): Boolean |
| [isUiContext](index.md#2131014658%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isUiContext](index.md#2131014658%2FFunctions%2F1885615859)(): Boolean |
| [isVoiceInteraction](index.md#-1356218592%2FFunctions%2F1885615859) | [JVM]<br>open fun [isVoiceInteraction](index.md#-1356218592%2FFunctions%2F1885615859)(): Boolean |
| [isVoiceInteractionRoot](index.md#-1896831266%2FFunctions%2F1885615859) | [JVM]<br>open fun [isVoiceInteractionRoot](index.md#-1896831266%2FFunctions%2F1885615859)(): Boolean |
| [managedQuery](index.md#1633132857%2FFunctions%2F1885615859) | [JVM]<br>fun [~~managedQuery~~](index.md#1633132857%2FFunctions%2F1885615859)(p0: Uri, p1: Array&lt;String&gt;, p2: String, p3: Array&lt;String&gt;, p4: String): Cursor |
| [moveDatabaseFrom](index.md#-1531556325%2FFunctions%2F1885615859) | [JVM]<br>open override fun [moveDatabaseFrom](index.md#-1531556325%2FFunctions%2F1885615859)(p0: Context, p1: String): Boolean |
| [moveSharedPreferencesFrom](index.md#-336755131%2FFunctions%2F1885615859) | [JVM]<br>open override fun [moveSharedPreferencesFrom](index.md#-336755131%2FFunctions%2F1885615859)(p0: Context, p1: String): Boolean |
| [moveTaskToBack](index.md#-1282212521%2FFunctions%2F1885615859) | [JVM]<br>open fun [moveTaskToBack](index.md#-1282212521%2FFunctions%2F1885615859)(p0: Boolean): Boolean |
| [navigateUpTo](index.md#-1674464237%2FFunctions%2F1885615859) | [JVM]<br>open fun [navigateUpTo](index.md#-1674464237%2FFunctions%2F1885615859)(p0: Intent): Boolean |
| [navigateUpToFromChild](index.md#1538020645%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~navigateUpToFromChild~~](index.md#1538020645%2FFunctions%2F1885615859)(p0: Activity, p1: Intent): Boolean |
| [obtainStyledAttributes](index.md#1790084466%2FFunctions%2F1885615859) | [JVM]<br>fun [obtainStyledAttributes](index.md#1790084466%2FFunctions%2F1885615859)(p0: IntArray): TypedArray<br>fun [obtainStyledAttributes](index.md#-1642243463%2FFunctions%2F1885615859)(p0: AttributeSet?, p1: IntArray): TypedArray<br>fun [obtainStyledAttributes](index.md#-1436889597%2FFunctions%2F1885615859)(p0: Int, p1: IntArray): TypedArray<br>fun [obtainStyledAttributes](index.md#1344552345%2FFunctions%2F1885615859)(p0: AttributeSet?, p1: IntArray, p2: Int, p3: Int): TypedArray |
| [onActionModeFinished](index.md#841259903%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onActionModeFinished](index.md#841259903%2FFunctions%2F1885615859)(p0: ActionMode) |
| [onActionModeStarted](index.md#-312043496%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onActionModeStarted](index.md#-312043496%2FFunctions%2F1885615859)(p0: ActionMode) |
| [onActivityReenter](index.md#799400472%2FFunctions%2F1885615859) | [JVM]<br>open fun [onActivityReenter](index.md#799400472%2FFunctions%2F1885615859)(p0: Int, p1: Intent) |
| [onActivityResult](index.md#-898889669%2FFunctions%2F1885615859) | [JVM]<br>open fun [onActivityResult](index.md#-898889669%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: Intent?, p3: ComponentCaller) |
| [onAttachedToWindow](index.md#353137244%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onAttachedToWindow](index.md#353137244%2FFunctions%2F1885615859)() |
| [onAttachFragment](index.md#-194096070%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~onAttachFragment~~](index.md#-194096070%2FFunctions%2F1885615859)(p0: Fragment) |
| [onBackPressed](index.md#1244181503%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~onBackPressed~~](index.md#1244181503%2FFunctions%2F1885615859)() |
| [onConfigurationChanged](index.md#1632619660%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onConfigurationChanged](index.md#1632619660%2FFunctions%2F1885615859)(newConfig: Configuration) |
| [onContentChanged](index.md#379969392%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onContentChanged](index.md#379969392%2FFunctions%2F1885615859)() |
| [onContextItemSelected](index.md#1812307060%2FFunctions%2F1885615859) | [JVM]<br>open fun [onContextItemSelected](index.md#1812307060%2FFunctions%2F1885615859)(p0: MenuItem): Boolean |
| [onContextMenuClosed](index.md#306528228%2FFunctions%2F1885615859) | [JVM]<br>open fun [onContextMenuClosed](index.md#306528228%2FFunctions%2F1885615859)(p0: Menu) |
| [onCreate](index.md#1495493222%2FFunctions%2F1885615859) | [JVM]<br>open fun [onCreate](index.md#1495493222%2FFunctions%2F1885615859)(p0: Bundle?, p1: PersistableBundle?) |
| [onCreateContextMenu](index.md#-1293424512%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onCreateContextMenu](index.md#-1293424512%2FFunctions%2F1885615859)(p0: ContextMenu, p1: View, p2: ContextMenu.ContextMenuInfo) |
| [onCreateDescription](index.md#1717196879%2FFunctions%2F1885615859) | [JVM]<br>open fun [onCreateDescription](index.md#1717196879%2FFunctions%2F1885615859)(): CharSequence? |
| [onCreateNavigateUpTaskStack](index.md#2062770608%2FFunctions%2F1885615859) | [JVM]<br>open fun [onCreateNavigateUpTaskStack](index.md#2062770608%2FFunctions%2F1885615859)(p0: TaskStackBuilder) |
| [onCreateOptionsMenu](index.md#-825108757%2FFunctions%2F1885615859) | [JVM]<br>open fun [onCreateOptionsMenu](index.md#-825108757%2FFunctions%2F1885615859)(p0: Menu): Boolean |
| [onCreatePanelMenu](index.md#-694036789%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onCreatePanelMenu](index.md#-694036789%2FFunctions%2F1885615859)(featureId: Int, menu: Menu): Boolean |
| [onCreatePanelView](index.md#-691578688%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onCreatePanelView](index.md#-691578688%2FFunctions%2F1885615859)(p0: Int): View? |
| [onCreateThumbnail](index.md#203639607%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~onCreateThumbnail~~](index.md#203639607%2FFunctions%2F1885615859)(p0: Bitmap, p1: Canvas): Boolean |
| [onCreateView](index.md#-1918397358%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onCreateView](index.md#-1918397358%2FFunctions%2F1885615859)(p0: String, p1: Context, p2: AttributeSet): View?<br>open override fun [onCreateView](index.md#-440552105%2FFunctions%2F1885615859)(p0: View?, p1: String, p2: Context, p3: AttributeSet): View? |
| [onDetachedFromWindow](index.md#808892479%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onDetachedFromWindow](index.md#808892479%2FFunctions%2F1885615859)() |
| [onEnterAnimationComplete](index.md#1066137542%2FFunctions%2F1885615859) | [JVM]<br>open fun [onEnterAnimationComplete](index.md#1066137542%2FFunctions%2F1885615859)() |
| [onGenericMotionEvent](index.md#1628846596%2FFunctions%2F1885615859) | [JVM]<br>open fun [onGenericMotionEvent](index.md#1628846596%2FFunctions%2F1885615859)(p0: MotionEvent): Boolean |
| [onGetDirectActions](index.md#1666408073%2FFunctions%2F1885615859) | [JVM]<br>open fun [onGetDirectActions](index.md#1666408073%2FFunctions%2F1885615859)(p0: CancellationSignal, p1: Consumer&lt;MutableList&lt;DirectAction&gt;&gt;) |
| [onKeyDown](index.md#-1567192054%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onKeyDown](index.md#-1567192054%2FFunctions%2F1885615859)(p0: Int, p1: KeyEvent): Boolean |
| [onKeyLongPress](index.md#1340579935%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onKeyLongPress](index.md#1340579935%2FFunctions%2F1885615859)(p0: Int, p1: KeyEvent): Boolean |
| [onKeyMultiple](index.md#441707645%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onKeyMultiple](index.md#441707645%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: KeyEvent): Boolean |
| [onKeyShortcut](index.md#1852777318%2FFunctions%2F1885615859) | [JVM]<br>open fun [onKeyShortcut](index.md#1852777318%2FFunctions%2F1885615859)(p0: Int, p1: KeyEvent): Boolean |
| [onKeyUp](index.md#37075185%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onKeyUp](index.md#37075185%2FFunctions%2F1885615859)(p0: Int, p1: KeyEvent): Boolean |
| [onLocalVoiceInteractionStarted](index.md#-1083603883%2FFunctions%2F1885615859) | [JVM]<br>open fun [onLocalVoiceInteractionStarted](index.md#-1083603883%2FFunctions%2F1885615859)() |
| [onLocalVoiceInteractionStopped](index.md#-1292435319%2FFunctions%2F1885615859) | [JVM]<br>open fun [onLocalVoiceInteractionStopped](index.md#-1292435319%2FFunctions%2F1885615859)() |
| [onLowMemory](index.md#-1356917798%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onLowMemory](index.md#-1356917798%2FFunctions%2F1885615859)() |
| [onMenuItemSelected](index.md#902152312%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onMenuItemSelected](index.md#902152312%2FFunctions%2F1885615859)(featureId: Int, item: MenuItem): Boolean |
| [onMenuOpened](index.md#-357118245%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onMenuOpened](index.md#-357118245%2FFunctions%2F1885615859)(p0: Int, p1: Menu): Boolean |
| [onMultiWindowModeChanged](index.md#-619850883%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~onMultiWindowModeChanged~~](index.md#-619850883%2FFunctions%2F1885615859)(isInMultiWindowMode: Boolean)<br>open override fun [onMultiWindowModeChanged](index.md#1446971916%2FFunctions%2F1885615859)(isInMultiWindowMode: Boolean, newConfig: Configuration) |
| [onNavigateUp](index.md#272358303%2FFunctions%2F1885615859) | [JVM]<br>open fun [onNavigateUp](index.md#272358303%2FFunctions%2F1885615859)(): Boolean |
| [onNavigateUpFromChild](index.md#-706598130%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~onNavigateUpFromChild~~](index.md#-706598130%2FFunctions%2F1885615859)(p0: Activity): Boolean |
| [onNewIntent](index.md#673765386%2FFunctions%2F1885615859) | [JVM]<br>open fun [onNewIntent](index.md#673765386%2FFunctions%2F1885615859)(p0: Intent, p1: ComponentCaller) |
| [onOptionsItemSelected](index.md#-506784605%2FFunctions%2F1885615859) | [JVM]<br>open fun [onOptionsItemSelected](index.md#-506784605%2FFunctions%2F1885615859)(p0: MenuItem): Boolean |
| [onOptionsMenuClosed](index.md#1188579155%2FFunctions%2F1885615859) | [JVM]<br>open fun [onOptionsMenuClosed](index.md#1188579155%2FFunctions%2F1885615859)(p0: Menu) |
| [onPanelClosed](index.md#1071254594%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onPanelClosed](index.md#1071254594%2FFunctions%2F1885615859)(featureId: Int, menu: Menu) |
| [onPerformDirectAction](index.md#-1343051192%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPerformDirectAction](index.md#-1343051192%2FFunctions%2F1885615859)(p0: String, p1: Bundle, p2: CancellationSignal, p3: Consumer&lt;Bundle&gt;) |
| [onPictureInPictureModeChanged](index.md#2039040009%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~onPictureInPictureModeChanged~~](index.md#2039040009%2FFunctions%2F1885615859)(isInPictureInPictureMode: Boolean)<br>open override fun [onPictureInPictureModeChanged](index.md#191257496%2FFunctions%2F1885615859)(isInPictureInPictureMode: Boolean, newConfig: Configuration) |
| [onPictureInPictureRequested](index.md#-631987684%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPictureInPictureRequested](index.md#-631987684%2FFunctions%2F1885615859)(): Boolean |
| [onPictureInPictureUiStateChanged](index.md#-1210218221%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPictureInPictureUiStateChanged](index.md#-1210218221%2FFunctions%2F1885615859)(p0: PictureInPictureUiState) |
| [onPointerCaptureChanged](index.md#755634413%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPointerCaptureChanged](index.md#755634413%2FFunctions%2F1885615859)(p0: Boolean) |
| [onPostCreate](index.md#-1126572378%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPostCreate](index.md#-1126572378%2FFunctions%2F1885615859)(p0: Bundle?, p1: PersistableBundle?) |
| [onPrepareNavigateUpTaskStack](index.md#-366149865%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPrepareNavigateUpTaskStack](index.md#-366149865%2FFunctions%2F1885615859)(p0: TaskStackBuilder) |
| [onPrepareOptionsMenu](index.md#-90596124%2FFunctions%2F1885615859) | [JVM]<br>open fun [onPrepareOptionsMenu](index.md#-90596124%2FFunctions%2F1885615859)(p0: Menu): Boolean |
| [onPreparePanel](index.md#1084795592%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onPreparePanel](index.md#1084795592%2FFunctions%2F1885615859)(featureId: Int, view: View?, menu: Menu): Boolean |
| [onProvideAssistContent](index.md#1232228773%2FFunctions%2F1885615859) | [JVM]<br>open fun [onProvideAssistContent](index.md#1232228773%2FFunctions%2F1885615859)(p0: AssistContent) |
| [onProvideAssistData](index.md#1477722778%2FFunctions%2F1885615859) | [JVM]<br>open fun [onProvideAssistData](index.md#1477722778%2FFunctions%2F1885615859)(p0: Bundle) |
| [onProvideKeyboardShortcuts](index.md#-1927998462%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onProvideKeyboardShortcuts](index.md#-1927998462%2FFunctions%2F1885615859)(p0: MutableList&lt;KeyboardShortcutGroup&gt;, p1: Menu?, p2: Int) |
| [onProvideReferrer](index.md#89494607%2FFunctions%2F1885615859) | [JVM]<br>open fun [onProvideReferrer](index.md#89494607%2FFunctions%2F1885615859)(): Uri |
| [onRequestPermissionsResult](index.md#1679198085%2FFunctions%2F1885615859) | [JVM]<br>open fun [onRequestPermissionsResult](index.md#1679198085%2FFunctions%2F1885615859)(p0: Int, p1: Array&lt;String&gt;, p2: IntArray, p3: Int)<br>open override fun [~~onRequestPermissionsResult~~](index.md#1692690765%2FFunctions%2F1885615859)(requestCode: Int, permissions: Array&lt;String&gt;, grantResults: IntArray) |
| [onRestoreInstanceState](index.md#2129192468%2FFunctions%2F1885615859) | [JVM]<br>open fun [onRestoreInstanceState](index.md#2129192468%2FFunctions%2F1885615859)(p0: Bundle?, p1: PersistableBundle?) |
| [onRetainCustomNonConfigurationInstance](index.md#-2134745620%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~onRetainCustomNonConfigurationInstance~~](index.md#-2134745620%2FFunctions%2F1885615859)(): Any? |
| [onRetainNonConfigurationInstance](index.md#-535503907%2FFunctions%2F1885615859) | [JVM]<br>override fun [onRetainNonConfigurationInstance](index.md#-535503907%2FFunctions%2F1885615859)(): Any? |
| [onSaveInstanceState](index.md#811680277%2FFunctions%2F1885615859) | [JVM]<br>open fun [onSaveInstanceState](index.md#811680277%2FFunctions%2F1885615859)(p0: Bundle, p1: PersistableBundle) |
| [onSearchRequested](index.md#1896099401%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onSearchRequested](index.md#1896099401%2FFunctions%2F1885615859)(): Boolean<br>open override fun [onSearchRequested](index.md#1053649730%2FFunctions%2F1885615859)(p0: SearchEvent?): Boolean |
| [onStateNotSaved](index.md#1764681514%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~onStateNotSaved~~](index.md#1764681514%2FFunctions%2F1885615859)() |
| [onTopResumedActivityChanged](index.md#1063399889%2FFunctions%2F1885615859) | [JVM]<br>open fun [onTopResumedActivityChanged](index.md#1063399889%2FFunctions%2F1885615859)(p0: Boolean) |
| [onTouchEvent](index.md#-1666515626%2FFunctions%2F1885615859) | [JVM]<br>open fun [onTouchEvent](index.md#-1666515626%2FFunctions%2F1885615859)(p0: MotionEvent): Boolean |
| [onTrackballEvent](index.md#-606180703%2FFunctions%2F1885615859) | [JVM]<br>open fun [onTrackballEvent](index.md#-606180703%2FFunctions%2F1885615859)(p0: MotionEvent): Boolean |
| [onTrimMemory](index.md#-1006709253%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onTrimMemory](index.md#-1006709253%2FFunctions%2F1885615859)(level: Int) |
| [onUserInteraction](index.md#1612486344%2FFunctions%2F1885615859) | [JVM]<br>open fun [onUserInteraction](index.md#1612486344%2FFunctions%2F1885615859)() |
| [onVisibleBehindCanceled](index.md#1691659082%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~onVisibleBehindCanceled~~](index.md#1691659082%2FFunctions%2F1885615859)() |
| [onWindowAttributesChanged](index.md#-1250318987%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onWindowAttributesChanged](index.md#-1250318987%2FFunctions%2F1885615859)(p0: WindowManager.LayoutParams) |
| [onWindowFocusChanged](index.md#223445956%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onWindowFocusChanged](index.md#223445956%2FFunctions%2F1885615859)(p0: Boolean) |
| [onWindowStartingActionMode](index.md#524415698%2FFunctions%2F1885615859) | [JVM]<br>open override fun [onWindowStartingActionMode](index.md#524415698%2FFunctions%2F1885615859)(p0: ActionMode.Callback): ActionMode?<br>open override fun [onWindowStartingActionMode](index.md#541659979%2FFunctions%2F1885615859)(p0: ActionMode.Callback, p1: Int): ActionMode? |
| [openContextMenu](index.md#-321075321%2FFunctions%2F1885615859) | [JVM]<br>open fun [openContextMenu](index.md#-321075321%2FFunctions%2F1885615859)(p0: View) |
| [openFileInput](index.md#-436133483%2FFunctions%2F1885615859) | [JVM]<br>open override fun [openFileInput](index.md#-436133483%2FFunctions%2F1885615859)(p0: String): FileInputStream |
| [openFileOutput](index.md#-1288028519%2FFunctions%2F1885615859) | [JVM]<br>open override fun [openFileOutput](index.md#-1288028519%2FFunctions%2F1885615859)(p0: String, p1: Int): FileOutputStream |
| [openOptionsMenu](index.md#-215824675%2FFunctions%2F1885615859) | [JVM]<br>open fun [openOptionsMenu](index.md#-215824675%2FFunctions%2F1885615859)() |
| [openOrCreateDatabase](index.md#-352848248%2FFunctions%2F1885615859) | [JVM]<br>open override fun [openOrCreateDatabase](index.md#-352848248%2FFunctions%2F1885615859)(p0: String, p1: Int, p2: SQLiteDatabase.CursorFactory): SQLiteDatabase<br>open override fun [openOrCreateDatabase](index.md#1846808329%2FFunctions%2F1885615859)(p0: String, p1: Int, p2: SQLiteDatabase.CursorFactory, p3: DatabaseErrorHandler?): SQLiteDatabase |
| [overrideActivityTransition](index.md#1697183736%2FFunctions%2F1885615859) | [JVM]<br>open fun [overrideActivityTransition](index.md#1697183736%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: Int)<br>open fun [overrideActivityTransition](index.md#-1868858779%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: Int, p3: Int) |
| [overridePendingTransition](index.md#-848669009%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~overridePendingTransition~~](index.md#-848669009%2FFunctions%2F1885615859)(p0: Int, p1: Int)<br>open fun [~~overridePendingTransition~~](index.md#-529493170%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: Int) |
| [peekAvailableContext](index.md#151152734%2FFunctions%2F1885615859) | [JVM]<br>open override fun [peekAvailableContext](index.md#151152734%2FFunctions%2F1885615859)(): Context? |
| [peekWallpaper](index.md#-1166010676%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~peekWallpaper~~](index.md#-1166010676%2FFunctions%2F1885615859)(): Drawable |
| [postponeEnterTransition](index.md#1864516089%2FFunctions%2F1885615859) | [JVM]<br>open fun [postponeEnterTransition](index.md#1864516089%2FFunctions%2F1885615859)() |
| [putExtraData](index.md#665992618%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~putExtraData~~](index.md#665992618%2FFunctions%2F1885615859)(extraData: ComponentActivity.ExtraData) |
| [recreate](index.md#-2032215845%2FFunctions%2F1885615859) | [JVM]<br>open fun [recreate](index.md#-2032215845%2FFunctions%2F1885615859)() |
| [registerActivityLifecycleCallbacks](index.md#1746376759%2FFunctions%2F1885615859) | [JVM]<br>open fun [registerActivityLifecycleCallbacks](index.md#1746376759%2FFunctions%2F1885615859)(p0: Application.ActivityLifecycleCallbacks) |
| [registerComponentCallbacks](index.md#-2039313903%2FFunctions%2F1885615859) | [JVM]<br>open override fun [registerComponentCallbacks](index.md#-2039313903%2FFunctions%2F1885615859)(p0: ComponentCallbacks) |
| [registerDeviceIdChangeListener](index.md#221277319%2FFunctions%2F1885615859) | [JVM]<br>open override fun [registerDeviceIdChangeListener](index.md#221277319%2FFunctions%2F1885615859)(p0: Executor, p1: IntConsumer) |
| [registerForActivityResult](index.md#-1202400269%2FFunctions%2F1885615859) | [JVM]<br>override fun &lt;[I](index.md#-1202400269%2FFunctions%2F1885615859), [O](index.md#-1202400269%2FFunctions%2F1885615859)&gt; [registerForActivityResult](index.md#-1202400269%2FFunctions%2F1885615859)(contract: ActivityResultContract&lt;[I](index.md#-1202400269%2FFunctions%2F1885615859), [O](index.md#-1202400269%2FFunctions%2F1885615859)&gt;, callback: ActivityResultCallback&lt;[O](index.md#-1202400269%2FFunctions%2F1885615859)&gt;): ActivityResultLauncher&lt;[I](index.md#-1202400269%2FFunctions%2F1885615859)&gt;<br>override fun &lt;[I](index.md#-1139375376%2FFunctions%2F1885615859), [O](index.md#-1139375376%2FFunctions%2F1885615859)&gt; [registerForActivityResult](index.md#-1139375376%2FFunctions%2F1885615859)(contract: ActivityResultContract&lt;[I](index.md#-1139375376%2FFunctions%2F1885615859), [O](index.md#-1139375376%2FFunctions%2F1885615859)&gt;, registry: ActivityResultRegistry, callback: ActivityResultCallback&lt;[O](index.md#-1139375376%2FFunctions%2F1885615859)&gt;): ActivityResultLauncher&lt;[I](index.md#-1139375376%2FFunctions%2F1885615859)&gt; |
| [registerForContextMenu](index.md#2070422321%2FFunctions%2F1885615859) | [JVM]<br>open fun [registerForContextMenu](index.md#2070422321%2FFunctions%2F1885615859)(p0: View) |
| [registerReceiver](index.md#369060837%2FFunctions%2F1885615859) | [JVM]<br>open override fun [registerReceiver](index.md#369060837%2FFunctions%2F1885615859)(p0: BroadcastReceiver?, p1: IntentFilter): Intent?<br>open override fun [registerReceiver](index.md#180699224%2FFunctions%2F1885615859)(p0: BroadcastReceiver?, p1: IntentFilter, p2: Int): Intent?<br>open override fun [registerReceiver](index.md#1896280668%2FFunctions%2F1885615859)(p0: BroadcastReceiver?, p1: IntentFilter, p2: String?, p3: Handler?): Intent?<br>open override fun [registerReceiver](index.md#-444475007%2FFunctions%2F1885615859)(p0: BroadcastReceiver?, p1: IntentFilter, p2: String?, p3: Handler?, p4: Int): Intent? |
| [registerScreenCaptureCallback](index.md#1138477327%2FFunctions%2F1885615859) | [JVM]<br>open fun [registerScreenCaptureCallback](index.md#1138477327%2FFunctions%2F1885615859)(p0: Executor, p1: Activity.ScreenCaptureCallback) |
| [releaseInstance](index.md#1568969140%2FFunctions%2F1885615859) | [JVM]<br>open fun [releaseInstance](index.md#1568969140%2FFunctions%2F1885615859)(): Boolean |
| [removeDialog](index.md#1722688284%2FFunctions%2F1885615859) | [JVM]<br>fun [~~removeDialog~~](index.md#1722688284%2FFunctions%2F1885615859)(p0: Int) |
| [removeMenuProvider](index.md#-1544602520%2FFunctions%2F1885615859) | [JVM]<br>open override fun [removeMenuProvider](index.md#-1544602520%2FFunctions%2F1885615859)(provider: MenuProvider) |
| [removeOnConfigurationChangedListener](index.md#2138271518%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnConfigurationChangedListener](index.md#2138271518%2FFunctions%2F1885615859)(listener: Consumer&lt;Configuration&gt;) |
| [removeOnContextAvailableListener](index.md#-2046743102%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnContextAvailableListener](index.md#-2046743102%2FFunctions%2F1885615859)(listener: OnContextAvailableListener) |
| [removeOnMultiWindowModeChangedListener](index.md#-209732651%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnMultiWindowModeChangedListener](index.md#-209732651%2FFunctions%2F1885615859)(listener: Consumer&lt;MultiWindowModeChangedInfo&gt;) |
| [removeOnNewIntentListener](index.md#-1845614934%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnNewIntentListener](index.md#-1845614934%2FFunctions%2F1885615859)(listener: Consumer&lt;Intent&gt;) |
| [removeOnPictureInPictureModeChangedListener](index.md#902597185%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnPictureInPictureModeChangedListener](index.md#902597185%2FFunctions%2F1885615859)(listener: Consumer&lt;PictureInPictureModeChangedInfo&gt;) |
| [removeOnTrimMemoryListener](index.md#1640414565%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnTrimMemoryListener](index.md#1640414565%2FFunctions%2F1885615859)(listener: Consumer&lt;Int&gt;) |
| [removeOnUserLeaveHintListener](index.md#-2046760090%2FFunctions%2F1885615859) | [JVM]<br>override fun [removeOnUserLeaveHintListener](index.md#-2046760090%2FFunctions%2F1885615859)(listener: Runnable) |
| [removeStickyBroadcast](index.md#-1734837009%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~removeStickyBroadcast~~](index.md#-1734837009%2FFunctions%2F1885615859)(p0: Intent) |
| [removeStickyBroadcastAsUser](index.md#588277431%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~removeStickyBroadcastAsUser~~](index.md#588277431%2FFunctions%2F1885615859)(p0: Intent, p1: UserHandle) |
| [reportFullyDrawn](index.md#1513000075%2FFunctions%2F1885615859) | [JVM]<br>open override fun [reportFullyDrawn](index.md#1513000075%2FFunctions%2F1885615859)() |
| [requestDragAndDropPermissions](index.md#1897880531%2FFunctions%2F1885615859) | [JVM]<br>open fun [requestDragAndDropPermissions](index.md#1897880531%2FFunctions%2F1885615859)(p0: DragEvent): DragAndDropPermissions |
| [requestFullscreenMode](index.md#1820407242%2FFunctions%2F1885615859) | [JVM]<br>open fun [requestFullscreenMode](index.md#1820407242%2FFunctions%2F1885615859)(p0: Int, p1: OutcomeReceiver&lt;Void, Throwable&gt;?) |
| [requestOpenInBrowserEducation](index.md#-726292878%2FFunctions%2F1885615859) | [JVM]<br>fun [requestOpenInBrowserEducation](index.md#-726292878%2FFunctions%2F1885615859)() |
| [requestPermissions](index.md#-118591778%2FFunctions%2F1885615859) | [JVM]<br>fun [requestPermissions](index.md#-118591778%2FFunctions%2F1885615859)(p0: Array&lt;String&gt;, p1: Int)<br>fun [requestPermissions](index.md#730519487%2FFunctions%2F1885615859)(p0: Array&lt;String&gt;, p1: Int, p2: Int) |
| [requestShowKeyboardShortcuts](index.md#602908592%2FFunctions%2F1885615859) | [JVM]<br>fun [requestShowKeyboardShortcuts](index.md#602908592%2FFunctions%2F1885615859)() |
| [requestVisibleBehind](index.md#-240253806%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~requestVisibleBehind~~](index.md#-240253806%2FFunctions%2F1885615859)(p0: Boolean): Boolean |
| [requestWindowFeature](index.md#1008014993%2FFunctions%2F1885615859) | [JVM]<br>fun [requestWindowFeature](index.md#1008014993%2FFunctions%2F1885615859)(p0: Int): Boolean |
| [requireViewById](index.md#595482482%2FFunctions%2F1885615859) | [JVM]<br>fun &lt;[T](index.md#595482482%2FFunctions%2F1885615859) : View&gt; [requireViewById](index.md#595482482%2FFunctions%2F1885615859)(p0: Int): [T](index.md#595482482%2FFunctions%2F1885615859) |
| [revokeSelfPermissionOnKill](index.md#71314554%2FFunctions%2F1885615859) | [JVM]<br>open fun [revokeSelfPermissionOnKill](index.md#71314554%2FFunctions%2F1885615859)(p0: String) |
| [revokeSelfPermissionsOnKill](index.md#-1222544766%2FFunctions%2F1885615859) | [JVM]<br>open override fun [revokeSelfPermissionsOnKill](index.md#-1222544766%2FFunctions%2F1885615859)(p0: MutableCollection&lt;String&gt;) |
| [revokeUriPermission](index.md#-1459364395%2FFunctions%2F1885615859) | [JVM]<br>open override fun [revokeUriPermission](index.md#-1459364395%2FFunctions%2F1885615859)(p0: Uri, p1: Int)<br>open override fun [revokeUriPermission](index.md#-401097840%2FFunctions%2F1885615859)(p0: String, p1: Uri, p2: Int) |
| [runOnUiThread](index.md#1975015607%2FFunctions%2F1885615859) | [JVM]<br>fun [runOnUiThread](index.md#1975015607%2FFunctions%2F1885615859)(p0: Runnable) |
| [sendBroadcast](index.md#689861098%2FFunctions%2F1885615859) | [JVM]<br>open override fun [sendBroadcast](index.md#689861098%2FFunctions%2F1885615859)(p0: Intent)<br>open override fun [sendBroadcast](index.md#281415540%2FFunctions%2F1885615859)(p0: Intent, p1: String?)<br>open override fun [sendBroadcast](index.md#839382041%2FFunctions%2F1885615859)(p0: Intent, p1: String?, p2: Bundle?) |
| [sendBroadcastAsUser](index.md#288711986%2FFunctions%2F1885615859) | [JVM]<br>open override fun [sendBroadcastAsUser](index.md#288711986%2FFunctions%2F1885615859)(p0: Intent, p1: UserHandle)<br>open override fun [sendBroadcastAsUser](index.md#546382636%2FFunctions%2F1885615859)(p0: Intent, p1: UserHandle, p2: String?) |
| [sendBroadcastWithMultiplePermissions](index.md#298882104%2FFunctions%2F1885615859) | [JVM]<br>open fun [sendBroadcastWithMultiplePermissions](index.md#298882104%2FFunctions%2F1885615859)(p0: Intent, p1: Array&lt;String&gt;) |
| [sendOrderedBroadcast](index.md#-2119529981%2FFunctions%2F1885615859) | [JVM]<br>open override fun [sendOrderedBroadcast](index.md#-2119529981%2FFunctions%2F1885615859)(p0: Intent, p1: String?)<br>open override fun [sendOrderedBroadcast](index.md#842266922%2FFunctions%2F1885615859)(p0: Intent, p1: String?, p2: Bundle?)<br>open override fun [sendOrderedBroadcast](index.md#2070291024%2FFunctions%2F1885615859)(p0: Intent, p1: String?, p2: BroadcastReceiver?, p3: Handler?, p4: Int, p5: String?, p6: Bundle?)<br>open override fun [sendOrderedBroadcast](index.md#165974519%2FFunctions%2F1885615859)(p0: Intent, p1: String?, p2: Bundle?, p3: BroadcastReceiver?, p4: Handler?, p5: Int, p6: String?, p7: Bundle?)<br>open override fun [sendOrderedBroadcast](index.md#-1131561336%2FFunctions%2F1885615859)(p0: Intent, p1: String?, p2: String?, p3: BroadcastReceiver?, p4: Handler?, p5: Int, p6: String?, p7: Bundle?)<br>open fun [sendOrderedBroadcast](index.md#1922483713%2FFunctions%2F1885615859)(p0: Intent, p1: Int, p2: String?, p3: String?, p4: BroadcastReceiver?, p5: Handler?, p6: String?, p7: Bundle?, p8: Bundle?) |
| [sendOrderedBroadcastAsUser](index.md#1495784840%2FFunctions%2F1885615859) | [JVM]<br>open override fun [sendOrderedBroadcastAsUser](index.md#1495784840%2FFunctions%2F1885615859)(p0: Intent, p1: UserHandle, p2: String?, p3: BroadcastReceiver?, p4: Handler?, p5: Int, p6: String?, p7: Bundle?) |
| [sendStickyBroadcast](index.md#112235123%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~sendStickyBroadcast~~](index.md#112235123%2FFunctions%2F1885615859)(p0: Intent)<br>open override fun [~~sendStickyBroadcast~~](index.md#-118572358%2FFunctions%2F1885615859)(p0: Intent, p1: Bundle?) |
| [sendStickyBroadcastAsUser](index.md#-669462981%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~sendStickyBroadcastAsUser~~](index.md#-669462981%2FFunctions%2F1885615859)(p0: Intent, p1: UserHandle) |
| [sendStickyOrderedBroadcast](index.md#758100831%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~sendStickyOrderedBroadcast~~](index.md#758100831%2FFunctions%2F1885615859)(p0: Intent, p1: BroadcastReceiver?, p2: Handler?, p3: Int, p4: String?, p5: Bundle?) |
| [sendStickyOrderedBroadcastAsUser](index.md#1135629991%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~sendStickyOrderedBroadcastAsUser~~](index.md#1135629991%2FFunctions%2F1885615859)(p0: Intent, p1: UserHandle, p2: BroadcastReceiver?, p3: Handler?, p4: Int, p5: String?, p6: Bundle?) |
| [setActionBar](index.md#-1108993724%2FFunctions%2F1885615859) | [JVM]<br>open fun [setActionBar](index.md#-1108993724%2FFunctions%2F1885615859)(p0: Toolbar?) |
| [setAllowCrossUidActivitySwitchFromBelow](index.md#-817301016%2FFunctions%2F1885615859) | [JVM]<br>open fun [setAllowCrossUidActivitySwitchFromBelow](index.md#-817301016%2FFunctions%2F1885615859)(p0: Boolean) |
| [setContentTransitionManager](index.md#376493809%2FFunctions%2F1885615859) | [JVM]<br>open fun [setContentTransitionManager](index.md#376493809%2FFunctions%2F1885615859)(p0: TransitionManager) |
| [setContentView](index.md#-630899085%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setContentView](index.md#-630899085%2FFunctions%2F1885615859)(view: View?)<br>open override fun [setContentView](index.md#-1018288831%2FFunctions%2F1885615859)(layoutResID: Int)<br>open override fun [setContentView](index.md#1434165851%2FFunctions%2F1885615859)(view: View?, params: ViewGroup.LayoutParams?) |
| [setDefaultKeyMode](index.md#1824989643%2FFunctions%2F1885615859) | [JVM]<br>fun [setDefaultKeyMode](index.md#1824989643%2FFunctions%2F1885615859)(p0: Int) |
| [setEnterSharedElementCallback](index.md#-1834414904%2FFunctions%2F1885615859) | [JVM]<br>open fun [setEnterSharedElementCallback](index.md#-1834414904%2FFunctions%2F1885615859)(p0: SharedElementCallback) |
| [setExitSharedElementCallback](index.md#-1951695356%2FFunctions%2F1885615859) | [JVM]<br>open fun [setExitSharedElementCallback](index.md#-1951695356%2FFunctions%2F1885615859)(p0: SharedElementCallback) |
| [setFeatureDrawable](index.md#-912515041%2FFunctions%2F1885615859) | [JVM]<br>fun [setFeatureDrawable](index.md#-912515041%2FFunctions%2F1885615859)(p0: Int, p1: Drawable) |
| [setFeatureDrawableAlpha](index.md#-892724069%2FFunctions%2F1885615859) | [JVM]<br>fun [setFeatureDrawableAlpha](index.md#-892724069%2FFunctions%2F1885615859)(p0: Int, p1: Int) |
| [setFeatureDrawableResource](index.md#1600818357%2FFunctions%2F1885615859) | [JVM]<br>fun [setFeatureDrawableResource](index.md#1600818357%2FFunctions%2F1885615859)(p0: Int, p1: Int) |
| [setFeatureDrawableUri](index.md#1884656987%2FFunctions%2F1885615859) | [JVM]<br>fun [setFeatureDrawableUri](index.md#1884656987%2FFunctions%2F1885615859)(p0: Int, p1: Uri) |
| [setFinishOnTouchOutside](index.md#-1187445989%2FFunctions%2F1885615859) | [JVM]<br>open fun [setFinishOnTouchOutside](index.md#-1187445989%2FFunctions%2F1885615859)(p0: Boolean) |
| [setImmersive](index.md#-496320618%2FFunctions%2F1885615859) | [JVM]<br>open fun [setImmersive](index.md#-496320618%2FFunctions%2F1885615859)(p0: Boolean) |
| [setInheritShowWhenLocked](index.md#-1727786731%2FFunctions%2F1885615859) | [JVM]<br>open fun [setInheritShowWhenLocked](index.md#-1727786731%2FFunctions%2F1885615859)(p0: Boolean) |
| [setIntent](index.md#-696482206%2FFunctions%2F1885615859) | [JVM]<br>open fun [setIntent](index.md#-696482206%2FFunctions%2F1885615859)(p0: Intent)<br>open fun [setIntent](index.md#42662971%2FFunctions%2F1885615859)(p0: Intent?, p1: ComponentCaller?) |
| [setLocusContext](index.md#534698986%2FFunctions%2F1885615859) | [JVM]<br>open fun [setLocusContext](index.md#534698986%2FFunctions%2F1885615859)(p0: LocusId?, p1: Bundle?) |
| [setMediaController](index.md#345348023%2FFunctions%2F1885615859) | [JVM]<br>fun [setMediaController](index.md#345348023%2FFunctions%2F1885615859)(p0: MediaController) |
| [setPictureInPictureParams](index.md#2122172224%2FFunctions%2F1885615859) | [JVM]<br>open fun [setPictureInPictureParams](index.md#2122172224%2FFunctions%2F1885615859)(p0: PictureInPictureParams) |
| [setProgress](index.md#-263997441%2FFunctions%2F1885615859) | [JVM]<br>fun [~~setProgress~~](index.md#-263997441%2FFunctions%2F1885615859)(p0: Int) |
| [setProgressBarIndeterminate](index.md#-203128674%2FFunctions%2F1885615859) | [JVM]<br>fun [~~setProgressBarIndeterminate~~](index.md#-203128674%2FFunctions%2F1885615859)(p0: Boolean) |
| [setProgressBarIndeterminateVisibility](index.md#-2105038292%2FFunctions%2F1885615859) | [JVM]<br>fun [~~setProgressBarIndeterminateVisibility~~](index.md#-2105038292%2FFunctions%2F1885615859)(p0: Boolean) |
| [setProgressBarVisibility](index.md#-22448423%2FFunctions%2F1885615859) | [JVM]<br>fun [~~setProgressBarVisibility~~](index.md#-22448423%2FFunctions%2F1885615859)(p0: Boolean) |
| [setRecentsScreenshotEnabled](index.md#431596592%2FFunctions%2F1885615859) | [JVM]<br>open fun [setRecentsScreenshotEnabled](index.md#431596592%2FFunctions%2F1885615859)(p0: Boolean) |
| [setRequestedOrientation](index.md#-502080758%2FFunctions%2F1885615859) | [JVM]<br>open fun [setRequestedOrientation](index.md#-502080758%2FFunctions%2F1885615859)(p0: Int) |
| [setResult](index.md#-540228529%2FFunctions%2F1885615859) | [JVM]<br>fun [setResult](index.md#-540228529%2FFunctions%2F1885615859)(p0: Int)<br>fun [setResult](index.md#-1158025824%2FFunctions%2F1885615859)(p0: Int, p1: Intent) |
| [setSecondaryProgress](index.md#337951913%2FFunctions%2F1885615859) | [JVM]<br>fun [~~setSecondaryProgress~~](index.md#337951913%2FFunctions%2F1885615859)(p0: Int) |
| [setShouldDockBigOverlays](index.md#279540916%2FFunctions%2F1885615859) | [JVM]<br>open fun [setShouldDockBigOverlays](index.md#279540916%2FFunctions%2F1885615859)(p0: Boolean) |
| [setShowWhenLocked](index.md#2015957586%2FFunctions%2F1885615859) | [JVM]<br>open fun [setShowWhenLocked](index.md#2015957586%2FFunctions%2F1885615859)(p0: Boolean) |
| [setTaskDescription](index.md#-1241466222%2FFunctions%2F1885615859) | [JVM]<br>open fun [setTaskDescription](index.md#-1241466222%2FFunctions%2F1885615859)(p0: ActivityManager.TaskDescription) |
| [setTheme](index.md#2081709089%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setTheme](index.md#2081709089%2FFunctions%2F1885615859)(p0: Int)<br>open fun [setTheme](index.md#-1492744364%2FFunctions%2F1885615859)(p0: Resources.Theme?) |
| [setTitle](index.md#428356874%2FFunctions%2F1885615859) | [JVM]<br>open fun [setTitle](index.md#428356874%2FFunctions%2F1885615859)(p0: CharSequence)<br>open fun [setTitle](index.md#-448484046%2FFunctions%2F1885615859)(p0: Int) |
| [setTitleColor](index.md#106206529%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~setTitleColor~~](index.md#106206529%2FFunctions%2F1885615859)(p0: Int) |
| [setTranslucent](index.md#-299059848%2FFunctions%2F1885615859) | [JVM]<br>open fun [setTranslucent](index.md#-299059848%2FFunctions%2F1885615859)(p0: Boolean): Boolean |
| [setTurnScreenOn](index.md#-1223219349%2FFunctions%2F1885615859) | [JVM]<br>open fun [setTurnScreenOn](index.md#-1223219349%2FFunctions%2F1885615859)(p0: Boolean) |
| [setVisible](index.md#-937109057%2FFunctions%2F1885615859) | [JVM]<br>open fun [setVisible](index.md#-937109057%2FFunctions%2F1885615859)(p0: Boolean) |
| [setVolumeControlStream](index.md#-2130446553%2FFunctions%2F1885615859) | [JVM]<br>fun [setVolumeControlStream](index.md#-2130446553%2FFunctions%2F1885615859)(p0: Int) |
| [setVrModeEnabled](index.md#-1342078786%2FFunctions%2F1885615859) | [JVM]<br>open fun [setVrModeEnabled](index.md#-1342078786%2FFunctions%2F1885615859)(p0: Boolean, p1: ComponentName) |
| [setWallpaper](index.md#-2108598200%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~setWallpaper~~](index.md#-2108598200%2FFunctions%2F1885615859)(p0: Bitmap)<br>open override fun [~~setWallpaper~~](index.md#-659870931%2FFunctions%2F1885615859)(p0: InputStream) |
| [shouldDockBigOverlays](index.md#1470700403%2FFunctions%2F1885615859) | [JVM]<br>open fun [shouldDockBigOverlays](index.md#1470700403%2FFunctions%2F1885615859)(): Boolean |
| [shouldShowRequestPermissionRationale](index.md#979814755%2FFunctions%2F1885615859) | [JVM]<br>open fun [shouldShowRequestPermissionRationale](index.md#979814755%2FFunctions%2F1885615859)(p0: String): Boolean<br>open fun [shouldShowRequestPermissionRationale](index.md#1115760666%2FFunctions%2F1885615859)(p0: String, p1: Int): Boolean |
| [shouldUpRecreateTask](index.md#1897505624%2FFunctions%2F1885615859) | [JVM]<br>open fun [shouldUpRecreateTask](index.md#1897505624%2FFunctions%2F1885615859)(p0: Intent): Boolean |
| [showAssist](index.md#367507473%2FFunctions%2F1885615859) | [JVM]<br>open fun [showAssist](index.md#367507473%2FFunctions%2F1885615859)(p0: Bundle): Boolean |
| [showDialog](index.md#-633351165%2FFunctions%2F1885615859) | [JVM]<br>fun [~~showDialog~~](index.md#-633351165%2FFunctions%2F1885615859)(p0: Int)<br>fun [~~showDialog~~](index.md#1685258969%2FFunctions%2F1885615859)(p0: Int, p1: Bundle): Boolean |
| [showLockTaskEscapeMessage](index.md#1477638263%2FFunctions%2F1885615859) | [JVM]<br>open fun [showLockTaskEscapeMessage](index.md#1477638263%2FFunctions%2F1885615859)() |
| [startActionMode](index.md#-839047195%2FFunctions%2F1885615859) | [JVM]<br>open fun [startActionMode](index.md#-839047195%2FFunctions%2F1885615859)(p0: ActionMode.Callback): ActionMode?<br>open fun [startActionMode](index.md#-669383592%2FFunctions%2F1885615859)(p0: ActionMode.Callback, p1: Int): ActionMode? |
| [startActivities](index.md#976395171%2FFunctions%2F1885615859) | [JVM]<br>open override fun [startActivities](index.md#976395171%2FFunctions%2F1885615859)(p0: Array&lt;Intent&gt;)<br>open override fun [startActivities](index.md#-519158902%2FFunctions%2F1885615859)(p0: Array&lt;Intent&gt;, p1: Bundle?) |
| [startActivity](index.md#129134735%2FFunctions%2F1885615859) | [JVM]<br>open override fun [startActivity](index.md#129134735%2FFunctions%2F1885615859)(p0: Intent)<br>open override fun [startActivity](index.md#-605581538%2FFunctions%2F1885615859)(p0: Intent, p1: Bundle?) |
| [startActivityForResult](index.md#-1912663485%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~startActivityForResult~~](index.md#-1912663485%2FFunctions%2F1885615859)(intent: Intent, requestCode: Int)<br>open override fun [~~startActivityForResult~~](index.md#-541587222%2FFunctions%2F1885615859)(intent: Intent, requestCode: Int, options: Bundle?) |
| [startActivityFromChild](index.md#-905015780%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~startActivityFromChild~~](index.md#-905015780%2FFunctions%2F1885615859)(p0: Activity, p1: Intent, p2: Int)<br>open fun [~~startActivityFromChild~~](index.md#-847813519%2FFunctions%2F1885615859)(p0: Activity, p1: Intent, p2: Int, p3: Bundle?) |
| [startActivityFromFragment](index.md#1518249207%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~startActivityFromFragment~~](index.md#1518249207%2FFunctions%2F1885615859)(p0: Fragment, p1: Intent, p2: Int)<br>open fun [~~startActivityFromFragment~~](index.md#384168374%2FFunctions%2F1885615859)(p0: Fragment, p1: Intent, p2: Int, p3: Bundle?) |
| [startActivityIfNeeded](index.md#-459743168%2FFunctions%2F1885615859) | [JVM]<br>open fun [startActivityIfNeeded](index.md#-459743168%2FFunctions%2F1885615859)(p0: Intent, p1: Int): Boolean<br>open fun [startActivityIfNeeded](index.md#1813641165%2FFunctions%2F1885615859)(p0: Intent, p1: Int, p2: Bundle?): Boolean |
| [startForegroundService](index.md#-291854073%2FFunctions%2F1885615859) | [JVM]<br>open override fun [startForegroundService](index.md#-291854073%2FFunctions%2F1885615859)(p0: Intent): ComponentName? |
| [startInstrumentation](index.md#-1028122110%2FFunctions%2F1885615859) | [JVM]<br>open override fun [startInstrumentation](index.md#-1028122110%2FFunctions%2F1885615859)(p0: ComponentName, p1: String?, p2: Bundle?): Boolean |
| [startIntentSender](index.md#-1364634351%2FFunctions%2F1885615859) | [JVM]<br>open override fun [startIntentSender](index.md#-1364634351%2FFunctions%2F1885615859)(p0: IntentSender, p1: Intent?, p2: Int, p3: Int, p4: Int)<br>open override fun [startIntentSender](index.md#944572252%2FFunctions%2F1885615859)(p0: IntentSender, p1: Intent?, p2: Int, p3: Int, p4: Int, p5: Bundle?) |
| [startIntentSenderForResult](index.md#858983763%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~startIntentSenderForResult~~](index.md#858983763%2FFunctions%2F1885615859)(intent: IntentSender, requestCode: Int, fillInIntent: Intent?, flagsMask: Int, flagsValues: Int, extraFlags: Int)<br>open override fun [~~startIntentSenderForResult~~](index.md#-151940134%2FFunctions%2F1885615859)(intent: IntentSender, requestCode: Int, fillInIntent: Intent?, flagsMask: Int, flagsValues: Int, extraFlags: Int, options: Bundle?) |
| [startIntentSenderFromChild](index.md#2072239265%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~startIntentSenderFromChild~~](index.md#2072239265%2FFunctions%2F1885615859)(p0: Activity, p1: IntentSender, p2: Int, p3: Intent, p4: Int, p5: Int, p6: Int)<br>open fun [~~startIntentSenderFromChild~~](index.md#474461644%2FFunctions%2F1885615859)(p0: Activity, p1: IntentSender, p2: Int, p3: Intent, p4: Int, p5: Int, p6: Int, p7: Bundle?) |
| [startLocalVoiceInteraction](index.md#1177981524%2FFunctions%2F1885615859) | [JVM]<br>open fun [startLocalVoiceInteraction](index.md#1177981524%2FFunctions%2F1885615859)(p0: Bundle) |
| [startLockTask](index.md#-1759344354%2FFunctions%2F1885615859) | [JVM]<br>open fun [startLockTask](index.md#-1759344354%2FFunctions%2F1885615859)() |
| [startManagingCursor](index.md#-1186407006%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~startManagingCursor~~](index.md#-1186407006%2FFunctions%2F1885615859)(p0: Cursor) |
| [startNextMatchingActivity](index.md#-1814455073%2FFunctions%2F1885615859) | [JVM]<br>open fun [startNextMatchingActivity](index.md#-1814455073%2FFunctions%2F1885615859)(p0: Intent): Boolean<br>open fun [startNextMatchingActivity](index.md#-1412702002%2FFunctions%2F1885615859)(p0: Intent, p1: Bundle?): Boolean |
| [startPostponedEnterTransition](index.md#1851940207%2FFunctions%2F1885615859) | [JVM]<br>open fun [startPostponedEnterTransition](index.md#1851940207%2FFunctions%2F1885615859)() |
| [startSearch](index.md#-478932714%2FFunctions%2F1885615859) | [JVM]<br>open fun [startSearch](index.md#-478932714%2FFunctions%2F1885615859)(p0: String?, p1: Boolean, p2: Bundle?, p3: Boolean) |
| [startService](index.md#1648257764%2FFunctions%2F1885615859) | [JVM]<br>open override fun [startService](index.md#1648257764%2FFunctions%2F1885615859)(p0: Intent): ComponentName? |
| [stopLocalVoiceInteraction](index.md#1860702247%2FFunctions%2F1885615859) | [JVM]<br>open fun [stopLocalVoiceInteraction](index.md#1860702247%2FFunctions%2F1885615859)() |
| [stopLockTask](index.md#-285436616%2FFunctions%2F1885615859) | [JVM]<br>open fun [stopLockTask](index.md#-285436616%2FFunctions%2F1885615859)() |
| [stopManagingCursor](index.md#289652680%2FFunctions%2F1885615859) | [JVM]<br>open fun [~~stopManagingCursor~~](index.md#289652680%2FFunctions%2F1885615859)(p0: Cursor) |
| [stopService](index.md#784453104%2FFunctions%2F1885615859) | [JVM]<br>open override fun [stopService](index.md#784453104%2FFunctions%2F1885615859)(p0: Intent): Boolean |
| [superDispatchKeyEvent](index.md#-691651435%2FFunctions%2F1885615859) | [JVM]<br>open override fun [superDispatchKeyEvent](index.md#-691651435%2FFunctions%2F1885615859)(event: KeyEvent): Boolean |
| [takeKeyEvents](index.md#1120732996%2FFunctions%2F1885615859) | [JVM]<br>open fun [takeKeyEvents](index.md#1120732996%2FFunctions%2F1885615859)(p0: Boolean) |
| [triggerSearch](index.md#-1891181639%2FFunctions%2F1885615859) | [JVM]<br>open fun [triggerSearch](index.md#-1891181639%2FFunctions%2F1885615859)(p0: String, p1: Bundle?) |
| [unbindService](index.md#391044623%2FFunctions%2F1885615859) | [JVM]<br>open override fun [unbindService](index.md#391044623%2FFunctions%2F1885615859)(p0: ServiceConnection) |
| [unregisterActivityLifecycleCallbacks](index.md#-1246757122%2FFunctions%2F1885615859) | [JVM]<br>open fun [unregisterActivityLifecycleCallbacks](index.md#-1246757122%2FFunctions%2F1885615859)(p0: Application.ActivityLifecycleCallbacks) |
| [unregisterComponentCallbacks](index.md#2142246360%2FFunctions%2F1885615859) | [JVM]<br>open override fun [unregisterComponentCallbacks](index.md#2142246360%2FFunctions%2F1885615859)(p0: ComponentCallbacks) |
| [unregisterDeviceIdChangeListener](index.md#-1253598297%2FFunctions%2F1885615859) | [JVM]<br>open override fun [unregisterDeviceIdChangeListener](index.md#-1253598297%2FFunctions%2F1885615859)(p0: IntConsumer) |
| [unregisterForContextMenu](index.md#1919084810%2FFunctions%2F1885615859) | [JVM]<br>open fun [unregisterForContextMenu](index.md#1919084810%2FFunctions%2F1885615859)(p0: View) |
| [unregisterReceiver](index.md#1949248458%2FFunctions%2F1885615859) | [JVM]<br>open override fun [unregisterReceiver](index.md#1949248458%2FFunctions%2F1885615859)(p0: BroadcastReceiver) |
| [unregisterScreenCaptureCallback](index.md#-1914969407%2FFunctions%2F1885615859) | [JVM]<br>open fun [unregisterScreenCaptureCallback](index.md#-1914969407%2FFunctions%2F1885615859)(p0: Activity.ScreenCaptureCallback) |
| [updateServiceGroup](index.md#178246991%2FFunctions%2F1885615859) | [JVM]<br>open override fun [updateServiceGroup](index.md#178246991%2FFunctions%2F1885615859)(p0: ServiceConnection, p1: Int, p2: Int) |

## Properties

| Name | Summary |
|---|---|
| [activityResultRegistry](index.md#-1751458154%2FProperties%2F1885615859) | [JVM]<br>override val [activityResultRegistry](index.md#-1751458154%2FProperties%2F1885615859): ActivityResultRegistry |
| [defaultViewModelCreationExtras](index.md#261882170%2FProperties%2F1885615859) | [JVM]<br>open override val [defaultViewModelCreationExtras](index.md#261882170%2FProperties%2F1885615859): CreationExtras |
| [defaultViewModelProviderFactory](index.md#-1768617339%2FProperties%2F1885615859) | [JVM]<br>open override val [defaultViewModelProviderFactory](index.md#-1768617339%2FProperties%2F1885615859): ViewModelProvider.Factory |
| [fullyDrawnReporter](index.md#412356606%2FProperties%2F1885615859) | [JVM]<br>open override val [fullyDrawnReporter](index.md#412356606%2FProperties%2F1885615859): FullyDrawnReporter |
| [lastCustomNonConfigurationInstance](index.md#-119787558%2FProperties%2F1885615859) | [JVM]<br>open val [lastCustomNonConfigurationInstance](index.md#-119787558%2FProperties%2F1885615859): Any? |
| [lifecycle](index.md#-540226255%2FProperties%2F1885615859) | [JVM]<br>open override val [lifecycle](index.md#-540226255%2FProperties%2F1885615859): Lifecycle |
| [onBackPressedDispatcher](index.md#-2136002408%2FProperties%2F1885615859) | [JVM]<br>override val [onBackPressedDispatcher](index.md#-2136002408%2FProperties%2F1885615859): OnBackPressedDispatcher |
| [savedStateRegistry](index.md#-1476592360%2FProperties%2F1885615859) | [JVM]<br>override val [savedStateRegistry](index.md#-1476592360%2FProperties%2F1885615859): SavedStateRegistry |
| [viewModelStore](index.md#-1121451070%2FProperties%2F1885615859) | [JVM]<br>open override val [viewModelStore](index.md#-1121451070%2FProperties%2F1885615859): ViewModelStore |
