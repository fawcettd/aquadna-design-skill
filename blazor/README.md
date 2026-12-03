# AquaDNA.Components — Razor Class Library

> **EXPERIMENTAL — version 0.2.0-experimental.** Not supported for production yet. The API can change or be removed without notice. Every use raises diagnostic **AQDNA001**, which is an error until a project opts in.

Razor components for Blazor (.NET 8) that write the AquaDNA design-system markup: Bootstrap 5.3.8 with the AquaDNA tokens and variants. The design system in [`../aquadna-design/`](../aquadna-design/) is the source of truth. This library only writes its markup, so page developers use typed parameters and never type a design-system class.

## Opt in

```xml
<ItemGroup>
  <ProjectReference Include="path/to/blazor/src/AquaDNA.Components/AquaDNA.Components.csproj" />
</ItemGroup>
<PropertyGroup>
  <!-- I accept that AquaDNA.Components is experimental. -->
  <NoWarn>$(NoWarn);AQDNA001</NoWarn>
</PropertyGroup>
```

Add `@using AquaDNA.Components` to `_Imports.razor`.

## Load the CSS contract

The library serves the design-system files from `_content/AquaDNA.Components/`. Load them in `App.razor`, in this order, after IBM Plex and Material Symbols Sharp:

```html
<link rel="stylesheet" href="_content/AquaDNA.Components/css/aquadna-bootstrap.min.css" />
<link rel="stylesheet" href="_content/AquaDNA.Components/css/tokens.css" />
<link rel="stylesheet" href="_content/AquaDNA.Components/css/aquadna-bs5.css" />
…
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"></script>
<script src="_framework/blazor.web.js"></script>
```

The build copies these files from `aquadna-design/` (git-ignored copies, see the `.csproj`). A test checks that the copies are identical.

## Components

| Component | Writes | Origin |
| --- | --- | --- |
| `AppShell`, `NavShellLink` | `.aq-shell`, `.nav.nav-shell` + `.nav-link` (`.active`, `aria-current="page"`), the logo | AquaDNA component, AquaDNA variant |
| `PageHeader` | `.aq-page-header`, `h1.aq-page-title` | AquaDNA component |
| `AqButton` | `.btn` + `.btn-primary` / `-outline-secondary` / `-danger` / `-ghost` / `-link`, `.btn-sm`, `.aq-btn-icon` | Bootstrap + AquaDNA tokens |
| `AqIcon` | `.aq-icon` (Material Symbols Sharp) | AquaDNA component |
| `StatusBadge` | `.badge.badge-state-{state}` with the fixed icon | AquaDNA variant |
| `AqCard` | `.card` (`.aq-card-primary`), header title + Mono meta | Bootstrap + AquaDNA tokens |
| `Stat` | `d-flex flex-column gap-1`, `.aq-stat-label`, `.aq-stat-value` | Utilities + type roles |
| `LabelValueList`, `LabelValue` | `dl.aq-dl` | AquaDNA component |
| `FolderTabs`, `FolderTab` | `.nav.nav-tabs`, Blazor keeps the active tab | Bootstrap + AquaDNA tokens |
| `FilterBar`, `FilterChip` | utilities, `.badge.badge-chip` + `.btn-close` | Utilities, AquaDNA variant |
| `AbsenceCell` | typed absence `td` (valid null, `NO DATA`, excluded, `?`) with a Bootstrap tooltip | AquaDNA component |
| `EmptyState` | `.aq-empty` | AquaDNA component |
| `LoadingBar` | `.progress.progress-indeterminate` | AquaDNA variant |
| `AuditLog`, `AuditEntry`, `StateTransition` | `.list-group.list-group-flush.list-group-audit`, ISO timestamp | AquaDNA variant + utilities |
| `AqAlert` | `.alert-danger` / `-warning` / `-info` / `-success` with the fixed icon, `.alert-heading`, one action; `role="alert"` for an error, `role="status"` otherwise | Bootstrap + AquaDNA tokens |
| `AqModal` | `.modal.fade` with `.modal-title`, `.btn-close`, a ghost Cancel then the Primary or Danger action; `.modal-lg`; opened and closed through Bootstrap JavaScript | Bootstrap + AquaDNA tokens |
| `AqTextField`, `AqNumberField<T>`, `AqTextArea`, `AqSelect<T>` | `.form-label` (`.aq-required`), `.form-control` / `.form-select`, `.input-group-text` for the unit, `.form-text`, `.is-invalid` + `.invalid-feedback` | Bootstrap + AquaDNA tokens |
| `AqCheckbox`, `AqRadioGroup<T>` | `.form-check` (`.form-switch`, `role="switch"`), radios in a `fieldset` with a `legend` | Bootstrap + AquaDNA tokens |

Types: `AqState` (one value for each entry in `$aq-states`), `AqButtonVariant`, `AqSize`, `AqIconSize`, `AqAbsence`, `AqAlertKind`, `AqModalSize`, `AqOption<T>`, and `AqFormat` (ISO timestamps, value + unit with a non-breaking space).

```razor
<StatusBadge State="AqState.Breach" />
<AqButton Variant="AqButtonVariant.Primary" Icon="check">Confirm exclusion</AqButton>
<AbsenceCell Kind="AqAbsence.Missing" Reason="No reading from 02:00 to 05:15. Last good value 0.387 m at 01:45Z." />

<AqModal Title="Exclude reading" @bind-Visible="open" PrimaryLabel="Exclude reading"
         PrimaryVariant="AqButtonVariant.Danger" FormId="exclude-form" StaticBackdrop="true">
  <EditForm Model="model" OnValidSubmit="ExcludeAsync" id="exclude-form">
    <DataAnnotationsValidator />
    <AqTextArea Label="Reason" Required="true" Help="The regulator sees this text." @bind-Value="model.Reason" />
  </EditForm>
</AqModal>
```

**Forms.** The controls work inside an `EditForm` (errors from the `EditContext`, for example `[Required]` with `DataAnnotationsValidator`) or alone (the `Error` parameter, for example from the server). They write plain Bootstrap markup: no Blazor `valid`/`modified` classes. An error goes below the control and stays until the value is correct; the control gets `aria-invalid` and `aria-describedby`. `Required` adds `.aq-required` and `aria-required="true"`, not the HTML `required` attribute, because the browser's own check would stop the submit and show its pop-up instead of the AquaDNA error. Make the field required in the model.

## Rules the components enforce

- The state decides the badge icon and colours (AQ-CMP-05). The alert kind decides the alert icon and role.
- Every form control has a visible label (AQ-CMP-02). The unit goes in an input group. Numbers are Mono and right-aligned.
- An error alert cannot be dismissed (AQ-CMP-08).
- A modal does not open over another modal (AQ-CMP-06). Its primary action is Primary or Danger, after a ghost Cancel. Bootstrap gives the focus trap, Escape, and the backdrop; the component returns focus to the control that opened it (AQ-A11Y-06).
- An icon-only button needs an `AriaLabel`. An audit entry needs a reason (AQ-AUD). A missing, excluded, or unknown cell needs a reason (AQ-ABS-05).
- A `class` from the page is **added** to the component's classes (layout utilities such as `mb-3`, `h-100`). A `style` attribute is refused (AQ-GOV-03).
- No CSS isolation (`.razor.css`) in the library or in apps (references/platform-mapping.md 3.2).

## Tests

```bash
dotnet test
```

48 bUnit tests. Besides the markup of each component, they fail if:

- `AqState` and `$aq-states` in the Sass build differ;
- a component writes a class that the approved CSS does not define (AQ-GOV-03);
- the copied CSS or logos differ from `aquadna-design/`.

The sample app (`samples/AquaDNA.Sample`) shows an asset page built only from these components:

```bash
dotnet run --project samples/AquaDNA.Sample
```

## Known limits (experimental)

- Not all library parts are wrapped yet: toasts, dropdowns, popovers, tables, and charts use Bootstrap markup directly.
- Validation messages from a previous attempt stay in a closed modal until the page resets its model.
- `NavShellLink` decides the active page from the URL path (prefix match by default).
- Tooltips use Bootstrap without animation: Bootstrap fails if a tooltip is disposed during its fade-out.
- Only checked on .NET 8 and Chromium. Not checked with Blazor WebAssembly.
- A change to a component is a design-system change. It follows `../CONTRIBUTING.md`.
