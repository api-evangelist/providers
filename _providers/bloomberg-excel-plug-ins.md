---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Bloomberg Add-in for Microsoft Excel provides formula functions including BDP (Bloomberg Data Point), BDH (Bloomberg Data History), BDS (Bloomberg Data Set), and BQL for accessing Bloomberg data d
  name: Bloomberg Excel Add-in
  slug: bloomberg-excel-addin
- description: Access Bloomberg Query Language (BQL) directly within Excel to run flexible, custom queries for financial data, analytics, and derived metrics using the Bloomberg BQL Add-in.
  name: Bloomberg BQL in Excel
  slug: bloomberg-bql-excel
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/well-known/bloomberg-excel-plug-ins-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-excel-plug-ins-www-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/well-known/bloomberg-excel-plug-ins-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-excel-plug-ins-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/well-known/bloomberg-excel-plug-ins-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-excel-plug-ins-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/hosts/bloomberg-excel-plug-ins-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bloomberg-excel-plug-ins-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/vendors/bloomberg-excel-plug-ins-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bloomberg-excel-plug-ins-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/security/bloomberg-excel-plug-ins-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-excel-plug-ins-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/plans/bloomberg-excel-plug-ins-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-excel-plug-ins-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/rate-limits/bloomberg-excel-plug-ins-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-excel-plug-ins-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/finops/bloomberg-excel-plug-ins-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-excel-plug-ins-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/security/bloomberg-excel-plug-ins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-excel-plug-ins-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/terms/bloomberg-excel-plug-ins-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-excel-plug-ins-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/eligibility/bloomberg-excel-plug-ins-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-excel-plug-ins-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/ai-preferences/bloomberg-excel-plug-ins-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-excel-plug-ins-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-excel-plug-ins/data-license/bloomberg-excel-plug-ins-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-excel-plug-ins-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: The Bloomberg Excel Add-in (BDP/BDH/BDS/BQL) is a Terminal-bundled desktop plug-in with no public HTTP contract; developer.bloomberg.com renders only a login link (/wisp/login) and the professional support pages refuse anonymous fetches.
  evidence:
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 403
    url: https://bloomberg.com/mcp
  - status: 403
    url: https://www.bloomberg.com/mcp
  - status: 403
    url: https://developer.bloomberg.com/api/mcp
  - status: 403
    url: https://bloomberg.com
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 403
    url: https://www.bloomberg.com/professional/solution/bloomberg-excel/
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg Excel Plug-ins integrate Bloomberg market data, analytics, and functions directly into Microsoft Excel. The Bloomberg Add-in for Excel provides the BDH, BDP, BDS, and other Bloomberg formula functions to pull real-time and historical data, enabling quantitative analysis, financial modeling, and reporting without leaving the spreadsheet environment.
features:
- description: Bloomberg Data Point formula for real-time and static data retrieval in Excel.
  name: BDP Formula
- description: Bloomberg Data History formula for historical time series data retrieval.
  name: BDH Formula
- description: Bloomberg Data Set formula for multi-cell data retrieval and tables.
  name: BDS Formula
- description: Bloomberg Query Language support directly in Excel for advanced custom queries.
  name: BQL Integration
- description: Automatic data refresh for real-time market data in Excel cells.
  name: Real-Time Updates
- description: Pre-built Excel templates for portfolio analysis, risk, and reporting.
  name: Portfolio Analysis Templates
finops:
- has_sources: false
  method: generated
  name: Bloomberg Excel Plug-ins Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-excel-plug-ins-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-excel-plug-ins.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Excel Plug-ins
nav: Providers
network: true
overview: 'Bloomberg Excel Plug-ins is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Excel, Spreadsheets, Financial Modeling, Market Data, and Bloomberg.


  Bloomberg Excel Plug-ins'' developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Excel Plug-ins Plans Pricing
  plan_count: 3
  slug: bloomberg-excel-plug-ins-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Bloomberg Excel Plug-ins Rate Limits
  slug: bloomberg-excel-plug-ins-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.6
      score: 31.2
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 16.7
  previous_composite: 22.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-excel-plug-ins/bloomberg-excel-plug-ins-2026-06-20T173424.png
security:
- kind: domain-security
  name: Bloomberg Excel Plug-ins Domain Security
  slug: bloomberg-excel-plug-ins-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Excel Plug-ins Vulnerability Disclosure
  slug: bloomberg-excel-plug-ins-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-excel-plug-ins
tags:
- Excel
- Spreadsheets
- Financial Modeling
- Market Data
- Bloomberg
- Add-in
use_cases:
- description: Build discounted cash flow models and valuation models with live Bloomberg data.
  name: Financial Modeling
- description: Create automated portfolio reports with real-time and historical data.
  name: Portfolio Reporting
- description: Pull pricing, volatility, and correlation data for risk calculations.
  name: Risk Analysis
- description: Analyze market trends and securities data without leaving Excel.
  name: Market Research
- description: Run quantitative screens and backtests using Bloomberg historical data in Excel.
  name: Quantitative Analysis
website: https://bloomberg.com
---
