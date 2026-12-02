namespace AquaDNA.Components;

/// <summary>
/// The AquaDNA states. One value for each entry in <c>$aq-states</c> in
/// <c>aquadna-design/assets/scss/aquadna-bootstrap.scss</c>. A test fails if the two lists differ.
/// </summary>
public enum AqState
{
    Compliant,
    Warning,
    Breach,
    Info,
    Modelled,
    Excluded,
    Inactive,
    Unknown,
    Missing,
}

/// <summary>Fixed facts for each state (AQ-CMP-05). The icon list is fixed so that a state always has the same shape.</summary>
public static class AqStateExtensions
{
    /// <summary>The CSS name: <c>badge-state-{name}</c>, <c>text-state-{name}</c>.</summary>
    public static string CssName(this AqState state) => state.ToString().ToLowerInvariant();

    /// <summary>The Material Symbols Sharp icon for the state.</summary>
    public static string Icon(this AqState state) => state switch
    {
        AqState.Compliant => "check_circle",
        AqState.Warning => "warning",
        AqState.Breach => "error",
        AqState.Info => "info",
        AqState.Modelled => "function",
        AqState.Excluded => "block",
        AqState.Inactive => "power_settings_new",
        AqState.Missing => "signal_disconnected",
        _ => "help",
    };

    /// <summary>The default label (glossary, references/voice.md).</summary>
    public static string DefaultLabel(this AqState state) => state switch
    {
        AqState.Info => "In progress",
        AqState.Inactive => "Out of service",
        AqState.Missing => "No data",
        _ => state.ToString(),
    };
}
