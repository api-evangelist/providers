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
  href: https://artifacts.apis.io/dagangan/security/dagangan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dagangan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dagangan/llms/dagangan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dagangan-llms.txt
- group: company
  title: ''
  type: Website
  url: https://dagangan.com
- group: company
  title: ''
  type: About
  url: https://dagangan.com/about.php
- group: company
  title: ''
  type: Blog
  url: https://blogdagangan.wordpress.com/
- group: operate
  title: ''
  type: Support
  url: https://wa.me/62811202395
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dagangan.com/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dagangan.com/privacy.php
- group: commercial
  href: https://artifacts.apis.io/dagangan/terms/dagangan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dagangan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dagangan/privacy/dagangan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dagangan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dagangan/eligibility/dagangan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dagangan-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dagangan/data-license/dagangan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dagangan-data-license.yml
created: '2026-07-17'
description: Dagangan is an Indonesian tech-enabled wholesale e-commerce platform serving small and medium retailers (SMEs) in tier 3-4 cities and rural areas. Through a hub-and-spoke network of 50+ micro-warehouses across remote regions, it connects large suppliers to traditional local retailers, giving them affordable mobile access to daily necessities and groceries while reducing delivery costs and supply-chain friction. The company operates a consumer/retailer Android shopping application (Dagangan Mall), is backed by 500 Global, and is recognized as a Rural Digitalization Partner of Indonesia's Ministry of Villages, Disadvantaged Regions, and Transmigration. As of this profile, Dagangan publishes no public developer API or OpenAPI specification.
image: https://dagangan.com/assets/images/logos/dagangan-logo.svg
layout: provider
modified: '2026-07-18'
name: Dagangan
nav: Providers
network: true
overview: 'Dagangan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Wholesale, Logistics, and Retail.


  Dagangan''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dagangan/dagangan-2026-07-25T211128.png
security:
- kind: domain-security
  name: Dagangan Domain Security
  slug: dagangan-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dagangan
tags:
- Company
- E-Commerce
- Wholesale
- Logistics
- Retail
- Supply Chain
- Rural Commerce
- Indonesia
website: https://dagangan.com
---
