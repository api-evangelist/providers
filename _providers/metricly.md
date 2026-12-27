---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/metricly/llms/metricly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricly-llms.txt
- group: other
  href: https://artifacts.apis.io/metricly/hosts/metricly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metricly-hosts.yml
- group: auth
  href: https://artifacts.apis.io/metricly/security/metricly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metricly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metricly.com/
coverage:
  checked: '2026-10-29'
  detail: The company's website redirects to a parked domain with no accessible documentation.
  evidence:
  - status: 307
    url: https://www.metricly.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: 'Metricly is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by bowery-capital) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-29'
name: Metricly
nav: Providers
network: true
overview: Metricly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 33
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.29
  coverage:
    artifact_dirs: 19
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
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metricly/metricly-2026-12-08T231006.png
security:
- kind: authentication
  name: Metricly Authentication
  slug: metricly-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Metricly Domain Security
  slug: metricly-domain-security
  summary_line: TLSv1.3
slug: metricly
tags:
- Company
website: https://www.metricly.com/
---
