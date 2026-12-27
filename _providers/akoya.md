---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: FDX-aligned REST endpoints returning the list of a consumer's permissioned accounts and detailed account information (account identifiers, type, status, nickname, and product details) for the accounts
  name: Akoya Accounts API
  slug: accounts-api
- description: Returns real-time and available balance information for a consumer's permissioned accounts across the Akoya network. Balances are exposed as FDX-aligned fields and are commonly combined with the Accou
  name: Akoya Balances API
  slug: balances-api
- description: Retrieves transaction history for a consumer's permissioned accounts, returning FDX-aligned transaction records (amount, date, description, categorization, and status). Supports a mode query parameter
  name: Akoya Transactions API
  slug: transactions-api
- description: Provides FDX-aligned investment and brokerage account data for consumer-permissioned accounts, including holdings/positions and tax lots for wealth-management and investing use cases. The taxlots endp
  name: Akoya Investments API
  slug: investments-api
- description: Lists and retrieves account statements for a consumer's consented accounts, returning the set of available statements (period, type, and document reference) so recipients can access official statement
  name: Akoya Statements API
  slug: statements-api
- description: Returns FDX-aligned customer/party information for the consumer who owns the permissioned accounts — name, contact details, and identity attributes — supporting identity verification, account opening,
  name: Akoya Customers API
  slug: customers-api
- description: Provides secure, consumer-permissioned access to ACH and real-time payment (RTP) account credentials — tokenized account and routing identifiers (bankId, identifier, type, identifierType) — so recipie
  name: Akoya Payments API
  slug: payments-api
- description: Retrieves FDX-aligned tax documents for a consumer's permissioned accounts — 1099 form variants (1099-INT, 1099-DIV, 1099-B, and related) and associated tax data — so recipients such as tax-preparatio
  name: Akoya Tax API
  slug: tax-api
- description: Platform/service API for managing consumer consent grants across the Akoya network, letting data recipients look up and manage the consent records that authorize access to a consumer's financial data.
  name: Akoya Consent API
  slug: consent-api
- description: Platform/service API for creating and managing a data recipient's applications on the Akoya network — registering apps, managing client credentials and configuration, and administering the app registr
  name: Akoya Apps Management API
  slug: apps-management-api
- description: Platform/service API for subscribing to and receiving operational notifications about the Akoya network, such as data-provider outages and availability events, delivered via webhook callbacks to regis
  name: Akoya Notifications API
  slug: notifications-api
- baseURL: https://sandbox-products.ddp.akoya.com
  baseurl_source: declared
  description: Akoya API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Akoya API
  slug: akoya-api
artifact_total: 28
asyncapis:
- description: ''
  name: Akoya Notifications Webhooks
  slug: akoya-notifications-webhooks
- description: ''
  name: Akoya Webhooks
  slug: akoya-webhooks
common:
- group: other
  href: https://artifacts.apis.io/akoya/capabilities/akoya-capability-edges.yml
  title: Akoya Business Capability Map
  type: CapabilityMap
  url: capabilities/akoya-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/akoya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/akoya/rules/akoya-rules.yml
  title: ''
  type: Spectral
  url: rules/akoya-rules.yml
- group: design
  href: https://artifacts.apis.io/akoya/json-ld/akoya-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akoya-context.jsonld
- group: design
  href: https://artifacts.apis.io/akoya/vocabulary/akoya-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/akoya-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/akoya/asyncapi/akoya-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/akoya-webhooks.yml
- group: design
  href: https://artifacts.apis.io/akoya/data-model/akoya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akoya-data-model.yml
- group: operate
  href: https://artifacts.apis.io/akoya/lifecycle/akoya-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/akoya-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/akoya/hosts/akoya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akoya-hosts.yml
- group: build
  href: https://artifacts.apis.io/akoya/integrations/akoya-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akoya-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/akoya/vendors/akoya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akoya-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://akoya.com/news
- group: company
  title: ''
  type: Blog
  url: https://akoya.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://akoya.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://akoya.com/
- group: start
  title: ''
  type: Portal
  url: https://akoya.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.akoya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akoya.com/reference/api-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akoya-llc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akoyanetwork
- group: operate
  title: ''
  type: Support
  url: https://akoya.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://akoya.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://akoya.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akoya.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://akoya.com/security
- group: other
  title: ''
  type: FDX Standard
  url: https://financialdataexchange.org/
- group: auth
  href: https://artifacts.apis.io/akoya/security/akoya-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akoya-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/akoya/security/akoya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akoya-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/akoya/plans/akoya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akoya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akoya/rate-limits/akoya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akoya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akoya/finops/akoya-finops.yml
  title: ''
  type: FinOps
  url: finops/akoya-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://akoya.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.akoya.com/reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akoya.com/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.akoya.com/changelog
- group: start
  title: ''
  type: Login
  url: https://recipient.ddp.akoya.com/login
- group: auth
  href: https://artifacts.apis.io/akoya/authentication/akoya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akoya-authentication.yml
- group: design
  href: https://artifacts.apis.io/akoya/conventions/akoya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/akoya-conventions.yml
- group: start
  href: https://artifacts.apis.io/akoya/sandbox/akoya-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/akoya-sandbox.yml
- group: design
  href: https://artifacts.apis.io/akoya/lifecycle/akoya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akoya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/akoya/conformance/akoya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akoya-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://akoya.com/security
- group: design
  href: https://artifacts.apis.io/akoya/errors/akoya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akoya-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akoya/asyncapi/akoya-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/akoya-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/akoya/llms/akoya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akoya-llms.txt
- group: commercial
  href: https://artifacts.apis.io/akoya/terms/akoya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akoya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akoya/privacy/akoya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akoya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akoya/compliance/akoya-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akoya-compliance.yml
- group: other
  href: https://artifacts.apis.io/akoya/eligibility/akoya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akoya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/akoya/ai-preferences/akoya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/akoya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/akoya/data-license/akoya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akoya-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: API documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec accessible.
  evidence:
  - status: 200
    url: https://docs.akoya.com/reference/api-overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Akoya operates a tokenized, consumer-permissioned data-access network for US open finance, reaching 4,500+ financial institutions and powering 7,500+ apps and data recipients. It implements the Financial Data Exchange (FDX) API standard to replace screen-scraping with token-permissioned, OAuth 2.0 access to consumer financial data. The Akoya API surface is a 100% API-driven catalog organized into consumer data-access products — Accounts, Balances, Transactions, Investments (holdings and tax lots), Statements, Customers, Tax forms, and Payments (ACH/RTP payment networks) — plus a set of platform/service APIs for Consent, Apps Management, and Notifications. Consumers authenticate at their own financial institution's authorization server; data recipients exchange authorization codes for access tokens and call FDX-aligned REST endpoints. Documentation is published as OpenAPI 3.1.0 (rendered via the docs.akoya.com reference hub); Akoya's GitHub org ships Go code samples for the OAuth
  client-credentials, auth-code, and account-fetch flows. There is no publicly downloadable OpenAPI/Postman artifact — production access requires a network membership agreement.
finops:
- has_sources: true
  method: derived
  name: Akoya Finops
  primary_unit: ''
  service_category: ''
  slug: akoya-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akoya.png
json_schemas:
- name: GetAccountsInfoVersionProvideridResponse
  property_count: 15
  slug: akoya-get-accounts-info-version-providerid-response
- name: GetCustomersVersionProvideridCurrentResponse
  property_count: 5
  slug: akoya-get-customers-version-providerid-current-response
- name: GetPaymentsVersionProvideridAccountidPaymentNetworksResponse
  property_count: 7
  slug: akoya-get-payments-version-providerid-accountid-payment-networks-response
- name: GetStatementsVersionProvideridAccountidResponse
  property_count: 6
  slug: akoya-get-statements-version-providerid-accountid-response
- name: GetTaxlotsVersionProvideridAccountidHoldingidResponse
  property_count: 10
  slug: akoya-get-taxlots-version-providerid-accountid-holdingid-response
- name: GetTransactionsVersionProvideridAccountidResponse
  property_count: 8
  slug: akoya-get-transactions-version-providerid-accountid-response
jsonld:
- class_count: 11
  name: Akoya Context
  property_count: 51
  slug: akoya-context
layout: provider
modified: '2026-10-06'
name: Akoya
nav: Providers
network: true
overview: 'Akoya is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Open Banking, Open Finance, Aggregator, and Data Access Network.


  The Akoya catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Akoya''s developer surface includes engineering blog, developer portal, documentation, support, pricing, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Akoya Plans Pricing
  plan_count: 2
  slug: akoya-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Akoya Rate Limits
  slug: akoya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Akoya API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: akoya-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 20.4
      score: 36.4
      weight: 0.15
    base: 58.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.94
  coverage:
    artifact_dirs: 41
    catalog_earned: 75.8
    catalog_earned_first_party: 8.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 69.1
    discoverability: 80.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fdx
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akoya/akoya-2026-06-20T171457.png
security:
- kind: authentication
  name: Akoya Authentication
  slug: akoya-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Akoya Domain Security
  slug: akoya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Akoya Trust Center
  slug: akoya-trust-center
  summary_line: SOC 2, FIPS 140
slug: akoya
tags:
- Fintech
- Open Banking
- Open Finance
- Aggregator
- Data Access Network
- Tokenized
- Consumer-Permissioned
- FDX
- Account Aggregation
- United States
- Data Aggregation
website: https://akoya.com/
---
