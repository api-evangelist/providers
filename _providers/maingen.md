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
- description: Maingen provides an API for industrial AI safety benchmarking, as described in its developer documentation.
  name: Maingen API
  slug: maingen-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/maingen/hosts/maingen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maingen-hosts.yml
- group: other
  href: https://artifacts.apis.io/maingen/vendors/maingen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maingen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maingen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maingen.com/privacy
- group: auth
  href: https://artifacts.apis.io/maingen/security/maingen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maingen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maingen.com/
coverage:
  checked: '2026-12-23'
  detail: Main website returns a JavaScript shell, preventing machine‑readable documentation extraction.
  evidence:
  - status: 200
    url: https://www.maingen.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: Maingen is an industrial deployment research lab that benchmarks AI models on safely running critical infrastructure. It conducts research across energy, factories, and operations, providing insights and evaluation frameworks for industrial AI safety and reliability.
image: https://www.maingen.com/logo-mountain.png
layout: provider
modified: '2026-12-21'
name: Maingen
nav: Providers
network: true
overview: Maingen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Industrial, Research, Benchmarking, and Safety.
random_paper: 15
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maingen Domain Security
  slug: maingen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maingen
tags:
- Artificial Intelligence
- Industrial
- Research
- Benchmarking
- Safety
website: https://www.maingen.com/
---
