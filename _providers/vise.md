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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vise/security/vise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vise.com
- group: start
  title: ''
  type: Login
  url: https://app.vise.com/md/login
- group: company
  title: ''
  type: Blog
  url: https://vise.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vise.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://7041678.fs1.hubspotusercontent-na1.net/hubfs/7041678/Vise%20Privacy%20Notice%20(March%202024).pdf
- group: company
  title: ''
  type: Careers
  url: https://vise.com/careers
- group: commercial
  href: https://artifacts.apis.io/vise/terms/vise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vise/privacy/vise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vise/eligibility/vise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vise/ai-preferences/vise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vise/data-license/vise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vise-data-license.yml
created: '2026-07-17'
description: Vise is an SEC-registered investment adviser that provides an AI-powered wealth management platform for financial advisors, RIAs, enterprise wealth firms, and asset managers. The platform helps advisors build personalized, tax-aware portfolios and supports direct indexing, fixed income management, long/short strategies, tax-loss harvesting, portfolio rebalancing, and client reporting, managing over $100B in platform assets across 135K+ accounts. Vise publishes no public API, developer portal, or SDK; this profile captures its public company, legal, and domain-security surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vise.png
layout: provider
modified: '2026-07-21'
name: Vise
nav: Providers
network: true
overview: 'Vise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Investment Management, and Financial Advisors.


  Vise''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/vise/vise-2026-10-11T193310.png
security:
- kind: domain-security
  name: Vise Domain Security
  slug: vise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vise
tags:
- Company
- Fintech
- Wealth Management
- Investment Management
- Financial Advisors
- Portfolio Management
- Direct Indexing
- RIA
website: https://vise.com
---
