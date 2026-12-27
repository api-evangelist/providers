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
  href: https://artifacts.apis.io/alpineai/llms/alpineai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alpineai-llms.txt
- group: agent
  href: https://artifacts.apis.io/alpineai/well-known/alpineai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpineai-well-known.yml
- group: other
  href: https://artifacts.apis.io/alpineai/hosts/alpineai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpineai-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://alpineai.swiss/blog/
- group: auth
  href: https://artifacts.apis.io/alpineai/security/alpineai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpineai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alpineai.swiss
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://alpineai.swiss
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: 'AlpineAI is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by true-ventures) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-24'
name: AlpineAI
nav: Providers
network: true
overview: 'AlpineAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  AlpineAI''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 3.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.76
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alpineai/alpineai-2026-11-03T120730.png
security:
- kind: domain-security
  name: AlpineAI Domain Security
  slug: alpineai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alpineai
tags:
- Company
website: https://alpineai.swiss
---
