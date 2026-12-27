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
  href: https://artifacts.apis.io/talos-us-com/hosts/talos-us-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talos-us-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/talos-us-com/vendors/talos-us-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talos-us-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/talos-us-com/security/talos-us-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talos-us-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.talos-us.com/
- group: start
  title: ''
  type: Login
  url: https://dash.talos-us.com
coverage:
  checked: '2026-12-24'
  detail: Talos sells predictive-maintenance sensor hardware through founder-led demos; its Next.js site has no docs, API, llms.txt or pricing pages, and its only software surface is the Clerk-backed customer dashboard sign-in at dash.talos-us.com.
  evidence:
  - status: 200
    url: https://www.talos-us.com/
  - status: 200
    url: https://dash.talos-us.com/
  - status: 404
    url: https://www.talos-us.com/docs
  - status: 404
    url: https://www.talos-us.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Talos is a Y Combinator-backed predictive-maintenance company building an early-warning system for critical power infrastructure. Compact sensor hardware attached to pumps, blowers, utility poles and other field equipment streams vibration, magnetic flux, temperature, humidity and 9-axis motion data; Talos learns each machine's normal behavior and alerts teams with likely causes and recommended next steps before a failure. Customers use a hosted dashboard at dash.talos-us.com; the company publishes no public API, developer documentation or pricing, and sells through founder-led demos.
image: https://www.talos-us.com/assets/film/power-poster.jpg
layout: provider
modified: '2026-12-24'
name: Talos
nav: Providers
network: true
overview: Talos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Predictive Maintenance, Industrial IoT, Energy, and Power Grid.
plans:
- name: Talos Plans Pricing
  plan_count: 0
  slug: talos-us-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Talos Rate Limits
  slug: talos-us-com-rate-limits
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talos Domain Security
  slug: talos-us-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: talos-us-com
tags:
- Company
- Predictive Maintenance
- Industrial IoT
- Energy
- Power Grid
- Sensors
- Hardware
website: https://www.talos-us.com/
---
