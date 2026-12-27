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
  href: https://artifacts.apis.io/solarcycle/security/solarcycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solarcycle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solarcycle.us/
- group: operate
  title: ''
  type: Support
  url: https://www.solarcycle.us/contact
- group: company
  title: ''
  type: Blog
  url: https://www.solarcycle.us/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solarcycle.us/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarcycle.us/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solarcycle-inc/
- group: commercial
  href: https://artifacts.apis.io/solarcycle/terms/solarcycle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solarcycle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solarcycle/privacy/solarcycle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solarcycle-privacy-policy.yml
created: '2026-07-17'
description: SolarCycle is a technology-driven solar recycling company founded in 2022 that provides certified end-of-life management for solar energy systems. It recovers up to 97% of panel materials (silver, copper, gold, aluminum, glass), recycles power electronics such as inverters and transformers, and handles logistics and field operations for large-scale solar projects, achieving 100% landfill diversion. SolarCycle operates seven facilities across Georgia, Illinois, Texas, Nevada, and Arizona and is building a domestic recycled-solar-glass manufacturing plant, serving major solar companies including Q Cells, AES, Orsted, and Sunrun. It is a portfolio company of Fifth Wall. This is a physical circular-economy operations business with no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solarcycle.png
layout: provider
modified: '2026-07-21'
name: SolarCycle
nav: Providers
network: true
overview: 'SolarCycle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Solar, Recycling, and Circular Economy.


  SolarCycle''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solarcycle/solarcycle-2026-09-02T160109.png
security:
- kind: domain-security
  name: SolarCycle Domain Security
  slug: solarcycle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solarcycle
tags:
- Company
- Climate
- Solar
- Recycling
- Circular Economy
- Sustainability
- Clean Energy
- Waste Management
website: https://www.solarcycle.us/
---
