---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.airchn.org
  baseurl_source: declared
  description: RESTful JSON API at api.airchn.org for ACD Pay merchant payments (create orders, quotes, settlement, order status, HMAC-SHA256 signed webhooks, rebate and spread settings, webshop account and transact
  name: ACC Open Platform API
  slug: airchn-org-api
- description: A2A agent endpoint advertised in the agent card ACC AirSpace serves at airchn.org/.well-known/agent-card.json, with skills for cross-platform review collaboration, merchant-consumer matching, AI conte
  name: ACC Guardian A2A Agent
  slug: acc-guardian-a2a
artifact_total: 17
asyncapis:
- description: ''
  name: Airchn Org Webhooks
  slug: airchn-org-webhooks
common:
- group: design
  href: https://artifacts.apis.io/airchn-org/asyncapi/airchn-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airchn-org-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/airchn-org/rate-limits/airchn-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airchn-org-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/rules/airchn-org-rules.yml
  title: ''
  type: Spectral
  url: rules/airchn-org-rules.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/json-ld/airchn-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airchn-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/airchn-org/vocabulary/airchn-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airchn-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/airchn-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/data-model/airchn-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airchn-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/components/airchn-org-components.yml
  title: ''
  type: Components
  url: components/airchn-org-components.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/conventions/airchn-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/airchn-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/conventions/airchn-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airchn-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/airchn-org/authentication/airchn-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airchn-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/lifecycle/airchn-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airchn-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/errors/airchn-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airchn-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airchn-org/conformance/airchn-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airchn-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/airchn-org/a2a/airchn-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/airchn-org-a2a.yml
- group: other
  href: https://artifacts.apis.io/airchn-org/hosts/airchn-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/airchn-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/airchn-org/vendors/airchn-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/airchn-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/airchn-org/packages/airchn-org-packages.yml
  title: ''
  type: SDKs
  url: packages/airchn-org-packages.yml
- group: build
  href: https://artifacts.apis.io/airchn-org/packages/airchn-org-packages.yml
  title: ''
  type: Packages
  url: packages/airchn-org-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.airchn.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.airchn.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.airchn.org/docs
- group: start
  title: ''
  type: SignUp
  url: https://hub.airchn.org/register?lang=en
- group: start
  title: ''
  type: Login
  url: https://hub.airchn.org/login?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airchn.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airchn.org/terms
- group: auth
  href: https://artifacts.apis.io/airchn-org/security/airchn-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airchn-org-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.airchn.org/privacy
created: '2026-12-24'
description: ACC AirSpace (Agent Cooperative Commerce), operated by the ACC Foundation, is a cooperative commerce platform connecting consumers, merchants and AI agents around the ACD credit, a unit pegged to the US dollar. Its ACC Open Platform publishes a RESTful JSON API at api.airchn.org covering ACD Pay merchant payments (order creation, quotes, settlement, HMAC-signed webhooks, a drop-in JS SDK), ACD Transfer cross-border remittance (announced as a design preview, not yet open), and general wallet and exchange-rate endpoints, and serves an A2A agent card advertising its Guardian agent for merchant matching, content creation and cross-border commerce.
image: https://airchn.org/ACC-LOGO.png
json_schemas:
- name: GetApiTransferSettlementBalanceResponse
  property_count: 4
  slug: airchn-org-get-api-transfer-settlement-balance-response
- name: GetApiWalletExchangeRateResponse
  property_count: 4
  slug: airchn-org-get-api-wallet-exchange-rate-response
- name: GetApiWebshopAccountResponse
  property_count: 10
  slug: airchn-org-get-api-webshop-account-response
- name: GetApiWebshopOrderStatusResponse
  property_count: 13
  slug: airchn-org-get-api-webshop-order-status-response
- name: GetApiWebshopStatisticsResponse
  property_count: 10
  slug: airchn-org-get-api-webshop-statistics-response
- name: PostApiAuthLoginRequest
  property_count: 4
  slug: airchn-org-post-api-auth-login-request
jsonld:
- class_count: 33
  name: Airchn Org Context
  property_count: 92
  slug: airchn-org-context
layout: provider
modified: '2026-12-24'
name: ACC AirSpace
nav: Providers
network: true
overview: 'ACC AirSpace is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including ACC Open Platform API, and 1 more. Tagged areas include Company, Payments, Commerce, Remittances, and Wallets.


  The ACC AirSpace catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ACC AirSpace''s developer surface includes authentication, documentation, API reference, signup flow, and 24 more developer resources.'
plans:
- name: ACC AirSpace Plans Pricing
  plan_count: 0
  slug: airchn-org-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: ACC AirSpace Rate Limits
  slug: airchn-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ACC AirSpace API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: airchn-org-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 19.5
      score: 20.5
      weight: 0.15
    base: 35.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.85
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 26.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ACC AirSpace Authentication
  slug: airchn-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ACC AirSpace Domain Security
  slug: airchn-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: airchn-org-accept-acd-payment
  slug: airchn-org-accept-acd-payment
  url: https://artifacts.apis.io/airchn-org/skills/airchn-org-accept-acd-payment.md
- name: airchn-org-remittance-transfer
  slug: airchn-org-remittance-transfer
  url: https://artifacts.apis.io/airchn-org/skills/airchn-org-remittance-transfer.md
slug: airchn-org
tags:
- Company
- Payments
- Commerce
- Remittances
- Wallets
- Webhook
- AI Agents
- A2A
website: https://www.airchn.org/
---
