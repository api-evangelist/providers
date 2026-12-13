---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://telcare.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.usa.philips.com/healthcare/ambulatory-monitoring-and-diagnostics — a different registrable domain (telcare.com -> philips.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://telcare.com
created: '2026-07-17'
description: 'Telcare was a digital-health company that built the first cellular-enabled blood glucose monitoring (BGM) system: a meter with an embedded cellular module that pushed readings to Telcare''s Telserve/Telcloud back end, connected to EMR systems, and paired with companion smartphone apps for people managing diabetes and their caregivers. The brand was acquired into BioTelemetry and is now part of Philips (BioTel Care); the telcare.com domain redirects to Philips ambulatory monitoring, and device-data integration is offered through the third-party Validic health-data platform rather than a first-party public API. Surfaced as a Norwest Venture Partners portfolio lead; enrichment found no first-party developer portal, OpenAPI, or public API surface for the Telcare brand.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telcare.png
layout: provider
modified: '2026-07-21'
name: Telcare
nav: Providers
network: true
overview: Telcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Medical Devices, Diabetes, and Remote Patient Monitoring.
random_paper: 8
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.01
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telcare/telcare-2026-09-02T162736.png
slug: telcare
tags:
- Company
- Digital Health
- Medical Devices
- Diabetes
- Remote Patient Monitoring
- Blood Glucose Monitoring
- Health
- Acquired
website: https://telcare.com
---
