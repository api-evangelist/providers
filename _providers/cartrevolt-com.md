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
    agentic_commerce: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cartrevolt-com/well-known/cartrevolt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartrevolt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartrevolt-com/hosts/cartrevolt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartrevolt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartrevolt-com/vendors/cartrevolt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartrevolt-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cartrevolt.com/terms
- group: operate
  title: ''
  type: Support
  url: https://cartrevolt.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cartrevolt.com/privacy
- group: start
  title: ''
  type: Login
  url: https://cartrevolt.com/sign-in
- group: auth
  href: https://artifacts.apis.io/cartrevolt-com/security/cartrevolt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartrevolt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cartrevolt.com/
- group: commercial
  href: https://artifacts.apis.io/cartrevolt-com/terms/cartrevolt-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cartrevolt-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cartrevolt-com/privacy/cartrevolt-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cartrevolt-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cartrevolt-com/eligibility/cartrevolt-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cartrevolt-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cartrevolt-com/ai-preferences/cartrevolt-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cartrevolt-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cartrevolt-com/data-license/cartrevolt-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cartrevolt-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No public API contract discovered; attempts to fetch OpenAPI at https://api.cartrevolt.com/openapi.json returned error 525.
  evidence:
  - status: 525
    url: https://api.cartrevolt.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-03'
description: CartRevolt is a community-driven platform that aggregates real‑time deals, discounts, and hacks to help shoppers save money as prices rise. It offers curated deals, user‑submitted hacks, gift‑card promotions, and a draw system, aiming to empower consumers with verified savings and smarter shopping choices.
image: https://cartrevolt.com/og/default.png
layout: provider
modified: '2026-11-03'
name: CartRevolt
nav: Providers
network: true
overview: 'CartRevolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Coupons, Discounts, Gift Cards, Shopping Hacks, and Community Deals.


  CartRevolt''s developer surface includes support and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.44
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CartRevolt Domain Security
  slug: cartrevolt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cartrevolt-com
tags:
- Coupons
- Discounts
- Gift Cards
- Shopping Hacks
- Community Deals
website: https://cartrevolt.com/
---
