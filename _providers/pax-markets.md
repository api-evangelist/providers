---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: PAX Markets Agentic Access
  operation_count: 58
  slug: pax-markets-agentic-access
  summary_line: 58 operations · 17 acting · 1 human-in-the-loop
api_count: 7
apis:
- description: WebSocket channels for real-time market data (order book snapshots and every book event, public) and user data (status updates for your orders and λ programs, authenticated), with keep-alive, subscrip
  name: PAX Markets WebSocket API
  slug: pax-markets-websocket-api
- baseURL: https://api.pax.markets
  baseurl_source: declared
  description: The AccountService API from PAX Markets, for accountservice.
  name: PAX Markets Account Service API
  slug: pax-markets-accountservice-api
- baseURL: https://api.pax.markets
  baseurl_source: declared
  description: The CompatibilityOrderService API from PAX Markets, for compatibilityorderservice.
  name: PAX Markets Compatibility Order Service API
  slug: pax-markets-compatibilityorderservice-api
- baseURL: https://api.pax.markets
  baseurl_source: declared
  description: The lambda API from PAX Markets, for lambda.
  name: PAX Markets Lambda API
  slug: pax-markets-lambda-api
- baseURL: https://api.pax.markets
  baseurl_source: declared
  description: The MoneyService API from PAX Markets, for moneyservice.
  name: PAX Markets Money Service API
  slug: pax-markets-moneyservice-api
- baseURL: https://api.pax.markets
  baseurl_source: declared
  description: The OrderService API from PAX Markets, for orderservice.
  name: PAX Markets Order Service API
  slug: pax-markets-orderservice-api
- baseURL: https://api.pax.markets
  baseurl_source: declared
  description: The Metadata Service API from PAX Markets, for metadata service.
  name: PAX Markets Metadata Service API
  slug: pax-markets-metadata-service-api
artifact_total: 25
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pax.markets{path}&quot;
- group: build
  href: https://artifacts.apis.io/pax-markets/integrations/pax-markets-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pax-markets-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/pax-markets/agentic-access/pax-markets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pax-markets-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pax-markets/rate-limits/pax-markets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pax-markets-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pax-markets/plans/pax-markets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pax-markets-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/rules/pax-markets-rules.yml
  title: ''
  type: Spectral
  url: rules/pax-markets-rules.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/json-ld/pax-markets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pax-markets-context.jsonld
- group: design
  href: https://artifacts.apis.io/pax-markets/vocabulary/pax-markets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pax-markets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pax-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/data-model/pax-markets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pax-markets-data-model.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/conventions/pax-markets-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pax-markets-conventions.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/conventions/pax-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pax-markets-conventions.yml
- group: start
  href: https://artifacts.apis.io/pax-markets/sandbox/pax-markets-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pax-markets-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pax-markets/security/pax-markets-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pax-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pax-markets/authentication/pax-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pax-markets-authentication.yml
- group: operate
  href: https://artifacts.apis.io/pax-markets/lifecycle/pax-markets-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pax-markets-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/lifecycle/pax-markets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pax-markets-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/errors/pax-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pax-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pax-markets/conformance/pax-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pax-markets-conformance.yml
- group: other
  href: https://artifacts.apis.io/pax-markets/overlays/pax-markets-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pax-markets-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pax-markets/llms/pax-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pax-markets-llms.txt
- group: auth
  href: https://artifacts.apis.io/pax-markets/well-known/pax-markets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pax-markets-security.txt
- group: auth
  href: https://artifacts.apis.io/pax-markets/well-known/pax-markets-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pax-markets-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/pax-markets/well-known/pax-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pax-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/pax-markets/hosts/pax-markets-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pax-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/pax-markets/vendors/pax-markets-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pax-markets-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pax-markets/security/pax-markets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pax-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pax-markets/security/pax-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pax-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pax.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pax.markets/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pax.markets/api-reference/rest/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pax.markets/sandbox/
- group: company
  title: ''
  type: Blog
  url: https://pax.markets/blog/
- group: operate
  title: ''
  type: Support
  url: https://app.pax.markets/support
- group: start
  title: ''
  type: Login
  url: https://app.pax.markets/login
- group: start
  title: ''
  type: SignUp
  url: https://app.pax.markets/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pax.markets/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pax.markets/legal/privacy/
- group: other
  title: ''
  type: Leadership
  url: https://pax.markets/team/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pax.markets/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.pax.markets/trading/fee-structure/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.pax.markets/llms.txt
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pax.markets/legal/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pax.markets/legal/privacy/
- group: other
  title: ''
  type: AgeAssurance
  url: https://pax.markets/legal/privacy/
created: '2026-12-23'
description: PAX Markets (PAX Markets Technology, LLC) runs a crypto spot exchange whose matching engine runs on a single chip, offering co-located on-chip trading, nanosecond market data, zero-fee free-tier orders with cash-back rebates, and opt-in lambda (λ) programs that pair a predicate with an order evaluated beside the matching engine. Developers integrate through a signed REST API (orders, λ programs, accounts, exchange metadata, deposits, withdrawals and conversions), a Binance-compatible order API, and WebSocket market-data and user-data streams, with a full sandbox at api-sandbox.pax.markets. Regulated custodial services are provided by 1Money USA, Inc. Backed by Y Combinator.
image: https://pax.markets/images/card/og-chip.jpg
json_schemas:
- name: Lambda
  property_count: 7
  slug: pax-markets-lambda
- name: paxmetadata_apiGetExchangeInfoResponse
  property_count: 3
  slug: pax-markets-paxmetadata-api-get-exchange-info-response
- name: paxmoneyCreateConversionQuoteResponse
  property_count: 6
  slug: pax-markets-paxmoney-create-conversion-quote-response
- name: paxorder_apiCancelLiquidityOrderRequest
  property_count: 6
  slug: pax-markets-paxorder-api-cancel-liquidity-order-request
- name: paxorder_apiGetOrderResponse
  property_count: 16
  slug: pax-markets-paxorder-api-get-order-response
- name: paxorder_apiSubmitOrderRequest
  property_count: 3
  slug: pax-markets-paxorder-api-submit-order-request
jsonld:
- class_count: 120
  name: Pax Markets Context
  property_count: 155
  slug: pax-markets-context
layout: provider
modified: '2026-12-23'
name: PAX Markets
nav: Providers
network: true
overview: 'PAX Markets publishes 7 API contracts indexed on the [APIs.io](https://apis.io/) network, including Account Service API, Compatibility Order Service API, Lambda API, and 4 more. Tagged areas include Company, Cryptocurrency, Trading, Exchange, and Market Data.


  The PAX Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PAX Markets'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 38 more developer resources.'
plans:
- name: PAX Markets Plans Pricing
  plan_count: 2
  slug: pax-markets-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: PAX Markets Rate Limits
  slug: pax-markets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PAX Markets API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 4
  slug: pax-markets-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 20.6
      score: 47.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.88
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 64.5
    discoverability: 91.1
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PAX Markets Authentication
  slug: pax-markets-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PAX Markets Domain Security
  slug: pax-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PAX Markets Vulnerability Disclosure
  slug: pax-markets-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: pax-markets-manage-api-keys
  slug: pax-markets-manage-api-keys
  url: https://artifacts.apis.io/pax-markets/skills/pax-markets-manage-api-keys.md
- name: pax-markets-submit-and-track-lambda
  slug: pax-markets-submit-and-track-lambda
  url: https://artifacts.apis.io/pax-markets/skills/pax-markets-submit-and-track-lambda.md
- name: pax-markets-submit-and-track-order
  slug: pax-markets-submit-and-track-order
  url: https://artifacts.apis.io/pax-markets/skills/pax-markets-submit-and-track-order.md
- name: pax-markets-submit-crypto-withdrawal
  slug: pax-markets-submit-crypto-withdrawal
  url: https://artifacts.apis.io/pax-markets/skills/pax-markets-submit-crypto-withdrawal.md
slug: pax-markets
tags:
- Company
- Cryptocurrency
- Trading
- Exchange
- Market Data
- WebSocket
- Fintech
- Low Latency
website: https://pax.markets/
---
