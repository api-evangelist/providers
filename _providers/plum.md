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
  url: https://withplum.com
- group: company
  title: ''
  type: Blog
  url: https://blog.withplum.com
- group: operate
  title: ''
  type: Support
  url: https://help.withplum.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://withplum.com/subscriptions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withplum.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withplum.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/plum/well-known/plum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plum-well-known.yml
- group: auth
  href: https://artifacts.apis.io/plum/security/plum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plum-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/plum/terms/plum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plum/privacy/plum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plum/eligibility/plum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plum/ai-preferences/plum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plum/data-license/plum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plum-data-license.yml
created: '2026-07-17'
description: Plum is a UK-based personal finance "money app" that helps consumers save and invest automatically. Its mobile app pairs automated savings algorithms (eight saving automations) with a range of regulated products including Easy Access Savings, a Cash ISA, a 95-day Notice Account, a money-market Interest pocket, a Stocks & Shares ISA, a Self-Invested Personal Pension (SIPP), and access to thousands of stocks and funds. Plum operates under FCA oversight through multiple entities covering payment services, e-money, investment broking, and account information services, and monetizes via subscription tiers (Basic, Plus, Boost, Max). It is a consumer-facing product with no public developer API; this profile was surfaced as a portfolio company of 500 Global and Partech and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plum.png
layout: provider
modified: '2026-07-20'
name: Plum
nav: Providers
network: true
overview: 'Plum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Savings, and Investing.


  Plum''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.4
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
screenshot: https://apis.io/screenshots/plum/plum-2026-09-02T151534.png
security:
- kind: domain-security
  name: Plum Domain Security
  slug: plum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plum
tags:
- Company
- Fintech
- Personal Finance
- Savings
- Investing
- Wealth Management
- Consumer
- Mobile App
website: https://withplum.com
---
