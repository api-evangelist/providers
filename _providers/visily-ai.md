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
  href: https://artifacts.apis.io/visily-ai/well-known/visily-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visily-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/visily-ai/hosts/visily-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visily-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.visily.ai/portal/en/home
- group: auth
  href: https://artifacts.apis.io/visily-ai/security/visily-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visily-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visily.ai/
coverage:
  checked: '2026-11-28'
  detail: The main site https://visily.ai/ returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://visily.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: 'visily-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-28'
name: visily-ai
nav: Providers
network: true
overview: 'visily-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  visily-ai''s developer surface includes support and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 3.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: visily-ai Domain Security
  slug: visily-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: visily-ai
tags:
- Company
website: https://visily.ai/
---
