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
  href: https://artifacts.apis.io/mahzi-therapeutics/well-known/mahzi-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mahzi-therapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/mahzi-therapeutics/hosts/mahzi-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mahzi-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/mahzi-therapeutics/vendors/mahzi-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mahzi-therapeutics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mahzi.com/news-amp-publications-category/news/
- group: auth
  href: https://artifacts.apis.io/mahzi-therapeutics/security/mahzi-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mahzi-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mahzi.com
coverage:
  checked: '2026-12-15'
  detail: Mahzi Therapeutics is a biotech company with no public API surface.
  evidence:
  - status: 200
    url: https://mahzi.com
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: 'Mahzi Therapeutics is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-15'
name: Mahzi Therapeutics
nav: Providers
network: true
overview: Mahzi Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 39
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 2.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.84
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
    developer_ergonomics: 0.0
    discoverability: 28.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mahzi Therapeutics Domain Security
  slug: mahzi-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mahzi-therapeutics
tags:
- Company
website: https://mahzi.com
---
