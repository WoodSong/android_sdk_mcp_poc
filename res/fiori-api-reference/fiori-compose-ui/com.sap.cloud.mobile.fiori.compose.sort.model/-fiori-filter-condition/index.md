//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriFilterCondition](index.md)

# FioriFilterCondition

data class [FioriFilterCondition](index.md)&lt;out [T](index.md)&gt;(val id: String, val values: List&lt;[T](index.md)&gt;, val idValues: List&lt;*&gt; = emptyList&lt;Int&gt;())

A model class to define a filter condition.

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter condition. |
| values | A list of filter values to be applied. |
| T | The data type of the filter values. |
| idValues | A list of filter id values to be applied. |

## Constructors

| | |
|---|---|
| [FioriFilterCondition](-fiori-filter-condition.md) | [JVM]<br>constructor(id: String, values: List&lt;[T](index.md)&gt;, idValues: List&lt;*&gt; = emptyList&lt;Int&gt;()) |

## Properties

| Name | Summary |
|---|---|
| [booleanValues](boolean-values.md) | [JVM]<br>val [booleanValues](boolean-values.md): List&lt;Boolean&gt;<br>A list of boolean filter values to be applied. java.lang.ClassCastException will be thrown if the concrete type is not Boolean. |
| [floatValues](float-values.md) | [JVM]<br>val [floatValues](float-values.md): List&lt;Float&gt;<br>A list of float filter values to be applied. java.lang.ClassCastException will be thrown if the concrete type is not Float. |
| [id](id.md) | [JVM]<br>val [id](id.md): String |
| [idValues](id-values.md) | [JVM]<br>val [idValues](id-values.md): List&lt;*&gt; |
| [intValues](int-values.md) | [JVM]<br>val [intValues](int-values.md): List&lt;Int&gt;<br>A list of Int filter values to be applied. java.lang.ClassCastException will be thrown if the concrete type is not Int. |
| [stringValues](string-values.md) | [JVM]<br>val [stringValues](string-values.md): List&lt;String&gt;<br>A list of string filter values to be applied. java.lang.ClassCastException will be thrown if the concrete type is not String. |
| [values](values.md) | [JVM]<br>val [values](values.md): List&lt;[T](index.md)&gt; |
