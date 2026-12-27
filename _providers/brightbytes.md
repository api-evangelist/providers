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
  title: Google
  type: ParentCompany
  url: https://apis.io/providers/google/
- group: company
  title: ''
  type: Website
  url: https://www.brightbytes.net
- group: auth
  href: https://artifacts.apis.io/brightbytes/security/brightbytes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightbytes-domain-security.yml
- group: design
  href: https://artifacts.apis.io/brightbytes/lifecycle/brightbytes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brightbytes-lifecycle.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brightbytes
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/brightbytes
created: '2026-07-17'
description: 'BrightBytes was a San Francisco-based K-12 education data and analytics company founded in 2012 by Rob Mancabelli, best known for Clarity, a decision-support and analytics platform used by schools and districts to connect technology spending and classroom use to student learning outcomes, and for DataSense, a data-integration platform that captured, cleaned, and synced student data between disparate school systems. The company sold DataSense and its team to Microsoft in February 2019 and was itself acquired by Google in 2022. BrightBytes no longer operates independently: as of July 2026 www.brightbytes.net returns an expired-site placeholder and no developer portal, documentation, API, SDK, or status surface remains. This profile is retained as a historical company record with no API surface to catalog.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightbytes.png
layout: provider
modified: '2026-07-20'
name: BrightBytes
nav: Providers
network: true
overview: BrightBytes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Education, Analytics, and Data.
random_paper: 31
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
    artifact_dirs: 4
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightbytes/brightbytes-2026-10-11T183629.png
security:
- kind: domain-security
  name: BrightBytes Domain Security
  slug: brightbytes-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brightbytes
tags:
- Company
- Cloud
- Education
- Analytics
- Data
- K-12
- EdTech
- Acquired
website: https://www.brightbytes.net
---
