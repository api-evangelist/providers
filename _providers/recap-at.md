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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/recap-at/llms/recap-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recap-at-llms.txt
- group: agent
  href: https://artifacts.apis.io/recap-at/well-known/recap-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recap-at-well-known.yml
- group: other
  href: https://artifacts.apis.io/recap-at/hosts/recap-at-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recap-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/recap-at/vendors/recap-at-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recap-at-vendors.yml
- group: auth
  href: https://artifacts.apis.io/recap-at/security/recap-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recap-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recap.at/
- group: docs
  title: ''
  type: Documentation
  url: https://recap.at/docs
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://recap.at/api/mcp
  - status: 403
    url: https://recap.at/
  reason: partner-login
  state: gated
created: '2026-12-21'
description: Recap.at provides a free, searchable archive of historically significant events, offering structured recaps with sources, timelines, and contextual data. Users can browse by era, country, or theme, and access a public REST API and MCP server to retrieve recaps programmatically.
layout: provider
modified: '2026-12-21'
name: Recap.at
nav: Providers
network: true
overview: 'Recap.at is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include History and Archives.


  Recap.at''s developer surface includes documentation and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recap.at Domain Security
  slug: recap-at-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recap-at
tags:
- History
- Archives
website: https://recap.at/
---
