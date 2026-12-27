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
- description: Red Bull developer portal (under construction)
  name: Red Bull API
  slug: red-bull-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/redbull/llms/redbull-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redbull-llms.txt
- group: other
  href: https://artifacts.apis.io/redbull/hosts/redbull-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redbull-hosts.yml
- group: other
  href: https://artifacts.apis.io/redbull/vendors/redbull-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redbull-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.redbull.com/
- group: auth
  href: https://artifacts.apis.io/redbull/security/redbull-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redbull-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redbull.com
coverage:
  checked: '2026-12-24'
  detail: Developer portal pages are under construction and provide no machine-readable API specifications.
  evidence:
  - status: 404
    url: https://api.redbull.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: 'Redbull is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-20'
name: Redbull
nav: Providers
network: true
overview: 'Redbull is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Drinks, Event, and Athletes.


  Redbull''s developer surface includes documentation and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.46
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
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redbull Domain Security
  slug: redbull-domain-security
  summary_line: TLSv1.3 · DMARC
slug: redbull
tags:
- Energy Drinks
- Event
- Athletes
website: https://www.redbull.com
---
