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
  url: https://www.savvywealth.com/
- group: company
  title: ''
  type: About
  url: https://www.savvywealth.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.savvywealth.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.savvywealth.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.savvywealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.savvywealth.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/savvy/llms/savvy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savvy-llms.txt
- group: auth
  href: https://artifacts.apis.io/savvy/security/savvy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savvy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/savvy/terms/savvy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savvy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savvy/privacy/savvy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savvy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savvy/eligibility/savvy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savvy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/savvy/ai-preferences/savvy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/savvy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/savvy/data-license/savvy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savvy-data-license.yml
created: '2026-07-17'
description: 'Savvy (Savvy Advisors, Inc.) is a technology-driven, SEC-registered investment advisory firm founded in 2021 and headquartered in New York, NY. It combines licensed fiduciary financial advisors with proprietary technology — including Savvy Intelligence, an AI workspace for advisors — to deliver personalized wealth management for high-net-worth individuals and independent financial advisors. Savvy manages $5B+ in assets across 100+ advisors in 30+ U.S. locations, custodying at Fidelity and Charles Schwab. The firm serves two audiences: clients seeking wealth management (financial planning, investment management, direct indexing, tax optimization, retirement, trust and estate planning) and advisors looking to join or build a practice on its platform. Savvy publishes no public developer API; this profile captures its identity, domain security posture, and the verbatim /llms.txt it exposes for agents.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/savvy.png
layout: provider
modified: '2026-07-21'
name: Savvy
nav: Providers
network: true
overview: 'Savvy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Financial Services, Investment Management, and Financial Advisors.


  Savvy''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savvy/savvy-2026-09-02T154453.png
security:
- kind: domain-security
  name: Savvy Domain Security
  slug: savvy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: savvy
tags:
- Company
- Wealth Management
- Financial Services
- Investment Management
- Financial Advisors
- Financial Planning
- Fintech
- Registered Investment Advisor
website: https://www.savvywealth.com/
---
