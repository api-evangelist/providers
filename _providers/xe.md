---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Xe Agentic Access
  operation_count: 70
  slug: xe-agentic-access
  summary_line: 70 operations · 19 acting
api_count: 2
apis:
- baseURL: https://xecdapi.xe.com
  baseurl_source: declared
  description: The Xe Rates API (formerly the Xe Currency Data API, XECD) delivers live and historical mid-market exchange rates, currency conversion, central bank rates and alternative-source rates, with account us
  name: Xe Rates API
  slug: currency-data-api
- baseURL: https://pay-api.xe.com
  baseurl_source: declared
  description: 'The Xe Payments API (formerly listed as the Xe Pay API) lets software partners and finance teams embed cross-border payments: request FX quotes, book contracts from quotes, attach and manage payments '
  name: Xe Payments API
  slug: payments-api
artifact_total: 35
asyncapis:
- description: ''
  name: Xe Webhooks
  slug: xe-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/xe/rate-limits/xe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xe-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/xe/asyncapi/xe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xe-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xe/conventions/xe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xe-conventions.yml
- group: agent
  href: https://artifacts.apis.io/xe/agentic-access/xe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xe-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xe/errors/xe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xe/rules/xe-rules.yml
  title: ''
  type: Spectral
  url: rules/xe-rules.yml
- group: design
  href: https://artifacts.apis.io/xe/json-ld/xe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xe-context.jsonld
- group: design
  href: https://artifacts.apis.io/xe/vocabulary/xe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xe-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xe/data-model/xe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xe-data-model.yml
- group: design
  href: https://artifacts.apis.io/xe/conformance/xe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xe-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/xe/plans/xe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xe/changelog/xe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xe-changelog.yml
- group: start
  href: https://artifacts.apis.io/xe/sandbox/xe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xe-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/xe/authentication/xe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xe-authentication.yml
- group: agent
  href: https://artifacts.apis.io/xe/llms/xe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xe-llms.txt
- group: agent
  href: https://artifacts.apis.io/xe/well-known/xe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xe-well-known.yml
- group: other
  href: https://artifacts.apis.io/xe/hosts/xe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xe-hosts.yml
- group: other
  href: https://artifacts.apis.io/xe/vendors/xe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xe-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xe.com/terms/
- group: commercial
  title: Legal
  type: TermsOfService
  url: https://www.xe.com/legal/
- group: commercial
  title: Terms and conditions (Help Centre)
  type: TermsOfService
  url: https://help.xe.com/hc/en-gb/p/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.xe.com/hc/en-gb/articles/19592734245009-Global-Privacy-Notice
- group: operate
  title: ''
  type: Support
  url: https://help.xe.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xe.com/
- group: auth
  title: ''
  type: Security
  url: https://www.xe.com/en-us/security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.xe.com/
- group: company
  title: ''
  type: Blog
  url: https://www.xe.com/en-us/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.xe.com/docs/currency-data-api/getting-started
- group: auth
  href: https://artifacts.apis.io/xe/security/xe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xe/security/xe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xe.com/en-us/platform/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.xe.com/docs/payments-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.xe.com/docs/payments-api
created: '2026-12-04'
description: Xe provides an embedded payments API and currency data platform that enables businesses to embed global cross‑border payment capabilities directly into their applications. The service supports spot payments, forward payments, mass payments and multi‑currency accounts, covering over 220 countries and territories in more than 120 currencies. Xe’s API helps reduce manual processes by integrating payment information across quoting, invoicing, reconciliation and treasury workflows, offering sandbox access for testing and comprehensive documentation for developers.
image: https://images.ctfassets.net/izij9rskv5y1/5jFmVlj9wn3EtpRjar3FBm/8154d8ed40180d2ee7f08b4912be3c9b/Xe_thumbnail__1_.png
json_schemas:
- name: AccountInfoResponse
  property_count: 8
  slug: xe-account-info-response
- name: AlternativeSourceExchangeRateResponse
  property_count: 7
  slug: xe-alternative-source-exchange-rate-response
- name: AttachPayment
  property_count: 6
  slug: xe-attach-payment
- name: CentralBankExchangeRateResponse
  property_count: 8
  slug: xe-central-bank-exchange-rate-response
- name: CentralBankV2Response
  property_count: 3
  slug: xe-central-bank-v2-response
- name: Contract
  property_count: 10
  slug: xe-contract
- name: FxQuotePatchRequest
  property_count: 4
  slug: xe-fx-quote-patch-request
- name: FxQuoteResponse
  property_count: 13
  slug: xe-fx-quote-response
- name: GetV1AccountInfoResponse
  property_count: 8
  slug: xe-get-v1-account-info-response
- name: GetV1AlternativeSourceRateResponse
  property_count: 7
  slug: xe-get-v1-alternative-source-rate-response
- name: GetV1CentralBankRateResponse
  property_count: 8
  slug: xe-get-v1-central-bank-rate-response
- name: GetV1ConvertToResponse
  property_count: 6
  slug: xe-get-v1-convert-to-response
- name: GetV1StatsResponse
  property_count: 4
  slug: xe-get-v1-stats-response
- name: GetV2CentralBankMetadataResponse
  property_count: 3
  slug: xe-get-v2-central-bank-metadata-response
- name: GetV2ContractsContractnumberPaymentsResponse
  property_count: 1
  slug: xe-get-v2-contracts-contractnumber-payments-response
- name: GetV2ContractsResponse
  property_count: 1
  slug: xe-get-v2-contracts-response
- name: HistoricRatePeriodResponse
  property_count: 5
  slug: xe-historic-rate-period-response
- name: MonthlyAverageResponse
  property_count: 6
  slug: xe-monthly-average-response
- name: Payment
  property_count: 7
  slug: xe-payment
- name: PaymentSummary
  property_count: 16
  slug: xe-payment-summary
- name: PostV2SimulateContractsContractnumberCompleteResponse
  property_count: 4
  slug: xe-post-v2-simulate-contracts-contractnumber-complete-response
- name: PostV2SimulateContractsContractnumberSettleRequest
  property_count: 1
  slug: xe-post-v2-simulate-contracts-contractnumber-settle-request
- name: PostV2SimulateContractsContractnumberSettleResponse
  property_count: 4
  slug: xe-post-v2-simulate-contracts-contractnumber-settle-response
- name: PostV2WebhookRegistrationsResponse
  property_count: 7
  slug: xe-post-v2-webhook-registrations-response
jsonld:
- class_count: 14
  name: Xe Context
  property_count: 28
  slug: xe-context
layout: provider
modified: '2026-12-23'
name: Xe
nav: Providers
network: true
overview: 'Xe publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Rates API and Payments API. Tagged areas include Payments, Currency, Fintech, and Embedded.


  The Xe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Xe''s developer surface includes changelog, sandbox, authentication, support, engineering blog, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: Xe Plans Pricing
  plan_count: 5
  slug: xe-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 9
  name: Xe Rate Limits
  slug: xe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Xe API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 8
  slug: xe-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.59
  coverage:
    artifact_dirs: 28
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.5
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 51.0
    developer_ergonomics: 62.8
    discoverability: 64.3
    operational_transparency: 73.8
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 60.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Xe Authentication
  slug: xe-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Xe Domain Security
  slug: xe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xe Vulnerability Disclosure
  slug: xe-vulnerability-disclosure
  summary_line: no policy recorded
slug: xe
tags:
- Payments
- Currency
- Fintech
- Embedded
website: https://www.xe.com/en-us/platform/
---
