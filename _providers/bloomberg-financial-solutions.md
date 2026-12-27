---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - finops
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Core Bloomberg API providing real-time and reference data access for financial applications across trading, risk, analytics, and compliance workflows.
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- description: Bloomberg's portfolio risk and analytics solution providing attribution, risk factor analysis, stress testing, and regulatory reporting for asset managers and institutional investors.
  name: Bloomberg PORT (Portfolio Risk and Analytics)
  slug: port-api
- description: Bloomberg's order and portfolio management system for asset managers supporting the full investment lifecycle from order creation through compliance and settlement.
  name: Bloomberg AIM (Asset and Investment Manager)
  slug: aim-api
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-financial-solutions/well-known/bloomberg-financial-solutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-financial-solutions-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-financial-solutions/well-known/bloomberg-financial-solutions-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-financial-solutions-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-financial-solutions/well-known/bloomberg-financial-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-financial-solutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-financial-solutions/hosts/bloomberg-financial-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-financial-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-financial-solutions/vendors/bloomberg-financial-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-financial-solutions-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-financial-solutions/packages/bloomberg-financial-solutions-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-financial-solutions-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-financial-solutions/packages/bloomberg-financial-solutions-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-financial-solutions-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-financial-solutions/security/bloomberg-financial-solutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-financial-solutions-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-financial-solutions/finops/bloomberg-financial-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-financial-solutions-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-financial-solutions/security/bloomberg-financial-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-financial-solutions-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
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
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-financial-solutions/terms/bloomberg-financial-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-financial-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-financial-solutions/eligibility/bloomberg-financial-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-financial-solutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-financial-solutions/ai-preferences/bloomberg-financial-solutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-financial-solutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-financial-solutions/data-license/bloomberg-financial-solutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-financial-solutions-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: BLPAPI is a terminal/B-PIPE session protocol documented publicly only at bloomberg.github.io/blpapi-docs, while developer.bloomberg.com shows only a Log In link and the www.bloomberg.com/professional product pages refuse anonymous fetches; no HTTP contract is published.
  evidence:
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 403
    url: https://www.bloomberg.com/mcp
  - status: 403
    url: https://developer.bloomberg.com/api/mcp
  - status: 403
    url: https://bloomberg.com/mcp
  - status: 403
    url: https://bloomberg.com
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 403
    url: https://www.bloomberg.com/professional/
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg Financial Solutions encompasses the full suite of Bloomberg financial data, analytics, and technology products designed to support front, middle, and back office workflows across asset management, banking, insurance, and corporate treasury. Solutions include market data, risk analytics, portfolio management, trading, compliance, and regulatory reporting capabilities.
features:
- description: Real-time and historical market data across equities, fixed income, FX, and commodities.
  name: Market Data
- description: Portfolio risk, attribution, and performance analytics.
  name: Portfolio Analytics
- description: End-to-end order management and execution workflow.
  name: Order Management
- description: Pre- and post-trade compliance monitoring and reporting.
  name: Compliance
- description: Regulatory data and reporting for MiFID II, EMIR, and other frameworks.
  name: Regulatory Reporting
finops:
- has_sources: false
  method: generated
  name: Bloomberg Financial Solutions Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-financial-solutions-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-financial-solutions.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Financial Solutions
nav: Providers
network: true
overview: 'Bloomberg Financial Solutions is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Solutions, Market Data, Analytics, Trading, and Risk Management.


  Bloomberg Financial Solutions'' developer surface includes developer portal, documentation, support, and 21 more developer resources.'
plans:
- name: Bloomberg Financial Solutions Plans Pricing
  plan_count: 0
  slug: bloomberg-financial-solutions-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Bloomberg Financial Solutions Rate Limits
  slug: bloomberg-financial-solutions-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.6
      score: 31.2
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 22.3
  provenance: null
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
screenshot: https://apis.io/screenshots/bloomberg-financial-solutions/bloomberg-financial-solutions-2026-06-20T173430.png
security:
- kind: domain-security
  name: Bloomberg Financial Solutions Domain Security
  slug: bloomberg-financial-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Financial Solutions Vulnerability Disclosure
  slug: bloomberg-financial-solutions-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-financial-solutions
tags:
- Financial Solutions
- Market Data
- Analytics
- Trading
- Risk Management
- Bloomberg
use_cases:
- description: Full-service data and analytics for portfolio management and investment operations.
  name: Asset Management
- description: Market data and analytics for capital markets, M&A, and advisory.
  name: Investment Banking
- description: Cross-asset risk analytics for trading and investment portfolios.
  name: Risk Management
- description: FX, fixed income, and liquidity management solutions for corporates.
  name: Corporate Treasury
website: https://bloomberg.com
---
