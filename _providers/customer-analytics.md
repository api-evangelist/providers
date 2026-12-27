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
  href: https://artifacts.apis.io/customer-analytics/security/customer-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customer-analytics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/customer-analytics/llms/customer-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customer-analytics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.customeranalytics.com/
- group: company
  title: ''
  type: About
  url: https://www.customeranalytics.com/company/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.customeranalytics.com/company/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.customeranalytics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.customeranalytics.com/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://www.customeranalytics.com/company/careers
- group: other
  title: ''
  type: WhitePapers
  url: https://www.customeranalytics.com/company/whitepapers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/customer-analytics-llc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/humantechnology
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CustomerAnalyticsLLC/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/customeranalyticsindia/
- group: commercial
  href: https://artifacts.apis.io/customer-analytics/terms/customer-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/customer-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/customer-analytics/privacy/customer-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customer-analytics-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/customer-analytics/data-license/customer-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/customer-analytics-data-license.yml
created: '2026-07-17'
description: 'Customer Analytics (CA) is a data, analytics and AI consultancy headquartered in Middleton, Wisconsin with a delivery centre in Guindy, Chennai, India. The firm delivers AI/ML and data analytics, data engineering, business intelligence and reporting, business solutions design and software development, platform implementation and software management (Microsoft Dynamics 365, Microsoft Fabric, Salesforce), and quality assurance. Alongside these services it packages six productised offerings — DataWorks 360, BI Xpert 360, AI Assist 360, Retail AI Insights 360, PBILens 360 and Smart IoT Data Track 360 — and publishes case studies across healthcare, manufacturing, retail/B2B, education, agriculture, clinical research, warehouse operations, the art industry and government. Customer Analytics is a professional services company: as of this enrichment pass it publishes no public developer portal, API documentation, SDKs or machine-readable API specifications.'
image: https://cawebapp-v2-ep.azureedge.net/ca-website/assets/images/header/ca-main-logo.svg
layout: provider
modified: '2026-07-20'
name: Customer Analytics
nav: Providers
network: true
overview: 'Customer Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Data, Artificial Intelligence, Machine Learning, and Business Intelligence.


  Customer Analytics'' developer surface includes support and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/customer-analytics/customer-analytics-2026-07-25T211424.png
security:
- kind: domain-security
  name: Customer Analytics Domain Security
  slug: customer-analytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: customer-analytics
tags:
- Analytics
- Data
- Artificial Intelligence
- Machine Learning
- Business Intelligence
- Data Engineering
- Quality Assurance
- IoT
- Consulting
- Company
website: https://www.customeranalytics.com/
---
