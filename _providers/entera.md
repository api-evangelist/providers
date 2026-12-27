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
  url: https://www.entera.ai
- group: company
  title: ''
  type: Blog
  url: https://www.entera.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entera.ai/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entera.ai/legal/privacy-notice/
- group: start
  title: ''
  type: Login
  url: https://app.entera.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.entera.ai/contact/social/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entera-ai
- group: auth
  href: https://artifacts.apis.io/entera/security/entera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entera-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/entera/terms/entera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entera/privacy/entera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entera/eligibility/entera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/entera/data-license/entera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entera-data-license.yml
created: '2026-07-17'
description: Entera is an AI-powered SaaS and services platform for single-family rental (SFR) real estate investing, describing itself as the operating system for single-family real estate. It helps operators, funds, new-construction companies, agents, and service partners buy, sell, and operate homes at scale across 34+ U.S. residential markets. The platform spans acquisitions (asset discovery, underwriting, diligence coordination), dispositions (pricing, buyer targeting, offer management), transaction enablement, market data and intelligence, and expert brokerage services. Entera is backed by investors including Goldman Sachs Asset Management and Bullpen Capital. As of this enrichment pass Entera exposes no public developer portal, API documentation, or OpenAPI/SDK surface; this profile captures its published company, legal, and brand properties plus a live domain-security probe.
image: https://www.entera.ai/images/entera-og-tag.png
layout: provider
modified: '2026-07-19'
name: Entera
nav: Providers
network: true
overview: 'Entera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Single-Family Rental, and SFR.


  Entera''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/entera/entera-2026-07-25T213429.png
security:
- kind: domain-security
  name: Entera Domain Security
  slug: entera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entera
tags:
- Company
- Real Estate
- PropTech
- Single-Family Rental
- SFR
- Real Estate Investing
- Property Data
- Real Estate Analytics
website: https://www.entera.ai
---
