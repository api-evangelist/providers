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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: DOKU Agentic Access
  operation_count: 19
  slug: doku-agentic-access
  summary_line: 19 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.doku.com
  baseurl_source: declared
  description: SNAP B2B / B2B2C access-token issuance.
  name: DOKU Access Token API
  phrasing_intents:
  - id: getAccessTokenB2B
    intent: Get a B2B access token for SNAP
    question: How do I mint a 15-minute B2B access token for SNAP?
  - id: getAccessTokenB2B2C
    intent: Get a customer-scoped B2B2C access token
    question: How do I exchange an auth code for a B2B2C access token?
  phrasing_ops: 2
  slug: doku-access-token-api
- baseURL: https://api.doku.com
  baseurl_source: declared
  description: DOKU-hosted checkout page (non-SNAP).
  name: DOKU Checkout API
  phrasing_intents:
  - id: createCheckoutPayment
    intent: Generate a hosted checkout page
    question: How do I send a customer to a hosted DOKU checkout page?
  phrasing_ops: 1
  slug: doku-checkout-api
- baseURL: https://api.doku.com
  baseurl_source: declared
  description: SNAP account binding and host-to-host debit for e-wallets and bank direct debit.
  name: DOKU Direct Debit & e-Wallet API
  phrasing_intents:
  - id: bindEwalletAccount
    intent: Bind a customer's e-wallet or bank direct debit
    question: How do I let a customer pay by OVO, DANA or ShopeePay?
  - id: ewalletBalanceInquiry
    intent: Check a buyer's e-Wallet balance
    question: Can I check a customer's e-Wallet balance before charging them?
  - id: debitPaymentHostToHost
    intent: Charge a bound e-wallet or direct debit
    question: How do I debit a customer's OVO or DANA account?
  - id: debitRefund
    intent: Refund a direct-debit or e-wallet payment
    question: How do I refund money to a customer's OVO or DANA account?
  - id: unbindEwalletAccount
    intent: Unbind an e-wallet or direct-debit account
    question: How do I unlink a customer's OVO or DANA account?
  phrasing_ops: 5
  slug: doku-direct-debit-e-wallet-api
- baseURL: https://api.doku.com
  baseurl_source: declared
  description: Kirim DOKU disbursement to bank accounts.
  name: DOKU Payout API
  phrasing_intents:
  - id: payoutBalanceInquiry
    intent: Check the disbursement account balance
    question: How much money is available in my disbursement account?
  - id: payoutAccountInquiry
    intent: Validate a recipient bank account
    question: Can I confirm a beneficiary's bank account details before paying them?
  - id: payoutTransferBank
    intent: Disburse funds to a bank account
    question: How do I pay a vendor into their bank account?
  - id: payoutCheckStatus
    intent: Check a disbursement transaction status
    question: Has my payout to a bank account been credited yet?
  phrasing_ops: 4
  slug: doku-payout-api
- baseURL: https://api.doku.com
  baseurl_source: declared
  description: SNAP QRIS Merchant-Presented Mode.
  name: DOKU QRIS API
  phrasing_intents:
  - id: generateQrisMpm
    intent: Generate a QRIS merchant-presented code
    question: How do I generate a QRIS code for a customer to scan and pay?
  - id: queryQrisMpm
    intent: Check a QRIS payment's status
    question: Has a customer's QRIS payment been paid yet?
  - id: refundQrisMpm
    intent: Refund a QRIS payment
    question: How do I refund a QRIS payment to a customer?
  phrasing_ops: 3
  slug: doku-qris-api
- baseURL: https://api.doku.com
  baseurl_source: declared
  description: SNAP BI-SNAP Virtual Account lifecycle.
  name: DOKU Virtual Account API
  phrasing_intents:
  - id: createVirtualAccount
    intent: Create a SNAP virtual account
    question: How do I issue a virtual account for a customer to pay by bank transfer?
  - id: updateVirtualAccount
    intent: Update a SNAP virtual account
    question: Can I change the amount on a virtual account after it's created?
  - id: deleteVirtualAccount
    intent: Delete a SNAP virtual account
    question: How do I close a virtual account once the payment is received?
  - id: inquiryVirtualAccountStatus
    intent: Check a SNAP virtual account payment status
    question: Has the payment been received on a virtual account?
  phrasing_ops: 4
  slug: doku-virtual-account-api
artifact_total: 45
asyncapis:
- description: ''
  name: Doku Webhooks
  slug: doku-webhooks
collections:
- collection_type: postman
  name: DOKU Payment Access Token API
  slug: postman-doku-access-token-api
- collection_type: postman
  name: DOKU Payment Access Token Checkout API
  slug: postman-doku-checkout-api
- collection_type: postman
  name: DOKU Payment Access Token Direct Debit & e-Wallet API
  slug: postman-doku-direct-debit-e-wallet-api
- collection_type: postman
  name: DOKU Payment Access Token Payout API
  slug: postman-doku-payout-api
- collection_type: postman
  name: DOKU Payment Access Token QRIS API
  slug: postman-doku-qris-api
- collection_type: postman
  name: DOKU Payment Access Token Virtual Account API
  slug: postman-doku-virtual-account-api
- collection_type: open
  name: DOKU Payment Access Token API
  slug: open-doku-access-token-api
- collection_type: open
  name: DOKU Payment Access Token Checkout API
  slug: open-doku-checkout-api
- collection_type: open
  name: DOKU Payment Access Token Direct Debit & e-Wallet API
  slug: open-doku-direct-debit-e-wallet-api
- collection_type: open
  name: DOKU Payment Access Token Payout API
  slug: open-doku-payout-api
- collection_type: open
  name: DOKU Payment Access Token QRIS API
  slug: open-doku-qris-api
- collection_type: open
  name: DOKU Payment Access Token Virtual Account API
  slug: open-doku-virtual-account-api
common:
- group: start
  href: https://artifacts.apis.io/doku/sandbox/doku-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/doku-sandbox.yml
- group: design
  href: https://artifacts.apis.io/doku/rules/doku-rules.yml
  title: ''
  type: Spectral
  url: rules/doku-rules.yml
- group: design
  href: https://artifacts.apis.io/doku/json-ld/doku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doku-context.jsonld
- group: design
  href: https://artifacts.apis.io/doku/vocabulary/doku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doku-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/doku/changelog/doku-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doku-changelog.yml
- group: auth
  href: https://artifacts.apis.io/doku/security/doku-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/doku-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/doku/hosts/doku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doku-hosts.yml
- group: build
  href: https://artifacts.apis.io/doku/integrations/doku-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/doku-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doku/vendors/doku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doku-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.doku.com/changelog
- group: agent
  href: https://artifacts.apis.io/doku/mcp/doku-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/doku-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/doku/capabilities/doku-capability-edges.yml
  title: DOKU Business Capability Map
  type: CapabilityMap
  url: capabilities/doku-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/doku/overview
- group: agent
  href: https://artifacts.apis.io/doku/agentic-access/doku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doku-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/doku/security/doku-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/doku-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/doku/security/doku-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doku-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doku/security/doku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doku-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doku/authentication/doku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doku-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PTNUSASATUINTIARTHA-DOKU
- group: company
  title: ''
  type: Website
  url: https://www.doku.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.doku.com/
- group: commercial
  href: https://artifacts.apis.io/doku/plans/doku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doku/rate-limits/doku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doku/finops/doku-finops.yml
  title: ''
  type: FinOps
  url: finops/doku-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.doku.com/en-us/blog
- group: build
  href: https://artifacts.apis.io/doku/packages/doku-packages.yml
  title: ''
  type: Packages
  url: packages/doku-packages.yml
- group: build
  href: https://artifacts.apis.io/doku/packages/doku-packages.yml
  title: ''
  type: SDKs
  url: packages/doku-packages.yml
- group: agent
  href: https://artifacts.apis.io/doku/mcp/doku-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doku-mcp.yml
- group: agent
  href: https://artifacts.apis.io/doku/llms/doku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doku-llms.txt
- group: other
  href: https://artifacts.apis.io/doku/overlays/doku-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/doku-overlay.yaml
- group: design
  href: https://artifacts.apis.io/doku/conventions/doku-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doku-conventions.yml
- group: design
  href: https://artifacts.apis.io/doku/conventions/doku-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/doku-conventions.yml
- group: design
  href: https://artifacts.apis.io/doku/errors/doku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doku-problem-types.yml
- group: build
  href: https://artifacts.apis.io/doku/errors/doku-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/doku-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/doku/conformance/doku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doku-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.doku.com/security/licenses
- group: design
  href: https://artifacts.apis.io/doku/lifecycle/doku-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doku-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doku.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.doku.com/miscellaneous/snap-migration
- group: design
  href: https://artifacts.apis.io/doku/data-model/doku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doku-data-model.yml
- group: design
  href: https://artifacts.apis.io/doku/asyncapi/doku-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/doku-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/doku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.doku.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.doku.com/get-started-with-doku-api/user-registration
- group: operate
  title: ''
  type: Support
  url: https://help.doku.com/en/support/home
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doku.com/en-us/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.doku.com/bo/registration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dashboard.doku.com/doku-agreement/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dashboard.doku.com/doku-agreement/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/doku/terms/doku-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doku-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doku/privacy/doku-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doku-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doku/compliance/doku-compliance.yml
  title: ''
  type: Attestations
  url: compliance/doku-compliance.yml
- group: other
  href: https://artifacts.apis.io/doku/eligibility/doku-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doku-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ptnusasatuintiartha-doku/doku-claude-codegen-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ptnusasatuintiartha-doku/doku-cursor-codegen-plugin
coverage:
  checked: '2026-12-08'
  detail: Documentation is served via Gitbook with JavaScript rendering and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developers.doku.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: DOKU (PT Nusa Satu Inti Artha) is Indonesia's pioneering payment gateway, founded in 2007 and licensed by Bank Indonesia as a Category 1 Payment Service Provider. Its developer platform exposes a hosted Checkout API plus a full suite of Bank Indonesia SNAP (Standar Nasional Open API Pembayaran) endpoints for Virtual Account, e-Wallet, Direct Debit, QRIS, and Kirim (payout/disbursement), all settling in Indonesian Rupiah (IDR).
finops:
- has_sources: true
  method: derived
  name: DOKU Finops
  primary_unit: transaction
  service_category: ''
  slug: doku-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doku.png
json_schemas:
- name: AccessTokenResponse
  property_count: 5
  slug: doku-access-token-response
- name: AccountBindingRequest
  property_count: 3
  slug: doku-account-binding-request
- name: Amount
  property_count: 2
  slug: doku-amount
- name: CheckoutPaymentRequest
  property_count: 3
  slug: doku-checkout-payment-request
- name: CheckoutPaymentResponse
  property_count: 2
  slug: doku-checkout-payment-response
- name: CreateVaRequest
  property_count: 7
  slug: doku-create-va-request
- name: DebitPaymentRequest
  property_count: 3
  slug: doku-debit-payment-request
- name: QrisGenerateRequest
  property_count: 4
  slug: doku-qris-generate-request
- name: SnapResponse
  property_count: 4
  slug: doku-snap-response
jsonld:
- class_count: 9
  name: Doku Context
  property_count: 27
  slug: doku-context
layout: provider
mcp_servers:
- description: DOKU's official hosted Model Context Protocol server. It exposes DOKU's payment operations as MCP tools so AI agents can create payments on demand (checkout links, Virtual Account numbers, QRIS codes)
  name: DOKU MCP Server
  slug: doku-mcp-server
modified: '2026-07-17'
name: DOKU
nav: Providers
network: true
overview: 'DOKU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access Token API, Checkout API, Direct Debit & e-Wallet API, and 3 more. Tagged areas include Payments, Payment Gateway, Fintech, Indonesia, and SEA.


  The DOKU catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DOKU''s developer surface includes sandbox, changelog, authentication, documentation, engineering blog, getting-started guide, support, and 48 more developer resources.'
plans:
- name: DOKU Plans Pricing
  plan_count: 29
  slug: doku-plans-pricing
- name: DOKU Price Estimates
  plan_count: 0
  slug: doku-price-estimates
random_paper: 35
rate_limits:
- limit_count: 3
  name: DOKU Rate Limits
  slug: doku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: DOKU API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: doku-rules
score:
  band: exemplar
  composite: 73.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 19.5
      score: 40.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.44
  coverage:
    artifact_dirs: 47
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 69.0
    developer_ergonomics: 77.2
    discoverability: 75.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 73.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doku/doku-2026-07-25T212238.png
security:
- kind: authentication
  name: DOKU Authentication
  slug: doku-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: DOKU Domain Security
  slug: doku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DOKU Vulnerability Disclosure
  slug: doku-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DOKU Trust Center
  slug: doku-trust-center
  summary_line: PCI DSS Level 1 Service Provider, ISO/IEC 27001, AES-256 encryption standard
skill_count: 5
skills:
- name: bind-an-e-wallet-and-charge-host-to-host
  slug: doku-ewallet-debit
  url: https://artifacts.apis.io/doku/skills/doku-ewallet-debit.md
- name: Create a DOKU-hosted checkout page
  slug: doku-hosted-checkout
  url: https://artifacts.apis.io/doku/skills/doku-hosted-checkout.md
- name: disburse-funds-with-kirim-payout
  slug: doku-payout
  url: https://artifacts.apis.io/doku/skills/doku-payout.md
- name: generate-and-reconcile-a-qris-payment
  slug: doku-qris-mpm
  url: https://artifacts.apis.io/doku/skills/doku-qris-mpm.md
- name: issue-and-reconcile-a-snap-virtual-account
  slug: doku-virtual-account
  url: https://artifacts.apis.io/doku/skills/doku-virtual-account.md
slug: doku
tags:
- Payments
- Payment Gateway
- Fintech
- Indonesia
- SEA
- SNAP
- Virtual Accounts
- Digital Wallet
- QRIS
- Direct Debit
- Payouts
website: https://www.doku.com/
---
