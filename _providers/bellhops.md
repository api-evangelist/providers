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
  href: https://artifacts.apis.io/bellhops/security/bellhops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bellhops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbellhops.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getbellhops.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.getbellhops.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://dashboard.bellhop.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbellhops.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbellhops.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/bellhops/terms/bellhops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bellhops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bellhops/privacy/bellhops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bellhops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bellhops/eligibility/bellhops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bellhops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bellhops/ai-preferences/bellhops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bellhops-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bellhops/data-license/bellhops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bellhops-data-license.yml
created: '2026-07-17'
description: Bellhops (branded as Bellhop) is a US technology-enabled moving-services company that operates an online booking platform for residential and commercial relocations. Customers get a free estimate and reserve local moves, long-distance relocations, hourly moving labor, packing help, and last-minute moves with no money down, then manage their reservation through an online dashboard staffed by background-checked movers. The company reports more than 300,000 completed moves and a 4.8/5 average rating across 20,000+ reviews. It was surfaced as a portfolio company of Canaan Partners and Initialized Capital and added to the API Evangelist network. Bellhops is a consumer-facing service with no publicly documented API, developer portal, or programmatic integration surface as of this profile.
image: https://us-east-1.graphassets.com/AFtSkJF2sQZy1WJRTVW2Qz/0yE8QFruQT2aB6HPLTqK
layout: provider
modified: '2026-07-18'
name: Bellhops
nav: Providers
network: true
overview: 'Bellhops is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Moving, Logistics, Relocation, and Moving Labor.


  Bellhops'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.8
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
screenshot: https://apis.io/screenshots/bellhops/bellhops-2026-07-25T202714.png
security:
- kind: domain-security
  name: Bellhops Domain Security
  slug: bellhops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bellhops
tags:
- Company
- Moving
- Logistics
- Relocation
- Moving Labor
- Consumer Services
- Marketplace
- Home Services
website: https://www.getbellhops.com/
---
