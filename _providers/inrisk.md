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
  type: Website
  url: https://inrisklabs.com/
- group: company
  title: ''
  type: Blog
  url: https://inrisklabs.com/blogs
- group: agent
  href: https://artifacts.apis.io/inrisk/llms/inrisk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inrisk-llms.txt
- group: auth
  href: https://artifacts.apis.io/inrisk/security/inrisk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inrisk-domain-security.yml
created: '2026-07-17'
description: InRisk Labs is a climate insurtech company building parametric insurance products for climate and disaster risk financing. Its platform pairs an AI-driven pricing engine, real-time geospatial and weather monitoring, and blockchain smart contracts to deliver rapid, data-triggered payouts across 15+ parametric products spanning agriculture (crop, livestock, agri-input), renewable energy (solar, wind), logistics, tourism, energy demand, infrastructure protection, and wage and business-interruption cover. Risk models incorporate global climate drivers such as ENSO and IOD and range from India to global coverage. InRisk exposes an "API on-demand" so insurance partners can integrate customized products, dynamic pricing, and real-time analytics into their own infrastructure. Surfaced as a portfolio company of Bessemer Venture Partners.
image: https://firebasestorage.googleapis.com/v0/b/inrisk-labs.firebasestorage.app/o/assets%2Finrisk-logo.svg?alt=media
layout: provider
modified: '2026-07-19'
name: InRisk
nav: Providers
network: true
overview: 'InRisk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Parametric Insurance.


  InRisk''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inrisk/inrisk-2026-07-25T222518.png
security:
- kind: domain-security
  name: InRisk Domain Security
  slug: inrisk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inrisk
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Parametric Insurance
- Climate Risk
- Agriculture
- Renewable Energy
- Climate Tech
- Parametric
website: https://inrisklabs.com/
---
