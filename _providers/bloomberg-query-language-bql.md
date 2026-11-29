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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: Execute BQL queries programmatically via the Bloomberg API to retrieve custom computed financial data, filtered security sets, and time series expressions from Bloomberg's data universe. Accessible vi
  name: Bloomberg Query Language (BQL) API
  slug: bql-api
- description: Use Bloomberg Query Language directly in Microsoft Excel to execute complex data queries and retrieve computed results in spreadsheet cells. Supports multi-row outputs, time series, and calculated fie
  name: BQL in Bloomberg Excel Add-in
  slug: bql-excel
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-query-language-bql/well-known/bloomberg-query-language-bql-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-query-language-bql-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-query-language-bql/well-known/bloomberg-query-language-bql-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-query-language-bql-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-query-language-bql/well-known/bloomberg-query-language-bql-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-query-language-bql-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-query-language-bql/hosts/bloomberg-query-language-bql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-query-language-bql-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-query-language-bql/vendors/bloomberg-query-language-bql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-query-language-bql-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-query-language-bql/packages/bloomberg-query-language-bql-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-query-language-bql-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-query-language-bql/packages/bloomberg-query-language-bql-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-query-language-bql-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-query-language-bql/security/bloomberg-query-language-bql-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-query-language-bql-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-query-language-bql/plans/bloomberg-query-language-bql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-query-language-bql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-query-language-bql/rate-limits/bloomberg-query-language-bql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-query-language-bql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-query-language-bql/finops/bloomberg-query-language-bql-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-query-language-bql-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-query-language-bql/security/bloomberg-query-language-bql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-query-language-bql-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/support/api-library/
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
  href: https://artifacts.apis.io/bloomberg-query-language-bql/terms/bloomberg-query-language-bql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-query-language-bql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-query-language-bql/eligibility/bloomberg-query-language-bql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-query-language-bql-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-query-language-bql/ai-preferences/bloomberg-query-language-bql-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-query-language-bql-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-query-language-bql/data-license/bloomberg-query-language-bql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-query-language-bql-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: BQL is reachable only through a Bloomberg Terminal/BQuant entitlement over BLPAPI; the public api-library page 403s non-browser clients and api.bloomberg.com/mcp answers 401, so no BQL contract or reference is public beyond the blpapi package.
  evidence:
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 403
    url: https://www.bloomberg.com/professional/support/api-library/
  - status: 200
    url: https://blpapi.bloomberg.com/repository/releases/python/simple/blpapi/
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg Query Language (BQL) is a proprietary query language for accessing, filtering, aggregating, and computing on Bloomberg's financial data universe. BQL enables users to write flexible data requests that go beyond standard API fields, supporting derived calculations, time series expressions, and complex filtering of securities and data points. Available in the Bloomberg Terminal, Excel Add-in, and via API.
features:
- description: Filter securities using complex logical and conditional expressions.
  name: Security Universe Filtering
- description: Compute derived financial metrics and ratios in BQL expressions.
  name: Derived Calculations
- description: Build time series queries for historical data analysis.
  name: Time Series Expressions
- description: Aggregate data with sum, average, rank, and other functions.
  name: Aggregation Functions
- description: Query Bloomberg data across equities, fixed income, FX, and commodities.
  name: Cross-Asset Data Access
- description: Execute BQL queries directly in Excel cells for spreadsheet analysis.
  name: BQL in Excel
finops:
- has_sources: false
  method: generated
  name: Bloomberg Query Language (BQL) Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-query-language-bql-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-query-language-bql.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Query Language (BQL)
nav: Providers
network: true
overview: 'Bloomberg Query Language (BQL) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include BQL, Query Language, Financial Data, Analytics, and Data Query.


  Bloomberg Query Language (BQL)''s developer surface includes developer portal, documentation, support, and 21 more developer resources.'
plans:
- name: Bloomberg Query Language (BQL) Plans Pricing
  plan_count: 3
  slug: bloomberg-query-language-bql-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Bloomberg Query Language (BQL) Rate Limits
  slug: bloomberg-query-language-bql-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.52
  coverage:
    artifact_dirs: 15
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.2
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.0
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-query-language-bql/bloomberg-query-language-bql-2026-07-25T203403.png
security:
- kind: domain-security
  name: Bloomberg Query Language (BQL) Domain Security
  slug: bloomberg-query-language-bql-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Query Language (BQL) Vulnerability Disclosure
  slug: bloomberg-query-language-bql-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-query-language-bql
tags:
- BQL
- Query Language
- Financial Data
- Analytics
- Data Query
- Bloomberg
use_cases:
- description: Screen securities using complex fundamental and technical criteria.
  name: Quantitative Screening
- description: Create custom financial metrics not available as standard data fields.
  name: Custom Analytics
- description: Analyze portfolio characteristics using flexible BQL expressions.
  name: Portfolio Analysis
- description: Access historical data via BQL time series for strategy backtesting.
  name: Backtesting
- description: Compute and aggregate risk metrics across portfolios using BQL.
  name: Risk Reporting
website: https://bloomberg.com
---
