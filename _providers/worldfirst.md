---
access_model:
  confidence: medium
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The WorldFirst Enterprise Solution (World Account) API — a RESTful, JSON, signed-request interface covering customer onboarding, account and beneficiary management, statements, foreign exchange, trans
  name: WorldFirst Enterprise Solution API
  slug: worldfirst-enterprise-solution-api
- description: 'The WorldFirst Pay Solution (Cashier Payment) API lets overseas e-commerce merchants accept payments through a hosted checkout: create a payment order, let the customer complete payment, inquire about'
  name: WorldFirst Pay Solution API
  slug: worldfirst-pay-solution-api
- description: The WorldTrade Solution API supports cross-border trade transactions between partners and the WorldFirst platform — e.g. inquiryQuotes (FX quote lookup at /amsin/api/v1/payments/inquiryQuotes), create
  name: WorldFirst WorldTrade Solution API
  slug: worldfirst-worldtrade-solution-api
- description: WorldFirst API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: WorldFirst API
  slug: worldfirst-api
artifact_total: 15
asyncapis:
- description: ''
  name: Worldfirst Webhooks
  slug: worldfirst-webhooks
common:
- group: design
  href: https://artifacts.apis.io/worldfirst/rules/worldfirst-rules.yml
  title: ''
  type: Spectral
  url: rules/worldfirst-rules.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/json-ld/worldfirst-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldfirst-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldfirst/vocabulary/worldfirst-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldfirst-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/data-model/worldfirst-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldfirst-data-model.yml
- group: operate
  href: https://artifacts.apis.io/worldfirst/changelog/worldfirst-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/worldfirst-changelog.yml
- group: other
  href: https://artifacts.apis.io/worldfirst/hosts/worldfirst-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/worldfirst-hosts.yml
- group: build
  href: https://artifacts.apis.io/worldfirst/integrations/worldfirst-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/worldfirst-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/worldfirst/vendors/worldfirst-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/worldfirst-vendors.yml
- group: auth
  href: https://artifacts.apis.io/worldfirst/security/worldfirst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldfirst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worldfirst.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.worldfirst.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.worldfirst.com/docs/alipay-worldfirst/overview/home
- group: docs
  title: ''
  type: APIReference
  url: https://developers.worldfirst.com/docs/alipay-worldfirst/overview/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.worldfirst.com/docs/alipay-worldfirst/cashier_payment/getting_started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.worldfirst.com/uk/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.worldfirst.com/uk/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worldfirst.com/uk/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worldfirst.com/uk/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-first
- group: start
  title: ''
  type: SignUp
  url: https://portal.worldfirst.com/register?lang=en-GB&region=global
- group: start
  title: ''
  type: Login
  url: https://portal.worldfirst.com/login?lang=en-GB&region=global
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.worldfirst.com/help-center/
- group: agent
  href: https://artifacts.apis.io/worldfirst/llms/worldfirst-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldfirst-llms.txt
- group: auth
  href: https://artifacts.apis.io/worldfirst/authentication/worldfirst-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldfirst-authentication.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/conventions/worldfirst-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worldfirst-conventions.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/errors/worldfirst-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worldfirst-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/asyncapi/worldfirst-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/worldfirst-webhooks.yml
- group: start
  href: https://artifacts.apis.io/worldfirst/sandbox/worldfirst-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/worldfirst-sandbox.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/lifecycle/worldfirst-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worldfirst-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/worldfirst/conformance/worldfirst-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldfirst-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/worldfirst/terms/worldfirst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worldfirst-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worldfirst/privacy/worldfirst-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worldfirst-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/worldfirst/eligibility/worldfirst-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/worldfirst-eligibility.yml
coverage:
  checked: '2026-12-24'
  detail: Documentation pages are publicly accessible but no downloadable OpenAPI spec is provided.
  evidence:
  - status: 200
    url: https://developers.worldfirst.com/docs/alipay-worldfirst/worldfirst_enterprise_solution/api_overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-24'
description: 'WorldFirst is a United Kingdom-founded cross-border payments and money-movement company, headquartered in London and owned by Ant Group (Alipay) since 2019. It gives online sellers, marketplaces, and SMEs a multi-currency World Account to collect, hold, convert, and send money across borders, alongside a World Card for multi-currency spending and marketplace/supplier payouts. Its home market is the United Kingdom, but its book is global e-commerce and cross-border trade, serving merchants selling on Amazon and other marketplaces. WorldFirst ships a genuine, API-native developer platform at developers.worldfirst.com built on Ant Group''s Antom-style gateway (open-sea/open-eu/open-na hosts, /amsin/api/v1 paths): a RESTful, JSON, HTTPS-only interface segmented into an Enterprise Solution (account, beneficiary, FX, transfer, payout, invoicing, virtual-card credit), a Pay Solution (Cashier Payment / online checkout acceptance for merchants), and a WorldTrade Solution (cross-border
  trade orders). Requests are secured with RSA256/ECC224 digital signatures plus OAuth 2.0 access tokens; asynchronous notifications (webhooks) return payment and trade-order results. The public reference is documentation-and-console only — the underlying OpenAPI/Swagger is not offered as a downloadable spec (the gateway blocks anonymous spec fetches), so integration is gated behind partner onboarding and the console''s iMock/iTest tooling.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: GetApiOpenV1OauthAuthorizeResponse
  property_count: 2
  slug: worldfirst-get-api-open-v1-oauth-authorize-response
- name: PostApiOpenV1FxDealsListRequest
  property_count: 5
  slug: worldfirst-post-api-open-v1-fx-deals-list-request
- name: PostApiOpenV1FxDealsListResponse
  property_count: 3
  slug: worldfirst-post-api-open-v1-fx-deals-list-response
- name: PostApiOpenV1IssuingCardsListResponse
  property_count: 3
  slug: worldfirst-post-api-open-v1-issuing-cards-list-response
- name: PostApiOpenV1RfisListRequest
  property_count: 3
  slug: worldfirst-post-api-open-v1-rfis-list-request
- name: PostApiOpenV1RfisListResponse
  property_count: 3
  slug: worldfirst-post-api-open-v1-rfis-list-response
jsonld:
- class_count: 8
  name: Worldfirst Context
  property_count: 13
  slug: worldfirst-context
layout: provider
modified: '2026-07-24'
name: WorldFirst
nav: Providers
network: true
overview: 'WorldFirst is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Cross-Border, Money Transfer, and Foreign Exchange.


  The WorldFirst catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WorldFirst''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 26 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: WorldFirst API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 1
  slug: worldfirst-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 39.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.26
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 58.1
    discoverability: 69.6
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 37.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worldfirst/worldfirst-2026-08-17T083002.png
security:
- kind: authentication
  name: WorldFirst Authentication
  slug: worldfirst-authentication
  summary_line: signature/oauth2 · 2 schemes
- kind: domain-security
  name: WorldFirst Domain Security
  slug: worldfirst-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worldfirst
tags:
- Payments
- United Kingdom
- Cross-Border
- Money Transfer
- Foreign Exchange
- Payouts
- Payment Gateway
- E-Commerce
- Multi-Currency
- Card Issuing
- Cross-Border Payments
website: https://www.worldfirst.com/
---
