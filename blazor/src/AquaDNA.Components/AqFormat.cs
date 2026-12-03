using System.Globalization;

namespace AquaDNA.Components;

/// <summary>Formats from references/content.md (AQ-FMT).</summary>
public static class AqFormat
{
    /// <summary>ISO 8601 to the minute: <c>2026-11-27T14:05Z</c>, or <c>2026-11-27T15:05+01:00</c> with an offset.</summary>
    public static string Timestamp(DateTimeOffset value)
    {
        var body = value.ToString("yyyy-MM-dd'T'HH:mm", CultureInfo.InvariantCulture);
        if (value.Offset == TimeSpan.Zero) return body + "Z";
        var sign = value.Offset < TimeSpan.Zero ? "-" : "+";
        var o = value.Offset.Duration();
        return $"{body}{sign}{o.Hours:00}:{o.Minutes:00}";
    }

    /// <summary>A value and its unit, kept together with a non-breaking space: <c>412.50 h</c>.</summary>
    public static string WithUnit(string value, string? unit) =>
        string.IsNullOrEmpty(unit) ? value : value + " " + unit;
}
