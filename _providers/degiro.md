---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: DEGIRO Agentic Access
  operation_count: 17
  slug: degiro-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 1
apis:
- description: Endpoint suite for discovering tradable financial instruments on the DEGIRO platform. Supports full-text search across stocks, ETFs, bonds, options, futures, warrants, leveraged products, and investme
  name: DEGIRO Product Search API
  slug: degiro-product-search-api-2
- description: Real-time market data streaming service providing live ticker subscriptions for price, volume, bid/ask, and OHLC metrics across tradable instruments. Supports chart data retrieval with multiple time r
  name: DEGIRO Quotecast API
  slug: degiro-quotecast-api
- description: Account reporting endpoint providing downloadable financial statements and transaction records in multiple formats including CSV, HTML, PDF, and XLS. Supports account reports, transaction history expo
  name: DEGIRO Reporting API
  slug: degiro-reporting-api-2
- description: Company intelligence endpoints providing news feeds, company profiles, financial ratios, income statements, balance sheets, analyst estimates, and corporate event agendas (earnings, dividends, IPOs, s
  name: DEGIRO News and Company Intelligence API
  slug: degiro-news-and-company-intelligence-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The config API from DEGIRO — 1 operation(s) for config.
  name: DEGIRO Config API
  slug: degiro-config-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The login API from DEGIRO — 1 operation(s) for login.
  name: DEGIRO Login API
  slug: degiro-login-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The pa API from DEGIRO — 3 operation(s) for pa.
  name: DEGIRO Pa API
  slug: degiro-pa-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The product-search API from DEGIRO — 1 operation(s) for product-search.
  name: DEGIRO Product Search API
  slug: degiro-product-search-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The reporting API from DEGIRO — 2 operation(s) for reporting.
  name: DEGIRO Reporting API
  slug: degiro-reporting-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The settings API from DEGIRO — 4 operation(s) for settings.
  name: DEGIRO Settings API
  slug: degiro-settings-api
- baseURL: https://trader.degiro.nl
  baseurl_source: declared
  description: The trading API from DEGIRO — 4 operation(s) for trading.
  name: DEGIRO Trading API
  slug: degiro-trading-api
artifact_total: 46
collections:
- collection_type: open
  name: Unofficial Degiro config API
  slug: open-degiro-config-api
- collection_type: open
  name: Unofficial Degiro config login API
  slug: open-degiro-login-api
- collection_type: open
  name: Unofficial Degiro config pa API
  slug: open-degiro-pa-api
- collection_type: open
  name: Unofficial Degiro config product-search API
  slug: open-degiro-product-search-api
- collection_type: open
  name: Unofficial Degiro config reporting API
  slug: open-degiro-reporting-api
- collection_type: open
  name: Unofficial Degiro config settings API
  slug: open-degiro-settings-api
- collection_type: open
  name: Unofficial Degiro config trading API
  slug: open-degiro-trading-api
common:
- group: design
  href: https://artifacts.apis.io/degiro/rules/degiro-rules.yml
  title: ''
  type: Spectral
  url: rules/degiro-rules.yml
- group: design
  href: https://artifacts.apis.io/degiro/rules/degiro-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/degiro-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/degiro/json-ld/degiro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/degiro-context.jsonld
- group: design
  href: https://artifacts.apis.io/degiro/vocabulary/degiro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/degiro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/degiro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/degiro/data-model/degiro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/degiro-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.flatexdegiro.com/security
- group: design
  href: https://artifacts.apis.io/degiro/conformance/degiro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/degiro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/degiro/well-known/degiro-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/degiro-www-security.txt
- group: auth
  href: https://artifacts.apis.io/degiro/well-known/degiro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/degiro-security.txt
- group: agent
  href: https://artifacts.apis.io/degiro/well-known/degiro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/degiro-well-known.yml
- group: other
  href: https://artifacts.apis.io/degiro/hosts/degiro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/degiro-hosts.yml
- group: auth
  href: https://artifacts.apis.io/degiro/security/degiro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/degiro-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/degiro/capabilities/degiro-capability-edges.yml
  title: DEGIRO Business Capability Map
  type: CapabilityMap
  url: capabilities/degiro-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/degiro/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/degiro/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/degiro/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/degiro/agentic-access/degiro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/degiro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/degiro/security/degiro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/degiro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/degiro/authentication/degiro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/degiro-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/degiro
- group: company
  title: ''
  type: Website
  url: https://www.degiro.eu
- group: operate
  title: ''
  type: Support
  url: https://www.degiro.eu/contact
- group: start
  title: ''
  type: Login
  url: https://trader.degiro.nl/login
coverage:
  checked: '2026-12-08'
  detail: All probed API hosts returned empty or error responses and no documentation host is known.
  evidence:
  - status: 0
    url: https://api.degiro.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-06-13'
description: DEGIRO is a European discount brokerage platform providing low-cost trading across stocks, ETFs, bonds, options, futures, warrants, and investment funds. While DEGIRO does not publish an official public API, their trading platform exposes REST-style HTTP endpoints used by the web and mobile trading applications. These unofficial endpoints support session-based authentication, portfolio management, order execution, real-time and historical market data, product search, account reporting, and company intelligence. The platform serves retail investors across Europe with among the lowest trading commissions on the continent.
examples:
- key_count: 5
  name: DEGIRO Login Example
  slug: degiro-login-example
- key_count: 5
  name: DEGIRO Place Order Example
  slug: degiro-place-order-example
- key_count: 5
  name: DEGIRO Portfolio Example
  slug: degiro-portfolio-example
- key_count: 5
  name: DEGIRO Product Search Example
  slug: degiro-product-search-example
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/degiro.png
json_schemas:
- name: CheckOrderResponse
  property_count: 1
  slug: degiro-check-order-response
- name: ClientResponse
  property_count: 1
  slug: degiro-client-response
- name: ConfigResponse
  property_count: 1
  slug: degiro-config-response
- name: LoginRequest
  property_count: 5
  slug: degiro-login-request
- name: LoginResponse
  property_count: 6
  slug: degiro-login-response
- name: DEGIRO Login
  property_count: 5
  slug: degiro-login
- name: OrderRequest
  property_count: 6
  slug: degiro-order-request
- name: OrderResponse
  property_count: 1
  slug: degiro-order-response
- name: DEGIRO Order
  property_count: 7
  slug: degiro-order
- name: DEGIRO Portfolio Position
  property_count: 9
  slug: degiro-portfolio
- name: DEGIRO Product
  property_count: 12
  slug: degiro-product
- name: DEGIRO Session
  property_count: 6
  slug: degiro-session
- name: UpdateResponse
  property_count: 5
  slug: degiro-update-response
jsonld:
- class_count: 0
  name: Degiro Context
  property_count: 6
  slug: degiro-context
layout: provider
modified: '2026-06-13'
name: DEGIRO
nav: Providers
network: true
overview: 'DEGIRO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Config API, Login API, Pa API, and 8 more. Tagged areas include Trading, Brokerage, Stocks, ETFs, and Portfolio.


  The DEGIRO catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  DEGIRO''s developer surface includes authentication, support, and 22 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 34
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DEGIRO — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: degiro-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: DEGIRO API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: degiro-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.6
      score: 28.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.86
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 54.6
    developer_ergonomics: 27.3
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/degiro/degiro-2026-08-17T080852.png
security:
- kind: authentication
  name: DEGIRO Authentication
  slug: degiro-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DEGIRO Domain Security
  slug: degiro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DEGIRO Vulnerability Disclosure
  slug: degiro-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: degiro-place-order
  slug: degiro-place-order
  url: https://artifacts.apis.io/degiro/skills/degiro-place-order.md
slug: degiro
tags:
- Trading
- Brokerage
- Stocks
- ETFs
- Portfolio
- Market Data
- Finance
- Investing
- Financial Services
website: https://www.degiro.eu
---
