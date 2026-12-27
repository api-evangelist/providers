---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'The institutional REST APIs on the Morgan Stanley API Platform let onboarded clients and third-party partners integrate Morgan Stanley data and services directly into their own systems and processes. '
  name: Morgan Stanley API Platform (REST)
  slug: api-platform-rest
- description: Alongside its REST APIs, the Morgan Stanley API Platform exposes streaming WebSocket APIs for onboarded institutional clients who need low-latency, event-driven data feeds rather than request/response
  name: Morgan Stanley API Platform (WebSocket Streaming)
  slug: api-platform-websocket
- description: E*TRADE from Morgan Stanley operates a genuinely public, self-service developer platform whose REST Accounts API gives an authenticated E*TRADE user's authorized application access to detailed account
  name: E*TRADE from Morgan Stanley - Accounts API
  slug: etrade-accounts
- description: The E*TRADE from Morgan Stanley Market Data API is the market-data module of the public E*TRADE V1 REST platform. It provides real-time and delayed equity and option quotes, option chains, and product
  name: E*TRADE from Morgan Stanley - Market Data API
  slug: etrade-market-data
- description: The E*TRADE from Morgan Stanley Order API is the trading module of the public E*TRADE V1 REST platform, letting an authorized application list an account's orders and preview, place, change, and cance
  name: E*TRADE from Morgan Stanley - Order API
  slug: etrade-orders
- description: The E*TRADE from Morgan Stanley Alerts API is the notifications module of the public E*TRADE V1 REST platform. It lets an authorized application list the alerts E*TRADE has generated for the authentic
  name: E*TRADE from Morgan Stanley - Alerts API
  slug: etrade-alerts
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/morgan-stanley/plans/morgan-stanley-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/morgan-stanley-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/morgan-stanley/rate-limits/morgan-stanley-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/morgan-stanley-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/morgan-stanley/finops/morgan-stanley-finops.yml
  title: ''
  type: FinOps
  url: finops/morgan-stanley-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.morganstanley.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.morganstanley.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.morganstanley.com/apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.morganstanley.com/terms
- group: build
  title: ''
  type: SampleCode
  url: https://github.com/morganstanley/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morganstanley
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/morgan-stanley
- group: company
  title: ''
  type: Blog
  url: https://morganstanley.github.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.etrade.com/getting-started
- group: auth
  href: https://artifacts.apis.io/morgan-stanley/security/morgan-stanley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morgan-stanley-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/morgan-stanley/security/morgan-stanley-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/morgan-stanley-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.morganstanley.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/morgan-stanley/authentication/morgan-stanley-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morgan-stanley-authentication.yml
- group: design
  href: https://artifacts.apis.io/morgan-stanley/conventions/morgan-stanley-conventions.yml
  title: ''
  type: Conventions
  url: conventions/morgan-stanley-conventions.yml
- group: design
  href: https://artifacts.apis.io/morgan-stanley/conventions/morgan-stanley-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/morgan-stanley-conventions.yml
- group: design
  href: https://artifacts.apis.io/morgan-stanley/errors/morgan-stanley-etrade-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/morgan-stanley-etrade-error-codes.yml
- group: start
  href: https://artifacts.apis.io/morgan-stanley/sandbox/morgan-stanley-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/morgan-stanley-sandbox.yml
- group: design
  href: https://artifacts.apis.io/morgan-stanley/lifecycle/morgan-stanley-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/morgan-stanley-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/morgan-stanley/conformance/morgan-stanley-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morgan-stanley-conformance.yml
- group: build
  href: https://artifacts.apis.io/morgan-stanley/packages/morgan-stanley-packages.yml
  title: ''
  type: Packages
  url: packages/morgan-stanley-packages.yml
- group: agent
  href: https://artifacts.apis.io/morgan-stanley/llms/morgan-stanley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morgan-stanley-llms.txt
- group: commercial
  href: https://artifacts.apis.io/morgan-stanley/terms/morgan-stanley-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/morgan-stanley-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/morgan-stanley/eligibility/morgan-stanley-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/morgan-stanley-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/morgan-stanley/ai-preferences/morgan-stanley-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/morgan-stanley-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/morgan-stanley/data-license/morgan-stanley-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/morgan-stanley-data-license.yml
created: '2025-03-01'
description: Morgan Stanley is a global financial services firm that offers a wide range of services to individuals, corporations, and governments. The firm is known for its investment banking and wealth management services, helping clients raise capital, make strategic acquisitions, and manage their assets. Morgan Stanley also provides services in areas such as asset management, trading, research, and risk management. Its public developer surface is split between an invitation-only institutional API Platform at developer.morganstanley.com (OAuth 2.0 with certificate-based token exchange, REST and WebSocket, built to the OpenAPI Specification) and the genuinely public E*TRADE from Morgan Stanley brokerage API at developer.etrade.com (OAuth 1.0a, REST, with a sandbox).
finops:
- has_sources: true
  method: generated
  name: Morgan Stanley Finops
  primary_unit: ''
  service_category: Financial Services
  slug: morgan-stanley-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/morgan-stanley.png
layout: provider
modified: '2026-07-23'
name: Morgan Stanley
nav: Providers
network: true
overview: 'Morgan Stanley is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment Banking, Wealth Management, Brokerage, and Market Data.


  Morgan Stanley''s developer surface includes documentation, engineering blog, getting-started guide, authentication, sandbox, and 23 more developer resources.'
plans:
- name: Morgan Stanley Plans Pricing
  plan_count: 2
  slug: morgan-stanley-plans-pricing
press:
- date: ''
  title: Launch of AI @ Morgan Stanley Debrief
  url: https://www.morganstanley.com/press-releases/ai-at-morgan-stanley-debrief-launch
- date: ''
  title: Morgan Stanley uses AI evals to shape the future of ...
  url: https://openai.com/index/morgan-stanley/
- date: ''
  title: 'Artificial Intelligence: Firmwide Team'
  url: https://www.morganstanley.com/about-us/technology/artificial-intelligence-firmwide-team
- date: ''
  title: Morgan Stanley Research Announces AskResearchGPT
  url: https://www.morganstanley.com/press-releases/morgan-stanley-research-announces-askresearchgpt
- date: ''
  title: Research
  url: https://www.morganstanley.com/what-we-do/research
random_paper: 17
rate_limits:
- limit_count: 2
  name: Morgan Stanley Rate Limits
  slug: morgan-stanley-rate-limits
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 20.6
      score: 31.1
      weight: 0.15
    base: 25.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/morgan-stanley/morgan-stanley-2026-06-20T185816.png
security:
- kind: authentication
  name: Morgan Stanley Authentication
  slug: morgan-stanley-authentication
  summary_line: oauth1/oauth2 · 2 schemes
- kind: domain-security
  name: Morgan Stanley Domain Security
  slug: morgan-stanley-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Morgan Stanley Vulnerability Disclosure
  slug: morgan-stanley-vulnerability-disclosure
  summary_line: no policy recorded
slug: morgan-stanley
tags:
- Finance
- Investment Banking
- Wealth Management
- Brokerage
- Market Data
- Trading
- Fortune 100
- United States
website: https://www.morganstanley.com/
---
