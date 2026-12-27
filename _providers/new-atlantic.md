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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/new-atlantic/hosts/new-atlantic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/new-atlantic-hosts.yml
- group: other
  href: https://artifacts.apis.io/new-atlantic/vendors/new-atlantic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/new-atlantic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/new-atlantic/security/new-atlantic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-atlantic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newatlantic.ai/
coverage:
  checked: '2026-12-23'
  detail: The provider's website provides no API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://newatlantic.ai/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: New Atlantic partners with university labs to evaluate and train scientific research agents, improving AI capacity for scientific discovery. The company focuses on AI-driven acceleration of natural science computation, offering collaborations that enhance experimental design, data analysis, and model training across disciplines. By integrating cutting‑edge machine learning with domain expertise, New Atlantic aims to speed breakthroughs and increase reproducibility in research.
image: https://newatlantic.ai/og.png
layout: provider
modified: '2026-12-23'
name: New Atlantic
nav: Providers
network: true
overview: New Atlantic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Research Agents, Scientific Discovery, university labs, Computational Biology, and AI Evaluation.
random_paper: 23
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New Atlantic Domain Security
  slug: new-atlantic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: new-atlantic
tags:
- Research Agents
- Scientific Discovery
- university labs
- Computational Biology
- AI Evaluation
- Data Licensing
website: https://newatlantic.ai/
---
