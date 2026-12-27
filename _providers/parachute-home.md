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
- description: API documentation for Parachute Home guides and resources.
  name: Parachute Guides API
  slug: parachute-guides-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/parachute-home/llms/parachute-home-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parachute-home-llms.txt
- group: agent
  href: https://artifacts.apis.io/parachute-home/well-known/parachute-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parachute-home-well-known.yml
- group: other
  href: https://artifacts.apis.io/parachute-home/hosts/parachute-home-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parachute-home-hosts.yml
- group: other
  href: https://artifacts.apis.io/parachute-home/vendors/parachute-home-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parachute-home-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parachutehome.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parachutehome.com/pages/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://parachutehome.com/blogs/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parachutehome
- group: auth
  href: https://artifacts.apis.io/parachute-home/security/parachute-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parachute-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parachutehome.com
coverage:
  checked: '2026-12-17'
  detail: Developer guides are served as a JavaScript‑rendered site, preventing machine‑readable extraction of an OpenAPI spec.
  evidence:
  - status: 200
    url: https://parachutehome.com/blogs/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Parachute Home is a premium home goods brand offering high‑quality bedding, bath linens, décor, and accessories. Founded in 2014, the company focuses on timeless design, sustainable materials, and direct‑to‑consumer pricing. Its product line includes sheets, towels, pillows, blankets, and home accessories, all crafted with meticulous attention to comfort and durability. Parachute Home operates an online storefront at parachutehome.com and ships internationally, emphasizing customer service and a seamless shopping experience.
image: http://parachutehome.com/cdn/shop/files/20250513_ParachuteHome_2025_Q3_3776_96a4117c-3aee-46b8-8e48-9e38984e0429.jpg?v=1752002919
layout: provider
modified: '2026-12-17'
name: Parachute Home
nav: Providers
network: true
overview: 'Parachute Home is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Home Goods, E-Commerce, Bedding, Sustainable, and Direct to Consumer.


  Parachute Home''s developer surface includes documentation and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parachute Home Domain Security
  slug: parachute-home-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parachute-home
tags:
- Home Goods
- E-Commerce
- Bedding
- Sustainable
- Direct to Consumer
website: https://parachutehome.com
---
