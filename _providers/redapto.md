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
  href: https://artifacts.apis.io/redapto/hosts/redapto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redapto-hosts.yml
- group: other
  href: https://artifacts.apis.io/redapto/vendors/redapto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redapto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/redapto/security/redapto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redapto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redapto.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redapto
coverage:
  checked: '2026-12-23'
  detail: redapto.com is a two-page marketing site (homepage and careers) for the demo-sold Redapto OS platform with no docs, API reference, developer portal or SDK link; api.redapto.com and docs.redapto.com do not resolve, and no npm, PyPI or GitHub presence exists.
  evidence:
  - status: 200
    url: https://www.redapto.com/
  - status: 200
    url: https://www.redapto.com/careers
  - status: 404
    url: https://www.redapto.com/sitemap.xml
  - status: 404
    url: https://www.redapto.com/privacy
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Redapto is a Y Combinator-backed applied AI company building Redapto OS, an agentic operating platform for critical physical operations in manufacturing, logistics, energy, aerospace and defense. It connects signals from sensors, documents, systems and teams into a live operational model that specialized agents reason over, coordinating procurement, production, logistics, field service and support with human oversight, permissions, traceability and evaluations. Redapto operates from Bangalore and San Francisco and sells through demos; it publishes no public API, developer documentation or SDKs.
image: https://www.redapto.com/assets/redapto-mark.svg
layout: provider
modified: '2026-12-23'
name: Redapto
nav: Providers
network: true
overview: Redapto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Manufacturing, and Logistics.
random_paper: 31
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redapto Domain Security
  slug: redapto-domain-security
  summary_line: TLSv1.3
slug: redapto
tags:
- Company
- Artificial Intelligence
- AI Agents
- Manufacturing
- Logistics
- Energy
- Defense
- Industrial Operations
website: https://www.redapto.com/
---
