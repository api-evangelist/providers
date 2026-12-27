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
  href: https://artifacts.apis.io/insurdata/security/insurdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insurdata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insurdata.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insurdata.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.insurdata.io/contact-and-support
- group: other
  href: https://artifacts.apis.io/insurdata/privacy/insurdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insurdata-privacy-policy.yml
created: '2026-07-17'
description: Insurdata is a re/insurance technology company providing global, best-in-class geocoding and property exposure data. Its unique multi-sourced methodology delivers the highest-resolution, building-level geocoding available worldwide, together with building-perimeter and property-characteristic data that lets underwriters and catastrophe modelers assess risk at the individual-property level at the point of underwriting. Insurdata's augmented exposure data has been used in collaborative studies with carriers such as Canopius and flood modelers such as Fathom to sharpen exposure levels and average-annual-loss (AAL) forecasts. The company is a portfolio company of Anthemis and serves the global re/insurance market.
image: https://www.insurdata.io/img/insurdata-full_72rgb.png
layout: provider
modified: '2026-07-19'
name: Insurdata
nav: Providers
network: true
overview: 'Insurdata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Reinsurance, Geocoding, and Exposure Data.


  Insurdata''s developer surface includes support and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.63
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insurdata/insurdata-2026-07-25T222625.png
security:
- kind: domain-security
  name: Insurdata Domain Security
  slug: insurdata-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insurdata
tags:
- Company
- Insurance
- Reinsurance
- Geocoding
- Exposure Data
- Property Data
- Risk Management
- Catastrophe Modeling
- Insurtech
- Geospatial
website: https://www.insurdata.io/
---
