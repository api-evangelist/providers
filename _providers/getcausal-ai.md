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
- description: Causal Labs provides APIs for causal inference, simulation, and data-driven insights as described on their website.
  name: Causal API
  slug: causal-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/getcausal-ai/hosts/getcausal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcausal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcausal-ai/vendors/getcausal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcausal-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.causallabs.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.getcausal.ai/
- group: auth
  href: https://artifacts.apis.io/getcausal-ai/security/getcausal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcausal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcausal.ai/
- group: other
  href: https://artifacts.apis.io/getcausal-ai/privacy/getcausal-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getcausal-ai-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: Main site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.causallabs.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-25'
description: Causal Labs builds a Large Physics foundation Model (LPM) to learn causality through physics and weather, aiming for general causal intelligence. The company focuses on understanding how actions influence the world, advancing AI by integrating causal reasoning. It offers APIs for causal inference, simulation, and data-driven insights, supporting developers and researchers in building causally-aware applications.
image: https://cdn.prod.website-files.com/6977a9c6055cd296356ce1d0/69786945ff11eafe3793296d_44720ecd47dcbec811e851d0560d3a99_Open%20Graph.png
layout: provider
modified: '2026-10-25'
name: Causal
nav: Providers
network: true
overview: 'Causal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Causal-Intelligence, Machine Learning, Physics, and Weather.


  Causal''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getcausal-ai/getcausal-ai-2026-11-03T132653.png
security:
- kind: domain-security
  name: Causal Domain Security
  slug: getcausal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getcausal-ai
tags:
- Artificial Intelligence
- Causal-Intelligence
- Machine Learning
- Physics
- Weather
website: https://getcausal.ai/
---
