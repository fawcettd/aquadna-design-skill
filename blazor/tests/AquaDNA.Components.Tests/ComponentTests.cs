using Bunit;
using Bunit.TestDoubles;
using Microsoft.AspNetCore.Components;
using Microsoft.Extensions.DependencyInjection;
using Xunit;

namespace AquaDNA.Components.Tests;

/// <summary>Each component writes the markup in aquadna-design/references/components.md.</summary>
public class ComponentTests : TestContext
{
    public ComponentTests() => JSInterop.Mode = JSRuntimeMode.Loose;

    [Theory]
    [InlineData(AqState.Compliant, "compliant", "check_circle", "Compliant")]
    [InlineData(AqState.Warning, "warning", "warning", "Warning")]
    [InlineData(AqState.Breach, "breach", "error", "Breach")]
    [InlineData(AqState.Info, "info", "info", "In progress")]
    [InlineData(AqState.Modelled, "modelled", "function", "Modelled")]
    [InlineData(AqState.Excluded, "excluded", "block", "Excluded")]
    [InlineData(AqState.Inactive, "inactive", "power_settings_new", "Out of service")]
    [InlineData(AqState.Unknown, "unknown", "help", "Unknown")]
    public void StatusBadge_writes_the_badge_markup(AqState state, string css, string icon, string label)
    {
        var cut = RenderComponent<StatusBadge>(p => p.Add(x => x.State, state));
        cut.MarkupMatches($"<span class=\"badge badge-state-{css}\"><span class=\"aq-icon\" aria-hidden=\"true\">{icon}</span>{label}</span>");
    }

    [Fact]
    public void StatusBadge_takes_a_custom_label()
    {
        var cut = RenderComponent<StatusBadge>(p => p.Add(x => x.State, AqState.Warning).AddChildContent("Review"));
        Assert.EndsWith("Review", cut.Find("span.badge").TextContent);
    }

    [Theory]
    [InlineData(AqButtonVariant.Primary, "btn btn-primary")]
    [InlineData(AqButtonVariant.Secondary, "btn btn-outline-secondary")]
    [InlineData(AqButtonVariant.Danger, "btn btn-danger")]
    [InlineData(AqButtonVariant.Ghost, "btn btn-ghost")]
    [InlineData(AqButtonVariant.Link, "btn btn-link")]
    public void AqButton_maps_the_variant_to_the_Bootstrap_class(AqButtonVariant v, string css)
    {
        var cut = RenderComponent<AqButton>(p => p.Add(x => x.Variant, v).AddChildContent("Save changes"));
        Assert.Equal(css, cut.Find("button").ClassName);
        Assert.Equal("button", cut.Find("button").GetAttribute("type"));
    }

    [Fact]
    public void AqButton_icon_only_needs_an_aria_label()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<AqButton>(p => p.Add(x => x.IconOnly, true).Add(x => x.Icon, "download")));
        var cut = RenderComponent<AqButton>(p => p.Add(x => x.IconOnly, true).Add(x => x.Icon, "download").Add(x => x.AriaLabel, "Export CSV").Add(x => x.Size, AqSize.Small));
        Assert.Equal("btn btn-outline-secondary btn-sm aq-btn-icon", cut.Find("button").ClassName);
        Assert.Equal("Export CSV", cut.Find("button").GetAttribute("aria-label"));
    }

    [Fact]
    public void FilterChip_has_a_described_remove_button()
    {
        var removed = false;
        var cut = RenderComponent<FilterChip>(p => p.Add(x => x.Label, "State: Breach").Add(x => x.OnRemove, () => removed = true));
        var b = cut.Find("button.btn-close");
        Assert.Equal("Remove filter State: Breach", b.GetAttribute("aria-label"));
        b.Click();
        Assert.True(removed);
    }

    [Fact]
    public void AuditEntry_needs_a_reason_and_writes_an_ISO_timestamp()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<AuditEntry>(p => p.Add(x => x.Who, "A").Add(x => x.When, DateTimeOffset.UnixEpoch).Add(x => x.Reason, " ")));
        var cut = RenderComponent<AuditEntry>(p => p.Add(x => x.Who, "A. Okafor").Add(x => x.When, new DateTimeOffset(2026, 11, 27, 9, 12, 0, TimeSpan.Zero)).Add(x => x.Reason, "Backup sensor fouled."));
        Assert.Equal("A. Okafor · 2026-11-27T09:12Z", cut.Find(".aq-provenance").TextContent);
        Assert.Equal("list-group-item", cut.Find("li").ClassName);
    }

    [Fact]
    public void AbsenceCell_needs_a_reason_and_sets_its_tooltip()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<AbsenceCell>(p => p.Add(x => x.Kind, AqAbsence.Missing)));
        var cut = RenderComponent<AbsenceCell>(p => p.Add(x => x.Kind, AqAbsence.Missing).Add(x => x.Reason, "No reading from 02:00 to 05:15."));
        Assert.Equal("NO DATA", cut.Find("td.aq-missing button.aq-absence-reason").TextContent);
        var call = JSInterop.Invocations.Single(i => i.Identifier == "import");
        Assert.Equal("./_content/AquaDNA.Components/aquadna.js", call.Arguments[0]);
    }

    [Fact]
    public void AbsenceCell_valid_null_needs_no_reason()
    {
        var cut = RenderComponent<AbsenceCell>(p => p.Add(x => x.Kind, AqAbsence.ValidNull));
        Assert.Equal("aq-num aq-null", cut.Find("td").ClassName);
        Assert.Equal("No value expected", cut.Find("td").GetAttribute("title"));
    }

    [Fact]
    public void NavShellLink_marks_the_current_page()
    {
        var nav = Services.GetRequiredService<FakeNavigationManager>();
        nav.NavigateTo("/assets/cso-00418");
        var active = RenderComponent<NavShellLink>(p => p.Add(x => x.Href, "/assets").Add(x => x.Icon, "location_on").Add(x => x.Label, "Assets"));
        var other = RenderComponent<NavShellLink>(p => p.Add(x => x.Href, "/reports").Add(x => x.Icon, "download").Add(x => x.Label, "Reports"));
        Assert.Equal("nav-link active", active.Find("a").ClassName);
        Assert.Equal("page", active.Find("a").GetAttribute("aria-current"));
        Assert.Equal("nav-link", other.Find("a").ClassName);
        Assert.Null(other.Find("a").GetAttribute("aria-current"));
    }

    [Fact]
    public void FolderTabs_switch_the_active_tab()
    {
        var cut = RenderComponent<FolderTabs>(p => p.Add(x => x.AriaLabel, "Asset").Add(x => x.ActiveId, "overview")
            .AddChildContent<FolderTab>(t => t.Add(x => x.Id, "overview").Add(x => x.Label, "Overview"))
            .AddChildContent<FolderTab>(t => t.Add(x => x.Id, "channels").Add(x => x.Label, "Channels")));
        cut.Find("#channels-tab").Click();
        Assert.Equal("nav-link active", cut.Find("#channels-tab").ClassName);
        Assert.Equal("true", cut.Find("#channels-tab").GetAttribute("aria-selected"));
        Assert.Equal("nav-link", cut.Find("#overview-tab").ClassName);
    }

    [Fact]
    public void AqCard_primary_and_heading_level()
    {
        var cut = RenderComponent<AqCard>(p => p.Add(x => x.Title, "Permit compliance").Add(x => x.TitleLevel, 3).Add(x => x.Primary, true).AddChildContent("x"));
        Assert.Equal("card aq-card-primary", cut.Find("section").ClassName);
        Assert.Equal("Permit compliance", cut.Find(".card-header h3").TextContent);
    }

    [Fact]
    public void A_page_class_is_added_not_replaced()
    {
        var cut = RenderComponent<AqCard>(p => p.Add(x => x.Primary, true).AddUnmatched("class", "h-100").AddUnmatched("id", "status").AddChildContent("x"));
        Assert.Equal("card aq-card-primary h-100", cut.Find("section").ClassName);
        Assert.Equal("status", cut.Find("section").Id);
        var badge = RenderComponent<StatusBadge>(p => p.Add(x => x.State, AqState.Breach).AddUnmatched("class", "ms-2"));
        Assert.Equal("badge badge-state-breach ms-2", badge.Find("span").ClassName);
    }

    [Fact]
    public void A_style_attribute_is_refused()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<StatusBadge>(p => p.Add(x => x.State, AqState.Breach).AddUnmatched("style", "color: red")));
    }

    [Theory]
    [InlineData(0, "2026-11-27T14:05Z")]
    [InlineData(1, "2026-11-27T14:05+01:00")]
    public void AqFormat_timestamp_is_ISO_to_the_minute(int offsetHours, string expected)
    {
        var t = new DateTimeOffset(2026, 11, 27, 14, 5, 30, TimeSpan.FromHours(offsetHours));
        Assert.Equal(expected, AqFormat.Timestamp(t));
    }

    [Fact]
    public void AqFormat_keeps_value_and_unit_together()
    {
        Assert.Equal("412.50 h", AqFormat.WithUnit("412.50", "h"));
    }
}
