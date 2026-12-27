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
  href: https://artifacts.apis.io/kayrros/security/kayrros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kayrros-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kayrros.com
- group: company
  title: ''
  type: Blog
  url: https://www.kayrros.com/latest-news/
- group: operate
  title: ''
  type: Support
  url: https://www.kayrros.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.kayrros.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kayrros.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kayrros.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kayrros.com/
- group: design
  href: https://artifacts.apis.io/kayrros/lifecycle/kayrros-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kayrros-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/kayrros/llms/kayrros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kayrros-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kayrros/terms/kayrros-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kayrros-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kayrros/privacy/kayrros-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kayrros-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kayrros/eligibility/kayrros-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kayrros-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kayrros/data-license/kayrros-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kayrros-data-license.yml
created: '2026-07-17'
description: Kayrros is an environmental-intelligence and geospatial-AI company that independently tracks human activity and its physical footprint worldwide by combining satellite imagery, alternative data, and machine learning. Its products span energy markets — crude oil and jet fuel intelligence, LNG, renewables, solar and battery-storage construction monitoring, industrial and on-road energy demand, and stockpiles — and environmental risk — methane emissions via Methane Watch, wildfire risk, forest-carbon and deforestation monitoring, and carbon accounting. Kayrros delivers asset-level data feeds, APIs, and dashboards to traders, operators, financial institutions, regulators, insurers, and the public sector. The company was acquired by Energy Aspects in May 2026.
image: https://logo.clearbit.com/kayrros.com
layout: provider
modified: '2026-07-19'
name: Kayrros
nav: Providers
network: true
overview: 'Kayrros is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Geospatial, Satellite Imagery, and Energy.


  Kayrros'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kayrros/kayrros-2026-07-25T223539.png
security:
- kind: domain-security
  name: Kayrros Domain Security
  slug: kayrros-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kayrros
tags:
- Company
- Data
- Geospatial
- Satellite Imagery
- Energy
- Environmental Intelligence
- Emissions
- Methane
- Analytics
- Climate
- Machine Learning
- Remote Sensing
website: https://www.kayrros.com
---
