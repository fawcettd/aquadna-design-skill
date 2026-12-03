using Bunit;
using Microsoft.AspNetCore.Components;
using Xunit;

namespace AquaDNA.Components.Tests;

/// <summary>Form controls (AQ-CMP-02), alerts (AQ-CMP-08), and modals (AQ-CMP-06).</summary>
public class FormAlertModalTests : TestContext
{
    public FormAlertModalTests() => JSInterop.Mode = JSRuntimeMode.Loose;

    [Fact]
    public void Text_field_writes_label_control_and_help()
    {
        var cut = RenderComponent<AqTextField>(p => p.Add(x => x.Label, "Sensor ID").Add(x => x.Id, "sensor").Add(x => x.Required, true).Add(x => x.Mono, true).Add(x => x.Help, "Format: SEN-#####").Add(x => x.Value, "SEN-12345"));
        cut.MarkupMatches(@"<div class=""mb-3"">
  <label class=""form-label aq-required"" for=""sensor"">Sensor ID</label>
  <input type=""text"" id=""sensor"" class=""form-control font-monospace"" value=""SEN-12345"" aria-required=""true"" aria-describedby=""sensor-help"">
  <div class=""form-text"" id=""sensor-help"">Format: SEN-#####</div>
</div>");
    }

    [Fact]
    public void Every_label_points_to_its_control()
    {
        var cut = RenderComponent<ExclusionForm>();
        foreach (var label in cut.FindAll("label[for]"))
            Assert.Single(cut.FindAll($"#{label.GetAttribute("for")}"));
        Assert.Equal(8, cut.FindAll("label[for]").Count); // 6 controls + 2 radio options
    }

    [Fact]
    public void A_control_needs_a_label()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<AqTextField>(p => p.Add(x => x.Label, " ")));
    }

    [Fact]
    public void Unit_goes_in_an_input_group()
    {
        var cut = RenderComponent<AqNumberField<decimal?>>(p => p.Add(x => x.Label, "Weir depth").Add(x => x.Unit, "m").Add(x => x.Value, 1.24m));
        Assert.Equal("m", cut.Find(".input-group > .input-group-text").TextContent);
        var input = cut.Find(".input-group > input");
        Assert.Equal("form-control font-monospace text-end", input.ClassName);
        Assert.Equal("1.24", input.GetAttribute("value"));
    }

    [Fact]
    public void An_outside_error_shows_below_the_control()
    {
        var cut = RenderComponent<AqTextArea>(p => p.Add(x => x.Label, "Reason").Add(x => x.Id, "reason").Add(x => x.Error, "Enter a reason. The regulator sees this text."));
        var area = cut.Find("textarea");
        Assert.Equal("form-control is-invalid", area.ClassName);
        Assert.Equal("true", area.GetAttribute("aria-invalid"));
        Assert.Equal("reason-error", area.GetAttribute("aria-describedby"));
        Assert.Equal("Enter a reason. The regulator sees this text.", cut.Find("#reason-error.invalid-feedback").TextContent);
    }

    [Fact]
    public void EditForm_validation_marks_the_fields_and_blocks_submit()
    {
        var cut = RenderComponent<ExclusionForm>();
        cut.Find("form").Submit();
        Assert.False(cut.Instance.Submitted);
        Assert.Contains("is-invalid", cut.Find("#sensor").ClassName);
        Assert.Equal("Enter the sensor ID, for example SEN-12345.", cut.Find("#sensor-error").TextContent);
        Assert.Contains("is-invalid", cut.Find("#reason").ClassName);
        Assert.Equal("sensor-help sensor-error", cut.Find("#sensor").GetAttribute("aria-describedby"));

        // Correct the values: the errors go, the form submits.
        cut.Find("#sensor").Change("SEN-12345");
        cut.Find("#reason").Change("Backup sensor fouled.");
        Assert.DoesNotContain("is-invalid", cut.Find("#sensor").ClassName);
        Assert.Empty(cut.FindAll("#sensor-error"));
        cut.Find("form").Submit();
        Assert.True(cut.Instance.Submitted);
        Assert.Equal("SEN-12345", cut.Instance.model.SensorId);
    }

    [Fact]
    public void Number_field_range_and_conversion_errors()
    {
        var cut = RenderComponent<ExclusionForm>();
        cut.Find("#depth").Change("12");
        Assert.Equal("Enter a depth between 0 and 10 m.", cut.Find("#depth-error").TextContent);
        cut.Find("#depth").Change("1.5");
        Assert.Empty(cut.FindAll("#depth-error"));
        Assert.Equal(1.5m, cut.Instance.model.Depth);
    }

    [Fact]
    public void Select_checkbox_switch_and_radios_bind()
    {
        var cut = RenderComponent<ExclusionForm>();
        cut.Find("#catchment").Change("lower-mill");
        Assert.Equal("lower-mill", cut.Instance.model.Catchment);
        Assert.Equal("Select a catchment", cut.Find("#catchment option[value='']").TextContent);
        cut.Find("#modelled").Change(true);
        Assert.True(cut.Instance.model.IncludeModelled);
        Assert.Equal("switch", cut.Find("#excluded").GetAttribute("role"));
        Assert.Contains("form-switch", cut.Find("#excluded").ParentElement!.ClassName);
        cut.Find("#quality-1").Change(true);
        Assert.Equal("provisional", cut.Instance.model.Quality);
        Assert.Equal("Data quality", cut.Find("fieldset > legend").TextContent);
    }

    [Theory]
    [InlineData(AqAlertKind.Error, "alert alert-danger", "alert", "error")]
    [InlineData(AqAlertKind.Warning, "alert alert-warning", "status", "warning")]
    [InlineData(AqAlertKind.Info, "alert alert-info", "status", "info")]
    [InlineData(AqAlertKind.Success, "alert alert-success", "status", "check_circle")]
    public void Alert_kind_sets_class_role_and_icon(AqAlertKind kind, string css, string role, string icon)
    {
        var cut = RenderComponent<AqAlert>(p => p.Add(x => x.Kind, kind).Add(x => x.Title, "Channel data did not load").AddChildContent("Level channel CH-00418-L1 did not respond after 30 s."));
        var div = cut.Find("div.alert");
        Assert.Equal(css, div.ClassName);
        Assert.Equal(role, div.GetAttribute("role"));
        Assert.Equal(icon, cut.Find(".aq-icon").TextContent);
        Assert.Equal("Channel data did not load", cut.Find(".alert-heading").TextContent);
    }

    [Fact]
    public void An_error_alert_cannot_be_dismissed()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<AqAlert>(p => p.Add(x => x.Kind, AqAlertKind.Error).Add(x => x.Title, "x").Add(x => x.OnDismiss, () => { })));
        var dismissed = false;
        var cut = RenderComponent<AqAlert>(p => p.Add(x => x.Kind, AqAlertKind.Info).Add(x => x.Title, "x").Add(x => x.OnDismiss, () => dismissed = true));
        cut.Find("button.btn-close").Click();
        Assert.True(dismissed);
    }

    [Fact]
    public void Modal_writes_the_Bootstrap_markup_with_cancel_then_primary()
    {
        var cut = RenderComponent<AqModal>(p => p.Add(x => x.Title, "Exclude reading").Add(x => x.Id, "exclude").Add(x => x.PrimaryLabel, "Exclude reading").Add(x => x.PrimaryVariant, AqButtonVariant.Danger).AddChildContent("<p>Body</p>"));
        var modal = cut.Find("div.modal");
        Assert.Equal("modal fade", modal.ClassName);
        Assert.Equal("exclude-title", modal.GetAttribute("aria-labelledby"));
        Assert.Equal("Exclude reading", cut.Find("h2.modal-title#exclude-title").TextContent);
        Assert.Equal("Close", cut.Find(".modal-header .btn-close").GetAttribute("aria-label"));
        var buttons = cut.FindAll(".modal-footer button");
        Assert.Equal("btn btn-ghost", buttons[0].ClassName);
        Assert.Equal("Cancel", buttons[0].TextContent.Trim());
        Assert.Equal("btn btn-danger", buttons[1].ClassName);
    }

    [Fact]
    public void Modal_opens_and_closes_through_Bootstrap()
    {
        var module = JSInterop.SetupModule("./_content/AquaDNA.Components/aquadna.js");
        module.SetupVoid("modalInit", _ => true).SetVoidResult();
        module.Setup<bool>("modalShow", _ => true).SetResult(true);
        module.SetupVoid("modalHide", _ => true).SetVoidResult();
        var visible = false;
        var cut = RenderComponent<AqModal>(p => p.Add(x => x.Title, "Exclude reading").Add(x => x.Visible, false).Add(x => x.VisibleChanged, v => visible = v));
        cut.SetParametersAndRender(p => p.Add(x => x.Visible, true));
        Assert.Single(module.Invocations, i => i.Identifier == "modalShow");
        // Bootstrap reports Escape or the backdrop: the component tells the page.
        visible = true;
        cut.InvokeAsync(() => cut.Instance.OnModalHidden());
        Assert.False(visible);
    }

    [Fact]
    public void Modal_does_not_open_over_another_modal()
    {
        var module = JSInterop.SetupModule("./_content/AquaDNA.Components/aquadna.js");
        module.SetupVoid("modalInit", _ => true).SetVoidResult();
        module.Setup<bool>("modalShow", _ => true).SetResult(false); // another modal is open
        bool? reported = null;
        var cut = RenderComponent<AqModal>(p => p.Add(x => x.Title, "Second").Add(x => x.VisibleChanged, v => reported = v));
        cut.SetParametersAndRender(p => p.Add(x => x.Visible, true));
        Assert.False(reported);
    }

    [Fact]
    public void Modal_primary_is_primary_or_danger()
    {
        Assert.Throws<InvalidOperationException>(() => RenderComponent<AqModal>(p => p.Add(x => x.Title, "x").Add(x => x.PrimaryLabel, "Go").Add(x => x.PrimaryVariant, AqButtonVariant.Ghost)));
    }

    [Fact]
    public void Modal_primary_submits_a_form_in_the_body()
    {
        var cut = RenderComponent<AqModal>(p => p.Add(x => x.Title, "Exclude reading").Add(x => x.PrimaryLabel, "Exclude reading").Add(x => x.FormId, "exclusion-form"));
        var primary = cut.FindAll(".modal-footer button")[1];
        Assert.Equal("submit", primary.GetAttribute("type"));
        Assert.Equal("exclusion-form", primary.GetAttribute("form"));
    }
}
