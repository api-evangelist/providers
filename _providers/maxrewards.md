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
  href: https://artifacts.apis.io/maxrewards/security/maxrewards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxrewards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxrewards.com/
- group: company
  title: ''
  type: About
  url: https://maxrewards.com/about
- group: start
  title: ''
  type: Login
  url: https://maxrewards.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maxrewards.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maxrewards.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/maxrewards/llms/maxrewards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxrewards-llms.txt
- group: commercial
  href: https://artifacts.apis.io/maxrewards/terms/maxrewards-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maxrewards-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maxrewards/privacy/maxrewards-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maxrewards-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maxrewards/eligibility/maxrewards-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maxrewards-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maxrewards/ai-preferences/maxrewards-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maxrewards-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maxrewards/data-license/maxrewards-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maxrewards-data-license.yml
created: '2026-07-17'
description: 'MaxRewards is a consumer credit-card rewards app for iOS and Android that helps people manage their credit cards and maximize the rewards they earn on everyday spending. It links a user''s cards, tracks spending, automatically activates card-linked offers, surfaces personalized card recommendations, compares credit cards by rewards rate and welcome offer, and monitors credit scores — all in one place — so cardholders earn more cash back and points with less manual effort. MaxRewards is an Atlanta-based fintech backed by Techstars. It is a consumer product company: it publishes a public marketing site and an internal app API, but does not currently expose a public developer API, OpenAPI, SDKs, or a developer portal.'
image: https://cdn.prod.website-files.com/68b877fbbc4251d5c58e5055/698b681e25bad5facda24c61_opengraph-image-large.jpeg
layout: provider
modified: '2026-07-20'
name: MaxRewards
nav: Providers
network: true
overview: MaxRewards is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Cards, Rewards, and Personal Finance.
random_paper: 6
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maxrewards/maxrewards-2026-07-25T230447.png
security:
- kind: domain-security
  name: MaxRewards Domain Security
  slug: maxrewards-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maxrewards
tags:
- Company
- Fintech
- Credit Cards
- Rewards
- Personal Finance
- Consumer App
- Cashback
- Techstars
website: https://maxrewards.com/
---
