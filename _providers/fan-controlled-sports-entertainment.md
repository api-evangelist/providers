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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/fan-controlled-sports-entertainment/hosts/fan-controlled-sports-entertainment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fan-controlled-sports-entertainment-hosts.yml
- group: other
  href: https://artifacts.apis.io/fan-controlled-sports-entertainment/vendors/fan-controlled-sports-entertainment-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fan-controlled-sports-entertainment-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fan-controlled-sports-entertainment/security/fan-controlled-sports-entertainment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fan-controlled-sports-entertainment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-01'
  detail: The provider's website returns a JavaScript-rendered page with no accessible machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.fancontrolledsports.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Fan Controlled Sports + Entertainment (FCSE) is a pioneering sports and entertainment platform that enables fans to influence real‑world sports outcomes through interactive digital experiences, including fantasy‑style gameplay, live‑streamed events, and tokenized fan participation. The company blends traditional sports broadcasting with blockchain‑based fan engagement, offering a unique ecosystem where supporters can vote on plays, manage virtual teams, and earn rewards. FCSE aims to democratize sports entertainment by giving fans a direct voice in the action, leveraging cutting‑edge technology to create immersive, fan‑driven experiences across multiple sports leagues.
layout: provider
modified: '2026-12-01'
name: Fan Controlled Sports + Entertainment
nav: Providers
network: true
overview: Fan Controlled Sports + Entertainment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 27
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fan Controlled Sports + Entertainment Domain Security
  slug: fan-controlled-sports-entertainment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fan-controlled-sports-entertainment
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
