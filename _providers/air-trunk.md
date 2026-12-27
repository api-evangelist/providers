---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/air-trunk/plans/air-trunk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/air-trunk-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/air-trunk/hosts/air-trunk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/air-trunk-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.air-trunk.net/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.air-trunk.net/news
- group: auth
  href: https://artifacts.apis.io/air-trunk/security/air-trunk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-trunk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://air-trunk.net
coverage:
  checked: '2026-12-07'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.air-trunk.net/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Air Trunk provides on‑demand, portable storage solutions that are delivered, collected, and moved at no extra cost. Their service operates as a mobile “trunk room” where customers can store items, have them shipped to any location, and retrieve them whenever needed, with same‑day or next‑day delivery options. The company emphasizes flexibility, zero‑cost pickup and drop‑off, and a digital platform for managing inventory and scheduling. Air Trunk serves both residential and business customers looking for convenient, temporary storage without the hassle of traditional self‑storage facilities.
image: https://www.air-trunk.net/cms/wp-content/uploads/2025/07/ogp.png
layout: provider
modified: '2026-12-06'
name: Air Trunk
nav: Providers
network: true
overview: 'Air Trunk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Logistics, On-Demand, and Portable.


  Air Trunk''s developer surface includes pricing and 5 more developer resources.'
plans:
- name: Air Trunk Plans Pricing
  plan_count: 2
  slug: air-trunk-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air-trunk/air-trunk-2026-12-08T092326.png
security:
- kind: domain-security
  name: Air Trunk Domain Security
  slug: air-trunk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: air-trunk
tags:
- Company
- Storage
- Logistics
- On-Demand
- Portable
website: https://air-trunk.net
---
