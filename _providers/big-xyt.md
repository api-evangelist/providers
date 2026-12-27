---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The core big xyt (xyt hub) API gives trading firms and exchanges programmatic access to normalised and raw tick data and analytics across 120+ venues without in-house tick data infrastructure. Publicl
  name: big xyt API
  slug: big-xyt-api
- description: API access to the Liquidity Cockpit, big xyt's dark and lit liquidity, market share, and market quality analytics for navigating fragmented equity market structure. Publicly named on the xythub.github
  name: Liquidity Cockpit API
  slug: liquidity-cockpit-api
- description: Execution analytics API spanning basic Transaction Cost Analysis - benchmarking trades and orders for best execution, compliance, and client reporting - through full API access to quantitative modelli
  name: TCA API
  slug: tca-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://xyt.one/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://xyt.one/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/big-xyt/security/big-xyt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/big-xyt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/big-xyt/authentication/big-xyt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/big-xyt-authentication.yml
- group: agent
  href: https://artifacts.apis.io/big-xyt/llms/big-xyt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/big-xyt-llms.txt
- group: start
  title: ''
  type: Login
  url: https://platform.xyt.one/
- group: company
  title: ''
  type: Website
  url: https://xyt.one/
- group: start
  title: ''
  type: Portal
  url: https://xythub.github.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.big-xyt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xythub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/big-xyt/
- group: company
  title: ''
  type: Blog
  url: https://xyt.one/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xyt.one/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://xythub.github.io/support.html
- group: other
  href: https://artifacts.apis.io/big-xyt/privacy/big-xyt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/big-xyt-privacy-policy.yml
created: '2026-07-21'
description: big xyt AG (now branded simply xyt, with big-xyt.com redirecting to xyt.one) is an independent, majority employee-owned market data analytics firm headquartered in Frankfurt am Main, Germany. It sells tick-data-driven market intelligence covering equities, ETFs, listed derivatives, FX, and fixed income across 120+ venues, processing 12bn+ messages per day with roughly ten years of history at nanosecond precision and market-by-order granularity. Products include the Liquidity Cockpit (market share and liquidity analytics), Transaction Cost Analysis against its SMART benchmark, pre-trade cost modeling, a Datashop of analysis-ready datasets and APIs, and an xyt AI natural-language query layer. Three API products are publicly named - the big xyt API, Liquidity Cockpit API, and TCA API - but their reference documentation sits behind a login at docs.big-xyt.com (HTTP 403 unauthenticated), and access is sales-gated via a book-a-demo motion with no self-serve signup, public pricing,
  or public OpenAPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/big-xyt.png
layout: provider
modified: '2026-10-06'
name: big xyt
nav: Providers
network: true
overview: 'big xyt is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Tick Data, Trading, and Analytics.


  big xyt''s developer surface includes engineering blog, authentication, developer portal, documentation, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.6
      score: 11.9
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/big-xyt/big-xyt-2026-07-22T202227.png
security:
- kind: authentication
  name: big xyt Authentication
  slug: big-xyt-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: big xyt Domain Security
  slug: big-xyt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: big-xyt
tags:
- Finance
- Market Data
- Tick Data
- Trading
- Analytics
- Stocks
- ETFs
- Transaction Cost Analysis
- Liquidity
- Order Book
website: https://xyt.one/
---
