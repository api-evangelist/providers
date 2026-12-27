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
api_count: 6
apis:
- description: The Bloomberg Open API (BLPAPI) enables programmatic access to Bloomberg Terminal data from applications running on the same machine or connecting via Bloomberg's network. Provides real-time data subs
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- description: Extends Bloomberg Terminal functionality into Microsoft Excel with BDP, BDH, BDS, and BQL formula functions for retrieving real-time, historical, and reference data directly in spreadsheet cells.
  name: Bloomberg Excel Add-in
  slug: bloomberg-excel-addin
- description: Secure messaging platform built into the Bloomberg Terminal enabling real-time communication between financial professionals globally, with compliance archiving and monitoring capabilities.
  name: Bloomberg IB (Instant Bloomberg)
  slug: bloomberg-ib
- description: Electronic trading and order management system integrated in the Bloomberg Terminal for routing orders to brokers across equities, fixed income, FX, and derivatives with FIX connectivity and algorithm
  name: Bloomberg EMSX
  slug: bloomberg-emsx
- description: Remote access service extending Bloomberg Terminal functionality to any internet-connected device. Provides authentication and secure remote access to Terminal data, analytics, and messaging.
  name: Bloomberg Anywhere
  slug: bloomberg-anywhere
- description: Customizable Bloomberg Terminal display consisting of smaller panels for monitoring multiple securities, markets, and data streams simultaneously. Supports custom configurations for different workflow
  name: Bloomberg Launchpad
  slug: bloomberg-launchpad
artifact_total: 27
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-terminal/well-known/bloomberg-terminal-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-terminal-www-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-terminal/well-known/bloomberg-terminal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-terminal-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-terminal/well-known/bloomberg-terminal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-terminal-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-terminal/hosts/bloomberg-terminal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-terminal-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-terminal/vendors/bloomberg-terminal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-terminal-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-terminal/packages/bloomberg-terminal-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-terminal-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-terminal/security/bloomberg-terminal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-terminal-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-terminal/plans/bloomberg-terminal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-terminal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-terminal/rate-limits/bloomberg-terminal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-terminal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-terminal/finops/bloomberg-terminal-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-terminal-finops.yml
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
  href: https://artifacts.apis.io/bloomberg-terminal/security/bloomberg-terminal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-terminal-domain-security.yml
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
  href: https://artifacts.apis.io/bloomberg-terminal/terms/bloomberg-terminal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-terminal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-terminal/eligibility/bloomberg-terminal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-terminal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-terminal/ai-preferences/bloomberg-terminal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-terminal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-terminal/data-license/bloomberg-terminal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-terminal-data-license.yml
created: '2024-01-01'
description: The Bloomberg Terminal (Bloomberg Professional Service) is the flagship product of Bloomberg LP, providing financial professionals with real-time market data, news, analytics, trading capabilities, and secure messaging through a unified workstation. The Terminal connects over 325,000 subscribers globally and is the standard infrastructure for financial markets professionals. Developers can access Terminal data programmatically via the Bloomberg Open API (BLPAPI).
features:
- description: Streaming real-time prices and quotes across global markets.
  name: Real-Time Market Data
- description: Security attributes, identifiers, corporate actions, and fundamentals.
  name: Reference Data
- description: End-of-day and intraday historical data for all asset classes.
  name: Historical Data
- description: Bond pricing, yield calculations, risk analytics, and scenario analysis.
  name: Fixed Income Analytics
- description: Equity valuation, relative value, and quantitative screening tools.
  name: Equity Analytics
- description: Bloomberg News, analyst research, and Bloomberg Intelligence.
  name: News and Research
- description: Compliant secure messaging for the Bloomberg professional network.
  name: IB Messaging
- description: EMSX for order routing and execution across asset classes.
  name: Electronic Trading
- description: BDP, BDH, BDS formulas for Excel integration.
  name: Bloomberg Excel Add-in
- description: Mobile and remote access to Terminal capabilities.
  name: Bloomberg Anywhere
finops:
- has_sources: false
  method: generated
  name: Bloomberg Terminal Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-terminal-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-terminal.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Terminal
nav: Providers
network: true
overview: 'Bloomberg Terminal is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Terminal, Bloomberg Professional Service, Market Data, Financial Workstation, and Trading.


  Bloomberg Terminal''s developer surface includes developer portal, documentation, support, and 25 more developer resources.'
plans:
- name: Bloomberg Terminal Plans Pricing
  plan_count: 3
  slug: bloomberg-terminal-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Bloomberg Terminal Rate Limits
  slug: bloomberg-terminal-rate-limits
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 20.6
      score: 32.0
      weight: 0.15
    base: 25.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 27.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-terminal/bloomberg-terminal-2026-06-20T173517.png
security:
- kind: domain-security
  name: Bloomberg Terminal Domain Security
  slug: bloomberg-terminal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Terminal Vulnerability Disclosure
  slug: bloomberg-terminal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-terminal
tags:
- Terminal
- Bloomberg Professional Service
- Market Data
- Financial Workstation
- Trading
- Analytics
- Bloomberg
use_cases:
- description: Track real-time price movements and market events across global markets.
  name: Market Monitoring
- description: Analyze bonds using Bloomberg's fixed income analytics functions.
  name: Fixed Income Research
- description: Screen, analyze, and value equities using Terminal data and functions.
  name: Equity Research
- description: Monitor FX rates and execute currency trades through EMSX.
  name: FX Trading
- description: Manage and analyze investment portfolios with Bloomberg data.
  name: Portfolio Management
- description: Build quantitative models and strategies using BLPAPI data access.
  name: Quantitative Development
website: https://bloomberg.com
---
