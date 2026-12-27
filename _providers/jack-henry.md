---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Jack Henry & Associates Agentic Access
  operation_count: 52
  slug: jack-henry-agentic-access
  summary_line: 52 operations · 19 acting
api_count: 6
apis:
- baseURL: https://events.jackhenry.com
  baseurl_source: declared
  description: 'Real-time, pub/sub-based event streaming surface. Lets institutions and partners react to events emitted across Jack Henry''s platform (account events, transaction events, alert events, user-lifecycle '
  name: Enterprise Event System
  slug: enterprise-event-system
- description: Translation surface for the Symitar credit-union core. Query member accounts, post transactions, and execute PowerOn scripts.
  name: SymXchange
  slug: symxchange
- description: Customized bulk-data query interface for institution data. Sits alongside Data Hub for deeper analytics access.
  name: Operational Data Integration (ODI)
  slug: operational-data-integration-odi
- description: Provides deeper access to financial institution data for partners building analytics, BI, and personalization solutions on top of Jack Henry core systems.
  name: Data Hub
  slug: data-hub
- description: Cloud-native core banking platform — the next-generation successor surface alongside SilverLake, CIF 20/20, and Symitar. Targets modern API-first deployments for de novo banks and modernization progra
  name: Digital Core
  slug: digital-core
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Institution feature-flag map.
  name: Jack Henry & Associates Abilities API
  slug: jack-henry-abilities-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Deposit, loan, line-of-credit, and investment accounts.
  name: Jack Henry & Associates Accounts API
  slug: jack-henry-accounts-api
- baseURL: https://api.payments.jackhenry.com
  baseurl_source: contract
  description: ACH credit and debit origination.
  name: Jack Henry & Associates ACH Origination API
  slug: jack-henry-ach-origination-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Account and security alerts.
  name: Jack Henry & Associates Alerts API
  slug: jack-henry-alerts-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: OAuth authorization endpoint.
  name: Jack Henry & Associates Authorization API
  slug: jack-henry-authorization-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Bill-payment payees and payments.
  name: Jack Henry & Associates Bill Pay API
  slug: jack-henry-bill-pay-api
- baseURL: https://api.payments.jackhenry.com
  baseurl_source: contract
  description: Consumer and small-business bill pay.
  name: Jack Henry & Associates Bill Payments API
  slug: jack-henry-bill-payments-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Consumer account administration.
  name: Jack Henry & Associates Consumers API
  slug: jack-henry-consumers-api
- baseURL: https://jxchange.jackhenry.com
  baseurl_source: contract
  description: Customer (CIF) records.
  name: Jack Henry & Associates Customers API
  slug: jack-henry-customers-api
- baseURL: https://jxchange.jackhenry.com
  baseurl_source: contract
  description: DDA/savings/CD deposit accounts.
  name: Jack Henry & Associates Deposit Accounts API
  slug: jack-henry-deposit-accounts-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: OpenID Connect discovery and JWKS.
  name: Jack Henry & Associates Discovery API
  slug: jack-henry-discovery-api
- baseURL: https://jxchange.jackhenry.com
  baseurl_source: contract
  description: GL account inquiry.
  name: Jack Henry & Associates General Ledger API
  slug: jack-henry-general-ledger-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Sensitive operations requiring elevated authorization.
  name: Jack Henry & Associates High Risk Actions API
  slug: jack-henry-high-risk-actions-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Audit and activity history.
  name: Jack Henry & Associates History API
  slug: jack-henry-history-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Drive scheduled or emergency offline modes.
  name: Jack Henry & Associates Institution Offline Status API
  slug: jack-henry-institution-offline-status-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Public institution profile lookup.
  name: Jack Henry & Associates Institutions API
  slug: jack-henry-institutions-api
- baseURL: https://jxchange.jackhenry.com
  baseurl_source: contract
  description: Consumer and commercial loans.
  name: Jack Henry & Associates Loan Accounts API
  slug: jack-henry-loan-accounts-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Configure marketing/ad cards in the dashboard.
  name: Jack Henry & Associates Marketing Ads API
  slug: jack-henry-marketing-ads-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Two-way secure messaging with the institution.
  name: Jack Henry & Associates Messages API
  slug: jack-henry-messages-api
- baseURL: https://api.payments.jackhenry.com
  baseurl_source: contract
  description: Cross-rail routing and virtual accounts.
  name: Jack Henry & Associates Payments Orchestrator API
  slug: jack-henry-payments-orchestrator-api
- baseURL: https://api.payments.jackhenry.com
  baseurl_source: contract
  description: P2P transfers via partner networks.
  name: Jack Henry & Associates Peer To Peer API
  slug: jack-henry-peer-to-peer-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Bridge handshake and lifecycle.
  name: Jack Henry & Associates Plugin Bridge API
  slug: jack-henry-plugin-bridge-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Plugin metadata published by the host.
  name: Jack Henry & Associates Plugin Configuration API
  slug: jack-henry-plugin-configuration-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Configure external applications and plugins.
  name: Jack Henry & Associates Plugin Management API
  slug: jack-henry-plugin-management-api
- baseURL: https://api.payments.jackhenry.com
  baseurl_source: contract
  description: Consumer and commercial RDC.
  name: Jack Henry & Associates Remote Deposit Capture API
  slug: jack-henry-remote-deposit-capture-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Operational and audit reports.
  name: Jack Henry & Associates Reports API
  slug: jack-henry-reports-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Routing number validation.
  name: Jack Henry & Associates Routing Numbers API
  slug: jack-henry-routing-numbers-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: User segments for targeted experiences.
  name: Jack Henry & Associates Segments API
  slug: jack-henry-segments-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: OAuth token exchange.
  name: Jack Henry & Associates Token API
  slug: jack-henry-token-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Account-to-account and external transfers.
  name: Jack Henry & Associates Transfers API
  slug: jack-henry-transfers-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Profile and identity of the authenticated user.
  name: Jack Henry & Associates User API
  slug: jack-henry-user-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Authenticated user/account context surfaced to a plugin.
  name: Jack Henry & Associates User Context API
  slug: jack-henry-user-context-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Zelle peer-to-peer payments.
  name: Jack Henry & Associates Zelle API
  slug: jack-henry-zelle-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Debit and credit card management.
  name: Jack Henry & Associates Cards API
  slug: jack-henry-cards-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Posted and pending transactions per account.
  name: Jack Henry & Associates Transactions API
  slug: jack-henry-transactions-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: OpenID Connect UserInfo endpoint.
  name: Jack Henry & Associates User Info API
  slug: jack-henry-user-info-api
- baseURL: https://api.banno.com
  baseurl_source: declared
  description: Outbound wire requests.
  name: Jack Henry & Associates Wire Transfers API
  slug: jack-henry-wire-transfers-api
artifact_total: 176
asyncapis:
- description: Real-time, pub/sub-based event system for Jack Henry platform events. Lets partners and institutions subscribe to account events, transaction events, alert events, and user-lifecycle events without po
  name: Jack Henry Enterprise Event System
  slug: enterprise-event-system-asyncapi
collections:
- collection_type: open
  name: Banno Admin API
  slug: open-banno-admin-api
- collection_type: open
  name: Banno Authentication Framework
  slug: open-banno-authentication-framework
- collection_type: open
  name: Banno Consumer API
  slug: open-banno-consumer-api
- collection_type: open
  name: Banno Plugin Framework
  slug: open-banno-plugin-framework
- collection_type: open
  name: Banno Admin Abilities API
  slug: open-jack-henry-abilities-api
- collection_type: open
  name: Banno Admin Abilities Accounts API
  slug: open-jack-henry-accounts-api
- collection_type: open
  name: Banno Admin Abilities ACH Origination API
  slug: open-jack-henry-ach-origination-api
- collection_type: open
  name: Banno Admin Abilities Alerts API
  slug: open-jack-henry-alerts-api
- collection_type: open
  name: Banno Admin Abilities Authorization API
  slug: open-jack-henry-authorization-api
- collection_type: open
  name: Banno Admin Abilities Bill Pay API
  slug: open-jack-henry-bill-pay-api
- collection_type: open
  name: Banno Admin Abilities Bill Payments API
  slug: open-jack-henry-bill-payments-api
- collection_type: open
  name: Banno Admin Abilities Cards API
  slug: open-jack-henry-cards-api
- collection_type: open
  name: Banno Admin Abilities Consumers API
  slug: open-jack-henry-consumers-api
- collection_type: open
  name: Banno Admin Abilities Customers API
  slug: open-jack-henry-customers-api
- collection_type: open
  name: Banno Admin Abilities Deposit Accounts API
  slug: open-jack-henry-deposit-accounts-api
- collection_type: open
  name: Banno Admin Abilities Discovery API
  slug: open-jack-henry-discovery-api
- collection_type: open
  name: Banno Admin Abilities General Ledger API
  slug: open-jack-henry-general-ledger-api
- collection_type: open
  name: Banno Admin Abilities High Risk Actions API
  slug: open-jack-henry-high-risk-actions-api
- collection_type: open
  name: Banno Admin Abilities History API
  slug: open-jack-henry-history-api
- collection_type: open
  name: Banno Admin Abilities Institution Offline Status API
  slug: open-jack-henry-institution-offline-status-api
- collection_type: open
  name: Banno Admin Abilities Institutions API
  slug: open-jack-henry-institutions-api
- collection_type: open
  name: Banno Admin Abilities Loan Accounts API
  slug: open-jack-henry-loan-accounts-api
- collection_type: open
  name: Banno Admin Abilities Marketing Ads API
  slug: open-jack-henry-marketing-ads-api
- collection_type: open
  name: Banno Admin Abilities Messages API
  slug: open-jack-henry-messages-api
- collection_type: open
  name: Banno Admin Abilities Payments Orchestrator API
  slug: open-jack-henry-payments-orchestrator-api
- collection_type: open
  name: Jack Henry Payments
  slug: open-jack-henry-payments
- collection_type: open
  name: Banno Admin Abilities Peer To Peer API
  slug: open-jack-henry-peer-to-peer-api
- collection_type: open
  name: Banno Admin Abilities Plugin Bridge API
  slug: open-jack-henry-plugin-bridge-api
- collection_type: open
  name: Banno Admin Abilities Plugin Configuration API
  slug: open-jack-henry-plugin-configuration-api
- collection_type: open
  name: Banno Admin Abilities Plugin Management API
  slug: open-jack-henry-plugin-management-api
- collection_type: open
  name: Banno Admin Abilities Remote Deposit Capture API
  slug: open-jack-henry-remote-deposit-capture-api
- collection_type: open
  name: Banno Admin Abilities Reports API
  slug: open-jack-henry-reports-api
- collection_type: open
  name: Banno Admin Abilities Routing Numbers API
  slug: open-jack-henry-routing-numbers-api
- collection_type: open
  name: Banno Admin Abilities Segments API
  slug: open-jack-henry-segments-api
- collection_type: open
  name: Banno Admin Abilities Token API
  slug: open-jack-henry-token-api
- collection_type: open
  name: Banno Admin Abilities Transactions API
  slug: open-jack-henry-transactions-api
- collection_type: open
  name: Banno Admin Abilities Transfers API
  slug: open-jack-henry-transfers-api
- collection_type: open
  name: Banno Admin Abilities User API
  slug: open-jack-henry-user-api
- collection_type: open
  name: Banno Admin Abilities User Context API
  slug: open-jack-henry-user-context-api
- collection_type: open
  name: Banno Admin Abilities UserInfo API
  slug: open-jack-henry-userinfo-api
- collection_type: open
  name: Banno Admin Abilities Wire Transfers API
  slug: open-jack-henry-wire-transfers-api
- collection_type: open
  name: Banno Admin Abilities Zelle API
  slug: open-jack-henry-zelle-api
- collection_type: open
  name: jXchange REST
  slug: open-jxchange-rest
common:
- group: agent
  href: https://artifacts.apis.io/jack-henry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jackhenry.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.jackhenry.com/contact-us/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jackhenry.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/jxchange-rest-rules.yml
  title: ''
  type: Spectral
  url: rules/jxchange-rest-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/jack-henry-rules.yml
  title: ''
  type: Spectral
  url: rules/jack-henry-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/jack-henry-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/jack-henry-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/jack-henry-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jack-henry-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/jack-henry-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jack-henry-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/banno-consumer-api-rules.yml
  title: ''
  type: Spectral
  url: rules/banno-consumer-api-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/rules/banno-admin-api-rules.yml
  title: ''
  type: Spectral
  url: rules/banno-admin-api-rules.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/json-ld/jack-henry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jack-henry-context.jsonld
- group: design
  href: https://artifacts.apis.io/jack-henry/vocabulary/jack-henry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jack-henry-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/data-model/jack-henry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jack-henry-data-model.yml
- group: design
  href: https://artifacts.apis.io/jack-henry/conformance/jack-henry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jack-henry-conformance.yml
- group: other
  href: https://artifacts.apis.io/jack-henry/hosts/jack-henry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jack-henry-hosts.yml
- group: build
  href: https://artifacts.apis.io/jack-henry/integrations/jack-henry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jack-henry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jack-henry/vendors/jack-henry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jack-henry-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/jack-henry/plans/jack-henry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jack-henry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jack-henry/rate-limits/jack-henry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jack-henry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jack-henry/finops/jack-henry-finops.yml
  title: ''
  type: FinOps
  url: finops/jack-henry-finops.yml
- group: other
  href: https://artifacts.apis.io/jack-henry/capabilities/jack-henry-capability-edges.yml
  title: Jack Henry & Associates Business Capability Map
  type: CapabilityMap
  url: capabilities/jack-henry-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jack-henry/agentic-access/jack-henry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jack-henry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jack-henry/security/jack-henry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jack-henry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jack-henry/authentication/jack-henry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jack-henry-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.jackhenry.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jackhenry.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://banno.github.io/open-api-docs/
- group: company
  title: ''
  type: Blog
  url: https://www.jackhenry.com/fintalk
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.jackhenry.com/news-releases
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.jackhenry.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Banno
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/banno-digital-toolkit
- group: operate
  title: ''
  type: Status
  url: https://status.banno.com/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/JackHenryAssociates
coverage:
  checked: '2026-12-09'
  detail: Jack Henry developer site provides HTML documentation without any OpenAPI/GraphQL/AsyncAPI files.
  evidence:
  - status: 200
    url: https://jackhenry.dev/open-api-docs/consumer-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: 'Jack Henry & Associates (Nasdaq: JKHY) is an S&P 500 financial technology company that provides core banking, payments, lending, digital banking, and fraud-prevention technology to community and regional financial institutions in the United States. Approximately 7,400 client institutions and ~7,240 associates as of fiscal year-end June 30, 2025. The developer surface centers on the Banno Digital Toolkit (Plugin Framework, Consumer API, Admin API, Authentication Framework), the jXchange and SymXchange core banking translation APIs, the Payments Orchestrator + rails (ACH, A2A/Wire, Bill Pay, RDC, Cards, Zelle), the Enterprise Event System, Operational Data Integration (ODI), and the Digital Core. Banno''s developer documentation site at jackhenry.dev is mirrored at banno.github.io/open-api-docs.'
examples:
- key_count: 13
  name: Banno Admin Institution Abilities Response Example
  slug: banno-admin-institution-abilities-response-example
- key_count: 6
  name: Banno Consumer Create Transfer Request Example
  slug: banno-consumer-create-transfer-request-example
- key_count: 8
  name: Banno Consumer Create Transfer Response Example
  slug: banno-consumer-create-transfer-response-example
- key_count: 1
  name: Banno Consumer List Accounts Response Example
  slug: banno-consumer-list-accounts-response-example
- key_count: 2
  name: Banno Consumer List Transactions Response Example
  slug: banno-consumer-list-transactions-response-example
- key_count: 9
  name: Jxchange Customer Response Example
  slug: jxchange-customer-response-example
- key_count: 8
  name: Payments Ach Credit Request Example
  slug: payments-ach-credit-request-example
- key_count: 5
  name: Payments Ach Credit Response Example
  slug: payments-ach-credit-response-example
- key_count: 7
  name: Payments Orchestrator Route Request Example
  slug: payments-orchestrator-route-request-example
- key_count: 4
  name: Payments Orchestrator Route Response Example
  slug: payments-orchestrator-route-response-example
finops:
- has_sources: true
  method: generated
  name: Jack Henry & Associates Finops
  primary_unit: ''
  service_category: ''
  slug: jack-henry-finops
  template: true
image: https://avatars.githubusercontent.com/u/1130370?s=200&v=4
json_schemas:
- name: Banno Account
  property_count: 14
  slug: banno-account
- name: Banno Institution Abilities Map
  property_count: 0
  slug: banno-institution-abilities
- name: Banno Transaction
  property_count: 13
  slug: banno-transaction
- name: Banno Transfer
  property_count: 8
  slug: banno-transfer
- name: AbilitiesMap
  property_count: 0
  slug: jack-henry-abilities-map
- name: Account
  property_count: 14
  slug: jack-henry-account
- name: AchCreditRequest
  property_count: 8
  slug: jack-henry-ach-credit-request
- name: AchDebitRequest
  property_count: 8
  slug: jack-henry-ach-debit-request
- name: AchTransaction
  property_count: 5
  slug: jack-henry-ach-transaction
- name: AdRequest
  property_count: 7
  slug: jack-henry-ad-request
- name: Ad
  property_count: 9
  slug: jack-henry-ad
- name: Alert
  property_count: 5
  slug: jack-henry-alert
- name: BillPayPaymentRequest
  property_count: 5
  slug: jack-henry-bill-pay-payment-request
- name: BillPayPayment
  property_count: 6
  slug: jack-henry-bill-pay-payment
- name: BillPaymentRequest
  property_count: 5
  slug: jack-henry-bill-payment-request
- name: BillPayment
  property_count: 4
  slug: jack-henry-bill-payment
- name: CardAuthRequest
  property_count: 5
  slug: jack-henry-card-auth-request
- name: CardAuthResult
  property_count: 5
  slug: jack-henry-card-auth-result
- name: Card
  property_count: 6
  slug: jack-henry-card
- name: Consumer
  property_count: 7
  slug: jack-henry-consumer
- name: ContactInfo
  property_count: 3
  slug: jack-henry-contact-info
- name: CoreTransaction
  property_count: 9
  slug: jack-henry-core-transaction
- name: Customer
  property_count: 9
  slug: jack-henry-customer
- name: DepositAccount
  property_count: 9
  slug: jack-henry-deposit-account
- name: Discovery
  property_count: 8
  slug: jack-henry-discovery
- name: GLAccount
  property_count: 5
  slug: jack-henry-glaccount
- name: HighRiskAction
  property_count: 5
  slug: jack-henry-high-risk-action
- name: HistoryEvent
  property_count: 7
  slug: jack-henry-history-event
- name: Institution
  property_count: 5
  slug: jack-henry-institution
- name: Jwks
  property_count: 1
  slug: jack-henry-jwks
- name: LoanAccount
  property_count: 11
  slug: jack-henry-loan-account
- name: Message
  property_count: 6
  slug: jack-henry-message
- name: OfflineStatus
  property_count: 4
  slug: jack-henry-offline-status
- name: OrchestratorRequest
  property_count: 7
  slug: jack-henry-orchestrator-request
- name: OrchestratorResult
  property_count: 4
  slug: jack-henry-orchestrator-result
- name: P2PRequest
  property_count: 5
  slug: jack-henry-p2-prequest
- name: P2PTransfer
  property_count: 3
  slug: jack-henry-p2-ptransfer
- name: Payee
  property_count: 6
  slug: jack-henry-payee
- name: PluginContext
  property_count: 5
  slug: jack-henry-plugin-context
- name: PluginManifest
  property_count: 6
  slug: jack-henry-plugin-manifest
- name: Plugin
  property_count: 7
  slug: jack-henry-plugin
- name: RdcDeposit
  property_count: 4
  slug: jack-henry-rdc-deposit
- name: Report
  property_count: 5
  slug: jack-henry-report
- name: RoutingNumber
  property_count: 4
  slug: jack-henry-routing-number
- name: SegmentRequest
  property_count: 3
  slug: jack-henry-segment-request
- name: Segment
  property_count: 4
  slug: jack-henry-segment
- name: TokenResponse
  property_count: 6
  slug: jack-henry-token-response
- name: Transaction
  property_count: 14
  slug: jack-henry-transaction
- name: TransferRequest
  property_count: 6
  slug: jack-henry-transfer-request
- name: Transfer
  property_count: 8
  slug: jack-henry-transfer
- name: UserInfo
  property_count: 7
  slug: jack-henry-user-info
- name: User
  property_count: 7
  slug: jack-henry-user
- name: WireRequest
  property_count: 7
  slug: jack-henry-wire-request
- name: Wire
  property_count: 5
  slug: jack-henry-wire
- name: WireTransferRequest
  property_count: 7
  slug: jack-henry-wire-transfer-request
- name: WireTransfer
  property_count: 8
  slug: jack-henry-wire-transfer
- name: ZellePaymentRequest
  property_count: 4
  slug: jack-henry-zelle-payment-request
- name: ZellePayment
  property_count: 6
  slug: jack-henry-zelle-payment
- name: jXchange Customer
  property_count: 9
  slug: jxchange-customer
- name: jXchange Loan Account
  property_count: 11
  slug: jxchange-loan-account
- name: Jack Henry Payments ACH Transaction
  property_count: 6
  slug: payments-ach-transaction
json_structures:
- name: Banno Account Structure
  property_count: 0
  slug: banno-account-structure
- name: Banno Transaction Structure
  property_count: 0
  slug: banno-transaction-structure
- name: Payments Orchestrator Request Structure
  property_count: 0
  slug: payments-orchestrator-request-structure
jsonld:
- class_count: 26
  name: Jack Henry Context
  property_count: 8
  slug: jack-henry-context
layout: provider
modified: '2026-05-23'
name: Jack Henry & Associates
nav: Providers
network: true
overview: 'Jack Henry & Associates publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Enterprise Event System, Abilities API, Accounts API, and 39 more. Tagged areas include Financial Services, Banking, Core Banking, Digital Banking, and Payments.


  The Jack Henry & Associates catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 7 Spectral governance rulesets.


  Jack Henry & Associates'' developer surface includes support, authentication, documentation, engineering blog, GitHub presence, Stack Overflow tag, status page, and 28 more developer resources.'
plans:
- name: Jack Henry & Associates Plans Pricing
  plan_count: 2
  slug: jack-henry-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Jack Henry & Associates Rate Limits
  slug: jack-henry-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Jack Henry & Associates — banno admin api rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: banno-admin-api-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Jack Henry & Associates — banno consumer api rules
  rule_count: 5
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 1
  slug: banno-consumer-api-rules
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Jack Henry & Associates — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: jack-henry-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Jack Henry & Associates — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: jack-henry-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Jack Henry & Associates — payments rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: jack-henry-payments-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Jack Henry & Associates API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: jack-henry-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Jack Henry & Associates — jxchange rest rules
  rule_count: 3
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 1
  slug: jxchange-rest-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 20.4
      score: 11.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.83
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 81.1
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jack-henry/jack-henry-2026-06-20T183648.png
security:
- kind: authentication
  name: Jack Henry & Associates Authentication
  slug: jack-henry-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Jack Henry & Associates Domain Security
  slug: jack-henry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: jack-henry-bill-pay
  slug: jack-henry-bill-pay
  url: https://artifacts.apis.io/jack-henry/skills/jack-henry-bill-pay.md
- name: jack-henry-cards-authorization
  slug: jack-henry-cards-authorization
  url: https://artifacts.apis.io/jack-henry/skills/jack-henry-cards-authorization.md
slug: jack-henry
tags:
- Financial Services
- Banking
- Core Banking
- Digital Banking
- Payments
- Lending
- Fraud Prevention
- Open Banking
- Community Banks
- Credit Union
- Fintech
- OAuth
- OpenID Connect
- Real-Time
- Authentication
website: https://www.jackhenry.com/
---
