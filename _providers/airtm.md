---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Airtm Agentic Access
  operation_count: 69
  slug: airtm-agentic-access
  summary_line: 69 operations · 28 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The OAuth 2.0 resource server that lets a partner application move USDC in and out of an individual Airtm user's wallet on that user's behalf, read the wallet balance, and check KYC status. Authorized
  name: Airtm Wallet Resource (Connect) API
  slug: airtm-wallet-resource-connect-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Account Status endpoint enables your organization to verify recipient account information before initiating payments. This powerful verification tool helps prevent payment failures, re'
  name: Airtm Account Status API
  slug: airtm-account-status-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview Bulk Payments enable your organization to process multiple payouts simultaneously through a single API operation. This powerful feature is designed for businesses that need to send payment'
  name: Airtm Bulk Payments API
  slug: airtm-bulk-payments-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Bulk Payouts Process multiple payouts efficiently in a single batch operation. Ideal for payroll, affiliate payments, or mass distributions. ## Overview Bulk payouts allow you to submit hundreds or '
  name: Airtm Bulk Payouts API
  slug: airtm-bulk-payouts-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Deposits The Deposits API provides comprehensive tracking and management of funding transactions for your Airtm Enterprise account. This endpoint enables you to monitor incoming funds, track deposit'
  name: Airtm Deposits API
  slug: airtm-deposits-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Catalog API from Airtm — 1 operation(s) for embedded catalog.
  name: Airtm Embedded Catalog API
  slug: airtm-embedded-catalog-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Quotes API from Airtm — 1 operation(s) for embedded quotes.
  name: Airtm Embedded Quotes API
  slug: airtm-embedded-quotes-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Receivers API from Airtm — 4 operation(s) for embedded receivers.
  name: Airtm Embedded Receivers API
  slug: airtm-embedded-receivers-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Senders API from Airtm — 2 operation(s) for embedded senders.
  name: Airtm Embedded Senders API
  slug: airtm-embedded-senders-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Transactions API from Airtm — 2 operation(s) for embedded transactions.
  name: Airtm Embedded Transactions API
  slug: airtm-embedded-transactions-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# External Bank Account The external bank account API provides the capability to register an external bank account where you can withdraw your funds to.'
  name: Airtm External Bank Account API
  slug: airtm-external-bank-account-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# External Crypto Account The external crypto account API provides the capability to register an external crypto account where you can withdraw your funds to.'
  name: Airtm External Crypto Account API
  slug: airtm-external-crypto-account-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Account Management The Account Management API provides essential information about your Airtm Enterprise account, including account details, balance information, and configuration settings. This end'
  name: Airtm Me API
  slug: airtm-me-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Operations endpoint serves as the central hub for tracking all transaction-related activities within the Airtm Enterprise ecosystem. This comprehensive endpoint consolidates informatio'
  name: Airtm Operations API
  slug: airtm-operations-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Partner endpoint provides essential information about your Airtm Enterprise account, including account details, configuration settings, balance information, and operational status. Thi'
  name: Airtm Partner API
  slug: airtm-partner-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Payins The Payins API enables you to collect payments from users worldwide through their Airtm accounts. This is ideal for e-commerce platforms, service providers, and any business that needs to acc'
  name: Airtm Payins API
  slug: airtm-payins-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Payouts endpoint enables your organization to send payments to recipients worldwide through the Airtm platform. This powerful endpoint supports both individual and bulk payment process'
  name: Airtm Payments / Payouts API
  slug: airtm-payments-payouts-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Payouts Send money to recipients worldwide through their Airtm accounts. Payouts use a secure two-step process to prevent accidental payments. ## How Payouts Work ### Two-Step Process 1. **Create** '
  name: Airtm Payouts API
  slug: airtm-payouts-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Payins endpoint (also known as Purchases) enables your organization to accept payments from users for products, services, or any other transactions. This endpoint is essential for e-co'
  name: Airtm Purchases / Payins API
  slug: airtm-purchases-payins-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Reports Generate detailed financial reports for your Airtm Enterprise account. Reports provide transaction data, audit trails, and downloadable CSV files for accounting and compliance. ## How Report'
  name: Airtm Reports API
  slug: airtm-reports-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Users The Users API provides essential user management capabilities for your Airtm Enterprise integration. This endpoint allows you to verify recipient information, check account status, and ensure '
  name: Airtm Users API
  slug: airtm-users-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: Webhooks are how services notify each other of events. At their core they are just a POST request to a pre-determined endpoint. The endpoint can be whatever you want, and you can just add them from th
  name: Airtm Webhooks API
  slug: airtm-webhooks-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Withdrawals The withdrawals API provides the capability to withdraw your funds to a previously registered external account (Bank or Crypto)'
  name: Airtm Withdrawals API
  slug: airtm-withdrawals-api
- baseURL: https://api.enterprise.airtm.com/api/connect/v1
  baseurl_source: declared
  description: The API Keys API from Airtm — 3 operation(s) for api keys.
  name: Airtm API Keys API
  slug: airtm-api-keys-api
artifact_total: 61
asyncapis:
- description: ''
  name: Airtm Webhooks
  slug: airtm-webhooks
collections:
- collection_type: open
  name: Airtm Enterprise API V1 Account Status API
  slug: open-airtm-account-status-api
- collection_type: open
  name: Airtm Enterprise API V2 API Keys API
  slug: open-airtm-apikeys-api
- collection_type: open
  name: Airtm Enterprise API V1 Bulk Payments API
  slug: open-airtm-bulk-payments-api
- collection_type: open
  name: Airtm Enterprise API V2 Bulk Payouts API
  slug: open-airtm-bulk-payouts-api
- collection_type: open
  name: Airtm Enterprise API V2 Deposits API
  slug: open-airtm-deposits-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Catalog API
  slug: open-airtm-embedded-catalog-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Quotes API
  slug: open-airtm-embedded-quotes-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Receivers API
  slug: open-airtm-embedded-receivers-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Senders API
  slug: open-airtm-embedded-senders-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Transactions API
  slug: open-airtm-embedded-transactions-api
- collection_type: open
  name: Airtm Enterprise API V2 External Bank Account API
  slug: open-airtm-external-bank-account-api
- collection_type: open
  name: Airtm Enterprise API V2 External Crypto Account API
  slug: open-airtm-external-crypto-account-api
- collection_type: open
  name: Airtm Enterprise API V2 Me API
  slug: open-airtm-me-api
- collection_type: open
  name: Airtm Enterprise API V1 Operations API
  slug: open-airtm-operations-api
- collection_type: open
  name: Airtm Enterprise API V1 Partner API
  slug: open-airtm-partner-api
- collection_type: open
  name: Airtm Enterprise API V2 Payins API
  slug: open-airtm-payins-api
- collection_type: open
  name: Airtm Enterprise API V1 Payments / Payouts API
  slug: open-airtm-payments-payouts-api
- collection_type: open
  name: Airtm Enterprise API V2 Payouts API
  slug: open-airtm-payouts-api
- collection_type: open
  name: Airtm Enterprise API V1 Purchases / Payins API
  slug: open-airtm-purchases-payins-api
- collection_type: open
  name: Airtm Enterprise API V2 Reports API
  slug: open-airtm-reports-api
- collection_type: open
  name: Airtm Enterprise API V2 Users API
  slug: open-airtm-users-api
- collection_type: open
  name: Airtm Enterprise API V2 Webhooks API
  slug: open-airtm-webhooks-api
- collection_type: open
  name: Airtm Enterprise API V2 Withdrawals API
  slug: open-airtm-withdrawals-api
common:
- group: other
  href: https://artifacts.apis.io/airtm/capabilities/airtm-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/airtm-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/airtm/overlays/airtm-enterprise-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airtm-enterprise-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.airtm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.airtm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airtm.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.airtm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.airtm.com/en/support/solutions/folders/47000770266
- group: operate
  title: ''
  type: Support
  url: https://help.airtm.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.airtm.com/en/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.airtm.com/en/select-account/
- group: start
  title: ''
  type: Login
  url: https://app.airtm.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airtm.com/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airtm.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airtm.com/
- group: auth
  href: https://artifacts.apis.io/airtm/security/airtm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/airtm-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/airtm/changelog/airtm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airtm-changelog.yml
- group: design
  href: https://artifacts.apis.io/airtm/lifecycle/airtm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airtm-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/airtm/authentication/airtm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airtm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/airtm/scopes/airtm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airtm-scopes.yml
- group: design
  href: https://artifacts.apis.io/airtm/conventions/airtm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airtm-conventions.yml
- group: design
  href: https://artifacts.apis.io/airtm/conventions/airtm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/airtm-conventions.yml
- group: operate
  href: https://artifacts.apis.io/airtm/rate-limits/airtm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airtm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airtm/errors/airtm-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/airtm-error-codes.yml
- group: design
  href: https://artifacts.apis.io/airtm/errors/airtm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airtm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airtm/conformance/airtm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airtm-conformance.yml
- group: build
  href: https://artifacts.apis.io/airtm/packages/airtm-packages.yml
  title: ''
  type: Packages
  url: packages/airtm-packages.yml
- group: build
  href: https://artifacts.apis.io/airtm/packages/airtm-packages.yml
  title: ''
  type: SDKs
  url: packages/airtm-packages.yml
- group: start
  href: https://artifacts.apis.io/airtm/sandbox/airtm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airtm-sandbox.yml
- group: design
  href: https://artifacts.apis.io/airtm/components/airtm-components.yml
  title: ''
  type: Components
  url: components/airtm-components.yml
- group: design
  href: https://artifacts.apis.io/airtm/data-model/airtm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airtm-data-model.yml
- group: design
  href: https://artifacts.apis.io/airtm/asyncapi/airtm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airtm-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/airtm/well-known/airtm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airtm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/airtm/well-known/airtm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airtm-security.txt
- group: agent
  href: https://artifacts.apis.io/airtm/llms/airtm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airtm-llms.txt
- group: build
  href: https://artifacts.apis.io/airtm/mcp/airtm-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airtm-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/airtm/terms/airtm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airtm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airtm/privacy/airtm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airtm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airtm/eligibility/airtm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airtm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/airtm/data-license/airtm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airtm-data-license.yml
- group: agent
  href: https://artifacts.apis.io/airtm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/airtm/agentic-access/airtm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airtm-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://www.airtm.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/airtm/security/airtm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airtm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airtm/security/airtm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airtm-domain-security.yml
created: '2026-08-06'
description: 'Airtm is a US-registered (Airtm Inc., Delaware; FinCEN MSB #31000329787639) digital dollar wallet and cross-border payments network operating since 2015, built for freelancers, remote workers, contractors and businesses in emerging markets. Balances are held as USDC on Stellar and can be moved in and out through 500+ local payment methods, a US virtual account with ACH details, a USD virtual card, and peer-to-peer transfer. For businesses, Airtm publishes the Enterprise Payments API — a REST API for programmatic payouts to recipients in 190+ countries, hosted-checkout payins, bulk payouts, external bank and crypto accounts, withdrawals and reporting — plus an OAuth 2.0 / OIDC authorization server and a Wallet Resource (Connect) API that lets a partner application move value in and out of an individual user''s Airtm wallet on that user''s behalf.'
image: https://app.airtm.com/favicon.ico
layout: provider
modified: '2026-08-06'
name: Airtm
nav: Providers
network: true
overview: 'Airtm publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account Status API, Bulk Payments API, Bulk Payouts API, and 21 more. Tagged areas include Payments, Payouts, Cross-Border Payments, Fintech, and Digital Wallet.


  The Airtm catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airtm''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 37 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 1
  name: Airtm Rate Limits
  slug: airtm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Airtm API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 11
  slug: airtm-rules
scopes:
- name: Airtm Scopes
  scope_count: 8
  slug: airtm-scopes
  summary_line: 8 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 19.5
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.11
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 73.2
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airtm/airtm-2026-08-07T161117.png
security:
- kind: authentication
  name: Airtm Authentication
  slug: airtm-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Airtm Domain Security
  slug: airtm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Airtm Vulnerability Disclosure
  slug: airtm-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Airtm Trust Center
  slug: airtm-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: Run a bulk payout with Airtm
  slug: airtm-bulk-payout
- name: Collect a payment with an Airtm payin
  slug: airtm-collect-payin
- name: Generate and download an Airtm activity report
  slug: airtm-reporting-and-reconciliation
- name: Send a single payout with Airtm
  slug: airtm-single-payout
- name: Move funds in an Airtm user's wallet via OAuth (Connect)
  slug: airtm-wallet-connect-transfer
slug: airtm
tags:
- Payments
- Payouts
- Cross-Border Payments
- Fintech
- Digital Wallet
- Stablecoins
- USDC
- Stellar
- Mass Payouts
- Remittances
- Latin America
- Emerging Markets
- Money Services Business
- OAuth
- Authentication
website: https://www.airtm.com/
---
