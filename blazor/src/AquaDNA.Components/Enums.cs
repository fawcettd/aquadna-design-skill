namespace AquaDNA.Components;

/// <summary>Button types (AQ-CMP-01, AQ-CMP-10..13).</summary>
public enum AqButtonVariant
{
    /// <summary>One per page or container: <c>.btn-primary</c>.</summary>
    Primary,
    /// <summary>The default button: <c>.btn-outline-secondary</c>.</summary>
    Secondary,
    /// <summary>A destructive action: <c>.btn-danger</c>. One per container.</summary>
    Danger,
    /// <summary>Low emphasis in dense areas: <c>.btn-ghost</c>.</summary>
    Ghost,
    /// <summary>The quiet button: <c>.btn-link</c>.</summary>
    Link,
}

public enum AqSize { Regular, Small }

public enum AqIconSize { Small, Medium, Large }

/// <summary>Typed absence (AQ-ABS-01..05).</summary>
public enum AqAbsence
{
    /// <summary>No value is expected. Shows an en dash.</summary>
    ValidNull,
    /// <summary>A value was expected and did not arrive. Shows NO DATA.</summary>
    Missing,
    /// <summary>The value exists and is removed from compliance calculations.</summary>
    Excluded,
    /// <summary>It is not known whether a value exists. Shows ?.</summary>
    Unknown,
}
