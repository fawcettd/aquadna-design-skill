using System.Globalization;
using System.Linq.Expressions;
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Forms;

namespace AquaDNA.Components;

/// <summary>
/// The shared part of every AquaDNA form control (AQ-CMP-02): a visible label, the required marker,
/// help text, and an error that stays below the control until the value is corrected.
/// Works inside an <c>EditForm</c> (validation from the <see cref="EditContext"/>) or alone (<see cref="Error"/>).
/// The control writes plain Bootstrap markup, so no Blazor classes such as <c>valid</c> or <c>modified</c> appear.
/// </summary>
public abstract class AqFieldBase<TValue> : ComponentBase, IDisposable
{
    [CascadingParameter] EditContext? CascadedEditContext { get; set; }

    /// <summary>Always visible. Never a placeholder instead of a label.</summary>
    [Parameter, EditorRequired] public string Label { get; set; } = "";
    /// <summary>
    /// Adds <c>.aq-required</c> to the label and <c>aria-required="true"</c> to the control. Not the HTML
    /// <c>required</c> attribute: the browser's own check would stop the submit and show its own pop-up
    /// instead of the AquaDNA error below the control. Make the field required in the model (for example
    /// <c>[Required]</c>), so that the EditContext validates it.
    /// </summary>
    [Parameter] public bool Required { get; set; }
    /// <summary>Help text below the control, for example the format.</summary>
    [Parameter] public string? Help { get; set; }
    /// <summary>An error from outside an EditForm, for example from the server. Says how to fix it.</summary>
    [Parameter] public string? Error { get; set; }
    [Parameter] public bool Disabled { get; set; }
    /// <summary>The bottom margin of the field (<c>mb-3</c>). Set to false in a dense layout.</summary>
    [Parameter] public bool Spaced { get; set; } = true;
    [Parameter] public string? Id { get; set; }

    [Parameter] public TValue? Value { get; set; }
    [Parameter] public EventCallback<TValue?> ValueChanged { get; set; }
    [Parameter] public Expression<Func<TValue?>>? ValueExpression { get; set; }

    readonly string generatedId = "aq-field-" + Guid.NewGuid().ToString("N")[..8];
    EditContext? subscribed;
    FieldIdentifier? field;
    string? parseError;

    public string FieldId => Id ?? generatedId;
    public string HelpId => FieldId + "-help";
    public string ErrorId => FieldId + "-error";

    /// <summary>The messages to show, from <see cref="Error"/>, a failed conversion, or the EditContext.</summary>
    public IReadOnlyList<string> Messages
    {
        get
        {
            if (!string.IsNullOrEmpty(Error)) return new[] { Error };
            if (parseError is not null) return new[] { parseError };
            if (subscribed is not null && field is { } f) return subscribed.GetValidationMessages(f).ToList();
            return Array.Empty<string>();
        }
    }

    public bool Invalid => Messages.Count > 0;

    /// <summary>The ids for <c>aria-describedby</c>: help text and error.</summary>
    public string? DescribedBy
    {
        get
        {
            var ids = new List<string>();
            if (!string.IsNullOrEmpty(Help)) ids.Add(HelpId);
            if (Invalid) ids.Add(ErrorId);
            return ids.Count == 0 ? null : string.Join(' ', ids);
        }
    }

    protected override void OnParametersSet()
    {
        if (string.IsNullOrWhiteSpace(Label))
            throw new InvalidOperationException($"{GetType().Name}: every control has a visible label (AQ-CMP-02).");
        if (!ReferenceEquals(CascadedEditContext, subscribed))
        {
            if (subscribed is not null) subscribed.OnValidationStateChanged -= OnValidationStateChanged;
            subscribed = CascadedEditContext;
            if (subscribed is not null) subscribed.OnValidationStateChanged += OnValidationStateChanged;
        }
        field = ValueExpression is not null ? FieldIdentifier.Create(ValueExpression) : null;
    }

    void OnValidationStateChanged(object? sender, ValidationStateChangedEventArgs e) => InvokeAsync(StateHasChanged);

    /// <summary>Sets the value, and tells the EditContext, so that validation runs (on blur for text).</summary>
    protected async Task SetValueAsync(TValue? value)
    {
        parseError = null;
        Value = value;
        await ValueChanged.InvokeAsync(value);
        if (subscribed is not null && field is { } f) subscribed.NotifyFieldChanged(f);
    }

    /// <summary>Converts text from the control, and keeps a plain-language error if it fails.</summary>
    protected async Task SetTextAsync(string? text, string failMessage)
    {
        if (string.IsNullOrEmpty(text))
        {
            await SetValueAsync(default);
            return;
        }
        if (BindConverter.TryConvertTo<TValue>(text, CultureInfo.InvariantCulture, out var v))
        {
            await SetValueAsync(v);
        }
        else
        {
            parseError = failMessage;
            StateHasChanged();
        }
    }

    protected string? FormatValue() => Value switch
    {
        null => null,
        IFormattable f => f.ToString(null, CultureInfo.InvariantCulture),
        _ => Value.ToString(),
    };

    public void Dispose()
    {
        if (subscribed is not null) subscribed.OnValidationStateChanged -= OnValidationStateChanged;
        GC.SuppressFinalize(this);
    }
}
