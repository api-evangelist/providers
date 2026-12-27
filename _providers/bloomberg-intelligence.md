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
- description: The core Bloomberg API providing real-time market data, reference data, historical data, and intraday tick data. SDKs available for C++, Java, Python, C#/.NET, and Perl. Connects to Bloomberg Terminal
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- description: A powerful query language for requesting Bloomberg data with flexible filtering, aggregation, and calculation capabilities. Enables custom data requests beyond standard API fields.
  name: Bloomberg Query Language (BQL)
  slug: bql
- description: Enterprise data delivery platform providing bulk financial data via SFTP and SOAP API. Supports requesting reference data, pricing data, corporate actions, and derived data for specified securities an
  name: Bloomberg Data License API
  slug: data-license
- description: High-performance server-side API for distributing Bloomberg data within enterprise environments. Supports B-PIPE for managed data distribution with authentication, authorization, and entitlement manag
  name: Bloomberg Server API (SAPI)
  slug: server-api
- description: Access to Bloomberg Intelligence research reports, analyst insights, industry analysis, and company research across equities, credit, government, and ESG.
  name: Bloomberg Intelligence Research API
  slug: research-api
artifact_total: 33
common:
- group: design
  href: https://artifacts.apis.io/bloomberg-intelligence/rules/bloomberg-intelligence-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-intelligence-spectral-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-intelligence/well-known/bloomberg-intelligence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-intelligence-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-intelligence/well-known/bloomberg-intelligence-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-intelligence-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-intelligence/well-known/bloomberg-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-intelligence-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-intelligence/hosts/bloomberg-intelligence-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bloomberg-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-intelligence/vendors/bloomberg-intelligence-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bloomberg-intelligence-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-intelligence/packages/bloomberg-intelligence-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-intelligence-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-intelligence/security/bloomberg-intelligence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-intelligence-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-intelligence/plans/bloomberg-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-intelligence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-intelligence/rate-limits/bloomberg-intelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-intelligence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-intelligence/finops/bloomberg-intelligence-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-intelligence-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bloomberg/blpapi-node/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bloomberg/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bloomberg/.github/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/bloomberg-intelligence/security/bloomberg-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-intelligence-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/bloomberg-intelligence
- group: start
  title: ''
  type: Portal
  url: https://developer.bloomberg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/support/api-library/
- group: start
  title: ''
  type: GettingStarted
  url: https://bloomberg.github.io/blpapi-docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: build
  title: Python SDK (blpapi)
  type: SDKs
  url: https://pypi.org/project/blpapi/
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://www.npmjs.com/package/blpapi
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
  href: https://artifacts.apis.io/bloomberg-intelligence/terms/bloomberg-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-intelligence/eligibility/bloomberg-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-intelligence/ai-preferences/bloomberg-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-intelligence/data-license/bloomberg-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-intelligence-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: Bloomberg Intelligence has no API of its own; its content is reached only through the parent's entitled BLPAPI/B-PIPE/Data License products, developer.bloomberg.com renders only a login link, and the www.bloomberg.com product pages answer our browser with a "Are you a robot?" 403.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 403
    url: https://api.bloomberg.com/intelligence
  - status: 403
    url: https://www.bloomberg.com/professional/solution/bloomberg-intelligence/
  - status: 200
    url: https://bloomberg.github.io/blpapi-docs/
  reason: sales-gate
  state: gated
created: '2024-01-01'
description: Bloomberg Intelligence provides research, data, and analytics on companies, industries, credit, government, litigation, and ESG. The Bloomberg developer platform offers BLPAPI (Bloomberg Open API) for real-time and reference data, BQL (Bloomberg Query Language) for flexible data queries, Data License for enterprise data delivery, and Server API / B-PIPE for high-performance data distribution.
features:
- description: Streaming real-time prices, quotes, and market activity across global markets.
  name: Real-Time Market Data
- description: Static and semi-static security attributes, corporate actions, and fundamentals.
  name: Reference Data
- description: End-of-day and intraday historical pricing, volume, and analytics data.
  name: Historical Data
- description: Tick-by-tick trade and quote data for detailed market microstructure analysis.
  name: Intraday Tick Data
- description: Flexible query language for custom data requests with filtering and aggregation.
  name: Bloomberg Query Language (BQL)
- description: Bulk enterprise data delivery via SFTP and SOAP for reference data, pricing, and analytics.
  name: Data License
- description: Managed high-performance data distribution with entitlement management for enterprise.
  name: B-PIPE Data Distribution
- description: Analyst research reports, industry analysis, and ESG insights from Bloomberg Intelligence.
  name: Intelligence Research
- description: Official SDKs for Python, Java, C++, C#/.NET, Node.js, and Perl.
  name: Multi-Language SDKs
- description: Authentication, authorization, and permissioning for enterprise data distribution.
  name: Enterprise Authentication
finops:
- has_sources: false
  method: generated
  name: Bloomberg Intelligence Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-intelligence-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-intelligence.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Intelligence
nav: Providers
network: true
overview: 'Bloomberg Intelligence is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company Analysis, Credit Research, ESG Data, Financial Data, and Financial Research.


  The Bloomberg Intelligence catalog on APIs.io includes 1 Spectral governance ruleset.


  Bloomberg Intelligence''s developer surface includes developer portal, documentation, getting-started guide, support, and 28 more developer resources.'
plans:
- name: Bloomberg Intelligence Plans Pricing
  plan_count: 3
  slug: bloomberg-intelligence-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Bloomberg Intelligence Rate Limits
  slug: bloomberg-intelligence-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 17
  extends: []
  name: Bloomberg Intelligence API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: bloomberg-intelligence-spectral-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.6
      score: 31.2
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 28.0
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
screenshot: https://apis.io/screenshots/bloomberg-intelligence/bloomberg-intelligence-2026-06-20T173440.png
security:
- kind: domain-security
  name: Bloomberg Intelligence Domain Security
  slug: bloomberg-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Intelligence Vulnerability Disclosure
  slug: bloomberg-intelligence-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-intelligence
solutions:
- description: Professional terminal with integrated BLPAPI for desktop application development.
  name: Bloomberg Terminal
- description: Server API and B-PIPE for enterprise-wide data distribution.
  name: Bloomberg Enterprise
- description: Bulk data delivery platform for enterprise data management.
  name: Bloomberg Data License
- description: Research and analysis platform with proprietary data and expert insights.
  name: Bloomberg Intelligence
tags:
- Company Analysis
- Credit Research
- ESG Data
- Financial Data
- Financial Research
- Market Data
- Market Intelligence
use_cases:
- description: Feed real-time market data into trading and execution management systems.
  name: Trading Systems
- description: Source pricing and reference data for portfolio risk calculations.
  name: Risk Management
- description: Access historical data and BQL for quantitative analysis and backtesting.
  name: Quantitative Research
- description: Retrieve security attributes and pricing for portfolio valuation and attribution.
  name: Portfolio Analytics
- description: Source reference data for regulatory reporting and compliance.
  name: Compliance and Reporting
- description: Bulk load financial data via Data License for enterprise data warehouses.
  name: Data Warehousing
- description: Access Bloomberg Intelligence ESG scores and research for sustainable investing.
  name: ESG Analysis
- description: Access credit analysis, ratings data, and fixed income research.
  name: Credit Research
website: https://bloomberg.com
---
