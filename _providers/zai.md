---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Zai Agentic Access
  operation_count: 127
  slug: zai-agentic-access
  summary_line: 127 operations · 52 acting
api_count: 4
apis:
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Addresses API from Zai — 1 operation(s) for addresses.
  name: Zai Addresses API
  slug: zai-addresses-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Authentication API from Zai — 1 operation(s) for authentication.
  name: Zai Authentication API
  slug: zai-authentication-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Bank Accounts API from Zai — 6 operation(s) for bank accounts.
  name: Zai Bank Accounts API
  slug: zai-bank-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Batch Transactions API from Zai — 2 operation(s) for batch transactions.
  name: Zai Batch Transactions API
  slug: zai-batch-transactions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The BPay Accounts API from Zai — 3 operation(s) for bpay accounts.
  name: Zai BPay Accounts API
  slug: zai-bpay-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Callbacks API from Zai — 4 operation(s) for callbacks.
  name: Zai Callbacks API
  slug: zai-callbacks-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Card Accounts API from Zai — 4 operation(s) for card accounts.
  name: Zai Card Accounts API
  slug: zai-card-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Charges API from Zai — 4 operation(s) for charges.
  name: Zai Charges API
  slug: zai-charges-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Companies API from Zai — 2 operation(s) for companies.
  name: Zai Companies API
  slug: zai-companies-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Direct Debit Authorities API from Zai — 2 operation(s) for direct debit authorities.
  name: Zai Direct Debit Authorities API
  slug: zai-direct-debit-authorities-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Disbursements API from Zai — 7 operation(s) for disbursements.
  name: Zai Disbursements API
  slug: zai-disbursements-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Fees API from Zai — 2 operation(s) for fees.
  name: Zai Fees API
  slug: zai-fees-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Item Actions API from Zai — 8 operation(s) for item actions.
  name: Zai Item Actions API
  slug: zai-item-actions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Items API from Zai — 9 operation(s) for items.
  name: Zai Items API
  slug: zai-items-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Marketplaces API from Zai — 1 operation(s) for marketplaces.
  name: Zai Marketplaces API
  slug: zai-marketplaces-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The PayIDs API from Zai — 3 operation(s) for payids.
  name: Zai PayIDs API
  slug: zai-payids-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: Agreement Management APIs
  name: Zai PayTo Agreements API
  slug: zai-payto-agreements-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: Payment Initiation APIs
  name: Zai PayTo Payments API
  slug: zai-payto-payments-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Requests API from Zai — 2 operation(s) for requests.
  name: Zai Requests API
  slug: zai-requests-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Sub-wallets API from Zai — 9 operation(s) for sub-wallets.
  name: Zai Sub Wallets API
  slug: zai-sub-wallets-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Token Auth API from Zai — 1 operation(s) for token auth.
  name: Zai Token Auth API
  slug: zai-token-auth-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Tools API from Zai — 1 operation(s) for tools.
  name: Zai Tools API
  slug: zai-tools-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Transactions API from Zai — 7 operation(s) for transactions.
  name: Zai Transactions API
  slug: zai-transactions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Users API from Zai — 9 operation(s) for users.
  name: Zai Users API
  slug: zai-users-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Virtual Accounts API from Zai — 5 operation(s) for virtual accounts.
  name: Zai Virtual Accounts API
  slug: zai-virtual-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Wallet Accounts API from Zai — 6 operation(s) for wallet accounts.
  name: Zai Wallet Accounts API
  slug: zai-wallet-accounts-api
artifact_total: 47
asyncapis:
- description: ''
  name: Zai Webhooks
  slug: zai-webhooks
collections:
- collection_type: postman
  name: Assembly API
  slug: postman-zai-assembly-api
- collection_type: postman
  name: Asynchronous API
  slug: postman-zai-async-api
- collection_type: postman
  name: PayTo
  slug: postman-zai-payto
- collection_type: postman
  name: Virtual Accounts and PayIDs
  slug: postman-zai-virtual-accounts-payid
- collection_type: open
  name: Assembly API
  slug: open-zai-assembly-api
- collection_type: open
  name: Asynchronous API
  slug: open-zai-async-api
- collection_type: open
  name: PayTo
  slug: open-zai-payto
- collection_type: open
  name: Virtual Accounts and PayIDs
  slug: open-zai-virtual-accounts-payid
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hellozai.com/blog/tag/company-news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hellozai.com/blog/rss.xml
- group: operate
  href: https://artifacts.apis.io/zai/rate-limits/zai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zai/plans/zai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zai/capabilities/zai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/zai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-assembly-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-assembly-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-virtual-accounts-payid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-virtual-accounts-payid-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-payto-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-payto-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-async-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-async-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zai/overview
- group: agent
  href: https://artifacts.apis.io/zai/agentic-access/zai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zai/security/zai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zai/scopes/zai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/zai/authentication/zai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellozai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hellozai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hellozai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hellozai.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hellozai.com/docs/developer-checklist
- group: auth
  title: ''
  type: Authentication
  url: https://developer.hellozai.com/reference/token
- group: design
  title: ''
  type: Webhooks
  url: https://developer.hellozai.com/docs/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hellozai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellozai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.hellozai.com/
- group: operate
  title: ''
  type: Support
  url: https://support.hellozai.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.hellozai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellozai.com/company/policies/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellozai.com/company/policies/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.hellozai.com/company/compliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hellozai/
- group: build
  href: https://artifacts.apis.io/zai/packages/zai-packages.yml
  title: ''
  type: Packages
  url: packages/zai-packages.yml
- group: build
  href: https://artifacts.apis.io/zai/packages/zai-packages.yml
  title: ''
  type: SDKs
  url: packages/zai-packages.yml
- group: agent
  href: https://artifacts.apis.io/zai/well-known/zai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zai/mcp/zai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zai-mcp.yml
- group: build
  href: https://artifacts.apis.io/zai/mcp/zai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zai/llms/zai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zai-llms.txt
- group: design
  href: https://artifacts.apis.io/zai/conformance/zai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zai-conformance.yml
- group: design
  href: https://artifacts.apis.io/zai/errors/zai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zai/lifecycle/zai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zai/conventions/zai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zai-conventions.yml
- group: design
  href: https://artifacts.apis.io/zai/asyncapi/zai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/zai/sandbox/zai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zai/data-model/zai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zai-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AssemblyPayments
- group: commercial
  href: https://artifacts.apis.io/zai/terms/zai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zai/privacy/zai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zai/compliance/zai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zai-compliance.yml
created: '2026-07-24'
description: 'Zai (hellozai.com, formerly Assembly Payments / Assembly) is an Australian payments and Payments-as-a-Service provider headquartered in Melbourne. Zai gives platforms, marketplaces and vertical software companies a programmable way to onboard users, hold funds in managed wallet accounts, collect pay-ins (card, direct debit, BPAY, PayID), and disburse pay-outs across many parties in a single transaction flow. It is API-first: the Assembly API exposes wallet accounts, users, items, transactions, bank accounts, card accounts, fees, callbacks and batch disbursements, layered with Australia''s New Payments Platform rails through dedicated Virtual Accounts / PayID and PayTo APIs, plus an Asynchronous API for long-running operations. Authentication is OAuth2 client-credentials (bearer tokens on PayTo), with a Live and Pre-live (sandbox) environment, webhooks with signature verification, and a developer dashboard. Positioned as the embedded-payments and marketplace-money-movement layer
  for the Australian market and platforms operating there.'
finops:
- has_sources: true
  method: derived
  name: Zai Finops
  primary_unit: card transaction
  service_category: ''
  slug: zai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Zai
nav: Providers
network: true
overview: 'Zai publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Addresses API, Authentication API, Bank Accounts API, and 23 more. Tagged areas include Payments, Australia, Payment Gateway, Payment Processing, and Marketplace Payments.


  The Zai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zai''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, pricing, support, and 41 more developer resources.'
plans:
- name: Zai Plans Pricing
  plan_count: 3
  slug: zai-plans-pricing
- name: Zai Price Estimates
  plan_count: 0
  slug: zai-price-estimates
random_paper: 12
rate_limits:
- limit_count: 0
  name: Zai Rate Limits
  slug: zai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Zai API Rules
  rule_count: 67
  severity_counts:
    error: 43
    hint: 0
    info: 8
    warn: 16
  slug: zai-rules
scopes:
- name: Zai Scopes
  scope_count: 0
  slug: zai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.4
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
    base: 58.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.44
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 59.2
    developer_ergonomics: 68.5
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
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
screenshot: https://apis.io/screenshots/zai/zai-2026-08-17T083031.png
security:
- kind: authentication
  name: Zai Authentication
  slug: zai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Zai Domain Security
  slug: zai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a PayTo agreement and collect a payment
  slug: zai-create-payto-agreement-and-collect
- name: Issue a Virtual Account and register a PayID
  slug: zai-issue-virtual-account-and-payid
- name: Onboard a user and collect a marketplace payment
  slug: zai-onboard-user-and-collect-payment
slug: zai
tags:
- Payments
- Australia
- Payment Gateway
- Payment Processing
- Marketplace Payments
- Payments-as-a-Service
- Real-Time Payments
- Account-to-Account
- Open Banking
- PayTo
- PayID
- New Payments Platform
- Direct Debit
- Digital Wallet
- Payouts
website: https://www.hellozai.com/
---
