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
- description: GraphQL API for Rowing Blazers e-commerce platform
  name: Rowing Blazers API
  slug: rowing-blazers-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rowing-blazers/llms/rowing-blazers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rowing-blazers-llms.txt
- group: agent
  href: https://artifacts.apis.io/rowing-blazers/well-known/rowing-blazers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rowing-blazers-well-known.yml
- group: other
  href: https://artifacts.apis.io/rowing-blazers/hosts/rowing-blazers-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rowing-blazers-hosts.yml
- group: other
  href: https://artifacts.apis.io/rowing-blazers/vendors/rowing-blazers-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rowing-blazers-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rowingblazers.com/pages/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://rowingblazers.com/blogs/press
- group: start
  title: ''
  type: Login
  url: https://rowingblazers.com/account/login
- group: auth
  href: https://artifacts.apis.io/rowing-blazers/security/rowing-blazers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowing-blazers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rowingblazers.com/
created: '2026-12-20'
description: Rowing Blazers is a fashion brand that creates classic, preppy clothing inspired by traditional rowing attire. The company offers a range of men’s and women’s apparel, including blazers, shirts, sweaters, and accessories, sold through its online store. It emphasizes quality materials, timeless style, and a community of enthusiasts who appreciate the heritage look. The brand’s website provides product collections, a story about its origins, and contact information for customers.
image: http://rowingblazers.com/cdn/shop/files/Capture.png?v=1632343985
layout: provider
modified: '2026-12-20'
name: Rowing Blazers
nav: Providers
network: true
overview: Rowing Blazers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clothing, Preppy, Rugby Shirts, and Blazers.
random_paper: 22
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rowing Blazers Domain Security
  slug: rowing-blazers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rowing-blazers
tags:
- Clothing
- Preppy
- Rugby Shirts
- Blazers
website: https://rowingblazers.com/
---
