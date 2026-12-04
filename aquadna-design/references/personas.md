# Mini personas

Read this file when a screen brief names a role (AQ-BRF-01), or when you must decide what a role sees first. `references/philosophy.md` Section 2 has the one-line summary of each role.

**Scope:** wastewater in England and Wales, December 2026. Regulators, laws and job titles differ in other countries.

**How to read a persona.**
- A line with a source number, for example [S2], states a fact from that source. In the source list, *Read* means that the page was read on 2026-12-04. *Search* means that only a search summary of the page was available. Check a *Search* source before you quote its numbers.
- A line marked **Inference** is a design conclusion from the facts. It is not from a source. Test it with real users.
- The personas do not have names, ages or photos. Those details are not supported by the sources and can mislead.

---

## Context that applies to all roles

- A sewerage undertaker in England must publish that a storm overflow discharge occurred, within one hour of the start. It must publish the end of the discharge within one hour of the end [S1].
- In 2025 the 9 water and sewerage companies in England got 16 of 36 stars in the Environment Agency (EA) Environmental Performance Assessment. This is the lowest result since the assessment started in 2011. There were 74 serious (category 1 and 2) pollution incidents [S2].
- Ofwat uses 3 EPA metrics as common performance commitments for 2025 to 2030: total pollution incidents, serious pollution incidents and discharge permit compliance. These can have financial consequences [S2].
- From 2026, each company must publish a Pollution Incident Reduction Plan (PIRP) before 1 April each year. The chief executive must state that they personally approved it [S3].
- Since January 2025, the EA classifies every dry-day spill as a pollution incident, no matter how small [S6].
- The EA water enforcement workforce increased from 41 roles in 2023 to 195 by March 2026. In the 12 months to March 2026, the EA did more than 10,000 inspections of water company assets [S4][S5].

**Inference:** every role works under more scrutiny than before. A value on screen today can be evidence in an enforcement case later. Show the source, the time and the data quality of each value.

---

## 1. Control-room operator

**Who.** A shift worker in a 24/7 control centre. Receives telemetry (SCADA) alarms from treatment works, pumping stations and overflows, and sends work to field teams and on-call staff [S9][S10].

**Work.**
- Interrogates and actions each alarm, then accepts it. Triage priorities include P1 incidents, storm events and pollution risk [S10].
- Responds to reports from the Environment Agency [S10].
- Tells the customer contact teams when a fault can cause customer contact [S9].
- Works 24/7 × 365 on rotating shifts, including weekends and bank holidays [S9].

**Pressures.**
- In a storm, many alarms arrive at the same time. Alarm-management guidance recommends less than 1 alarm per 10 minutes in steady operation. It calls a rate of more than 10 alarms in 10 minutes a flood [S14].
- The EA expects at least 80% of pollution incidents to be self-reported by the company, and more than 90% for treatment works and pumping stations [S2].

**Needs from AquaDNA (Inference).**
- Alarms ranked by environmental risk, with the cause next to the alarm: rainfall, asset history, linked alarms.
- One clear next action, and a record of who did it and when.
- A shift handover that shows what is open and why.
- A way to subdue a known event with a reason, so that it does not hide new events.

---

## 2. Network engineer

**Who.** An engineer who plans and improves the sewer network, so that there are fewer floods and fewer spills [S18].

**Work.**
- Builds and uses hydraulic sewer models to find deficiencies and to test outline solutions. UK modelling follows the CIWEM Urban Drainage Group code of practice [S18].
- Contributes to the statutory Drainage and Wastewater Management Plan (DWMP). The next drafts are due for consultation by November 2027. The final plans are due by August 2028, with an annual review after that [S3].
- Investigates storm overflows that spill too often. The EA Storm Overflow Assessment Framework now starts an investigation at a lower spill count [S6].

**Pressures.**
- By 2035, companies must improve all overflows that discharge into or near designated bathing waters, and 75% of the overflows that discharge to high-priority nature sites. By 2050, the targets apply to all remaining storm overflows [S8].
- About £10.2bn of the 2025–2030 environment programme is for storm overflow improvements [S6].

**Needs from AquaDNA (Inference).**
- Spill history next to rainfall and monitor uptime, for each overflow.
- A comparison before and after an intervention, with the same counting method.
- Export of the data to the model and to the DWMP.

---

## 3. Wastewater analyst

**Who.** A data specialist who checks and reports monitoring data: event duration monitoring (EDM), flow and permit data [S11][S12].

**Work.**
- Interrogates flow and EDM data for trends and inaccuracies, and checks them with operations staff [S12].
- Analyses compliance against permits, pass forward flow (PFF), storm overflows, storm tanks and emergency overflows [S11].
- Counts spills with the 12/24 method: all discharges in the first 12 hours count as one spill, and each later 24-hour block with a discharge counts as one more [S15].
- Gives a reason when a monitor recorded less than 90% of the reporting period [S15].
- Flow monitoring for permits must meet the MCERTS standard [S16].

**Pressures.**
- Monitors have downtime because of sensor faults and maintenance [S15].
- Regulators can examine annual returns. The EA uses EDM data to choose which overflows to inspect [S6].

**Needs from AquaDNA (Inference).**
- Gaps shown as gaps, never as zero.
- Raw value, validated value and the person who changed it.
- Spill counts that a reviewer can reproduce, with the counting rule visible.

---

## 4. Compliance officer

**Who.** The person who makes sure that the company meets its environmental permits and reporting duties, and who prepares the evidence for regulators.

**Work.**
- Tracks permit compliance, pollution incidents and self-reporting. These are EPA metrics, and three of them are also Ofwat performance commitments [S2].
- Prepares the annual PIRP, and from 2027 the annual implementation report. The chief executive must personally approve both [S3].
- Makes sure that overflow discharges are published within one hour of the start and of the end [S1].

**Pressures.**
- In 2025, sector self-reporting was 87% for all pollution incidents. Self-reporting of serious incidents was "far too low" for most companies, and discharge permit compliance fell [S2].
- If the company does not publish a PIRP, the company and its chief executive can both be liable [S3].

**Needs from AquaDNA (Inference).**
- For each event: who, when, why, the previous value and the evidence, on one screen.
- Deadlines with the time remaining (for example, the one-hour publication).
- An export that a regulator can read without the product.

---

## 5. Manager

**Who.** An operations, wastewater or compliance manager. Accountable for the performance of an area or a function.

**Work.**
- Reports performance against the EPA metrics and the Ofwat performance commitments [S2].
- Directs investment. Companies in England have £91.95bn to spend from 2025 to 2030, of which more than £50bn is for wastewater [S2].

**Pressures.**
- The EA says that most companies are rated 1 or 2 stars. It calls the 2025 results evidence of "the scale of underperformance across the sector" [S2].
- The PIRP must plan to meet the Ofwat pollution incident commitment levels [S3].

**Needs from AquaDNA (Inference).**
- One primary answer per screen: are we on track, and where are we not?
- The trend against the target, with a direct path to the evidence under each number.
- No number without its source and its date.

---

## 6. Regulator

**Who.** An Environment Agency Water Industry Regulation officer. Inspects sewage treatment works, pumping stations and combined sewer overflows, and responds to incidents [S5].

**Work.**
- Does desk research first: reviews permit conditions, site histories and compliance records [S5].
- Inspects on site, gathers evidence and speaks with company operators [S5].
- Writes a Compliance Assessment Report (CAR form) for each inspection. The EA publishes its water industry CAR forms online [S4][S5].
- Uses EDM data to find overflows with unusually high spill counts or durations, and to choose where to investigate [S6].

**Pressures.**
- Many officers are new: the enforcement workforce grew almost fivefold since 2023. An officer's first months include training in permit inspection, pollution incident response and enforcement [S4][S5].
- The Water (Special Measures) Act 2025 gives the EA cost recovery for enforcement and prison sanctions for obstruction. More powers, such as automatic penalties, are to follow [S4].
- The January 2026 white paper proposes one integrated regulator to replace Ofwat and to take the water functions of the EA, the Drinking Water Inspectorate and Natural England [S17]. The legislation status in December 2026 is not verified here.

**Needs from AquaDNA (Inference).**
- Read-only access to the history that the company saw, as the company saw it, with time stamps.
- Every change with who, when and why. No silent corrections.
- Data that matches the published returns, or a clear reason why it does not.

---

## 7. Field staff (tablet, 1024px)

**Who.** A network or field technician who works outdoors on the wastewater network: sewers, pumping stations and overflows [S7].

**Work.**
- Drives between sites. Usually needs a driving licence [S7].
- Works shifts and standby duties outside normal hours, because the network operates 24/7 [S7].
- Works with minimal supervision, often alone [S7][S13].
- Inspects combined sewer overflows, non-return valves, flow control devices and storage tanks. Clears blockages with rods and jetting equipment. Can work in confined spaces [S7].
- Records work and data on digital devices, for example hand-held devices [S7].

**Pressures.**
- Lone working, confined spaces and hazardous substances. The occupational standard includes the related safety knowledge [S7].

**Needs from AquaDNA (Inference).**
- The job, the asset and its recent alarms on one tablet screen, readable outdoors.
- Large touch targets. Short forms that save the work if the signal is lost.
- A quick way to record what they found, with the time and place, so that the control room and the compliance team see it.

---

## Sources

| ID | Source | Status |
| --- | --- | --- |
| S1 | Water Industry Act 1991, s141DA (inserted by Environment Act 2021, s81). legislation.gov.uk/ukpga/1991/56/section/141DA | Read |
| S2 | Environment Agency, *Water and sewerage companies in England: environmental performance report for 2025*. gov.uk | Read |
| S3 | Defra/EA, *Pollution Incident Reduction Plans (PIRPs) and Implementation Reports: how to prepare and publish*. gov.uk | Read |
| S4 | EA press release, *Largest ever enforcement workforce protecting waterways from pollution*, 11 February 2026 (updated 30 March 2026). gov.uk | Read |
| S5 | EA blog, *Inspecting water companies: a day in the life of an Environment Agency Water Industry Regulation Officer*, 31 March 2026. environmentagency.blog.gov.uk | Read |
| S6 | EA blog, *What are the 2024 EDM annual returns?*, 27 March 2025. environmentagency.blog.gov.uk | Read |
| S7 | Skills England occupational maps, water industry network technician (OCC1292A). occupational-maps.skillsengland.education.gov.uk | Read |
| S8 | Defra, *Storm overflows discharge reduction plan* (policy page). gov.uk | Read |
| S9 | Severn Trent, job advert *Telemetry Control Technician 24/7* (2024–2026). careers.severntrent.com | Search |
| S10 | South West Water, job advert *Alarm Technician*. careers.southwestwater.co.uk | Search |
| S11 | Yorkshire Water, job advert *Compliance Data Analyst*. mycareers.yorkshirewater.com | Search |
| S12 | Thames Water, job advert *Environmental Data Specialist* (Flow and EDM team), 2025. jobs.thameswater.co.uk | Search |
| S13 | Anglian Water, job advert *Field Technician (Water Recycling)*. flexa.careers | Search |
| S14 | EEMUA 191 alarm rate guidance, as summarised in the IChemE *Alarm management: a practical guide* (2021) | Search |
| S15 | EA, *Event Duration Monitoring – Storm Overflows – Annual Returns* dataset and notes. data.gov.uk | Search |
| S16 | EA, *Minimum requirements for self-monitoring of flow: MCERTS performance standard* (updated 28 August 2024). gov.uk | Search |
| S17 | Defra, *A New Vision for Water* (water white paper), January 2026. gov.uk | Search |
| S18 | CIWEM Urban Drainage Group, *Code of practice for the hydraulic modelling of urban drainage systems*; UK water company asset planning advert | Search |

Review these personas once a year. Review them also when the law, the regulator or the EPA method changes. The EA reviews the EPA every 5 years, with the investment period [S2].
