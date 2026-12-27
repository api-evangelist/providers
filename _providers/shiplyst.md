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
  url: https://shiplyst.com
- group: company
  title: ''
  type: Blog
  url: https://www.shiplyst.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shiplyst.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shiplyst.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/shiplyst/security/shiplyst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiplyst-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shiplyst/terms/shiplyst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shiplyst-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shiplyst/privacy/shiplyst-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shiplyst-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shiplyst/eligibility/shiplyst-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shiplyst-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shiplyst/ai-preferences/shiplyst-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shiplyst-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shiplyst/data-license/shiplyst-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shiplyst-data-license.yml
created: '2026-07-17'
description: Shiplyst is an India-based ocean freight procurement marketplace and supply-chain technology platform that lets exporters and importers search and compare container shipping rates from 50+ ocean carriers in real time, generate instant quotes, book containers with transparent pricing, and track cargo from pickup to delivery. The platform automates Bill of Lading and invoice generation and offers real-time tracking with exception alerts across its web and mobile apps. Shiplyst is backed by 500 Global. No public developer API or documentation surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shiplyst.png
layout: provider
modified: '2026-07-21'
name: Shiplyst
nav: Providers
network: true
overview: 'Shiplyst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, Ocean Freight, and Supply Chain.


  Shiplyst''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shiplyst/shiplyst-2026-09-02T155220.png
security:
- kind: domain-security
  name: Shiplyst Domain Security
  slug: shiplyst-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shiplyst
tags:
- Company
- Logistics
- Shipping
- Ocean Freight
- Supply Chain
- Freight Forwarding
- Container Shipping
- Cargo Tracking
- Marketplace
website: https://shiplyst.com
---
