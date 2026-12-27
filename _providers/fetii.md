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
api_count: 1
apis:
- description: Fetii provides a rideshare platform but no public machine‑readable API specification was found.
  name: Fetii API
  slug: fetii-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fetii/llms/fetii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetii-llms.txt
- group: agent
  href: https://artifacts.apis.io/fetii/well-known/fetii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetii-well-known.yml
- group: other
  href: https://artifacts.apis.io/fetii/hosts/fetii-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fetii-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetii/vendors/fetii-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fetii-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fetii/security/fetii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetii.com/
coverage:
  detail: Docs page renders via JavaScript shell with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://fetii.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Fetii is an AI‑powered group rideshare platform that redefines on‑demand transportation by allowing users to summon high‑capacity vehicles for their groups within minutes. Leveraging advanced AI algorithms, Fetii optimizes routing, vehicle allocation, and passenger matching to provide efficient, cost‑effective, and environmentally friendly travel solutions. The service aims to reduce traffic congestion and emissions while offering a seamless user experience through its intuitive app and web interface.
image: https://fetii.com/fetii-thumbnail.png
layout: provider
modified: '2026-12-01'
name: Fetii
nav: Providers
network: true
overview: Fetii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rideshare, Artificial Intelligence, Transportation, and On-Demand.
random_paper: 9
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.5
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fetii Domain Security
  slug: fetii-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fetii
tags:
- Company
- Rideshare
- Artificial Intelligence
- Transportation
- On-Demand
website: https://fetii.com/
---
