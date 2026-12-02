using System.Text.RegularExpressions;

namespace AquaDNA.Components.Tests;

/// <summary>Finds the design-system files in aquadna-design/.</summary>
internal static class Repo
{
    public static string Root
    {
        get
        {
            var d = new DirectoryInfo(AppContext.BaseDirectory);
            while (d is not null && !Directory.Exists(Path.Combine(d.FullName, "aquadna-design"))) d = d.Parent;
            return d?.FullName ?? throw new DirectoryNotFoundException("aquadna-design/ not found above the test output.");
        }
    }

    public static string Design(string relative) => Path.Combine(Root, "aquadna-design", relative);

    /// <summary>Every class name that the approved CSS defines.</summary>
    public static HashSet<string> KnownClasses()
    {
        var set = new HashSet<string>(StringComparer.Ordinal);
        foreach (var f in new[] { "vendor/aquadna-bootstrap.min.css", "assets/aquadna-bs5.css" })
            foreach (Match m in Regex.Matches(File.ReadAllText(Design(f)), @"\.(-?[_a-zA-Z][\w-]*)"))
                set.Add(m.Groups[1].Value);
        return set;
    }
}
