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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/soco/hosts/soco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soco-hosts.yml
- group: other
  href: https://artifacts.apis.io/soco/vendors/soco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soco-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soco/security/soco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socosearch.com/
coverage:
  checked: '2026-12-23'
  detail: socosearch.com is a consumer AI fashion search app by Watu, Inc. whose homepage links only to retailer product pages, Rakuten cash-back and a LinkedIn contact, with no docs, API reference or developer links, and api.socosearch.com answers 404.
  evidence:
  - status: 200
    url: https://socosearch.com/
  - status: 404
    url: https://api.socosearch.com/
  - status: 404
    url: https://socosearch.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Soco (socosearch.com) is an AI-powered fashion shopping search engine operated by Watu, Inc., a Y Combinator-backed company. Shoppers query for clothing across retailers such as Zara and Banana Republic, and Soco returns product results with AI styling notes, outfit building, price-change watching and cash-back offers. It is a consumer product and publishes no public API, SDK, developer portal or machine-readable contract.
layout: provider
modified: '2026-12-23'
name: Soco
nav: Providers
network: true
overview: Soco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, E-Commerce, Shopping, and Search.
plans:
- name: Soco Plans Pricing
  plan_count: 0
  slug: soco-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Soco Rate Limits
  slug: soco-rate-limits
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soco Domain Security
  slug: soco-domain-security
  summary_line: TLSv1.3
slug: soco
tags:
- Company
- Fashion
- E-Commerce
- Shopping
- Search
- Artificial Intelligence
- Consumer
website: https://socosearch.com/
---
