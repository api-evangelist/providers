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
- group: other
  href: https://artifacts.apis.io/elevate-brands/hosts/elevate-brands-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevate-brands-hosts.yml
- group: other
  href: https://artifacts.apis.io/elevate-brands/vendors/elevate-brands-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevate-brands-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sellerx.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/elevate-brands/security/elevate-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevate-brands-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellerx.com/
coverage:
  checked: '2026-12-01'
  detail: OpenAPI spec not found at https://sellerx.com/openapi.json (404)
  evidence:
  - status: 404
    url: https://sellerx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: SellerX is a Berlin‑based brand building platform founded in 2020. It scales consumer products into global icons, operating across Europe, Asia and North America. With over 20 owned brands, SellerX offers brand strategy, innovation, and operational excellence to transform listings into lasting market leaders. The company positions itself as the power behind everyday brands, delivering growth through differentiated strategy and operational expertise.
layout: provider
modified: '2026-11-30'
name: SellerX
nav: Providers
network: true
overview: SellerX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Brands, E-Commerce, Consumer Goods, Platform, and Berlin.
random_paper: 21
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SellerX Domain Security
  slug: elevate-brands-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elevate-brands
tags:
- Brands
- E-Commerce
- Consumer Goods
- Platform
- Berlin
website: https://sellerx.com/
---
