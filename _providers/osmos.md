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
- group: auth
  href: https://artifacts.apis.io/osmos/security/osmos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osmos.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.osmos.io
created: '2026-07-17'
description: Osmos is an AI-powered data ingestion and data onboarding platform that helps companies import, clean, transform, and validate data arriving from customers, partners, and third-party sources. Its core products include the Osmos Uploader, an embeddable data-import experience that lets end users upload spreadsheets and CSV files that are automatically mapped, validated, and cleaned; AI Data Wrangler capabilities that use AI agents to reshape messy inbound data into a target schema; and data pipelines for recurring ingestion from files, APIs, and other systems. Osmos is aimed at product and data teams that need to reliably onboard external data without building and maintaining bespoke import tooling. This API Evangelist profile was surfaced as a portfolio company of Lightspeed Venture Partners and enriched through the enrichment pipeline; public API surface details are gated behind the Osmos application and documentation.
image: https://osmos.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Osmos
nav: Providers
network: true
overview: 'Osmos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Ingestion, Data Onboarding, Data Integration, and ETL.


  Osmos'' developer surface includes documentation and 2 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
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
screenshot: https://apis.io/screenshots/osmos/osmos-2026-08-07T191015.png
security:
- kind: domain-security
  name: Osmos Domain Security
  slug: osmos-domain-security
  summary_line: DMARC
slug: osmos
tags:
- Company
- Data Ingestion
- Data Onboarding
- Data Integration
- ETL
- Data Import
- Artificial Intelligence
- Data Pipeline
- Data Quality
website: https://osmos.io
---
