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
  href: https://artifacts.apis.io/spectre-intelligence/hosts/spectre-intelligence-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spectre-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/spectre-intelligence/vendors/spectre-intelligence-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spectre-intelligence-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spectre-intelligence/security/spectre-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectre-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spectreintelligence.ai
coverage:
  checked: '2026-12-23'
  detail: www.spectreintelligence.ai is a Next.js site for an AI-driven trading firm (a fund, per its CEO philosophy essay) with only a philosophy essay, an expert-network signup form and a research blog marked coming soon; no API, docs host, SDK or developer program exists, and api./docs. subdomains do not resolve.
  evidence:
  - status: 200
    url: https://www.spectreintelligence.ai/philosophy
  - status: 200
    url: https://www.spectreintelligence.ai/experts
  - status: 404
    url: https://www.spectreintelligence.ai/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Spectre Intelligence is a Y Combinator-backed startup building an AI-driven, evolutionary trading firm, modeled on the multistrategy pod-shop hedge fund structure, where AI agents monitor markets and learn from real and simulated mistakes. It also runs an expert network that compensates domain specialists for grounded insight. It publishes no public API, SDK or developer program.
image: https://www.spectreintelligence.ai/spectre-logo.svg
layout: provider
modified: '2026-12-23'
name: Spectre Intelligence
nav: Providers
network: true
overview: Spectre Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Hedge Funds, Artificial Intelligence, and Financial Services.
random_paper: 30
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.6
      score: 2.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.03
  coverage:
    artifact_dirs: 6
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
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spectre Intelligence Domain Security
  slug: spectre-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spectre-intelligence
tags:
- Company
- Trading
- Hedge Funds
- Artificial Intelligence
- Financial Services
- Expert Networks
- Y Combinator
website: https://www.spectreintelligence.ai
---
