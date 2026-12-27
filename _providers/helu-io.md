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
  type: Blog
  url: https://www.helu.io/press
- group: auth
  href: https://artifacts.apis.io/helu-io/security/helu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helu-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helu.io
- group: commercial
  title: ''
  type: Pricing
  url: https://helu.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helu.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helu.io/agb
- group: operate
  title: ''
  type: Support
  url: https://helu.io/contact
- group: other
  href: https://artifacts.apis.io/helu-io/privacy/helu-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helu-io-privacy-policy.yml
created: '2026-07-17'
description: helu.io is a financial management, controlling, and reporting platform for startups and small-to-medium businesses. It connects directly to DATEV accounting data (via a certified DATEVconnect interface) to produce automated, real-time financial reports, customizable dashboards and KPIs, budget vs. actuals comparisons, multi-entity consolidation, and planning, so finance teams can analyze, plan, and collaborate without manual spreadsheet work. The company is a portfolio company of Speedinvest and hosts data on German servers in compliance with DSGVO/GDPR. helu.io is a SaaS product; it does not currently publish a public developer API, developer portal, SDKs, or OpenAPI — its integrations are product-level (DATEV, plus data upload from HubSpot, Salesforce, Google Sheets, Excel, and Personio).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helu-io.png
layout: provider
modified: '2026-10-06'
name: Helu Io
nav: Providers
network: true
overview: 'Helu Io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Controlling, Reporting, and Analytics.


  Helu Io''s developer surface includes engineering blog, pricing, support, and 5 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helu-io/helu-io-2026-07-25T220959.png
security:
- kind: domain-security
  name: Helu Io Domain Security
  slug: helu-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helu-io
tags:
- Company
- Finance
- Controlling
- Reporting
- Analytics
- Accounting
- DATEV
- Fintech
- Business Intelligence
- Small Business
website: https://helu.io
---
