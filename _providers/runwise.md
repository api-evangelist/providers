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
  href: https://artifacts.apis.io/runwise/security/runwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runwise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runwise.com/
- group: start
  title: ''
  type: Login
  url: https://app.runwise.com
- group: start
  title: ''
  type: SignUp
  url: https://www.runwise.com/?contactSales=true
- group: operate
  title: ''
  type: Support
  url: https://www.runwise.com/?contactSupport=true
- group: company
  title: ''
  type: Blog
  url: https://www.runwise.com/learn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runwise.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runwise.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/runwise/terms/runwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runwise/privacy/runwise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runwise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runwise/eligibility/runwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runwise-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/runwise/data-license/runwise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runwise-data-license.yml
created: '2026-07-17'
description: Runwise provides wireless smart-control systems that automate heating, cooling, water, and gas infrastructure in multifamily and commercial buildings. Its retrofit hardware and cloud platform replace legacy boiler, steam, and HVAC controls, cutting heating, cooling, and water bills by roughly 23% with same-day installation. Runwise reports more than 10,300 buildings under management and over $175 million in cumulative utility savings for customers. The company is backed by Fifth Wall, Initialized Capital, and Menlo Ventures. This API Evangelist profile tracks Runwise's public web presence; as of this pass no public API, developer portal, or programmatic integration surface has been identified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runwise.png
layout: provider
modified: '2026-07-21'
name: Runwise
nav: Providers
network: true
overview: 'Runwise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Building Automation, Smart Buildings, and Energy Efficiency.


  Runwise''s developer surface includes signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runwise/runwise-2026-09-02T154214.png
security:
- kind: domain-security
  name: Runwise Domain Security
  slug: runwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runwise
tags:
- Company
- Clean Energy
- Building Automation
- Smart Buildings
- Energy Efficiency
- Heating Controls
- IoT
- PropTech
website: https://www.runwise.com/
---
