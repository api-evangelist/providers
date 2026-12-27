---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Query reference data for the instruments, listings, and markets in the BMLL universe (equities, ETFs, futures, options), including availability by data type (LOB, listing/instrument/market-level metri
  name: BMLL Reference Data API
  slug: bmll-reference-data-api
- description: Daily time-series metrics and analytics derived from BMLL's harmonised Level 3 order book history, including classified trades, queried by instrument, listing, or market. Documented publicly through t
  name: BMLL Time-Series API
  slug: bmll-time-series-api
- description: 'Retrieve per-instrument market state and consolidated best bid and offer (CBBO) for listings on a given day, with an async poll-for-result request pattern. Documented publicly through the bmll Python '
  name: BMLL Market Data API
  slug: bmll-market-data-api
- description: 'Asynchronous dataset query API (initiate query, poll, download results as JSONL/Arrow into pandas or polars) over BMLL datasets, including a timeseries query endpoint. An OpenAPI definition exists at '
  name: BMLL APIv2 Query API
  slug: bmll-api-v2
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/bmll-technologies/security/bmll-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bmll-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bmlltech.com/
- group: start
  title: ''
  type: Portal
  url: https://data.bmlltech.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bmlltech.com/products/bmll-data-feed/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bmlltech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bmll
- group: company
  title: ''
  type: Blog
  url: https://www.bmlltech.com/knowledge-hub
- group: operate
  title: ''
  type: Support
  url: https://support.bmlltech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bmlltech.com/support-pages/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bmlltech.com/support-pages/terms
- group: auth
  title: ''
  type: Compliance
  url: https://www.bmlltech.com/news/our-news/bmll-awarded-iso-27001-certification
- group: build
  href: https://artifacts.apis.io/bmll-technologies/packages/bmll-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/bmll-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/bmll-technologies/packages/bmll-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/bmll-technologies-packages.yml
- group: auth
  href: https://artifacts.apis.io/bmll-technologies/authentication/bmll-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bmll-technologies-authentication.yml
- group: design
  href: https://artifacts.apis.io/bmll-technologies/conventions/bmll-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bmll-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/bmll-technologies/errors/bmll-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bmll-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bmll-technologies/conformance/bmll-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bmll-technologies-conformance.yml
- group: operate
  href: https://artifacts.apis.io/bmll-technologies/changelog/bmll-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bmll-technologies-changelog.yml
- group: build
  href: https://artifacts.apis.io/bmll-technologies/cli/bmll-technologies-cli.yml
  title: ''
  type: CLI
  url: cli/bmll-technologies-cli.yml
- group: design
  href: https://artifacts.apis.io/bmll-technologies/lifecycle/bmll-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bmll-technologies-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/bmll-technologies/llms/bmll-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bmll-technologies-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bmll-technologies/terms/bmll-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bmll-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bmll-technologies/privacy/bmll-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bmll-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bmll-technologies/compliance/bmll-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bmll-technologies-compliance.yml
- group: other
  href: https://artifacts.apis.io/bmll-technologies/eligibility/bmll-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bmll-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bmll-technologies/data-license/bmll-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bmll-technologies-data-license.yml
created: '2026-07-21'
description: BMLL is a London-based provider of harmonised historical Level 3, 2, and 1 order book data and analytics for capital markets, covering global equities, ETFs, futures, and options. Acquired by Nordic Capital in October 2025 (with Optiver as minority shareholder), BMLL sells its data through the BMLL Data Lab hosted Python environment, the BMLL Data Feed file product, and entitlement-gated REST APIs (Reference Data, Time-Series, Market Data, and an async query APIv2) documented publicly via the bmll Python SDK on PyPI, with delivery over API, S3, SFTP, and Snowflake. There is no self-serve signup - access is sales-led with key-pair credentials issued per account.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bmll-technologies.png
layout: provider
modified: '2026-07-22'
name: BMLL Technologies
nav: Providers
network: true
overview: 'BMLL Technologies is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Order Book, Stocks, and Trading.


  BMLL Technologies'' developer surface includes developer portal, documentation, engineering blog, support, authentication, changelog, CLI, and 19 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    base: 31.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bmll-technologies/bmll-technologies-2026-07-22T202240.png
security:
- kind: authentication
  name: BMLL Technologies Authentication
  slug: bmll-technologies-authentication
  summary_line: key-pair-jwt/bearer/apiKey · 3 schemes
- kind: domain-security
  name: BMLL Technologies Domain Security
  slug: bmll-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bmll-technologies
tags:
- Finance
- Market Data
- Order Book
- Stocks
- Trading
- Reference Data
- Historical Data
- Analytics
- ETFs
- Futures
- Options
website: https://bmlltech.com/
---
