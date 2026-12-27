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
api_count: 1
apis:
- description: Seamark provides a maritime navigation API for logging voyages and accessing route data.
  name: Seamark API
  slug: seamark-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/seamark-app/llms/seamark-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seamark-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/seamark-app/well-known/seamark-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seamark-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/seamark-app/hosts/seamark-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seamark-app-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://seamark.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seamark.app/privacy
- group: auth
  href: https://artifacts.apis.io/seamark-app/security/seamark-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seamark-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seamark.app/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP endpoint is available.
  evidence:
  - status: 200
    url: https://seamark.app/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Seamark provides a personal voyage log for sailors, offering tools to track trips, legs, crew, and GPX tracks. It cleans data into honest statistics and visualizes routes on nautical charts, helping mariners keep detailed, shareable records of their journeys.
image: https://seamark.app/og-card.png
layout: provider
modified: '2026-11-23'
name: Seamark
nav: Providers
network: true
overview: 'Seamark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Maritime, Navigation, Logging, Sailors, and Open Source.


  Seamark''s developer surface includes support and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 9.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seamark Domain Security
  slug: seamark-app-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: seamark-app
tags:
- Maritime
- Navigation
- Logging
- Sailors
- Open Source
website: https://seamark.app/
---
