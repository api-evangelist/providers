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
  href: https://artifacts.apis.io/picocom/hosts/picocom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/picocom-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picocom.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picocom.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://picocom.com/media/
- group: auth
  href: https://artifacts.apis.io/picocom/security/picocom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picocom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picocom.com/en/
coverage:
  checked: '2026-12-19'
  detail: Picocom website provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://picocom.com/en/
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Picocom Technology Limited is a multi-award‑winning semiconductor and communications technology company specializing in Open RAN‑compliant baseband System‑on‑Chips (SoCs) and carrier‑grade software for 4G/5G small‑cell infrastructure and non‑terrestrial networks via satellite. The company designs high‑performance, low‑power, programmable processors for integrated 5G + satellite solutions across mobile operators, emergency communications, confined spaces, smart wind farms, maritime, V2X, IoT and low‑altitude economies.
layout: provider
modified: '2026-12-18'
name: Picocom
nav: Providers
network: true
overview: Picocom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Baseband, Open RAN, 5G, and Satellite.
random_paper: 26
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Picocom Domain Security
  slug: picocom-domain-security
  summary_line: TLSv1.2 · DMARC
slug: picocom
tags:
- Semiconductors
- Baseband
- Open RAN
- 5G
- Satellite
- IoT
- V2X
- Wireless
website: https://picocom.com/en/
---
