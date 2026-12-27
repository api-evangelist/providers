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
- description: API for Bondbloxx Investment ETF data and operations.
  name: Bondbloxx Investment API
  slug: bondbloxx-investment-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bondbloxx-investment/hosts/bondbloxx-investment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bondbloxx-investment-hosts.yml
- group: other
  href: https://artifacts.apis.io/bondbloxx-investment/vendors/bondbloxx-investment-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bondbloxx-investment-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bondbloxxetf.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bondbloxxetf.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://bondbloxxetf.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/bondbloxx-investment/security/bondbloxx-investment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bondbloxx-investment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bondbloxxetf.com/
- group: commercial
  href: https://artifacts.apis.io/bondbloxx-investment/terms/bondbloxx-investment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bondbloxx-investment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bondbloxx-investment/privacy/bondbloxx-investment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bondbloxx-investment-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bondbloxx-investment/eligibility/bondbloxx-investment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bondbloxx-investment-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bondbloxx-investment/ai-preferences/bondbloxx-investment-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bondbloxx-investment-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bondbloxx-investment/data-license/bondbloxx-investment-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bondbloxx-investment-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-02'
description: Bondbloxx Investment is a provider of specialized fixed‑income exchange‑traded funds (ETFs) focused on U.S. Treasuries, corporate bonds, private credit, and tax‑aware strategies. The firm offers a suite of ETFs designed for precise income generation, capital preservation, and diversified exposure to various credit markets, serving institutional and retail investors seeking tailored bond market solutions.
image: https://bondbloxxetf.com/wp-content/uploads/2024/06/bondbloxx_meta_image_2024.png
layout: provider
modified: '2026-10-02'
name: Bondbloxx Investment
nav: Providers
network: true
overview: Bondbloxx Investment is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, ETFs, Fixed Income, Investment, and Asset Management.
random_paper: 2
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bondbloxx-investment/bondbloxx-investment-2026-11-03T122201.png
security:
- kind: domain-security
  name: Bondbloxx Investment Domain Security
  slug: bondbloxx-investment-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bondbloxx-investment
tags:
- Finance
- ETFs
- Fixed Income
- Investment
- Asset Management
website: https://bondbloxxetf.com/
---
