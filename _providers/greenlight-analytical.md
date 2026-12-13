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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/greenlight-analytical/hosts/greenlight-analytical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenlight-analytical-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenlight-analytical/vendors/greenlight-analytical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenlight-analytical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/greenlight-analytical/security/greenlight-analytical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenlight-analytical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/greenlight-analytical_stock/
coverage:
  checked: '2026-12-03'
  detail: The provider's website presents only HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://greenlightanalytical.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Greenlight Analytical provides advanced analytics and real-time monitoring solutions for indoor agriculture and cannabis production. Their platform offers chemical profiling of plants, enabling growers to optimize environmental conditions, inputs, and yields. By delivering actionable insights through easy-to-use tools, Greenlight Analytical helps producers increase crop quality, reduce waste, and improve revenue across vertical farming, precision agriculture, and bio-fuel production sectors.
layout: provider
modified: '2026-12-02'
name: Greenlight Analytical
nav: Providers
network: true
overview: Greenlight Analytical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 12
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Greenlight Analytical Domain Security
  slug: greenlight-analytical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greenlight-analytical
tags:
- Company
website: https://forgeglobal.com/greenlight-analytical_stock/
---
