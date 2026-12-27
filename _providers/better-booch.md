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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Better Booch e‑commerce store
  name: Better Booch GraphQL API
  slug: better-booch-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/better-booch/llms/better-booch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/better-booch-llms.txt
- group: agent
  href: https://artifacts.apis.io/better-booch/well-known/better-booch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/better-booch-well-known.yml
- group: other
  href: https://artifacts.apis.io/better-booch/hosts/better-booch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/better-booch-hosts.yml
- group: other
  href: https://artifacts.apis.io/better-booch/vendors/better-booch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/better-booch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betterbooch.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betterbooch.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://betterbooch.com/pages/press
- group: auth
  href: https://artifacts.apis.io/better-booch/security/better-booch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-booch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://betterbooch.com
- group: commercial
  href: https://artifacts.apis.io/better-booch/terms/better-booch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/better-booch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/better-booch/privacy/better-booch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/better-booch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/better-booch/eligibility/better-booch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/better-booch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/better-booch/ai-preferences/better-booch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/better-booch-ai-preferences.yml
created: '2026-09-28'
description: Better Booch is a premium small craft kombucha brand based in Los Angeles, CA. Their organic, canned kombucha is brewed with naturally-occurring probiotics, botanicals, herbs, and adaptogens, delivering a flavorful, health‑supporting beverage. Available at over 5,000 retailers nationwide, Better Booch emphasizes sustainability, quality ingredients, and innovative flavors, positioning itself as a leader in the craft kombucha market.
image: https://betterbooch.com/cdn/shop/files/Copy_of_BetterBooch_Logo_Stacked_Horizontal_Black_V1_532x266.png?v=1636060843
layout: provider
modified: '2026-09-28'
name: Better Booch
nav: Providers
network: true
overview: Better Booch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Kombucha, Health, and Organic.
random_paper: 14
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/better-booch/better-booch-2026-10-11T102007.png
security:
- kind: domain-security
  name: Better Booch Domain Security
  slug: better-booch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: better-booch
tags:
- Company
- Beverages
- Kombucha
- Health
- Organic
website: https://betterbooch.com
---
