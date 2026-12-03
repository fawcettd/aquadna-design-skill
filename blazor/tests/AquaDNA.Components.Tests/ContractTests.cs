using System.Text.RegularExpressions;
using Bunit;
using Bunit.TestDoubles;
using Microsoft.AspNetCore.Components;
using Microsoft.Extensions.DependencyInjection;
using Xunit;

namespace AquaDNA.Components.Tests;

/// <summary>The library must agree with the design-system files. These tests stop drift.</summary>
public class ContractTests : TestContext
{
    public ContractTests() => JSInterop.Mode = JSRuntimeMode.Loose;

    [Fact]
    public void AqState_matches_the_Sass_state_list()
    {
        var scss = File.ReadAllText(Repo.Design("assets/scss/aquadna-bootstrap.scss"));
        var m = Regex.Match(scss, @"\$aq-states:\s*([^;]+);");
        Assert.True(m.Success, "$aq-states not found in aquadna-bootstrap.scss");
        var sass = m.Groups[1].Value.Split(',').Select(s => s.Trim()).OrderBy(s => s).ToArray();
        var cs = Enum.GetValues<AqState>().Select(s => s.CssName()).OrderBy(s => s).ToArray();
        Assert.Equal(sass, cs);
    }

    [Fact]
    public void Every_class_the_components_write_exists_in_the_approved_CSS()
    {
        var known = Repo.KnownClasses();
        var markup = string.Join("\n", Samples().Select(r => r.Markup));
        var used = Regex.Matches(markup, "class=\"([^\"]*)\"")
            .SelectMany(m => m.Groups[1].Value.Split(' ', StringSplitOptions.RemoveEmptyEntries))
            .Distinct().ToList();
        var unknown = used.Where(c => !known.Contains(c)).ToList();
        Assert.True(unknown.Count == 0, "Classes not defined by the approved CSS (AQ-GOV-03): " + string.Join(", ", unknown));
        Assert.True(used.Count > 40, $"Too few classes checked ({used.Count}); the samples are incomplete.");
    }

    [Fact]
    public void Static_assets_are_copies_of_the_design_system_files()
    {
        var root = Path.Combine(Repo.Root, "blazor/src/AquaDNA.Components/wwwroot");
        foreach (var (src, dst) in new[] {
            ("vendor/aquadna-bootstrap.min.css", "css/aquadna-bootstrap.min.css"), ("assets/tokens.css", "css/tokens.css"),
            ("assets/aquadna-bs5.css", "css/aquadna-bs5.css"), ("assets/logos/aquadna-logo-reversed.svg", "logos/aquadna-logo-reversed.svg"),
            ("assets/logos/aquadna-symbol.svg", "logos/aquadna-symbol.svg") })
            Assert.Equal(File.ReadAllText(Repo.Design(src)), File.ReadAllText(Path.Combine(root, dst)));
    }

    IEnumerable<IRenderedFragment> Samples()
    {
        Services.AddSingleton<NavigationManager>(new FakeNavigationManager(this));
        foreach (var s in Enum.GetValues<AqState>())
        {
            yield return RenderComponent<StatusBadge>(p => p.Add(x => x.State, s));
            yield return RenderComponent<Stat>(p => p.Add(x => x.Label, "Uptime").Add(x => x.Value, "88.4").Add(x => x.Unit, "%").Add(x => x.State, s));
        }
        foreach (var v in Enum.GetValues<AqButtonVariant>())
            foreach (var z in Enum.GetValues<AqSize>())
            {
                yield return RenderComponent<AqButton>(p => p.Add(x => x.Variant, v).Add(x => x.Size, z).Add(x => x.Icon, "download").AddChildContent("Export CSV"));
                yield return RenderComponent<AqButton>(p => p.Add(x => x.Variant, v).Add(x => x.Size, z).Add(x => x.Icon, "download").Add(x => x.IconOnly, true).Add(x => x.AriaLabel, "Export CSV"));
            }
        foreach (var sz in Enum.GetValues<AqIconSize>())
            yield return RenderComponent<AqIcon>(p => p.Add(x => x.Name, "map").Add(x => x.Size, sz).Add(x => x.Filled, true));
        yield return RenderComponent<FilterBar>(p => p.AddChildContent<FilterChip>(c => c.Add(x => x.Label, "State: Breach")));
        yield return RenderComponent<AqCard>(p => p.Add(x => x.Title, "Channels").Add(x => x.Meta, "CH-00418").Add(x => x.Primary, true).AddChildContent("Body").Add(x => x.Footer, "Footer"));
        yield return RenderComponent<EmptyState>(p => p.Add(x => x.Title, "No comments yet").Add(x => x.Icon, "forum").Add(x => x.Body, "Comments appear here.").Add(x => x.Actions, "Add comment"));
        yield return RenderComponent<LoadingBar>(p => p.Add(x => x.AriaLabel, "Loading channel data"));
        yield return RenderComponent<AuditLog>(p => p.AddChildContent<AuditEntry>(e => e
            .Add(x => x.Who, "A. Okafor").Add(x => x.When, new DateTimeOffset(2026, 11, 27, 9, 12, 0, TimeSpan.Zero)).Add(x => x.Reason, "Backup sensor fouled.")
            .Add(x => x.Change, (RenderFragment)(b => { b.OpenComponent<StateTransition>(0); b.AddAttribute(1, "From", (RenderFragment)(f => f.AddContent(0, "Validated"))); b.AddAttribute(2, "To", (RenderFragment)(f => f.AddContent(0, "Excluded"))); b.CloseComponent(); }))));
        yield return RenderComponent<LabelValueList>(p => p.AddChildContent<LabelValue>(l => l.Add(x => x.Label, "Asset ID").Add(x => x.Mono, true).AddChildContent("CSO-00418")));
        foreach (var k in Enum.GetValues<AqAbsence>())
            yield return RenderComponent<AbsenceCell>(p => p.Add(x => x.Kind, k).Add(x => x.Reason, "Why").Add(x => x.Value, "3.02"));
        yield return RenderComponent<FolderTabs>(p => p.Add(x => x.AriaLabel, "Asset").Add(x => x.ActiveId, "a").AddChildContent<FolderTab>(t => t.Add(x => x.Id, "a").Add(x => x.Label, "Overview")));
        yield return RenderComponent<AppShell>(p => p.Add(x => x.Collapsed, true).Add(x => x.Navigation, (RenderFragment)(b => { b.OpenComponent<NavShellLink>(0); b.AddAttribute(1, "Href", "/"); b.AddAttribute(2, "Icon", "dashboard"); b.AddAttribute(3, "Label", "Dashboard"); b.CloseComponent(); })).AddChildContent("x"));
        foreach (var k in Enum.GetValues<AqAlertKind>())
            yield return RenderComponent<AqAlert>(p => p.Add(x => x.Kind, k).Add(x => x.Title, "Title").AddChildContent("Body").Add(x => x.Action, "Try again"));
        yield return RenderComponent<AqAlert>(p => p.Add(x => x.Kind, AqAlertKind.Info).Add(x => x.Title, "Title").Add(x => x.OnDismiss, () => { }));
        foreach (var size in Enum.GetValues<AqModalSize>())
            yield return RenderComponent<AqModal>(p => p.Add(x => x.Title, "Exclude reading").Add(x => x.Size, size).Add(x => x.PrimaryLabel, "Exclude reading").AddChildContent("x"));
        yield return RenderComponent<ExclusionForm>();
        yield return RenderComponent<AqTextField>(p => p.Add(x => x.Label, "Depth").Add(x => x.Unit, "m").Add(x => x.Error, "Enter a depth."));
        yield return RenderComponent<AqRadioGroup<string>>(p => p.Add(x => x.Label, "Quality").Add(x => x.Inline, true).Add(x => x.Required, true).Add(x => x.Error, "Select one.")
            .Add(x => x.Options, new[] { new AqOption<string>("a", "A") }));
        yield return RenderComponent<AqCheckbox>(p => p.Add(x => x.Label, "Agree").Add(x => x.Required, true).Add(x => x.Error, "Tick the box."));
        yield return RenderComponent<PageHeader>(p => p.Add(x => x.Title, "Mill Lane CSO").Add(x => x.Subtitle, "CSO-00418").Add(x => x.Actions, "a"));
    }
}
