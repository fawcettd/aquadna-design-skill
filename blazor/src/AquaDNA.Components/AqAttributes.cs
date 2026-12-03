namespace AquaDNA.Components;

/// <summary>
/// Extra attributes from the page. A <c>class</c> from the page is added to the component's own
/// classes (for layout utilities such as <c>mb-3</c> or <c>h-100</c>); it never replaces them.
/// </summary>
internal static class AqAttributes
{
    public static string Class(string own, IReadOnlyDictionary<string, object>? extra) =>
        extra is not null && extra.TryGetValue("class", out var c) && c?.ToString() is { Length: > 0 } s ? own + " " + s : own;

    public static IReadOnlyDictionary<string, object>? WithoutClass(IReadOnlyDictionary<string, object>? extra)
    {
        if (extra is null) return null;
        if (extra.ContainsKey("style"))
            throw new InvalidOperationException("AquaDNA components do not take a style attribute (AQ-GOV-03). Use utilities.");
        if (!extra.ContainsKey("class")) return extra;
        return extra.Where(kv => kv.Key != "class").ToDictionary(kv => kv.Key, kv => kv.Value);
    }
}
