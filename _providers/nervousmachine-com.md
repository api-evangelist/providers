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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Nervous Machine platform providing data ingestion, uncertainty quantification, and insight generation.
  name: Nervous Machine API
  slug: nervous-machine-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nervousmachine-com/llms/nervousmachine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nervousmachine-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nervousmachine-com/well-known/nervousmachine-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nervousmachine-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nervousmachine-com/hosts/nervousmachine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nervousmachine-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nervousmachine-com/vendors/nervousmachine-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nervousmachine-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nervousmachine-com/security/nervousmachine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nervousmachine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nervousmachine.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://context.nervousmachine.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Nervous Machine is a learning protocol that attaches a calibrated certainty to every cause-and-effect link in your system earned from real measurement, in place, without retraining. It debriefs teams on what holds, what doesn't, and what to measure next, enabling better decision‑making and model improvement across AI applications. The platform offers APIs for data ingestion, uncertainty quantification, and insight generation, targeting developers and enterprises seeking trustworthy AI.
layout: provider
modified: '2026-11-19'
name: Nervous Machine
nav: Providers
network: true
overview: Nervous Machine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, TrustworthyAI, Uncertainty Quantification, Data Ingestion, and Insight Generation.
random_paper: 35
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nervous Machine Domain Security
  slug: nervousmachine-com-domain-security
  summary_line: TLSv1.3
slug: nervousmachine-com
tags:
- Artificial Intelligence
- TrustworthyAI
- Uncertainty Quantification
- Data Ingestion
- Insight Generation
website: https://nervousmachine.com/
---
