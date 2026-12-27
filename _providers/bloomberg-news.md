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
api_count: 5
apis:
- description: Provides access to real-time and historical market data including stocks, bonds, commodities, and currencies through the Bloomberg Terminal and enterprise data feeds.
  name: Bloomberg Market Data API
  slug: market-data-api
- description: Access to Bloomberg's breaking news, articles, and multimedia content covering global markets and business through the Bloomberg Professional platform.
  name: Bloomberg News API
  slug: news-api
- description: 'Lightweight server-side API that delivers real-time market, historical, and key reference data as well as calculation engine capabilities for proprietary and third-party applications. Available in C, '
  name: Bloomberg Server API (SAPI)
  slug: server-api
- description: Provides programmatic access to Data License content via REST API, SFTP, or cloud providers, with available content including reference, pricing, regulatory, and alternative data for over 50 million s
  name: Bloomberg Data License API
  slug: data-license-api
- description: Core Bloomberg API providing a unified programming interface for Desktop API, Server API, B-PIPE, and Platform products. Available as SDKs for C++, C# (.NET), Java, and Python.
  name: Bloomberg BLPAPI
  slug: blpapi
artifact_total: 30
common:
- group: design
  href: https://artifacts.apis.io/bloomberg-news/rules/bloomberg-news-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-news-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-news/json-ld/bloomberg-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-news-context.jsonld
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-news/well-known/bloomberg-news-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-news-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-news/well-known/bloomberg-news-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-news-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-news/well-known/bloomberg-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-news/hosts/bloomberg-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-news/vendors/bloomberg-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-news-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-news/security/bloomberg-news-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-news-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-news/plans/bloomberg-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-news-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-news/rate-limits/bloomberg-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-news/finops/bloomberg-news-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-news-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-news/security/bloomberg-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-news-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bloomberg-news
- group: start
  title: ''
  type: Portal
  url: https://developer.bloomberg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bloomberg.github.io/blpapi-docs/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: company
  title: ''
  type: Blog
  url: https://www.bloomberg.com/company/stories/category/tech-at-bloomberg/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/notices/
- group: operate
  title: ''
  type: Contact
  url: https://www.bloomberg.com/professional/contact-menu/
- group: start
  title: ''
  type: Login
  url: https://bba.bloomberg.net/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-news/terms/bloomberg-news-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-news-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-news/eligibility/bloomberg-news-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-news-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-news/data-license/bloomberg-news-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-news-data-license.yml
created: '2024-01-01'
description: Bloomberg News is a leading global provider of financial news, data, and analysis, delivering breaking news and insights on markets, economics, politics, and business. Bloomberg provides APIs through the Bloomberg Professional Services platform including BLPAPI, Server API, Data License, and market data services.
features:
- description: Access streaming real-time market data for equities, fixed income, commodities, and currencies.
  name: Real-Time Market Data
- description: Query historical pricing, volume, and fundamental data for backtesting and analysis.
  name: Historical Data Services
- description: Access comprehensive reference data for securities identification, corporate actions, and classifications.
  name: Reference Data
- description: Programmatic access to Bloomberg breaking news, articles, and research content.
  name: News and Research
- description: Server-side APIs for distributing Bloomberg data to internal applications and trading systems.
  name: Enterprise Data Distribution
- description: SDKs available in Python, Java, C++, C#, and C for cross-platform integration.
  name: Multi-Language SDK Support
finops:
- has_sources: false
  method: generated
  name: Bloomberg News Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-news-finops
  template: true
image: /assets/icons/bloomberg-news.png
integrations:
- description: Bloomberg Excel Add-In for spreadsheet-based data analysis and modeling.
  name: Excel
- description: Python SDK (blpapi) for data science and quantitative finance applications.
  name: Python
- description: Bloomberg Datafeed Toolbox for MATLAB for financial modeling and analysis.
  name: MATLAB
- description: Rblpapi package for accessing Bloomberg data in R statistical computing.
  name: R
- description: Integration with order management and execution management systems.
  name: Trading Platforms
json_schemas:
- name: Bloomberg News Article
  property_count: 22
  slug: bloomberg-news-article
- name: Bloomberg Market Data
  property_count: 9
  slug: bloomberg-news-market-data
jsonld:
- class_count: 0
  name: Bloomberg News Context
  property_count: 10
  slug: bloomberg-news-context
layout: provider
modified: '2026-09-16'
name: Bloomberg News
nav: Providers
network: true
overview: 'Bloomberg News is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Business Intelligence, Financial Services, Market Data, and News.


  The Bloomberg News catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bloomberg News'' developer surface includes developer portal, documentation, support, engineering blog, and 24 more developer resources.'
plans:
- name: Bloomberg News Plans Pricing
  plan_count: 3
  slug: bloomberg-news-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Bloomberg News Rate Limits
  slug: bloomberg-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Bloomberg News — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: bloomberg-news-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    base: 35.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.08
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 38.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-news/bloomberg-news-2026-06-20T173445.png
security:
- kind: domain-security
  name: Bloomberg News Domain Security
  slug: bloomberg-news-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg News Vulnerability Disclosure
  slug: bloomberg-news-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-news
tags:
- Analytics
- Business Intelligence
- Financial Services
- Market Data
- News
use_cases:
- description: Build algorithmic trading strategies using real-time and historical market data feeds.
  name: Quantitative Trading
- description: Calculate portfolio risk metrics using Bloomberg's pricing and analytics data.
  name: Risk Management
- description: Automate financial research workflows with news, fundamental data, and analytics.
  name: Financial Research
- description: Generate regulatory compliance reports using reference data and pricing services.
  name: Regulatory Reporting
- description: Integrate Bloomberg data into portfolio management systems for real-time monitoring.
  name: Portfolio Management
website: https://bloomberg.com
---
