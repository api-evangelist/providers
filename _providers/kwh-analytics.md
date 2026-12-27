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
  url: https://kwhanalytics.com/
- group: company
  title: ''
  type: About
  url: https://kwhanalytics.com/about/
- group: start
  title: ''
  type: Login
  url: https://heliostats.kwhanalytics.com/authentication
- group: company
  title: ''
  type: Blog
  url: https://kwhanalytics.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://kwhanalytics.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://kwhanalytics.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kwhanalytics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kwhanalytics.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://kwhanalytics.com/cookie-policy/
- group: other
  title: ''
  type: Complaints
  url: https://kwhanalytics.com/complaints/
- group: company
  title: ''
  type: Careers
  url: https://kwhanalytics.com/careers/
- group: other
  title: ''
  type: Insights
  url: https://kwhanalytics.com/insights/
- group: other
  title: ''
  type: Report
  url: https://kwhanalytics.com/industry-report/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kwh-analytics/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/kwhanalytics
- group: agent
  href: https://artifacts.apis.io/kwh-analytics/llms/kwh-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kwh-analytics-llms.txt
- group: auth
  href: https://artifacts.apis.io/kwh-analytics/security/kwh-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kwh-analytics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kwh-analytics/privacy/kwh-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kwh-analytics-privacy-policy.yml
created: '2026-07-17'
description: kWh Analytics is a Beaverton, Oregon based managing general agent and data-analytics firm that underwrites property and performance insurance for renewable energy assets — solar, wind, and battery storage. Founded in 2012 and acquired by specialist insurer Beazley in 2023, the company operates what it describes as the industry's largest solar performance database, covering roughly 30% of U.S. solar assets across 300,000+ renewable energy assets and $100B+ in loss data. Its HelioStats platform ingests unstructured asset production documents (via AWS S3, Box, Dropbox, email attachment, or API) and applies OCR and machine learning to extract, validate, standardize, benchmark, and enrich operating data for investors, lenders, and asset owners. Commercial products include data-driven Property Insurance, the Solar Revenue Put credit enhancement, the Wind Proxy Hedge, and the SolarScape market intelligence offering. kWh Analytics also publishes the annual Solar Risk Assessment industry
  report. There is no public developer portal, published API reference, or machine-readable API specification — data delivery and the HelioStats ingest API are arranged through enterprise engagement.
image: https://kwhanalytics.com/wp-content/uploads/2025/02/kwh-logo-main.svg
layout: provider
modified: '2026-07-19'
name: kWh Analytics
nav: Providers
network: true
overview: 'kWh Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Solar, Wind, and Energy Storage.


  kWh Analytics'' developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kwh-analytics/kwh-analytics-2026-07-25T224345.png
security:
- kind: domain-security
  name: kWh Analytics Domain Security
  slug: kwh-analytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kwh-analytics
tags:
- Company
- Climate
- Solar
- Wind
- Energy Storage
- Renewable Energy
- Insurance
- Risk Management
- Analytics
- Data Intelligence
website: https://kwhanalytics.com/
---
