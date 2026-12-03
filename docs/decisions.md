# Design decisions

Short records of why a rule exists. People follow a rule better when they know the reason. Add a record when a rule is not obvious, or when a reviewer asks "why?" twice.

Format: the decision, the reason, the rejected options, and the rule IDs.

---

## D-001 Radius is 2px

**Decision.** Every surface and control has a 2px radius. A status badge and a switch are pills.
**Reason.** The interface is an instrument. A sharp edge reads as precise and dense. A large radius reads as consumer software and wastes space at table density. The pill is kept for badges so that a state stands out from structure.
**Rejected.** 4px (no visible difference at 2px borders, and it invited 6px and 8px). 0px (looks unfinished in Bootstrap controls).
**Rules.** AQ-SHP-01.

## D-002 No toast for an error

**Decision.** An error is an alert in place. It stays until the user resolves it.
**Reason.** Users defend decisions to a regulator. An error that disappears after 5 seconds cannot be read again, and the user cannot prove that they saw it. A toast also appears far from the cause.
**Rules.** AQ-CMP-08, AQ-CNT-02.

## D-003 Four types of absence

**Decision.** Valid null, missing, excluded, and unknown look different. Never a blank cell.
**Reason.** For a regulator, "no spill was recorded" and "the monitor was offline" are opposite statements. A blank cell lets the reader assume the better one.
**Rules.** AQ-ABS-01 to 05.

## D-004 Semantic tokens only

**Decision.** A component uses `--state-breach`, never `--ui-red-700`.
**Reason.** A primitive states a value. A semantic token states a decision. With semantic tokens, a theme change or a contrast fix changes one line, and a reviewer can see the meaning in the code.
**Rules.** AQ-TOK-01, AQ-TOK-02.

## D-005 Three suffixes for each state

**Decision.** `--state-X` (mark), `--state-X-text` (text), `--state-X-bg` (fill).
**Reason.** A colour that passes 3:1 as an icon often fails 4.5:1 as text. One token for both uses forces a failure in one of them. Version 1.2.0 had this defect for warning, excluded, and unknown.
**Rules.** AQ-COL-02, AQ-COL-05.

## D-006 WCAG 2.2 AA is the gate, APCA is information

**Decision.** `check_tokens.py` fails a pair below 4.5:1 (text) or 3:1 (marks). It reports APCA Lc values but does not fail on them.
**Reason.** WCAG 2.2 AA is the standard that UK public-sector and utility procurement refers to. APCA is a better model of perception but is not yet a standard. Version 1.2.0 said "verify with APCA" with no target, so nothing was verified.
**Rules.** AQ-COL-05.

## D-007 Times in UK local time, with the zone

**Decision.** Display Europe/London time, and always show GMT or BST. Store UTC.
**Reason.** The users work in UK local time. A local time without a zone is ambiguous for one hour each October, and spill durations cross clock changes.
**Rules.** AQ-FMT-01. Open: GAP-019.

## D-008 The theme file, not a mapping in each screen

**Decision.** `assets/aquadna-bs5.css` holds the only Bootstrap mapping.
**Reason.** Bootstrap 5.3 resolves custom properties where they are declared, compiles button colours from Sass, and needs `-rgb` triplets for utilities. A mapping in each screen got all three wrong in version 1.2.0. One tested file gets them right once.
**Rules.** AQ-PLT-03.

## D-009 Golden examples over prose

**Decision.** Each archetype has one complete example screen. The workflow tells agents to copy its structure.
**Reason.** Agents copy examples far more reliably than they apply prose rules. An example also shows a human reviewer what "correct" looks like.
**Rules.** AQ-BRF-01, AQ-GOV-01. Open: GAP-007.

## D-010 The prototype is the source of truth for the UI

**Decision.** When the skill and the prototype (`fawcettd/krakenproto`) disagree on how the UI looks, the prototype wins, and the skill changes. When the prototype breaks a rule that protects users (contrast, typed absence, errors that stay on the screen), the skill keeps the rule, and the gap log records the prototype issue.
**Reason.** The Figma file is behind the prototype. Agents must build what the product looks like now. But a prototype is also where shortcuts happen, so accessibility and regulatory rules do not follow it automatically.
**Rules.** AQ-GOV-01. Entries GAP-026 to GAP-043.

## D-011 A fluid type scale, with a 12px floor

**Decision.** Type sizes are fluid steps (Utopia), calculated for the product's 14px root. Small text uses `max(12px, --step--1)`.
**Reason.** One scale works from a tablet to a control-room screen without breakpoint overrides. The design ratio grows with the screen, so the small steps shrink on wide screens; the floor keeps captions and table text readable.
**Rules.** AQ-TYP-02, AQ-TYP-05.

## D-012 The brand typeface stays off the repository and off the web

**Decision.** Jacobs Chronos loads only from an installed copy or a git-ignored local folder. Every brand layout must work with IBM Plex Sans.
**Reason.** The font is proprietary (Dalton Maag EULA) and this repository is public. A published artifact or a CDN is a distribution. The fallback rule means a page never depends on a file that most viewers do not have.
**Rules.** AQ-BRD-01 to AQ-BRD-04. Open: GAP-048.

## D-013 The philosophy stands on its own

**Decision.** The design philosophy and the voice guide do not compare AquaDNA with other products or systems. They name only the Jacobs brand and the Jacobs Experience Library, which are its parents.
**Reason.** Owner direction. A comparison ties the rules to another product's choices, and agents copy the comparison rather than the reason.
**Record.** The first version (2.6.0) was written with input from the owner's answers, the Jacobs Brand Guidelines v8.3, a sibling Jacobs product's design skill, and the IBM Carbon content guidelines (writing style, common actions, empty states, notifications). Those sources are recorded here only.

## D-014 Lineage: the parent wins

**Decision.** AquaDNA inherits from the Jacobs brand and the Jacobs Experience Library, and may only narrow them. A conflict is recorded in the gap log; AquaDNA does not diverge.
**Reason.** The Experience Library is shared by Jacobs digital products, and is owned by the AquaDNA design owner together with the design lead of a sibling product. Divergence in one product would break the family.
**Rules.** AQ-GOV-02.

## D-015 Utilities first; nothing new without approval

**Decision.** Screens are built from Bootstrap utilities, Bootstrap components, and library classes only. A new CSS rule, class, inline style, component, variant, token, or utility needs the owner's approval first. Agents stop and ask. The AquaDNA Sass build removes the utilities that break the rules, and adds the utilities that people would otherwise write CSS for.
**Reason.** The prototype shows the cost of the alternative: 13,488 lines of custom CSS and 1,336 custom classes in markup, about 2 uses each. Rules that people must remember fail; a class that does not exist cannot be used, and a lint that fails the build does not depend on memory.
**Rules.** AQ-TOK-05, AQ-CSS-01, AQ-GOV-03, AQ-GOV-04.
