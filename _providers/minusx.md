---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: MinusX API provides access to the AI‑powered watchtower platform for metrics monitoring, forecasting, and anomaly detection.
  name: MinusX API
  slug: minusx-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/minusx/plans/minusx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minusx-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/minusx/llms/minusx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minusx-llms.txt
- group: other
  href: https://artifacts.apis.io/minusx/hosts/minusx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/minusx-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://minusx.ai/pricing.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.minusx.ai/
- group: auth
  href: https://artifacts.apis.io/minusx/security/minusx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minusx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minusx.ai
created: '2026-12-21'
description: MinusX provides an AI‑powered watchtower platform that continuously monitors business metrics, forecasts trends, and automatically flags anomalies. Their swarm of agents generates hypotheses, performs root‑cause analysis, and offers actionable insights, helping teams respond to issues before they impact operations. The service includes forecasting models, flagging, triage, RCA, and hypothesis testing to turn guesswork into peace of mind for enterprises.
image: https://minusx.ai/og-home.jpg
layout: provider
modified: '2026-12-21'
name: MinusX
nav: Providers
network: true
overview: 'MinusX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Monitoring, Forecasting, and Anomaly Detection.


  MinusX''s developer surface includes pricing, documentation, and 5 more developer resources.'
plans:
- name: MinusX Plans Pricing
  plan_count: 3
  slug: minusx-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MinusX Domain Security
  slug: minusx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: minusx
tags:
- Company
- Artificial Intelligence
- Monitoring
- Forecasting
- Anomaly Detection
website: https://minusx.ai
---
