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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Proven Personal Products e‑commerce platform (no public spec available).
  name: Proven Personal Products API
  slug: proven-personal-products-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/proven-personal-products/llms/proven-personal-products-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proven-personal-products-llms.txt
- group: agent
  href: https://artifacts.apis.io/proven-personal-products/well-known/proven-personal-products-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proven-personal-products-well-known.yml
- group: other
  href: https://artifacts.apis.io/proven-personal-products/hosts/proven-personal-products-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proven-personal-products-hosts.yml
- group: other
  href: https://artifacts.apis.io/proven-personal-products/vendors/proven-personal-products-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proven-personal-products-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.provenskincare.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.provenskincare.com/en-US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.provenskincare.com/policies/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.provenskincare.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.provenskincare.com/account/login/
- group: company
  title: ''
  type: Blog
  url: https://www.provenskincare.com/blog/
- group: auth
  href: https://artifacts.apis.io/proven-personal-products/security/proven-personal-products-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proven-personal-products-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://provenskincare.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL schema or other machine‑readable contract could be retrieved; only a GraphQL endpoint responded with an error for missing query.
  evidence:
  - status: 200
    url: https://provenskincare.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Proven Personal Products is a consumer‑focused brand that creates and sells high‑quality personal care products, including skincare, haircare, and body care lines. The company emphasizes natural ingredients, sustainable sourcing, and cruelty‑free formulations, aiming to provide effective solutions for everyday wellness. Their product portfolio features cleansers, moisturizers, serums, shampoos, conditioners, and body lotions, marketed through an e‑commerce platform and select retail partners. Proven Personal Products engages customers via social media, educational content, and a commitment to transparency about ingredient sourcing and environmental impact.
layout: provider
modified: '2026-12-17'
name: Proven Personal Products
nav: Providers
network: true
overview: 'Proven Personal Products is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Care, Skincare, Hair Care, and E-Commerce.


  Proven Personal Products'' developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Proven Personal Products Domain Security
  slug: proven-personal-products-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proven-personal-products
tags:
- Company
- Personal Care
- Skincare
- Hair Care
- E-Commerce
website: https://provenskincare.com
---
