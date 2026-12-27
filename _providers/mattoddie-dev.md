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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hyundai Bluelink and Kia Connect are connected car platforms offering remote vehicle access, diagnostics, and in‑car services.
  name: Hyundai Bluelink / Kia Connect API
  slug: hyundai-bluelink-kia-connect-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mattoddie-dev/llms/mattoddie-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mattoddie-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mattoddie-dev/hosts/mattoddie-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mattoddie-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mattoddie-dev/vendors/mattoddie-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mattoddie-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mattoddie
- group: auth
  href: https://artifacts.apis.io/mattoddie-dev/security/mattoddie-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mattoddie-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mattoddie.dev/
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 301
    url: https://bluelink-mcp.mattoddie.dev/openapi.json
  - status: 404
    url: https://apps.mattoddie.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Hyundai Bluelink and Kia Connect are connected car platforms offered by Hyundai Motor Group, providing remote vehicle access, diagnostics, and in‑car services such as digital key, payment, and safety score. The platforms integrate with mobile apps and support APIs for vehicle status, remote start, lock/unlock, and subscription management, targeting developers and fleet operators seeking telematics and connected‑car functionality.
image: https://mattoddie.dev/og.png?v=91384fa0
layout: provider
modified: '2026-12-24'
name: Hyundai Bluelink / Kia Connect
nav: Providers
network: true
overview: Hyundai Bluelink / Kia Connect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Connected Vehicles, Telematics, Hyundai, and Kia.
random_paper: 39
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 7.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.63
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hyundai Bluelink / Kia Connect Domain Security
  slug: mattoddie-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mattoddie-dev
tags:
- Automotive
- Connected Vehicles
- Telematics
- Hyundai
- Kia
website: https://mattoddie.dev/
---
