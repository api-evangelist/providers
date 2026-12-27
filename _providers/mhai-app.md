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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mhai-app/llms/mhai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mhai-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/mhai-app/well-known/mhai-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mhai-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mhai-app/hosts/mhai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mhai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mhai-app/vendors/mhai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mhai-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mhai-app/security/mhai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mhai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mhai.app/
coverage:
  checked: '2026-11-18'
  detail: No public developer documentation or machine‑readable API contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.mhai.app
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: mh​ai.app provides practical AI applications developed by Martin Havel, including cz‑agents MCP servers for ARES and due‑diligence, Reality Agent for distressed real‑estate analysis, and Print Doctor AI diagnostics for 3D printing. The platform offers multilingual support (Czech, English, German) and serves developers and businesses seeking AI‑enhanced tools.
image: https://mhai.app/og-image.png
layout: provider
modified: '2026-11-18'
name: mhai.app
nav: Providers
network: true
overview: mhai.app is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Tools, Czech, Multilingual, and Developers.
random_paper: 21
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.36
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mhai.app Domain Security
  slug: mhai-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mhai-app
tags:
- Artificial Intelligence
- Tools
- Czech
- Multilingual
- Developers
website: https://mhai.app/
---
