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
  href: https://artifacts.apis.io/krave-mart/hosts/krave-mart-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/krave-mart-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kravemart.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://api.kravemart.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.kravemart.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.k2accounts.kravemart.com/
- group: auth
  href: https://artifacts.apis.io/krave-mart/security/krave-mart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krave-mart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kravemart.com
coverage:
  checked: '2026-12-20'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were discovered despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.kravemart.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Krave Mart is an online grocery delivery service offering a wide range of products including fresh produce, pantry staples, household essentials, and specialty items. Customers can browse a user-friendly website to place orders for home delivery, benefiting from same‑day or next‑day shipping options in many regions. The platform emphasizes convenience, competitive pricing, and a curated selection of local and national brands, aiming to simplify everyday shopping for busy households and individuals.
layout: provider
modified: '2026-12-20'
name: Krave Mart
nav: Providers
network: true
overview: 'Krave Mart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Delivery, E-Commerce, and Online Shopping.


  Krave Mart''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    mcp: derived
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
  name: Krave Mart Domain Security
  slug: krave-mart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: krave-mart
tags:
- Company
- Grocery
- Delivery
- E-Commerce
- Online Shopping
website: https://www.kravemart.com
---
