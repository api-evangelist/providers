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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gpsdome provides GNSS protection APIs, but no public machine‑readable contract was found.
  name: Gpsdome API
  slug: gpsdome-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gpsdome/llms/gpsdome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpsdome-llms.txt
- group: agent
  href: https://artifacts.apis.io/gpsdome/well-known/gpsdome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gpsdome-well-known.yml
- group: other
  href: https://artifacts.apis.io/gpsdome/hosts/gpsdome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpsdome-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpsdome/vendors/gpsdome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpsdome-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gpsdome.com/blog
- group: auth
  href: https://artifacts.apis.io/gpsdome/security/gpsdome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpsdome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gpsdome.com
coverage:
  checked: '2026-12-02'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.gpsdome.com/openapi.json
  - status: 0
    url: https://api.gpsdome.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gpsdome provides advanced GNSS protection and navigation resiliency solutions for UAVs, vehicles, and defense applications. Their technology defends against jamming and interference, supporting both military and commercial use cases such as delivery drones and autonomous platforms. The company offers case studies, consulting, and integration services to ensure reliable positioning in contested environments.
layout: provider
modified: '2026-12-02'
name: Gpsdome
nav: Providers
network: true
overview: 'Gpsdome is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GNSS, Defense, UAV, and Navigation.


  Gpsdome''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpsdome/gpsdome-2026-12-08T213025.png
security:
- kind: domain-security
  name: Gpsdome Domain Security
  slug: gpsdome-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gpsdome
tags:
- Company
- GNSS
- Defense
- UAV
- Navigation
- Resiliency
website: https://www.gpsdome.com
---
