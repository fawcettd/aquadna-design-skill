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

/// <summary>Alert kinds (AQ-CMP-08). An error stays until the user resolves it.</summary>
public enum AqAlertKind
{
    /// <summary><c>.alert-danger</c>, role="alert". Cannot be dismissed.</summary>
    Error,
    /// <summary><c>.alert-warning</c>.</summary>
    Warning,
    /// <summary><c>.alert-info</c>.</summary>
    Info,
    /// <summary><c>.alert-success</c>. For a confirmation that must stay on screen; otherwise use a toast.</summary>
    Success,
}

/// <summary>Modal widths (AQ-CMP-06).</summary>
public enum AqModalSize
{
    Default,
    /// <summary><c>.modal-lg</c>: an asset selector or a complex form.</summary>
    Large,
}

/// <summary>One choice in an <see cref="AqRadioGroup{TValue}"/>.</summary>
public sealed record AqOption<TValue>(TValue Value, string Label);
