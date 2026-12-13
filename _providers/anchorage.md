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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 78
  human_in_the_loop: 0
  name: Anchorage Digital Agentic Access
  operation_count: 185
  slug: anchorage-agentic-access
  summary_line: 185 operations · 78 acting
api_count: 2
apis:
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: 'These endpoints allow the user to create and retrieve deposit addresses for specific assets. # Verifying Deposit Addresses The addresses REST API endpoints return signatures of the address strings and'
  name: Anchorage Digital Addresses API
  slug: anchorage-addresses-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Anti-Money Laundering compliance endpoints
  name: Anchorage Digital AML API
  slug: anchorage-aml-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow querying information about the current API key in use.
  name: Anchorage Digital API Key API
  slug: anchorage-api-key-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Descriptions of supported asset types
  name: Anchorage Digital Asset Types API
  slug: anchorage-asset-types-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for querying supported asset types, networks, and wallet key compatibility
  name: Anchorage Digital Asset Types & Networks API
  slug: anchorage-asset-types-networks-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Atlas Settlement Network API from Anchorage Digital — 9 operation(s) for atlas settlement network.
  name: Anchorage Digital Atlas Settlement Network API
  slug: anchorage-atlas-settlement-network-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for querying wallet balances and staking positions
  name: Anchorage Digital Balances API
  slug: anchorage-balances-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Collateral Management API from Anchorage Digital — 8 operation(s) for collateral management.
  name: Anchorage Digital Collateral Management API
  slug: anchorage-collateral-management-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Deposit Attribution is the process of gathering information about the originator of a given deposit. Once a deposit is initiated this process is automatically started being represented by a Deposit At
  name: Anchorage Digital Deposit Attribution API
  slug: anchorage-deposit-attribution-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for managing fiat bank payments and accounts
  name: Anchorage Digital Fiat Banking Operations API
  slug: anchorage-fiat-banking-operations-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow clients/partner institutions to start the customer onboarding process for a B2B2B/B2B2C end customer who would not be using the Anchorage Digital applications directly. They coll
  name: Anchorage Digital Onboarding API
  slug: anchorage-onboarding-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Endpoints for stablecoin conversion operations including issuance and redemption
  name: Anchorage Digital Stablecoins API
  slug: anchorage-stablecoins-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Statements API from Anchorage Digital — 4 operation(s) for statements.
  name: Anchorage Digital Statements API
  slug: anchorage-statements-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow the organization to manage subaccounts.
  name: Anchorage Digital Subaccounts API
  slug: anchorage-subaccounts-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow creating, applying, removing, and searching tags on operations.
  name: Anchorage Digital Tagging API
  slug: anchorage-tagging-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow the organization to manage tax. ** UNDER DEVELOPMENT **
  name: Anchorage Digital Tax API
  slug: anchorage-tax-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for managing tax accounts and cost basis reporting
  name: Anchorage Digital Tax Reporting API
  slug: anchorage-tax-reporting-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: API endpoints for managing RFQ, Market or Limit orders [Anchorage Digital websocket API documentation.](https://anchorage-wsapi.netlify.app/)
  name: Anchorage Digital Trading API
  slug: anchorage-trading-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for constructing and signing transactions via the Construct API
  name: Anchorage Digital Transaction Construction API
  slug: anchorage-transaction-construction-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for creating transactions with managed fees and replay protection
  name: Anchorage Digital Transaction Creation API
  slug: anchorage-transaction-creation-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Transactions include all of the blockchain actions that affect your vault balances, such as withdrawals, deposits, transfers, and participation actions. Each transaction may have a corresponding block
  name: Anchorage Digital Transactions API
  slug: anchorage-transactions-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow you to transfer assets from one of your API-enabled vaults to *another resource custodied by Anchorage Digital*.
  name: Anchorage Digital Transfers API
  slug: anchorage-transfers-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Trusted Destinations API from Anchorage Digital — 4 operation(s) for trusted destinations.
  name: Anchorage Digital Trusted Destinations API
  slug: anchorage-trusted-destinations-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: An Anchorage Digital organization has one or more vaults. Each vault may contain one or more assets which are held in wallets. Each wallet may be comprised of one or more addresses depending on the ty
  name: Anchorage Digital Vaults API
  slug: anchorage-vaults-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow access to vesting balance information for allocations.
  name: Anchorage Digital Vesting API
  slug: anchorage-vesting-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for creating and signing transactions that your organization broadcasts on-chain
  name: Anchorage Digital Wallet Operations API
  slug: anchorage-wallet-operations-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: A vault has one or more wallets. Each wallet is a collection of one or more addresses depending on the asset type. A wallet is created for a particular blockchain network, e.g. Bitcoin, Ethereum, etc.
  name: Anchorage Digital Wallets API
  slug: anchorage-wallets-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Webhook Notifications API from Anchorage Digital — 6 operation(s) for webhook notifications.
  name: Anchorage Digital Webhook Notifications API
  slug: anchorage-webhook-notifications-api
arazzos:
- description: Create a wallet in a vault, provision a deposit address, and watch for the inbound deposit.
  name: Anchorage Digital - Receive a crypto deposit
  slug: anchorage-receive-deposit
- description: Request a quote, accept it, and confirm the resulting order and trade.
  name: Anchorage Digital - Trade via RFQ
  slug: anchorage-trade-rfq
artifact_total: 70
asyncapis:
- description: ''
  name: Anchorage Webhooks
  slug: anchorage-webhooks
collections:
- collection_type: open
  name: Anchorage Digital API Reference Addresses API
  slug: open-anchorage-addresses-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses AML API
  slug: open-anchorage-aml-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses API Key API
  slug: open-anchorage-api-key-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Asset Types API
  slug: open-anchorage-asset-types-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Asset Types & Networks API
  slug: open-anchorage-asset-types-networks-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Atlas Settlement Network API
  slug: open-anchorage-atlas-settlement-network-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Balances API
  slug: open-anchorage-balances-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Collateral Management API
  slug: open-anchorage-collateral-management-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Deposit Attribution API
  slug: open-anchorage-deposit-attribution-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Fiat Banking Operations API
  slug: open-anchorage-fiat-banking-operations-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Onboarding API
  slug: open-anchorage-onboarding-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Stablecoins API
  slug: open-anchorage-stablecoins-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Statements API
  slug: open-anchorage-statements-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Subaccounts API
  slug: open-anchorage-subaccounts-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Tagging API
  slug: open-anchorage-tagging-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Tax API
  slug: open-anchorage-tax-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Tax Reporting API
  slug: open-anchorage-tax-reporting-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Trading API
  slug: open-anchorage-trading-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transaction Construction API
  slug: open-anchorage-transaction-construction-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transaction Creation API
  slug: open-anchorage-transaction-creation-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transactions API
  slug: open-anchorage-transactions-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transfers API
  slug: open-anchorage-transfers-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Trusted Destinations API
  slug: open-anchorage-trusted-destinations-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Vaults API
  slug: open-anchorage-vaults-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Vesting API
  slug: open-anchorage-vesting-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Wallet Operations API
  slug: open-anchorage-wallet-operations-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Wallets API
  slug: open-anchorage-wallets-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Webhook Notifications API
  slug: open-anchorage-webhook-notifications-api
common:
- group: other
  href: https://artifacts.apis.io/anchorage/capabilities/anchorage-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/anchorage-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/anchorage/overlays/anchorage-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anchorage-v2-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anchorage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anchorage.com/knowledge-base/index
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anchorage.com/knowledge-base/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anchorage.com/knowledge-base/platform/developers/setting-up
- group: company
  title: ''
  type: Blog
  url: https://www.anchorage.com/insights
- group: start
  title: ''
  type: Login
  url: https://anchoragelogin.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anchorage.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anchorage.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/anchorage/authentication/anchorage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anchorage-authentication.yml
- group: docs
  href: https://artifacts.apis.io/anchorage/openapi/_original/anchorage-v2-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/anchorage-v2-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/mcp/anchorage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anchorage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/llms/anchorage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchorage-llms.txt
- group: start
  href: https://artifacts.apis.io/anchorage/sandbox/anchorage-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/anchorage-sandbox.yml
- group: design
  href: https://artifacts.apis.io/anchorage/conventions/anchorage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anchorage-conventions.yml
- group: design
  href: https://artifacts.apis.io/anchorage/conventions/anchorage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anchorage-conventions.yml
- group: operate
  href: https://artifacts.apis.io/anchorage/rate-limits/anchorage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anchorage-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/anchorage/changelog/anchorage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anchorage-changelog.yml
- group: design
  href: https://artifacts.apis.io/anchorage/lifecycle/anchorage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anchorage-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://anchorage.statuspage.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.anchorage.com/knowledge-base/api-reference/changelog.md
- group: design
  href: https://artifacts.apis.io/anchorage/errors/anchorage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anchorage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anchorage/conformance/anchorage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchorage-conformance.yml
- group: design
  href: https://artifacts.apis.io/anchorage/data-model/anchorage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchorage-data-model.yml
- group: design
  href: https://artifacts.apis.io/anchorage/asyncapi/anchorage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/anchorage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anchorage/arazzo/anchorage-receive-deposit.yml
  title: ''
  type: Arazzo
  url: arazzo/anchorage-receive-deposit.yml
- group: design
  href: https://artifacts.apis.io/anchorage/arazzo/anchorage-trade-rfq.yml
  title: ''
  type: Arazzo
  url: arazzo/anchorage-trade-rfq.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/agentic-access/anchorage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anchorage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anchorage/security/anchorage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anchorage-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.anchorage.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/anchorage/security/anchorage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchorage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchorage.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anchorageoss
- group: commercial
  href: https://artifacts.apis.io/anchorage/terms/anchorage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anchorage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anchorage/privacy/anchorage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anchorage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anchorage/eligibility/anchorage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anchorage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anchorage/ai-preferences/anchorage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anchorage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anchorage/data-license/anchorage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anchorage-data-license.yml
created: '2026-07-17'
description: 'Anchorage Digital is the first federally chartered crypto bank in the U.S., providing institutional-grade digital asset infrastructure through its integrated Prime platform: qualified custody of crypto and USD, institutional trading with deep liquidity, staking across dozens of proof-of-stake networks, the Atlas on-chain settlement network, stablecoin issuance and conversion, and integrated cash-and-crypto banking. Its REST API v2.0 (and newer v3 surface) exposes 100+ operations across custody, wallets, addresses, transfers, transactions, trading, Atlas settlement, collateral management, onboarding, subaccounts, tax, stablecoins, and webhook notifications, secured with API keys plus Ed25519 request signing and quorum approval. Trusted by institutions including BlackRock, Goldman Sachs, and Grayscale.'
image: https://cdn.prod.website-files.com/649e7e19aca422fdfb636e26/64de142d90faade0441ac39c_favicon-256x256.png
layout: provider
mcp_servers:
- description: ''
  name: Anchorage Digital MCP Server
  slug: anchorage-mcp-yml
modified: '2026-07-17'
name: Anchorage Digital
nav: Providers
network: true
overview: 'Anchorage Digital publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Addresses API, AML API, API Key API, and 25 more. Tagged areas include Company, Cryptocurrency, Digital Assets, Custody, and Trading.


  The Anchorage Digital catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Anchorage Digital''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, changelog, and 33 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 1
  name: Anchorage Digital Rate Limits
  slug: anchorage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Anchorage Digital API Rules
  rule_count: 65
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 13
  slug: anchorage-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 20.4
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.55
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 65.8
    developer_ergonomics: 22.7
    discoverability: 71.7
    operational_transparency: 76.2
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 67.9
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/anchorage/anchorage-2026-07-25T200219.png
security:
- kind: authentication
  name: Anchorage Digital Authentication
  slug: anchorage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Anchorage Digital Domain Security
  slug: anchorage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Anchorage Digital Vulnerability Disclosure
  slug: anchorage-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: Receive a crypto deposit
  slug: anchorage-receive-crypto-deposit
- name: Subscribe to webhook events
  slug: anchorage-subscribe-webhooks
- name: Execute a trade via RFQ
  slug: anchorage-trade-rfq
- name: Withdraw crypto with quorum approval
  slug: anchorage-withdraw-crypto
slug: anchorage
tags:
- Company
- Cryptocurrency
- Digital Assets
- Custody
- Trading
- Staking
- Settlement
- Stablecoins
- Banking
- Institutional
website: https://anchorage.com
---
