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
  href: https://artifacts.apis.io/renotag-inc/security/renotag-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renotag-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renotag.com
created: '2026-07-17'
description: Renotag, Inc. is a Calgary, Canada based construction-technology startup (founded 2020, backed by 500 Global) that builds home-renovation and construction cost-estimation software. Its product produces localized renovation estimates and material takeoffs in minutes by combining user inputs with regional labor and material pricing data, helping contractors quote and close more business. As of this enrichment pass Renotag publishes no public developer program, API, OpenAPI specification, SDK, or documentation surface; the primary web properties (renotag.com and api.renotag.com) currently return HTTP 301 redirect loops, and the app is a private login at app.renotag.com. This profile is retained as a portfolio lead surfaced from the 500 Global portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/renotag-inc.png
layout: provider
modified: '2026-07-20'
name: Renotag, Inc.
nav: Providers
network: true
overview: Renotag, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Cost Estimation, Home Renovation, and Contractors.
random_paper: 31
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Renotag, Inc. Domain Security
  slug: renotag-inc-domain-security
  summary_line: DMARC
slug: renotag-inc
tags:
- Company
- Construction
- Cost Estimation
- Home Renovation
- Contractors
- Construction Technology
- Financial Software
website: https://renotag.com
---
