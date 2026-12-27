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
  href: https://artifacts.apis.io/cassie/security/cassie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cassie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aircassie.com/
- group: company
  title: ''
  type: About
  url: https://www.aircassie.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.aircassie.com/contact-8
created: '2026-07-17'
description: Cassie (Aircassie) develops advanced air filtration technology for healthcare and indoor environments. Its flagship CASSIE system uses patented filtration to eliminate mold, viruses, and bacteria with zero harmful emissions, contrasting with UV and ionizer systems that emit ozone. The company markets 99.9% effectiveness against viruses and bacteria, a 59-second disinfection cycle, and 24-hour air quality monitoring with real-time data. Cassie is a hardware and environmental-technology company backed by Techstars; it was added to the API Evangelist network as a portfolio lead. As of this enrichment pass it publishes a marketing website (Wix) with no public API, developer documentation, SDKs, or other machine-readable API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cassie.png
layout: provider
modified: '2026-07-18'
name: Cassie
nav: Providers
network: true
overview: 'Cassie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Filtration, Air Quality, Healthcare, and Environmental Technology.


  Cassie''s developer surface includes support and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.8
  coverage:
    artifact_dirs: 3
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cassie/cassie-2026-08-07T163119.png
security:
- kind: domain-security
  name: Cassie Domain Security
  slug: cassie-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cassie
tags:
- Company
- Air Filtration
- Air Quality
- Healthcare
- Environmental Technology
- Hardware
- Air Quality Monitoring
- Medical Devices
website: https://aircassie.com/
---
