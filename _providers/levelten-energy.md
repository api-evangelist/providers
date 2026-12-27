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
api_count: 1
apis:
- description: The authenticated API behind the LevelTen Energy Marketplace. The host at api.levelten.energy self-identifies as "the API for LevelTen Energy" and directs callers to log in at marketplace.levelten.ene
  name: LevelTen Energy Marketplace API
  slug: marketplace
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://leveltenenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.leveltenenergy.com/blog
- group: start
  title: ''
  type: Login
  url: https://marketplace.levelten.energy/login
- group: operate
  title: ''
  type: Support
  url: https://www.leveltenenergy.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leveltenenergy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leveltenenergy.com/privacy
- group: agent
  href: https://artifacts.apis.io/levelten-energy/llms/levelten-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levelten-energy-llms.txt
- group: auth
  href: https://artifacts.apis.io/levelten-energy/security/levelten-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levelten-energy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/levelten-energy/terms/levelten-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/levelten-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/levelten-energy/privacy/levelten-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levelten-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/levelten-energy/eligibility/levelten-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/levelten-energy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/levelten-energy/data-license/levelten-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/levelten-energy-data-license.yml
created: '2026-07-17'
description: LevelTen Energy operates a two-sided digital marketplace and transaction platform for carbon-free energy, describing itself as the transaction infrastructure for the energy transition. Clean energy buyers, advisors, project developers, utilities and financiers use the LevelTen Energy Marketplace to compare thousands of power purchase agreement (PPA) offers, run NPV and settlement cashflow analysis, evaluate risk scenarios and track a Development Maturity Score across projects in North America and Europe. The platform also covers granular certificates, hybrid and storage PPAs, and performance monitoring, alongside market intelligence products including MarketPulse, the LevelTen PPA Price Index and Market Transparency Reports. The marketplace is served by an authenticated API at api.levelten.energy, which is gated behind marketplace login and publishes no public developer documentation, SDKs or machine-readable specification at this time.
image: https://cdn.prod.website-files.com/5f9c624f18a34099c088258c/6053b1699e518e2ceaaf6a26_LTE_Webclip.png
layout: provider
modified: '2026-07-19'
name: LevelTen Energy
nav: Providers
network: true
overview: 'LevelTen Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Power Purchase Agreements, and Marketplace.


  LevelTen Energy''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 16.0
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
screenshot: https://apis.io/screenshots/levelten-energy/levelten-energy-2026-07-25T224950.png
security:
- kind: domain-security
  name: LevelTen Energy Domain Security
  slug: levelten-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levelten-energy
tags:
- Company
- Energy
- Renewable Energy
- Power Purchase Agreements
- Marketplace
- Clean Energy
- Market Intelligence
- Sustainability
- Carbon
website: https://leveltenenergy.com/
---
