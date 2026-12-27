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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/unitedstarlinktracker-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/unitedstarlinktracker-com/llms/unitedstarlinktracker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitedstarlinktracker-com-llms.txt
- group: other
  href: https://artifacts.apis.io/unitedstarlinktracker-com/hosts/unitedstarlinktracker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unitedstarlinktracker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unitedstarlinktracker-com/vendors/unitedstarlinktracker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unitedstarlinktracker-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unitedstarlinktracker-com/security/unitedstarlinktracker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitedstarlinktracker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitedstarlinktracker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://unitedstarlinktracker.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://unitedstarlinktracker.com/check-flight
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unitedstarlinktracker.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://unitedstarlinktracker.com/mcp
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are plain HTML without any machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://unitedstarlinktracker.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: United Starlink Tracker is a community‑driven, open‑source platform that monitors the deployment of Starlink satellite internet on United Airlines aircraft. It provides a flight‑by‑flight lookup, fleet overview, route planning tools, and a timeline of installations, helping passengers and enthusiasts see which planes have Starlink connectivity. The service aggregates public flight data and Starlink installation reports, offering real‑time insights without requiring any authentication or proprietary data sources.
image: https://unitedstarlinktracker.com/static/social-image.webp
layout: provider
modified: '2026-11-27'
name: United Starlink Tracker
nav: Providers
network: true
overview: 'United Starlink Tracker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Satellite, Open Source, Flight Tracking, and Community.


  United Starlink Tracker''s developer surface includes documentation, getting-started guide, API reference, and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 30.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: United Starlink Tracker Domain Security
  slug: unitedstarlinktracker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unitedstarlinktracker-com
tags:
- Aviation
- Satellite
- Open Source
- Flight Tracking
- Community
website: https://unitedstarlinktracker.com/
---
