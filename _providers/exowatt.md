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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/exowatt/security/exowatt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exowatt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exowatt.com
- group: company
  title: ''
  type: Blog
  url: https://exowatt.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exowatt.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exowatt.com/terms
- group: commercial
  href: https://artifacts.apis.io/exowatt/terms/exowatt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exowatt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exowatt/privacy/exowatt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exowatt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exowatt/eligibility/exowatt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exowatt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/exowatt/ai-preferences/exowatt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/exowatt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/exowatt/data-license/exowatt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exowatt-data-license.yml
created: '2026-07-17'
description: Exowatt is a clean-energy technology company redefining power generation for the AI era. Its flagship Exowatt P3 is a modular, dispatchable solar-thermal energy platform that captures solar energy with proprietary Fresnel lenses and heat exchangers, stores it in a high-efficiency heat battery, and dispatches electricity on demand via a proprietary heat engine, delivering up to 24 hours of dispatchable baseload power. The systems are factory-built in the USA from abundant, low-cost materials without rare-earth minerals, and are aimed at energy-intensive customers such as AI data centers and utilities. Backed by a16z and Felicis, Exowatt is added to the API Evangelist network as a company profile; it currently publishes no public developer API or documentation surface.
image: https://cdn.prod.website-files.com/67e1e99bdfdfadfce1b2adee/68b9c5bfa50348f9a1b4455a_Exowatt-SocialCard--.jpg
layout: provider
modified: '2026-07-19'
name: Exowatt
nav: Providers
network: true
overview: 'Exowatt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Clean Energy, Solar, and Energy Storage.


  Exowatt''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exowatt/exowatt-2026-07-25T213909.png
security:
- kind: domain-security
  name: Exowatt Domain Security
  slug: exowatt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exowatt
tags:
- Company
- Energy
- Clean Energy
- Solar
- Energy Storage
- Data Center
- Climate Tech
- Hardware
website: https://exowatt.com
---
