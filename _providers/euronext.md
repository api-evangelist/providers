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
api_count: 5
apis:
- description: On-demand real-time, delayed, and reference market data over HTTP in JSON (REST) covering equities, fixed income, ETFs and funds, warrants and certificates, derivatives, commodities, and indices, with
  name: Euronext Web Services Market Data API
  slug: euronext-web-services-market-data-api
- description: End-of-day summary time series (open, high, low, close, last, volumes, turnover, capitalization) for indices and cash markets by ISIN and MIC, requested as JSON over HTTPS using POST only (GET unsuppo
  name: Euronext Web Services Historical Data API
  slug: euronext-web-services-historical-data-api
- description: Index-level data for Euronext indices delivered through the Euronext Web Services JSON API, documented in a dedicated public client-specification PDF. Access is contracted through Euronext Market Data
  name: Euronext Web Services Indices API
  slug: euronext-web-services-indices-api
- description: REST web services for the Saturn global reporting solution covering MiFID II transaction reporting, trade submission (NEW, AMEND, CANCEL), and commodities positions reporting in JSON, XML, and CSV. HT
  name: Euronext Saturn Reporting API
  slug: euronext-saturn-reporting-api
- description: Low-latency real-time market data feed for Euronext cash and derivatives markets delivered as UDP multicast messages in Simple Binary Encoding (SBE) with LZ4-compressed snapshots, plus an MDG Lite var
  name: Euronext Optiq Market Data Gateway (MDG)
  slug: euronext-optiq-market-data-gateway
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/euronext/hosts/euronext-hosts.yml
  title: ''
  type: Hosts
  url: hosts/euronext-hosts.yml
- group: build
  href: https://artifacts.apis.io/euronext/integrations/euronext-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/euronext-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/euronext/vendors/euronext-vendors.yml
  title: ''
  type: Vendors
  url: vendors/euronext-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.euronext.com/en/clearing/news
- group: start
  title: ''
  type: Login
  url: https://www.euronext.com/en/csd/oslo/login
- group: other
  title: ''
  type: Leadership
  url: https://www.euronext.com/en/csd/copenhagen/corporate-governance/management
- group: auth
  href: https://artifacts.apis.io/euronext/security/euronext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euronext-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/euronext/authentication/euronext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/euronext-authentication.yml
- group: design
  href: https://artifacts.apis.io/euronext/errors/euronext-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/euronext-problem-types.yml
- group: design
  href: https://artifacts.apis.io/euronext/conformance/euronext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/euronext-conformance.yml
- group: design
  href: https://artifacts.apis.io/euronext/lifecycle/euronext-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/euronext-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/euronext/conventions/euronext-conventions.yml
  title: ''
  type: Conventions
  url: conventions/euronext-conventions.yml
- group: operate
  href: https://artifacts.apis.io/euronext/changelog/euronext-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/euronext-changelog.yml
- group: start
  href: https://artifacts.apis.io/euronext/sandbox/euronext-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/euronext-sandbox.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.euronext.com/en/data/how-access-market-data
- group: company
  title: ''
  type: Website
  url: https://www.euronext.com/
- group: start
  title: ''
  type: Portal
  url: https://connect.euronext.com/
- group: docs
  title: ''
  type: Documentation
  url: https://connect.euronext.com/en/it-documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/euronext
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/euronext
- group: company
  title: ''
  type: Blog
  url: https://www.euronext.com/en/news
- group: operate
  title: ''
  type: Support
  url: https://www.euronext.com/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.euronext.com/en/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.euronext.com/en/privacy-statement
- group: commercial
  href: https://artifacts.apis.io/euronext/terms/euronext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/euronext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/euronext/privacy/euronext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/euronext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/euronext/eligibility/euronext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/euronext-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/euronext/ai-preferences/euronext-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/euronext-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/euronext/data-license/euronext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/euronext-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: API specifications are only available to authorized clients; public OpenAPI files return 404.
  evidence:
  - status: 404
    url: https://gateway.euronext.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-21'
description: Euronext N.V. is the leading pan-European exchange operator, running regulated cash and derivatives markets in Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo, and Paris, and owning Borsa Italiana and power exchange Nord Pool. Its market data arm sells real-time, delayed, historical, index, and reference data through the low-latency Optiq Market Data Gateway (UDP multicast SBE feed, also cloud-delivered), Optiq flat files, and the Euronext Web Services JSON API, alongside the Saturn REST API for MiFID II regulatory reporting. All access is sales-gated and entitlement-managed - client specifications are published as public PDFs but base URLs and tokens are issued only at onboarding, with no self-serve developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/euronext.png
layout: provider
modified: '2026-07-22'
name: Euronext
nav: Providers
network: true
overview: 'Euronext is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Stocks, Exchange, and Real-Time.


  Euronext''s developer surface includes authentication, changelog, sandbox, getting-started guide, developer portal, documentation, engineering blog, and 22 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 33.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/euronext/euronext-2026-07-22T202350.png
security:
- kind: authentication
  name: Euronext Authentication
  slug: euronext-authentication
  summary_line: apiKey/token/mutualTLS · 4 schemes
- kind: domain-security
  name: Euronext Domain Security
  slug: euronext-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: euronext
tags:
- Finance
- Market Data
- Stocks
- Exchange
- Real-Time
- Historical Data
- Indices
- Reference Data
- Derivatives
- Regulatory Reporting
website: https://www.euronext.com/
---
