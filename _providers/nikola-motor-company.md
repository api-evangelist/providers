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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nikola-motor-company/well-known/nikola-motor-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nikola-motor-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/nikola-motor-company/vendors/nikola-motor-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nikola-motor-company-vendors.yml
- group: agent
  href: https://artifacts.apis.io/nikola-motor-company/llms/nikola-motor-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nikola-motor-company-llms.txt
- group: other
  href: https://artifacts.apis.io/nikola-motor-company/hosts/nikola-motor-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nikola-motor-company-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hyroadenergy.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.hyroadenergy.com/team
- group: company
  title: ''
  type: Website
  url: https://www.nikolamotor.com
- group: auth
  href: https://artifacts.apis.io/nikola-motor-company/security/nikola-motor-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nikola-motor-company-domain-security.yml
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: timeout
    url: https://api.nikolamotor.com/openapi.json
  - status: timeout
    url: https://api.hyroadenergy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Hyroad Energy provides an OEM‑agnostic solution for zero‑emission Class 8 trucking, bundling hydrogen fuel, trucks, maintenance, and fleet‑management software into a single service for fleets. It builds hydrogen supply and refueling infrastructure and offers pay‑per‑mile pricing, enabling fleets to operate hydrogen fuel‑cell trucks without managing the associated complexity.
image: https://static.wixstatic.com/media/396712_a76cf9747407422392d614fd97f02649%7Emv2.png/v1/fit/w_2500,h_1330,al_c/396712_a76cf9747407422392d614fd97f02649%7Emv2.png
layout: provider
modified: '2026-12-17'
name: Nikola Motor Company
nav: Providers
network: true
overview: Nikola Motor Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hydrogen, Trucking, Fleet Management, Fuel Supply, and Maintenance.
random_paper: 8
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.94
  coverage:
    artifact_dirs: 8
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
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: derived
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
  name: Nikola Motor Company Domain Security
  slug: nikola-motor-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nikola-motor-company
tags:
- Hydrogen
- Trucking
- Fleet Management
- Fuel Supply
- Maintenance
- OEM‑agnostic
website: https://www.nikolamotor.com
---
