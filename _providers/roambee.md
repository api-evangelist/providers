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
- description: API for Decklar (formerly Roambee) logistics platform
  name: Decklar API
  slug: decklar-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/roambee/llms/roambee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roambee-llms.txt
- group: other
  href: https://artifacts.apis.io/roambee/hosts/roambee-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roambee-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.decklar.com:443/about-us/newsroom/
- group: start
  title: ''
  type: Login
  url: https://view.roambee.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.roambee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.roambee.de
- group: auth
  href: https://artifacts.apis.io/roambee/security/roambee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roambee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roambee.com
coverage:
  checked: '2026-12-24'
  detail: Docs at https://docs.decklar.com/ provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.decklar.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Roambee, now operating as Decklar, provides AI‑driven logistics exception management and decision intelligence solutions. The platform offers real‑time shipment visibility, reusable asset tracking, dynamic replenishment planning, detention & demurrage reduction, automated quality release, and risk monitoring. Decklar’s AI platform helps supply‑chain companies automate decisions, forecast revenue, and reduce operational costs across global networks.
layout: provider
modified: '2026-12-20'
name: Roambee
nav: Providers
network: true
overview: 'Roambee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Artificial Intelligence, Supply Chain, and Visibility.


  Roambee''s developer surface includes documentation and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roambee Domain Security
  slug: roambee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roambee
tags:
- Company
- Logistics
- Artificial Intelligence
- Supply Chain
- Visibility
website: https://www.roambee.com
---
