---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TelecomsXchange API providing voice, SMS, eSIM, numbers, IoT and market data.
  name: TelecomsXchange API
  slug: telecomsxchange-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/telecomsxchange/conformance/telecomsxchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telecomsxchange-conformance.yml
- group: auth
  href: https://artifacts.apis.io/telecomsxchange/well-known/telecomsxchange-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telecomsxchange-help-security.txt
- group: agent
  href: https://artifacts.apis.io/telecomsxchange/well-known/telecomsxchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telecomsxchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/telecomsxchange/hosts/telecomsxchange-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telecomsxchange-hosts.yml
- group: auth
  href: https://artifacts.apis.io/telecomsxchange/security/telecomsxchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telecomsxchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telecomsxchange/authentication/telecomsxchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telecomsxchange-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.telecomsxchange.com/
created: '2026-12-22'
description: Telecomsxchange (TCXC) provides an autonomous wholesale telecom platform that enables operators to launch transparent, open‑access exchanges for voice, messaging, eSIM, numbers and IoT services. The platform integrates AI‑driven routing, fraud prevention, billing and interconnect, offering a unified API and AI stack to automate wholesale operations and accelerate market growth.
layout: provider
modified: '2026-12-22'
name: Telecomsxchange
nav: Providers
network: true
overview: 'Telecomsxchange is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Telecomsxchange''s developer surface includes authentication and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Telecomsxchange Authentication
  slug: telecomsxchange-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Telecomsxchange Domain Security
  slug: telecomsxchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telecomsxchange
tags:
- Company
website: https://www.telecomsxchange.com/
---
