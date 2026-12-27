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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
- acting_count: 14
  human_in_the_loop: 1
  name: Payzum Agentic Access
  operation_count: 35
  slug: payzum-com-agentic-access
  summary_line: 35 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: Buyer-facing polling. The invoice id is the bearer token.
  name: Payzum Buyer API
  slug: payzum-com-buyer-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: Accounting export + frozen monthly reports. Dual auth.
  name: Payzum Export API
  slug: payzum-com-export-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: EVM mass payouts. Auth `x-api-key`.
  name: Payzum Mass Payout Evm API
  slug: payzum-com-mass-payout-evm-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: UTXO mass payouts (BTC/LTC/DOGE). Auth `x-api-key`.
  name: Payzum Mass Payout Utxo API
  slug: payzum-com-mass-payout-utxo-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: Non-custodial EVM payouts (EIP-712 signed). Auth `x-api-key`.
  name: Payzum Nc Payout API
  slug: payzum-com-nc-payout-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: Operator-only (X-Operator-Key). Internal ops tooling.
  name: Payzum Operator API
  slug: payzum-com-operator-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: NowPayments-compatible invoice API. Auth `x-api-key`.
  name: Payzum Payments API
  slug: payzum-com-payments-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: No authentication.
  name: Payzum Public API
  slug: payzum-com-public-api
- baseURL: https://merchant.payzum.com
  baseurl_source: declared
  description: Agent-facing x402 discovery.
  name: Payzum X402 API
  slug: payzum-com-x402-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/payzum-com/llms/payzum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payzum-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/payzum-com/well-known/payzum-com-merchant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payzum-com-merchant-security.txt
- group: agent
  href: https://artifacts.apis.io/payzum-com/well-known/payzum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payzum-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/payzum-com/agentic-access/payzum-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payzum-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/payzum-com/rate-limits/payzum-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payzum-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/rules/payzum-com-rules.yml
  title: ''
  type: Spectral
  url: rules/payzum-com-rules.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/json-ld/payzum-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payzum-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/payzum-com/vocabulary/payzum-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payzum-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payzum-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/data-model/payzum-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payzum-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/components/payzum-com-components.yml
  title: ''
  type: Components
  url: components/payzum-com-components.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/conventions/payzum-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payzum-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/conventions/payzum-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payzum-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/payzum-com/sandbox/payzum-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payzum-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/payzum-com/lifecycle/payzum-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/payzum-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/lifecycle/payzum-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payzum-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/errors/payzum-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payzum-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payzum-com/conformance/payzum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payzum-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/payzum-com/overlays/payzum-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payzum-com-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payzum-com/hosts/payzum-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/payzum-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/payzum-com/integrations/payzum-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/payzum-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/payzum-com/vendors/payzum-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/payzum-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/payzum-com/packages/payzum-com-packages.yml
  title: ''
  type: SDKs
  url: packages/payzum-com-packages.yml
- group: build
  href: https://artifacts.apis.io/payzum-com/packages/payzum-com-packages.yml
  title: ''
  type: Packages
  url: packages/payzum-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/payzum-com/authentication/payzum-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payzum-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/payzum-com/security/payzum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payzum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payzum.com
- group: docs
  title: ''
  type: Documentation
  url: https://merchant.payzum.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://merchant.payzum.com/docs/accept-payments/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://merchant.payzum.com/docs/getting-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://payzum.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://payzum.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://merchant.payzum.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://merchant.payzum.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payzum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payzum.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payzum-dev
created: '2026-12-24'
description: Payzum is a non-custodial, crypto-only payment gateway REST API for merchants. Payments are accepted in stablecoins such as USDC and USDT alongside Bitcoin, Ethereum and other supported assets across chains including Base, Polygon, Arbitrum, Optimism, BNB and Avalanche, with funds settling directly to the merchant's own wallet rather than being pooled with the provider. The platform exposes hosted checkout, an embeddable widget, payment links, invoices, signed IPN webhooks, UTXO and EVM mass payouts, accounting export and an x402 pay-per-call endpoint for AI agents. Authentication is by x-api-key over HTTPS.
image: https://payzum.com/assets/images/og/payzum-og-en.v1.jpg
json_schemas:
- name: EcdsaSig
  property_count: 3
  slug: payzum-com-ecdsa-sig
- name: EvmBatch
  property_count: 8
  slug: payzum-com-evm-batch
- name: EvmOrder
  property_count: 24
  slug: payzum-com-evm-order
- name: EvmTxRequest
  property_count: 3
  slug: payzum-com-evm-tx-request
- name: NpPayment
  property_count: 28
  slug: payzum-com-np-payment
- name: UtxoOrder
  property_count: 19
  slug: payzum-com-utxo-order
jsonld:
- class_count: 9
  name: Payzum Com Context
  property_count: 75
  slug: payzum-com-context
layout: provider
modified: '2026-12-24'
name: Payzum
nav: Providers
network: true
overview: 'Payzum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Buyer API, Export API, Mass Payout Evm API, and 6 more. Tagged areas include Payments, Cryptocurrency, Payment Gateway, Stablecoins, and Checkout.


  The Payzum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Payzum''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 30 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 3
  name: Payzum Rate Limits
  slug: payzum-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Payzum API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 6
    warn: 4
  slug: payzum-com-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 19.5
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 28.6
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
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Payzum Authentication
  slug: payzum-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Payzum Domain Security
  slug: payzum-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: accept-a-crypto-payment
  slug: payzum-com-accept-a-crypto-payment
  url: https://artifacts.apis.io/payzum-com/skills/payzum-com-accept-a-crypto-payment.md
- name: authorize-a-non-custodial-eip712-payout
  slug: payzum-com-authorize-a-non-custodial-eip712-payout
  url: https://artifacts.apis.io/payzum-com/skills/payzum-com-authorize-a-non-custodial-eip712-payout.md
- name: export-accounting-data
  slug: payzum-com-export-accounting-data
  url: https://artifacts.apis.io/payzum-com/skills/payzum-com-export-accounting-data.md
- name: send-a-utxo-mass-payout
  slug: payzum-com-send-a-utxo-mass-payout
  url: https://artifacts.apis.io/payzum-com/skills/payzum-com-send-a-utxo-mass-payout.md
- name: send-an-evm-mass-payout
  slug: payzum-com-send-an-evm-mass-payout
  url: https://artifacts.apis.io/payzum-com/skills/payzum-com-send-an-evm-mass-payout.md
slug: payzum-com
tags:
- Payments
- Cryptocurrency
- Payment Gateway
- Stablecoins
- Checkout
- Webhook
- Payouts
- x402
website: https://payzum.com
---
