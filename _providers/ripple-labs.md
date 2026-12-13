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
  band: agent-native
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
    idempotency: documented
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 96
  human_in_the_loop: 0
  name: Ripple Labs Agentic Access
  operation_count: 201
  slug: ripple-labs-agentic-access
  summary_line: 201 operations · 96 acting
api_count: 5
apis:
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage addresses
  name: Ripple Labs Addresses API
  slug: ripple-labs-addresses-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage credentials
  name: Ripple Labs API Credentials API
  slug: ripple-labs-api-credentials-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: 'Use these operations to audit your accounts. | Operation | Method | Description | | -- | -- | -- | | [Get audits](/products/payments-odl/api-docs/ripplenet/reference/openapi/auditing/getaudits) | GET '
  name: Ripple Labs Auditing API
  slug: ripple-labs-auditing-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use this API operation to manage your authentication tokens. | Operation | Method | Description | | --------- | ------ | ----------- | | [Obtain an access token](#operation/getAccessToken) | POST | Re
  name: Ripple Labs Authentication API
  slug: ripple-labs-authentication-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to view balances and statements for a ledger. | Operation | Method | Description | | -- | -- | -- | | [Get balances](/products/payments-odl/api-docs/ripplenet/reference/openapi/ba
  name: Ripple Labs Balances and statements API
  slug: ripple-labs-balances-and-statements-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to view balances
  name: Ripple Labs Balances API
  slug: ripple-labs-balances-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to perform beneficiary confirmations. | Operation | Method | Description | | -- | -- | -- | | [Get account lookup by status](/products/payments-odl/api-docs/ripplenet/reference/op
  name: Ripple Labs Beneficiary confirmation API
  slug: ripple-labs-beneficiary-confirmation-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage counterparties
  name: Ripple Labs Counterparties API
  slug: ripple-labs-counterparties-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to view RippleNet Server health. | Operation | Method | Description | | -- | -- | -- | | [Check health](/products/payments-odl/api-docs/ripplenet/reference/openapi/diagnostics/che
  name: Ripple Labs Diagnostics API
  slug: ripple-labs-diagnostics-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage exchange transfers. | Operation | Method | Description | | -- | -- | -- | | [Get exchange transfers](/products/payments-odl/api-docs/ripplenet/reference/openapi/exchange
  name: Ripple Labs Exchange transfers API
  slug: ripple-labs-exchange-transfers-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to configure fees. | Operation | Method | Description | | -- | -- | -- | | [Get fees](/products/payments-odl/api-docs/ripplenet/reference/openapi/fees/getfees) | GET | List all fe
  name: Ripple Labs Fees API
  slug: ripple-labs-fees-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to retrieve liquidations from the Smart Liquidation service. | Operation | Method | Description | | -- | -- | -- | | [Get liquidations](#operation/getLiquidations) | GET | List al
  name: Ripple Labs Liquidations API
  slug: ripple-labs-liquidations-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these API operations to obtain details about market-capitalization supply for a stablecoin currency. | Operation | Method | Description | | --------- | ------ | ----------- | | [Get total supply](
  name: Ripple Labs Market Cap API
  slug: ripple-labs-market-cap-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: ''
  name: Ripple Labs Non-orchestration payments API
  slug: ripple-labs-non-orchestration-payments-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: ''
  name: Ripple Labs Orchestration payments API
  slug: ripple-labs-orchestration-payments-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage payment expirations. | Operation | Method | Description | | -- | -- | -- | | [Get payment expiry by ID](/products/payments-odl/api-docs/ripplenet/reference/openapi/payme
  name: Ripple Labs Payment expiration API
  slug: ripple-labs-payment-expiration-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Payout Method operations let receivers create and manage payout methods. Senders can generate quotes based on these receiver payout methods. | Operation | Method | Description | | -- | -- | -- | | [Cr
  name: Ripple Labs Payout method API
  slug: ripple-labs-payout-method-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to configure your RippleNet platform accounts. | Operation | Method | Description | | -- | -- | -- | | [Create platform](/products/payments-odl/api-docs/ripplenet/reference/openap
  name: Ripple Labs Platform accounts API
  slug: ripple-labs-platform-accounts-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage connections policies
  name: Ripple Labs Policies API
  slug: ripple-labs-policies-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to configure your RippleNet pool accounts. | Operation | Method | Description | | -- | -- | -- | | [Get all pool accounts](/products/payments-odl/api-docs/ripplenet/reference/open
  name: Ripple Labs Pool accounts API
  slug: ripple-labs-pool-accounts-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage quote expirations. | Operation | Method | Description | | -- | -- | -- | | [List quote expiries](/products/payments-odl/api-docs/ripplenet/reference/openapi/quote-expira
  name: Ripple Labs Quote expiration API
  slug: ripple-labs-quote-expiration-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage your quotes. | Operation | Method | Description | | -- | -- | -- | | [Accept quote](/products/payments-odl/api-docs/ripplenet/reference/openapi/quotes/acceptquote) | POS
  name: Ripple Labs Quotes API
  slug: ripple-labs-quotes-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: 'Use these operations to manage your rates. | Operation | Method | Description | | -- | -- | -- | | [Get rates](/products/payments-odl/api-docs/ripplenet/reference/openapi/rates/getrates) | GET | Gets '
  name: Ripple Labs Rates API
  slug: ripple-labs-rates-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: The Report Service API provides `PAYMENT_OPS`, `RECON`, and `FAILURE_CONVERSION_SSA` reports in either CSV or JSON format.
  name: Ripple Labs Reports API
  slug: ripple-labs-reports-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to interact with your payment requests. | Operation | Method | Description | | -- | -- | -- | | [Get requests for payment](/products/payments-odl/api-docs/ripplenet/reference/open
  name: Ripple Labs Request for payment API
  slug: ripple-labs-request-for-payment-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage sweep configurations
  name: Ripple Labs Sweep Configurations API
  slug: ripple-labs-sweep-configurations-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage organization tags
  name: Ripple Labs Tags API
  slug: ripple-labs-tags-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage transactions
  name: Ripple Labs Transactions API
  slug: ripple-labs-transactions-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: The Transactions - Sweep API from Ripple Labs — 2 operation(s) for transactions - sweep.
  name: Ripple Labs Transactions - Sweep API
  slug: ripple-labs-transactions-sweep-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage XRP specific transactions
  name: Ripple Labs Transactions - XRP API
  slug: ripple-labs-transactions-xrp-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage your transfers. | Operation | Method | Description | | -- | -- | -- | | [Get transfers](/products/payments-odl/api-docs/ripplenet/reference/openapi/transfers/gettransfer
  name: Ripple Labs Transfers API
  slug: ripple-labs-transfers-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage vault tags
  name: Ripple Labs Vault Tags API
  slug: ripple-labs-vault-tags-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage vaults
  name: Ripple Labs Vaults API
  slug: ripple-labs-vaults-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage wallet tags
  name: Ripple Labs Wallet Tags API
  slug: ripple-labs-wallet-tags-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage wallets
  name: Ripple Labs Wallets API
  slug: ripple-labs-wallets-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage webhooks
  name: Ripple Labs Webhooks API
  slug: ripple-labs-webhooks-api
artifact_total: 82
asyncapis:
- description: ''
  name: Ripple Labs Stablecoin Webhooks
  slug: ripple-labs-stablecoin-webhooks
collections:
- collection_type: open
  name: Palisade Addresses API
  slug: open-ripple-labs-addresses-api
- collection_type: open
  name: Palisade Addresses API Credentials API
  slug: open-ripple-labs-api-credentials-api
- collection_type: open
  name: Palisade Addresses Auditing API
  slug: open-ripple-labs-auditing-api
- collection_type: open
  name: Palisade Addresses Authentication API
  slug: open-ripple-labs-authentication-api
- collection_type: open
  name: Palisade Addresses Balances and statements API
  slug: open-ripple-labs-balances-and-statements-api
- collection_type: open
  name: Palisade Addresses Balances API
  slug: open-ripple-labs-balances-api
- collection_type: open
  name: Palisade Addresses Beneficiary confirmation API
  slug: open-ripple-labs-beneficiary-confirmation-api
- collection_type: open
  name: Palisade Addresses Counterparties API
  slug: open-ripple-labs-counterparties-api
- collection_type: open
  name: Palisade Addresses Diagnostics API
  slug: open-ripple-labs-diagnostics-api
- collection_type: open
  name: Palisade Addresses Exchange transfers API
  slug: open-ripple-labs-exchange-transfers-api
- collection_type: open
  name: Palisade Addresses Fees API
  slug: open-ripple-labs-fees-api
- collection_type: open
  name: Palisade Addresses Liquidations API
  slug: open-ripple-labs-liquidations-api
- collection_type: open
  name: Palisade Addresses Market Cap API
  slug: open-ripple-labs-market-cap-api
- collection_type: open
  name: Palisade Addresses Non-orchestration payments API
  slug: open-ripple-labs-non-orchestration-payments-api
- collection_type: open
  name: Palisade Addresses Orchestration payments API
  slug: open-ripple-labs-orchestration-payments-api
- collection_type: open
  name: Palisade Addresses Payment expiration API
  slug: open-ripple-labs-payment-expiration-api
- collection_type: open
  name: Palisade Addresses Payout method API
  slug: open-ripple-labs-payout-method-api
- collection_type: open
  name: Palisade Addresses Platform accounts API
  slug: open-ripple-labs-platform-accounts-api
- collection_type: open
  name: Palisade Addresses Policies API
  slug: open-ripple-labs-policies-api
- collection_type: open
  name: Palisade Addresses Pool accounts API
  slug: open-ripple-labs-pool-accounts-api
- collection_type: open
  name: Palisade Addresses Quote expiration API
  slug: open-ripple-labs-quote-expiration-api
- collection_type: open
  name: Palisade Addresses Quotes API
  slug: open-ripple-labs-quotes-api
- collection_type: open
  name: Palisade Addresses Rates API
  slug: open-ripple-labs-rates-api
- collection_type: open
  name: Palisade Addresses Reports API
  slug: open-ripple-labs-reports-api
- collection_type: open
  name: Palisade Addresses Request for payment API
  slug: open-ripple-labs-request-for-payment-api
- collection_type: open
  name: Palisade Addresses Sweep Configurations API
  slug: open-ripple-labs-sweep-configurations-api
- collection_type: open
  name: Palisade Addresses Tags API
  slug: open-ripple-labs-tags-api
- collection_type: open
  name: Palisade Addresses Transactions API
  slug: open-ripple-labs-transactions-api
- collection_type: open
  name: Palisade Addresses Transactions - Sweep API
  slug: open-ripple-labs-transactions-sweep-api
- collection_type: open
  name: Palisade Addresses Transactions - XRP API
  slug: open-ripple-labs-transactions-xrp-api
- collection_type: open
  name: Palisade Addresses Transfers API
  slug: open-ripple-labs-transfers-api
- collection_type: open
  name: Palisade Addresses Vault Tags API
  slug: open-ripple-labs-vault-tags-api
- collection_type: open
  name: Palisade Addresses Vaults API
  slug: open-ripple-labs-vaults-api
- collection_type: open
  name: Palisade Addresses Wallet Tags API
  slug: open-ripple-labs-wallet-tags-api
- collection_type: open
  name: Palisade Addresses Wallets API
  slug: open-ripple-labs-wallets-api
- collection_type: open
  name: Palisade Addresses Webhooks API
  slug: open-ripple-labs-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ripple-labs/capabilities/ripple-labs-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ripple-labs-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/security/ripple-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ripple-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/security/ripple-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripple-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/agentic-access/ripple-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ripple-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/scopes/ripple-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ripple-labs-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/authentication/ripple-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ripple-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ripple.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ripple.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ripple.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ripple.com/products/stablecoin/api/reference/rlusd-openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ripple.com/products/stablecoin/api/get-started
- group: company
  title: ''
  type: Blog
  url: https://ripple.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ripple
- group: operate
  title: ''
  type: Support
  url: https://ripple.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ripple.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripple.com/legal/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://ripple.com/security/
- group: design
  href: https://artifacts.apis.io/ripple-labs/conformance/ripple-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripple-labs-conformance.yml
- group: build
  href: https://artifacts.apis.io/ripple-labs/packages/ripple-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ripple-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ripple-labs/packages/ripple-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ripple-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/well-known/ripple-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ripple-labs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/mcp/ripple-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ripple-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/llms/ripple-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripple-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/ripple-labs/errors/ripple-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ripple-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/lifecycle/ripple-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ripple-labs-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ripple.com/products/stablecoin/api/change-history
- group: start
  href: https://artifacts.apis.io/ripple-labs/sandbox/ripple-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ripple-labs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/conventions/ripple-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ripple-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/conventions/ripple-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ripple-labs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ripple-labs/changelog/ripple-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ripple-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/data-model/ripple-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripple-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/asyncapi/ripple-labs-stablecoin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ripple-labs-stablecoin-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-rlusd-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripple-labs-rlusd-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-ripplenet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripple-labs-ripplenet-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-report-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripple-labs-report-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-smart-liquidation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripple-labs-smart-liquidation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-palisade-wallet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripple-labs-palisade-wallet-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ripple-labs/terms/ripple-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ripple-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/privacy/ripple-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ripple-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/compliance/ripple-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ripple-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/eligibility/ripple-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ripple-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ripple-labs/ai-preferences/ripple-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ripple-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ripple-labs/data-license/ripple-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ripple-labs-data-license.yml
created: '2026-07-17'
description: Ripple (legally Ripple Labs Inc.) is a blockchain and crypto-enabled financial infrastructure company whose developer surface spans Ripple Payments (RippleNet Server API, On-Demand Liquidity, Payments Direct, Report Service, and Smart Liquidation), the RLUSD stablecoin "Ripple Mint" API, and Palisade Wallet-as-a-Service for institutional digital-asset custody. Its APIs let banks, fintechs, and enterprises move money cross-border, mint and redeem the RLUSD stablecoin, run treasury and reporting, and custody digital assets. Ripple also stewards the open-source XRP Ledger (documented at xrpl.org) with first-party client libraries xrpl.js and xrpl-py. Product documentation lives at docs.ripple.com; the legacy ripplelabs.com domain redirects to ripple.com.
image: https://ripple.com/favicon.ico
layout: provider
mcp_servers:
- description: Ripple's product documentation (docs.ripple.com) is served on the Redocly platform, which exposes a hosted, OAuth-protected Model Context Protocol server over the docs and API references. An MCP clien
  name: Ripple Labs MCP Server
  slug: ripple-docs
modified: '2026-07-21'
name: Ripple Labs
nav: Providers
network: true
overview: 'Ripple Labs publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Addresses API, API Credentials API, Auditing API, and 33 more. Tagged areas include Company, Financial Services, Payments, Cross-Border Payments, and Blockchain.


  The Ripple Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ripple Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, sandbox, and 37 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ripple Labs API Rules
  rule_count: 59
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 22
  slug: ripple-labs-rules
scopes:
- name: Ripple Labs Scopes
  scope_count: 2
  slug: ripple-labs-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.63
      facet: regulatory
      mean: 19.5
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.68
  coverage:
    artifact_dirs: 39
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 60.3
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/ripple-labs/ripple-labs-2026-08-17T081609.png
security:
- kind: authentication
  name: Ripple Labs Authentication
  slug: ripple-labs-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Ripple Labs Domain Security
  slug: ripple-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ripple Labs Trust Center
  slug: ripple-labs-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Approve a flexible RLUSD redemption
  slug: ripple-labs-approve-flexible-redemption
- name: List and inspect RLUSD stablecoin transactions
  slug: ripple-labs-list-stablecoin-transactions
slug: ripple-labs
tags:
- Company
- Financial Services
- Payments
- Cross-Border Payments
- Blockchain
- Cryptocurrency
- Stablecoins
- Digital Assets
- Custody
- Wallets
- Fintech
website: https://ripple.com
---
