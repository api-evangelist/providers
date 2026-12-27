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
    agent_card: flavored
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
- description: API reference for iinventedlight.com providing AI and data services.
  name: iinventedlight API
  slug: iinventedlight-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iinventedlight-com/llms/iinventedlight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iinventedlight-com-llms.txt
- group: other
  href: https://artifacts.apis.io/iinventedlight-com/a2a/iinventedlight-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/iinventedlight-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/iinventedlight-com/hosts/iinventedlight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iinventedlight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iinventedlight-com/vendors/iinventedlight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iinventedlight-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iinventedlight.com/library/terms/
- group: docs
  title: ''
  type: APIReference
  url: https://iinventedlight.com/library/reference/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iinventedlight.com/
- group: auth
  href: https://artifacts.apis.io/iinventedlight-com/security/iinventedlight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iinventedlight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iinventedlight.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are served as JavaScript-rendered HTML, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://iinventedlight.com/library/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: 'iinventedlight-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-12'
name: iinventedlight-com
nav: Providers
network: true
overview: 'iinventedlight-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Art, Poetry, Microtonal, and DAW.


  iinventedlight-com''s developer surface includes API reference, documentation, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iinventedlight-com/iinventedlight-com-2026-12-08T215955.png
security:
- kind: domain-security
  name: iinventedlight-com Domain Security
  slug: iinventedlight-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iinventedlight-com
tags:
- Music
- Art
- Poetry
- Microtonal
- DAW
- Independent musician
website: https://iinventedlight.com/
---
