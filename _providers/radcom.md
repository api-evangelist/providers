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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RADCOM does not publicly expose a developer API; no machine‑readable contract was found and the site provides no developer portal.
  name: RADCOM API
  slug: radcom-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/radcom/well-known/radcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/radcom-well-known.yml
- group: other
  href: https://artifacts.apis.io/radcom/hosts/radcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radcom-hosts.yml
- group: auth
  href: https://artifacts.apis.io/radcom/security/radcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radcom-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: RADCOM website has no developer portal or API documentation, and no machine‑readable contract was discovered.
  evidence:
  - status: 200
    url: https://radcom.com
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: RADCOM provides AI‑native service assurance solutions for 5G and telecom networks, offering a unified platform that monitors network performance, predicts issues with AI‑driven analytics, and automates remediation. Their product suite includes RADCOM ACE, ADM, AIM, NEURA, and NWDAF, delivering end‑to‑end visibility, customer‑experience optimization, and proactive network operations for service providers.
layout: provider
modified: '2026-11-30'
name: RADCOM
nav: Providers
network: true
overview: RADCOM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Artificial Intelligence, Network Assurance, and 5G.
random_paper: 30
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 20.4
      score: 5.4
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.11
  coverage:
    artifact_dirs: 7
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RADCOM Domain Security
  slug: radcom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: radcom
tags:
- Company
- Telecommunications
- Artificial Intelligence
- Network Assurance
- 5G
---
