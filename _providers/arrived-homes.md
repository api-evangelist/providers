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
  url: https://arrived.com
- group: company
  title: ''
  type: Blog
  url: https://arrived.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.arrived.com/
- group: start
  title: ''
  type: SignUp
  url: https://arrived.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arrived.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arrived.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arrivedhomes
- group: agent
  href: https://artifacts.apis.io/arrived-homes/llms/arrived-homes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arrived-homes-llms.txt
- group: auth
  href: https://artifacts.apis.io/arrived-homes/security/arrived-homes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrived-homes-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/arrived-homes/terms/arrived-homes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arrived-homes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arrived-homes/privacy/arrived-homes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrived-homes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arrived-homes/eligibility/arrived-homes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arrived-homes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arrived-homes/ai-preferences/arrived-homes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arrived-homes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arrived-homes/data-license/arrived-homes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arrived-homes-data-license.yml
created: '2026-07-17'
description: Arrived (Arrived Homes) is an SEC-qualified real estate investing platform that lets anyone buy fractional shares of income-producing single-family rental homes and vacation rentals for as little as $100. Arrived curates and acquires properties nationwide, handles acquisition, financing, property management, tenant placement, maintenance, and financial reporting, and passes rental income to investors as quarterly dividends alongside long-term appreciation. The platform also offers pooled funds including a Single Family Residential Fund and a Real Estate Income (debt) Fund. As of profiling it reports roughly 981K registered investors, $445M invested, and $95M distributed. Backed by Forerunner Ventures, it operates as a consumer fintech / proptech product with a web and mobile app; it publishes no public developer API. This API Evangelist profile is enriched from public company surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arrived-homes.png
layout: provider
modified: '2026-07-18'
name: Arrived Homes
nav: Providers
network: true
overview: 'Arrived Homes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, PropTech, Real Estate, and Real Estate Investing.


  Arrived Homes'' developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 4.8
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/arrived-homes/arrived-homes-2026-07-25T201313.png
security:
- kind: domain-security
  name: Arrived Homes Domain Security
  slug: arrived-homes-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arrived-homes
tags:
- Company
- Fintech
- PropTech
- Real Estate
- Real Estate Investing
- Fractional Ownership
- Passive Income
website: https://arrived.com
---
