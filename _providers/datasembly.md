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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://datasembly.com
- group: company
  title: ''
  type: About
  url: https://datasembly.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://datasembly.com/blogs/
- group: operate
  title: ''
  type: Contact
  url: https://datasembly.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datasembly.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datasembly.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/datasembly/security/datasembly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datasembly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/datasembly/terms/datasembly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datasembly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datasembly/privacy/datasembly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datasembly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datasembly/eligibility/datasembly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datasembly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datasembly/ai-preferences/datasembly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datasembly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datasembly/data-license/datasembly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datasembly-data-license.yml
created: '2026-07-17'
description: Datasembly is a real-time retail intelligence platform that collects hyperlocal pricing, promotion, and assortment data from physical and online retail locations. The company reports gathering 12+ billion weekly prices across 150K+ stores from 230+ retailers, building a dataset of more than 2 trillion observations that consumer packaged goods (CPG) brands and retailers use to optimize pricing strategy, measure trade-spend effectiveness, monitor competitors, evaluate key value items, and plan seasonal launches. Datasembly delivers this competitive intelligence as fully shareable data and analytics rather than a public developer API. The company was acquired by SPINS. This profile was surfaced as a portfolio company of 500 Global and enriched by the API Evangelist pipeline; no public API, developer portal, or API documentation was found on the provider's surface at the time of enrichment.
image: https://datasembly.com/wp-content/uploads/2025/12/datasembly-social-image.webp
layout: provider
modified: '2026-07-18'
name: Datasembly
nav: Providers
network: true
overview: 'Datasembly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Grocery, Pricing, and Data.


  Datasembly''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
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
screenshot: https://apis.io/screenshots/datasembly/datasembly-2026-07-25T211354.png
security:
- kind: domain-security
  name: Datasembly Domain Security
  slug: datasembly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datasembly
tags:
- Company
- Retail
- Grocery
- Pricing
- Data
- Analytics
- Consumer Packaged Goods
- Market Intelligence
- Competitive Intelligence
website: https://datasembly.com
---
