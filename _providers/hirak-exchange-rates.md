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
- description: Exchange rates between 162 currency & 300 crypto currency update each 5 min, accurate, no limits
  name: Hirak Exchange Rates
  slug: hirak-exchange-rates
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hirak-exchange-rates/security/hirak-exchange-rates-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hirak-exchange-rates-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hirak-exchange-rates/security/hirak-exchange-rates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirak-exchange-rates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rates.hirak.site/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Exchange rates between 162 currency & 300 crypto currency update each 5 min, accurate, no limits
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hirak-exchange-rates.png
layout: provider
modified: '2026-05-28'
name: Hirak Exchange Rates
nav: Providers
network: true
overview: Hirak Exchange Rates is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency and Public APIs.
random_paper: 35
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 7.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.43
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirak-exchange-rates/hirak-exchange-rates-2026-06-20T182752.png
security:
- kind: domain-security
  name: Hirak Exchange Rates Domain Security
  slug: hirak-exchange-rates-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Hirak Exchange Rates Vulnerability Disclosure
  slug: hirak-exchange-rates-vulnerability-disclosure
  summary_line: no policy recorded
slug: hirak-exchange-rates
tags:
- Cryptocurrency
- Public APIs
website: https://rates.hirak.site/
---
