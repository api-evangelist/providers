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
- description: StarShip provides shipping services; the developer portal is at dev.starshipme.com but no machine‑readable API contract was found.
  name: StarShip Shipping API
  slug: starship-shipping-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/starship-shipping/hosts/starship-shipping-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starship-shipping-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starshipme.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://starshipme.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starshipme.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://starshipme.com/account/login/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.starshipme.com/
- group: auth
  href: https://artifacts.apis.io/starship-shipping/security/starship-shipping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starship-shipping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starshipme.com/
- group: commercial
  href: https://artifacts.apis.io/starship-shipping/terms/starship-shipping-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/starship-shipping-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/starship-shipping/privacy/starship-shipping-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/starship-shipping-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/starship-shipping/eligibility/starship-shipping-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/starship-shipping-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: The developer portal pages are rendered HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://dev.starshipme.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: 'StarShip is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-27'
name: StarShip
nav: Providers
network: true
overview: 'StarShip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Carrier Rates, and Discounted Shipping.


  StarShip''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 14.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/starship-shipping/starship-shipping-2026-11-03T143741.png
security:
- kind: domain-security
  name: StarShip Domain Security
  slug: starship-shipping-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starship-shipping
tags:
- Shipping
- Carrier Rates
- Discounted Shipping
website: https://starshipme.com/
---
