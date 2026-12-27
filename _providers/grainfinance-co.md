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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Grain Agentic Access
  operation_count: 36
  slug: grainfinance-co-agentic-access
  summary_line: 36 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: Conversion objects represent currency conversions executed for immediate or near-term settlement.
  name: Grain Conversions API
  slug: grainfinance-co-conversions-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: Customer objects represent your end customers on the Grain platform. A customer must be created before a hedge or conversion can be initiated.
  name: Grain Customers API
  slug: grainfinance-co-customers-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: A dual hedge mitigates FX risk by automatically generating two linked hedge legs - a customer leg and a supplier leg - both routed through the customer's functional currency. This structure reduces ex
  name: Grain Dual Hedges API
  slug: grainfinance-co-dual-hedges-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: The Grain API API from Grain — 0 operation(s) for grain api.
  name: Grain Grain API
  slug: grainfinance-co-grain-api-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: Hedge objects represent transactions that lock exchange rates for future dates. A single hedge locks an exchange rate for a future transaction between two currencies.
  name: Grain Hedges API
  slug: grainfinance-co-hedges-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: The Payouts API from Grain — 3 operation(s) for payouts.
  name: Grain Payouts API
  slug: grainfinance-co-payouts-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: Pricing endpoints provide access to FX rates for currency pairs that are not being hedged. These endpoints can be used for live rate display or bulk retrieval to support high-volume quoting workflows.
  name: Grain Pricing API
  slug: grainfinance-co-pricing-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: Vendor objects represent payees that payouts can be sent to. A vendor holds contact details and one or more payout methods — the bank accounts payouts are sent to.
  name: Grain Vendors API
  slug: grainfinance-co-vendors-api
- baseURL: https://api.grainfinance.co/v1
  baseurl_source: declared
  description: Endpoints to view balances, manage funding, and perform transfers.
  name: Grain Wallets API
  slug: grainfinance-co-wallets-api
artifact_total: 47
asyncapis:
- description: ''
  name: Grainfinance Co Webhooks
  slug: grainfinance-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/grainfinance-co/capabilities/grainfinance-co-capability-edges.yml
  title: Grain Business Capability Map
  type: CapabilityMap
  url: capabilities/grainfinance-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grainfinance-co/agentic-access/grainfinance-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grainfinance-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/grainfinance-co/rules/grainfinance-co-rules.yml
  title: ''
  type: Spectral
  url: rules/grainfinance-co-rules.yml
- group: design
  href: https://artifacts.apis.io/grainfinance-co/json-ld/grainfinance-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grainfinance-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/grainfinance-co/vocabulary/grainfinance-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grainfinance-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grainfinance-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grainfinance-co/asyncapi/grainfinance-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/grainfinance-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/grainfinance-co/data-model/grainfinance-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grainfinance-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/grainfinance-co/authentication/grainfinance-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grainfinance-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/grainfinance-co/errors/grainfinance-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grainfinance-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grainfinance-co/conformance/grainfinance-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grainfinance-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grainfinance-co/llms/grainfinance-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grainfinance-co-llms.txt
- group: other
  href: https://artifacts.apis.io/grainfinance-co/a2a/grainfinance-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/grainfinance-co-a2a.yml
- group: other
  href: https://artifacts.apis.io/grainfinance-co/hosts/grainfinance-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grainfinance-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/grainfinance-co/vendors/grainfinance-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grainfinance-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grainfinance.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.grainfinance.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grainfinance.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.grainfinance.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.grainfinance.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.grainfinance.co/get-started/setup-your-configuration
- group: docs
  title: ''
  type: Documentation
  url: https://docs.grainfinance.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.grainfinance.co/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grainfinance
- group: auth
  href: https://artifacts.apis.io/grainfinance-co/security/grainfinance-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grainfinance-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grainfinance.com/
- group: commercial
  href: https://artifacts.apis.io/grainfinance-co/terms/grainfinance-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grainfinance-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grainfinance-co/privacy/grainfinance-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grainfinance-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grainfinance-co/eligibility/grainfinance-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grainfinance-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grainfinance-co/ai-preferences/grainfinance-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grainfinance-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grainfinance-co/data-license/grainfinance-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grainfinance-co-data-license.yml
created: '2026-10-25'
description: Grain provides an embedded FX hedging solution for platforms and marketplaces, offering AI‑driven cross‑currency protection via a flexible API. It helps businesses eliminate foreign‑exchange risk, reduce hedging costs, and increase sales by guaranteeing rates and handling transactions in multiple currencies. Backed by Bain Capital Ventures, Grain serves travel, payment providers, marketplaces, and supply‑chain platforms.
image: https://static.wixstatic.com/media/4bced4_d1b65cdb19844fb29253bf3235765250~mv2.png/v1/fill/w_1200,h_628,al_c/4bced4_d1b65cdb19844fb29253bf3235765250~mv2.png
json_schemas:
- name: AcceptConversionProposalRequestBody
  property_count: 3
  slug: grainfinance-co-accept-conversion-proposal-request-body
- name: AcceptOfflineDualHedgeProposalRequestBody
  property_count: 10
  slug: grainfinance-co-accept-offline-dual-hedge-proposal-request-body
- name: AcceptOfflineHedgeProposalRequestBody
  property_count: 8
  slug: grainfinance-co-accept-offline-hedge-proposal-request-body
- name: ConversionActionResponseBody
  property_count: 1
  slug: grainfinance-co-conversion-action-response-body
- name: ConversionProposalResponseBody
  property_count: 7
  slug: grainfinance-co-conversion-proposal-response-body
- name: ConversionQuoteRequestBody
  property_count: 3
  slug: grainfinance-co-conversion-quote-request-body
- name: CreateObjectResponseBody
  property_count: 1
  slug: grainfinance-co-create-object-response-body
- name: CreateUpdateCustomerRequestBody
  property_count: 11
  slug: grainfinance-co-create-update-customer-request-body
- name: CreateVendorRequest
  property_count: 13
  slug: grainfinance-co-create-vendor-request
- name: CreatedCustomerHedgeProposalResponseBody
  property_count: 13
  slug: grainfinance-co-created-customer-hedge-proposal-response-body
- name: Customer
  property_count: 13
  slug: grainfinance-co-customer
- name: CustomerVendor
  property_count: 6
  slug: grainfinance-co-customer-vendor
- name: DrawdownProposalResponse
  property_count: 12
  slug: grainfinance-co-drawdown-proposal-response
- name: DrawdownResponse
  property_count: 13
  slug: grainfinance-co-drawdown-response
- name: GetDualHedgeResponseBody
  property_count: 8
  slug: grainfinance-co-get-dual-hedge-response-body
- name: InitiatePayoutRequest
  property_count: 6
  slug: grainfinance-co-initiate-payout-request
- name: ListConversionsResponseBody
  property_count: 2
  slug: grainfinance-co-list-conversions-response-body
- name: ListCustomersResponseBody
  property_count: 2
  slug: grainfinance-co-list-customers-response-body
- name: OrganizationConversion
  property_count: 10
  slug: grainfinance-co-organization-conversion
- name: PartnerWallet
  property_count: 6
  slug: grainfinance-co-partner-wallet
- name: PayoutListResponse
  property_count: 2
  slug: grainfinance-co-payout-list-response
- name: PayoutProposalResponse
  property_count: 11
  slug: grainfinance-co-payout-proposal-response
- name: PayoutResponse
  property_count: 12
  slug: grainfinance-co-payout-response
- name: SpotRatesResponseBody
  property_count: 1
  slug: grainfinance-co-spot-rates-response-body
- name: UpdateCustomerRequestBody
  property_count: 11
  slug: grainfinance-co-update-customer-request-body
- name: VendorListResponse
  property_count: 2
  slug: grainfinance-co-vendor-list-response
- name: WalletsResponse
  property_count: 1
  slug: grainfinance-co-wallets-response
- name: WithdrawRequestBody
  property_count: 1
  slug: grainfinance-co-withdraw-request-body
jsonld:
- class_count: 76
  name: Grainfinance Co Context
  property_count: 151
  slug: grainfinance-co-context
layout: provider
modified: '2026-10-25'
name: Grain
nav: Providers
network: true
overview: 'Grain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Conversions API, Customers API, Dual Hedges API, and 6 more. Tagged areas include Fintech, Payments, Currency, and Embedded.


  The Grain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Grain''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 26 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Grain API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: grainfinance-co-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/grainfinance-co/grainfinance-co-2026-11-03T133011.png
security:
- kind: authentication
  name: Grain Authentication
  slug: grainfinance-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Grain Domain Security
  slug: grainfinance-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: grainfinance-co-conversion-workflow
  slug: grainfinance-co-conversion-workflow
  url: https://artifacts.apis.io/grainfinance-co/skills/grainfinance-co-conversion-workflow.md
- name: grainfinance-co-create-customer
  slug: grainfinance-co-create-customer
  url: https://artifacts.apis.io/grainfinance-co/skills/grainfinance-co-create-customer.md
- name: grainfinance-co-payout-review-and-submit
  slug: grainfinance-co-payout-review-and-submit
  url: https://artifacts.apis.io/grainfinance-co/skills/grainfinance-co-payout-review-and-submit.md
- name: grainfinance-co-withdraw-funds
  slug: grainfinance-co-withdraw-funds
  url: https://artifacts.apis.io/grainfinance-co/skills/grainfinance-co-withdraw-funds.md
slug: grainfinance-co
tags:
- Fintech
- Payments
- Currency
- Embedded
website: https://www.grainfinance.com/
---
