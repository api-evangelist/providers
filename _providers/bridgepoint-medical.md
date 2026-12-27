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
- description: BridgePoint Medical has been acquired by Boston Scientific; no separate API is maintained.
  name: BridgePoint Medical API
  slug: bridgepoint-medical-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bridgepoint-medical/hosts/bridgepoint-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bridgepoint-medical-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bridgepoint-medical/security/bridgepoint-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgepoint-medical-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: BridgePoint Medical was acquired by Boston Scientific and does not maintain its own developer API.
  evidence:
  - status: 200
    url: https://www.bridgepointmedical.com
  reason: tenant-only
  state: none
created: '2026-11-29'
description: BridgePoint Medical develops innovative medical devices and technologies aimed at improving patient outcomes in critical care settings. The company focuses on integrating advanced engineering with clinical insights to create solutions that enhance procedural efficiency and safety. Backed by NEA, BridgePoint Medical is positioned within the healthcare technology ecosystem, collaborating with partners to bring its products to market.
layout: provider
modified: '2026-11-29'
name: BridgePoint Medical
nav: Providers
network: true
overview: BridgePoint Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Critical Care, and Innovation.
random_paper: 19
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.95
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BridgePoint Medical Domain Security
  slug: bridgepoint-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bridgepoint-medical
tags:
- Company
- Medical Devices
- Healthcare
- Critical Care
- Innovation
---
