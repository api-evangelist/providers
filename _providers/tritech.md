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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tritech/hosts/tritech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tritech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tritech/security/tritech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tritech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.tritech.com/
coverage:
  checked: '2026-12-24'
  detail: tritech.com (TriTech Software Systems, 911 CAD and police RMS software) 301-redirected to centralsquare.com from March 2018 after TriTech was absorbed into CentralSquare Technologies, later served only a default IIS page, and in December 2026 refuses connections on ports 80 and 443.
  evidence:
  - status: 0
    url: http://www.tritech.com/
  - status: 0
    url: https://www.tritech.com/
  - status: 200
    url: http://web.archive.org/web/20180108142353/http://www.tritech.com:80/
  - status: 301
    url: http://web.archive.org/web/20221006053942/http://www.tritech.com/
  reason: defunct
  state: none
created: '2026-12-24'
description: TriTech Software Systems was a public safety software company selling 911 computer-aided dispatch (CAD), police records management (RMS) and related emergency-response software, backed by Insight Partners. Its domain tritech.com began redirecting to centralsquare.com in early 2018, when TriTech was absorbed into CentralSquare Technologies; by late 2024 the host served only a default IIS page and in December 2026 it accepts no HTTP or HTTPS connections. No public API surface of its own remains.
layout: provider
modified: '2026-12-24'
name: TriTech Software Systems
nav: Providers
network: true
overview: TriTech Software Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Public Safety, Computer-Aided Dispatch, and Records Management.
random_paper: 35
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TriTech Software Systems Domain Security
  slug: tritech-domain-security
  summary_line: no transport/DNS hardening detected
slug: tritech
tags:
- Company
- Defunct
- Public Safety
- Computer-Aided Dispatch
- Records Management
- Emergency Services
website: http://www.tritech.com/
---
