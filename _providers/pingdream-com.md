---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/pingdream-com/hosts/pingdream-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pingdream-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pingdream-com/vendors/pingdream-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pingdream-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pingdream-com/security/pingdream-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingdream-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pingdream.com/
- group: start
  title: ''
  type: Login
  url: https://dash.pingdream.com/
coverage:
  checked: '2026-12-23'
  detail: Dream's site is a single marketing page whose only calls to action are a Google Calendar demo booking and a customer login at dash.pingdream.com; no docs, API reference, pricing or developer pages exist (/docs, /pricing, /llms.txt all 404) and the undocumented dash.pingdream.com/mcp path answers a generic CloudFront 403.
  evidence:
  - status: 200
    url: https://www.pingdream.com/
  - status: 404
    url: https://www.pingdream.com/docs
  - status: 404
    url: https://www.pingdream.com/llms.txt
  - status: 200
    url: https://dash.pingdream.com/
  - status: 403
    url: https://dash.pingdream.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Dream (Dream Technology, Inc.) builds DREAM, an AI damage detection system for fleets and equipment yards. Cameras at gates, lanes and service drives capture every pass of a vehicle or asset, identify it, build a 3D reconstruction, and automatically flag new dents, scrapes and visible changes, maintaining a dated before-and-after condition record per asset for rental fleets, cargo vans, semi-trucks and heavy equipment. Customers use a hosted dashboard; the company publishes no public developer API. Backed by Y Combinator.
layout: provider
modified: '2026-12-23'
name: Dream
nav: Providers
network: true
overview: Dream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Damage Detection, and Fleet Management.
plans:
- name: Dream Plans Pricing
  plan_count: 0
  slug: pingdream-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Dream Rate Limits
  slug: pingdream-com-rate-limits
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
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
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dream Domain Security
  slug: pingdream-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pingdream-com
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Damage Detection
- Fleet Management
- Asset Inspection
website: https://www.pingdream.com/
---
