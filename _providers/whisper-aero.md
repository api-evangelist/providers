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
- group: auth
  href: https://artifacts.apis.io/whisper-aero/security/whisper-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whisper-aero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.whisper.aero/
- group: company
  title: ''
  type: Blog
  url: https://www.whisper.aero/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whisper.aero/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.whisper.aero/legal/terms-and-conditions
- group: docs
  title: ''
  type: Documentation
  url: https://www.whisper.aero/about
- group: commercial
  href: https://artifacts.apis.io/whisper-aero/terms/whisper-aero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whisper-aero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whisper-aero/privacy/whisper-aero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whisper-aero-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/whisper-aero/data-license/whisper-aero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whisper-aero-data-license.yml
created: '2026-07-17'
description: Whisper Aero is a Crossville, Tennessee based aerospace company developing ultra-quiet electric ducted-fan propulsion that converts electricity into thrust with roughly 20 percent more efficiency and 20 dB less noise than conventional systems, scaling from 5 to 500 pounds of thrust and 40 to 400 knots for aviation, defense, and commercial applications. Backed by Kindred Ventures, Lux Capital, and Menlo Ventures. The company is a hardware manufacturer and, as of this enrichment pass, publishes no public developer API, portal, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whisper-aero.png
layout: provider
modified: '2026-07-21'
name: Whisper Aero
nav: Providers
network: true
overview: 'Whisper Aero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility Logistics, Aerospace, Electric Propulsion, and Aviation.


  Whisper Aero''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whisper-aero/whisper-aero-2026-09-02T170707.png
security:
- kind: domain-security
  name: Whisper Aero Domain Security
  slug: whisper-aero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whisper-aero
tags:
- Company
- Mobility Logistics
- Aerospace
- Electric Propulsion
- Aviation
- Defense
- Manufacturing
- Cleantech
website: https://www.whisper.aero/
---
