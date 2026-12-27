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
  href: https://artifacts.apis.io/raincoat/security/raincoat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raincoat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raincoat.com/
- group: company
  title: ''
  type: About
  url: https://www.raincoat.com/climate-insurance-101
created: '2026-07-17'
description: Raincoat builds embedded, highly scalable parametric climate insurance products and the automated infrastructure that powers them. Founded in 2019 and headquartered in San Juan, Puerto Rico, the company combines real-time environmental and geospatial data with parametric risk models to automatically trigger coverage and deliver instant, direct payouts to beneficiaries after natural disasters such as hurricanes, earthquakes, floods and excess rainfall. Raincoat operates as B2B2C infrastructure, connecting insurers, reinsurers and distribution partners so they can offer embedded disaster protection across Latin America, the Caribbean, the United States and other climate-exposed markets. The company is backed by Anthemis and Two Sigma Ventures. Raincoat publishes no public developer API, developer portal, or API documentation at this time; integration is handled directly through partnership.
image: https://cdn.prod.website-files.com/612d40cd06decf6c311f4d04/612d40cd06decf44471f4d55_R-Square-256.png
layout: provider
modified: '2026-07-20'
name: Raincoat
nav: Providers
network: true
overview: Raincoat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Parametric Insurance, and Climate.
random_paper: 9
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 16.6
      score: 4.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.93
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
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raincoat/raincoat-2026-09-02T152814.png
security:
- kind: domain-security
  name: Raincoat Domain Security
  slug: raincoat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: raincoat
tags:
- Company
- Insurance
- Insurtech
- Parametric Insurance
- Climate
- Natural Disasters
- Embedded Insurance
- Financial Services
- Risk Management
- Geospatial Data
website: https://www.raincoat.com/
---
