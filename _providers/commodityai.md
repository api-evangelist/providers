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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for CommodityAI platform providing data and operations for commodity trading automation.
  name: CommodityAI API
  slug: commodityai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/commodityai/well-known/commodityai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commodityai-well-known.yml
- group: other
  href: https://artifacts.apis.io/commodityai/hosts/commodityai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commodityai-hosts.yml
- group: other
  href: https://artifacts.apis.io/commodityai/vendors/commodityai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commodityai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commodityai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commodityai.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.commodityai.io/
- group: auth
  href: https://artifacts.apis.io/commodityai/security/commodityai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commodityai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commodityai.io/
coverage:
  checked: '2026-12-14'
  detail: Documentation requires login before accessing API details, preventing discovery of a machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.commodityai.io/login?redirect=%2F
  reason: auth-required
  state: gated
created: '2026-12-14'
description: CommodityAI builds an agentic operating system for commodities, unifying commercial, logistics, and finance operations. It replaces patchwork tools and brittle internal builds with a modern platform. The hidden operating system of the global economy, it serves the physical commodity trading industry, which traditionally relies on phone calls, PDFs, and legacy systems, by providing robust software solutions.
image: https://www.commodityai.com/og-commodityai.png
layout: provider
modified: '2026-12-14'
name: CommodityAI
nav: Providers
network: true
overview: 'CommodityAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commodities, Logistics, Finance, and Artificial Intelligence.


  CommodityAI''s developer surface includes documentation and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.91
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CommodityAI Domain Security
  slug: commodityai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commodityai
tags:
- Company
- Commodities
- Logistics
- Finance
- Artificial Intelligence
website: https://commodityai.io/
---
