---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://hounddiagnostics.com/
- group: operate
  title: ''
  type: Support
  url: https://hounddiagnostics.com/contact
- group: auth
  href: https://artifacts.apis.io/hound-labs/security/hound-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hound-labs-domain-security.yml
coverage:
  checked: '2026-08-22'
  detail: Hound Labs sells a handheld cannabis breathalyzer and, as Hound Diagnostics since the rename, a HIPAA-compliant results dashboard called Hound Chart, but the dashboard is an end-user web product with no developer portal, no API reference and no login host of its own — the whole site is a five-page brochure whose only call to action is a demo request form, and the retired houndlabs.com is now a Flywheel "Unknown Domain" 404 served under a certificate that does not even cover the name.
  evidence:
  - status: 404
    url: https://houndlabs.com/
  - status: 404
    url: https://houndlabs.com/.well-known/agent-card.json
  - status: 200
    url: https://hounddiagnostics.com/
  - status: 404
    url: https://hounddiagnostics.com/openapi.json
  - status: 404
    url: https://hounddiagnostics.com/developers
  - status: 200
    url: https://hounddiagnostics.com/robots.txt
  - status: 200
    url: https://api.github.com/orgs/Hound-Labs
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Hound Labs was a breath-measurement company founded in 2014 in the San Francisco Bay Area that built the HOUND CANNABIS BREATHALYZER, an ultra-sensitive analytical test that identifies THC molecules in breath down to picogram levels and so narrows cannabis detection to a two-to-three hour recent-use window rather than the days-to-weeks window of urine testing. The company shipped its first commercial product, the HOUND CANNABIS BREATHALYZER Collect + Send, in 2023 into construction, energy, gaming, manufacturing and transportation employers, pairing the handheld device with the Hound Labs Retriever results portal for paperless chain-of-custody and result delivery. The business now trades as Hound Diagnostics, whose about page states it is "formerly known as Hound Labs" and which sells Hound Breathalyzer, Hound Screens (a customizable panel covering cannabis plus up to nineteen substances), Hound Chart (a HIPAA-compliant cloud results platform) and Hound Check background screening.
  The original houndlabs.com host has been decommissioned and now answers a Flywheel "Unknown Domain" 404 behind a TLS certificate that does not cover the name; neither the retired domain nor the live successor site publishes a developer program, API reference, SDK, or machine-readable contract of any kind, so the products are sold and delivered as devices plus a customer-facing web dashboard rather than as a programmable surface.
image: https://hounddiagnostics.com/assets/img/logo-hound.png
layout: provider
modified: '2026-08-22'
name: Hound Labs
nav: Providers
network: true
overview: 'Hound Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Drug Testing, Medical Devices, and Occupational Health.


  Hound Labs'' developer surface includes support and 2 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hound-labs/hound-labs-2026-09-02T145746.png
security:
- kind: domain-security
  name: Hound Labs Domain Security
  slug: hound-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hound-labs
tags:
- Company
- Diagnostics
- Drug Testing
- Medical Devices
- Occupational Health
- Workplace Safety
- Cannabis
- Breath Analysis
- Renamed
website: https://hounddiagnostics.com/
---
