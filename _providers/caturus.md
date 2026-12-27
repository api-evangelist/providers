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
    consent_identity: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/caturus/well-known/caturus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caturus-well-known.yml
- group: other
  href: https://artifacts.apis.io/caturus/hosts/caturus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caturus-hosts.yml
- group: other
  href: https://artifacts.apis.io/caturus/vendors/caturus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caturus-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.caturus.com/
- group: company
  title: ''
  type: Newsroom
  url: https://caturus.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://caturus.com/leadership/
- group: auth
  href: https://artifacts.apis.io/caturus/security/caturus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caturus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caturus.com
coverage:
  checked: '2026-12-13'
  detail: No machine‑readable API specification was found; the site provides only HTML pages without OpenAPI, AsyncAPI, GraphQL or other contract formats.
  evidence:
  - status: 200
    url: https://caturus.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: Caturus is an energy company focused on building America’s leading independent integrated natural gas and LNG operations. It powers tomorrow’s energy with purpose, delivering reliable, low‑carbon natural gas solutions to residential, commercial, and industrial customers while investing in sustainable infrastructure and innovative technologies to support the transition to cleaner energy sources.
image: https://caturus.com/wp-content/uploads/2026/05/og_image.jpg
layout: provider
modified: '2026-12-12'
name: Caturus
nav: Providers
network: true
overview: Caturus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, LNG, Infrastructure, and Company.
random_paper: 15
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 13.2
      score: 8.2
      weight: 0.15
    base: 7.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Caturus Domain Security
  slug: caturus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: caturus
tags:
- Energy
- Natural Gas
- LNG
- Infrastructure
- Company
website: https://caturus.com
---
