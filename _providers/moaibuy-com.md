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
- group: agent
  href: https://artifacts.apis.io/moaibuy-com/llms/moaibuy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moaibuy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/moaibuy-com/hosts/moaibuy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moaibuy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/moaibuy-com/vendors/moaibuy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moaibuy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moaibuy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moaibuy.com/privacy
- group: auth
  href: https://artifacts.apis.io/moaibuy-com/security/moaibuy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moaibuy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moaibuy.com/
created: '2026-11-18'
description: MoA (모아) is a Korean domestic wholesale marketplace platform that aggregates a wide range of product categories, allowing users to compare total costs including shipping. It offers AI‑assisted search, free shipping on many items, and real‑time inventory across fashion, beauty, food, home, electronics, and more, serving both individual shoppers and small businesses.
image: https://moaibuy.com/static/img/share/site.png?v=tonkv2
layout: provider
modified: '2026-11-18'
name: MoA
nav: Providers
network: true
overview: MoA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Wholesale, E-Commerce, and Korean.
random_paper: 2
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoA Domain Security
  slug: moaibuy-com-domain-security
  summary_line: TLSv1.3
slug: moaibuy-com
tags:
- Company
- Marketplace
- Wholesale
- E-Commerce
- Korean
website: https://moaibuy.com/
---
