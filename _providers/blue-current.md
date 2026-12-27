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
- group: company
  title: ''
  type: BlogRSS
  url: https://bluecurrent.com/news/feed/
- group: agent
  href: https://artifacts.apis.io/blue-current/llms/blue-current-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-current-llms.txt
- group: other
  href: https://artifacts.apis.io/blue-current/hosts/blue-current-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blue-current-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bluecurrent.com/news/
- group: auth
  href: https://artifacts.apis.io/blue-current/security/blue-current-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-current-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluecurrent.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://forgeglobal.com/blue-current_stock/
  reason: no-developer-program
  state: none
created: '2026-09-29'
description: Blue Current is a stub entry created by the API Evangelist harvest process, representing a company identified in secondary-market data sources. The entry serves as a placeholder for future enrichment, awaiting verification of its official website, detailed description, and associated API documentation. This placeholder enables the profiling pipeline to track and eventually incorporate comprehensive information about the company’s services, products, and technical interfaces as they become available.
layout: provider
modified: '2026-10-06'
name: Blue Current
nav: Providers
network: true
overview: Blue Current is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Energy, Silicon, and Startups.
random_paper: 0
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-current/blue-current-2026-10-11T102456.png
security:
- kind: domain-security
  name: Blue Current Domain Security
  slug: blue-current-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-current
tags:
- Company
- Battery
- Energy
- Silicon
- Startups
- Hayward
website: https://bluecurrent.com/
---
