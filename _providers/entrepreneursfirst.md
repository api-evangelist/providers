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
api_count: 1
apis:
- description: API documented on the Getting Started page.
  name: Entrepreneursfirst API
  slug: entrepreneursfirst-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/entrepreneursfirst/hosts/entrepreneursfirst-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entrepreneursfirst-hosts.yml
- group: other
  href: https://artifacts.apis.io/entrepreneursfirst/vendors/entrepreneursfirst-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entrepreneursfirst-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.entrepreneursfirst.org/get-started
- group: auth
  href: https://artifacts.apis.io/entrepreneursfirst/security/entrepreneursfirst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entrepreneursfirst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entrepreneursfirst.org
coverage:
  checked: '2026-12-01'
  detail: The developer docs page is rendered via JavaScript and provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.entrepreneursfirst.org/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: 'Entrepreneursfirst is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://static1.squarespace.com/static/5ee7df44ce122f51620cd658/t/5ee7f5da9cbc990ded08ac8f/1592421568905/e1logo.png?format=1500w
layout: provider
modified: '2026-12-01'
name: Entrepreneursfirst
nav: Providers
network: true
overview: 'Entrepreneursfirst is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Entrepreneursfirst''s developer surface includes getting-started guide and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.15
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Entrepreneursfirst Domain Security
  slug: entrepreneursfirst-domain-security
  summary_line: TLSv1.3 · HSTS
slug: entrepreneursfirst
tags:
- Company
website: https://www.entrepreneursfirst.org
---
