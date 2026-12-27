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
  href: https://artifacts.apis.io/celestrak/hosts/celestrak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celestrak-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://celestrak.org/GPS/status/
- group: docs
  title: ''
  type: Documentation
  url: https://celestrak.org/NORAD/documentation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CelesTrak
- group: auth
  href: https://artifacts.apis.io/celestrak/security/celestrak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celestrak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://celestrak.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://celestrak.org/
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: 'CelesTrak is a company surfaced via the API Evangelist harvest backlog (source: space) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-12'
name: CelesTrak
nav: Providers
network: true
overview: 'CelesTrak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  CelesTrak''s developer surface includes documentation and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 26.8
    operational_transparency: 11.9
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celestrak/celestrak-2026-11-03T123602.png
security:
- kind: domain-security
  name: CelesTrak Domain Security
  slug: celestrak-domain-security
  summary_line: DMARC
slug: celestrak
tags:
- Company
website: https://celestrak.org/
---
