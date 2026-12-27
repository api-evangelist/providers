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
  type: BlogRSS
  url: https://go.solovis.com/insights/rss.xml
- group: auth
  href: https://artifacts.apis.io/solovis/security/solovis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solovis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solovis.com/
- group: start
  title: ''
  type: Login
  url: https://go.solovis.com/client-log-in
- group: operate
  title: ''
  type: Support
  url: https://community.solovis.com/
- group: company
  title: ''
  type: Blog
  url: https://go.solovis.com/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solovis.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solovis.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/solovis/terms/solovis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solovis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solovis/privacy/solovis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solovis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solovis/eligibility/solovis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solovis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solovis/ai-preferences/solovis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solovis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solovis/data-license/solovis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solovis-data-license.yml
created: '2026-07-17'
description: Solovis is a multi-asset investment analytics and portfolio management software platform for institutional investors, including endowments, foundations, pension plans, outsourced CIOs (OCIOs), and family offices. It aggregates data across public and private asset classes into a single dashboard for portfolio modeling, performance analysis, risk analytics, and reporting. Core products include Portfolio Analytics, Risk Analytics, Predict (performance and risk prediction for asset allocation), Risk Pro (factor-based risk analytics, formerly Venn Pro), and Analyst Services for outsourced data capture and portfolio data aggregation. Solovis became part of Nasdaq's investment intelligence business following its 2020 acquisition. The platform is delivered as a private, authenticated SaaS accessed through a client login; as of this enrichment pass it publishes no public developer API, documentation portal, OpenAPI specification, or `/.well-known/` discovery surface. The host api.solovis.com
  exists but is fully authentication-gated (HTTP 401) with no public specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solovis.png
layout: provider
modified: '2026-10-06'
name: Solovis
nav: Providers
network: true
overview: 'Solovis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment Analytics, Portfolio Management, Risk Analytics, and Institutional Investors.


  Solovis'' developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/solovis/solovis-2026-09-02T160131.png
security:
- kind: domain-security
  name: Solovis Domain Security
  slug: solovis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solovis
tags:
- Company
- Investment Analytics
- Portfolio Management
- Risk Analytics
- Institutional Investors
- Asset Allocation
- Multi-Asset
- Financial Data
- Reporting
website: https://solovis.com/
---
