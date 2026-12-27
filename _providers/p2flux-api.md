---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
    agent_skills: verified
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: Unsigned calldata for the customer's own wallet to send.
  name: P2Flux API Cancellation API
  phrasing_intents:
  - id: prepareAllowanceRevocation
    intent: Revoke a wallet's allowance for all subscriptions
    question: How do I stop every P2Flux subscription for a wallet at once?
  - id: prepareSubscriptionCancellation
    intent: Cancel one subscription with a stored capability
    question: Can I cancel a single subscription using a stored capability?
  - id: createCancellationSession
    intent: Get a short-lived token to cancel a subscription
    question: How do I give a browser a safe token to cancel a subscription?
  phrasing_ops: 3
  slug: p2flux-api-cancellation-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  conformant_ops: 1
  description: A single payment to a single recipient.
  name: P2Flux API One-time payments API
  phrasing_intents:
  - id: createPayment
    intent: Create a one-time payment intent
    question: How do I create a payment intent for a recipient on Base?
  - id: recoverPayment
    intent: Recover a lost payment transaction
    question: The buyer paid but I lost the transaction hash, how do I find it?
  - id: resolvePayment
    intent: Show the buyer's payment terms
    question: What will the buyer actually pay before signing?
  - id: verifyPayment
    intent: Verify a payment against the chain
    question: How do I confirm a payment actually settled on Base?
  - id: capabilities
    intent: List supported payment capabilities
    question: Which tokens and operations does this deployment support?
  - id: capabilitiesPost
    intent: List supported payment capabilities (POST)
    question: Can I fetch supported capabilities with a POST request?
  - id: sponsorPayment
    intent: Sponsor a payment the buyer signed
    question: How do I settle a payment when the buyer has no native currency?
  phrasing_ops: 7
  slug: p2flux-api-one-time-payments-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: Signed once by the customer, charged by your renewal job.
  name: P2Flux API Recurring payments API
  phrasing_intents:
  - id: resolveAllowanceRestore
    intent: Read the terms of an allowance restore session
    question: What terms does the browser need to show before restoring an allowance?
  - id: createAllowanceRestoreSession
    intent: Get a session to restore a subscription's allowance
    question: How do I fix an INSUFFICIENT_ALLOWANCE error on a subscription?
  - id: charge
    intent: Collect one recurring period
    question: How do I collect a customer's recurring payment for one period?
  - id: recoverCharge
    intent: Find the transaction that charged a period
    question: How do I find the transaction hash for a recurring charge that failed to return?
  - id: createSubscription
    intent: Create recurring subscription terms
    question: How do I set up a recurring subscription with a fixed amount and period?
  - id: finalizeSubscription
    intent: Exchange a signature for a charge capability
    question: How do I turn a customer's signature into a charge capability?
  - id: resolveSubscription
    intent: Get terms and EIP-712 data for a subscription
    question: What does the customer see before signing a recurring subscription?
  - id: subscriptionStatus
    intent: Get a subscription's current state
    question: Is a subscription still active on-chain?
  phrasing_ops: 8
  slug: p2flux-api-recurring-payments-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: A transfer from the merchant's own wallet back to the wallet that paid.
  name: P2Flux API Refunds API
  phrasing_intents:
  - id: prepareRefund
    intent: Lock refund terms for a payment
    question: How do I lock the terms of a refund for a payment?
  - id: resolveRefund
    intent: Read a refund token for the browser
    question: How does the hosted checkout read a refund token?
  - id: verifyRefund
    intent: Verify a refund actually settled
    question: Did the refund actually go through and settle?
  phrasing_ops: 3
  slug: p2flux-api-refunds-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  conformant_ops: 1
  description: Liveness.
  name: P2Flux API Service API
  phrasing_intents:
  - id: health
    intent: Check that the service is up
    question: Is the P2Flux service up right now?
  phrasing_ops: 1
  slug: p2flux-api-service-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: The Subscriptions API from P2Flux API — 1 operation(s) for subscriptions.
  name: P2Flux API Subscriptions API
  phrasing_intents:
  - id: submitAllowanceRestore
    intent: Restore or remove a subscription allowance
    question: How do I restore a subscription's allowance without paying gas?
  phrasing_ops: 1
  slug: p2flux-api-subscriptions-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/p2flux-api/mcp/p2flux-api-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/p2flux-api-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/p2flux-api/capabilities/p2flux-api-capability-edges.yml
  title: P2Flux API Business Capability Map
  type: CapabilityMap
  url: capabilities/p2flux-api-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/p2flux-api/overlays/p2flux-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/p2flux-api-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/p2flux-api/security/p2flux-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/p2flux-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://p2flux.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://p2flux.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://p2flux.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://p2flux.com/docs/quickstart.html
- group: docs
  title: ''
  type: APIReference
  url: https://p2flux.com/docs/api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://p2flux.com/#pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://p2flux.com/status.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://p2flux.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://p2flux.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://p2flux.com/integration-enquiries.html
- group: build
  title: ''
  type: Integrations
  url: https://p2flux.com/integrations.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/P2Flux
- group: agent
  title: ''
  type: LLMsTxt
  url: https://p2flux.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/p2flux-api/well-known/p2flux-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/p2flux-api-well-known.yml
- group: start
  title: ''
  type: APIOnboarding
  url: https://p2flux.com/.well-known/api-onboarding
- group: build
  href: https://artifacts.apis.io/p2flux-api/packages/p2flux-api-packages.yml
  title: ''
  type: Packages
  url: packages/p2flux-api-packages.yml
- group: build
  href: https://artifacts.apis.io/p2flux-api/packages/p2flux-api-packages.yml
  title: ''
  type: SDKs
  url: packages/p2flux-api-packages.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/components/p2flux-api-components.yml
  title: ''
  type: Components
  url: components/p2flux-api-components.yml
- group: start
  href: https://artifacts.apis.io/p2flux-api/sandbox/p2flux-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/p2flux-api-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/p2flux-api/rate-limits/p2flux-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/p2flux-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/p2flux-api/plans/p2flux-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/p2flux-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/conventions/p2flux-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/p2flux-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/conventions/p2flux-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/p2flux-api-conventions.yml
- group: auth
  href: https://artifacts.apis.io/p2flux-api/authentication/p2flux-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/p2flux-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/errors/p2flux-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/p2flux-api-problem-types.yml
- group: build
  href: https://artifacts.apis.io/p2flux-api/errors/p2flux-api-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/p2flux-api-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/conformance/p2flux-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/p2flux-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/lifecycle/p2flux-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/p2flux-api-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/p2flux-api/mcp/p2flux-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/p2flux-api-mcp.yml
- group: design
  href: https://artifacts.apis.io/p2flux-api/data-model/p2flux-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/p2flux-api-data-model.yml
- group: agent
  href: https://artifacts.apis.io/p2flux-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/p2flux-api/terms/p2flux-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/p2flux-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/p2flux-api/privacy/p2flux-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/p2flux-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/p2flux-api/eligibility/p2flux-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/p2flux-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/p2flux-api/ai-preferences/p2flux-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/p2flux-api-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/p2flux/mcp
created: '2026-09-15'
description: Non-custodial USDC payments API on the Base blockchain. Provides REST endpoints for one-time USDC payment intents with on-chain verification, recurring/subscription payments with merchant-triggered charges, and refunds. Payments are authorized per-request via HMAC-signed capabilities plus the payer's EIP-712 wallet signature — no signup, no dashboard, no issued credentials, and no custody of funds.
finops:
- has_sources: true
  method: derived
  name: P2Flux API Finops
  primary_unit: payment
  service_category: ''
  slug: p2flux-api-finops
  template: false
image: https://p2flux.com/assets/apple-touch-icon.png
layout: provider
mcp_servers:
- description: P2Flux ships no MCP server. This is a DERIVED candidate tool list mapping the public REST operations to prospective MCP tools, provided as a starting point only. Nobody serves these as MCP tools today
  name: P2Flux API MCP Server
  slug: p2flux-api-mcp-yml
modified: '2026-09-15'
name: P2Flux API
nav: Providers
network: true
overview: 'P2Flux API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cancellation API, One-time payments API, Recurring payments API, and 3 more. Tagged areas include Payments, Payment API, Cryptocurrency, Stablecoins, and USDC.


  The P2Flux API catalog on APIs.io includes 1 Spectral governance ruleset.


  P2Flux API''s developer surface includes documentation, getting-started guide, API reference, pricing, support, sandbox, authentication, and 33 more developer resources.'
plans:
- name: P2Flux API Plans Pricing
  plan_count: 3
  slug: p2flux-api-plans-pricing
- name: P2Flux API Price Estimates
  plan_count: 0
  slug: p2flux-api-price-estimates
random_paper: 8
rate_limits:
- limit_count: 13
  name: P2Flux API Rate Limits
  slug: p2flux-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: P2Flux API API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: p2flux-api-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.88
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 54.2
    developer_ergonomics: 69.2
    discoverability: 76.7
    operational_transparency: 47.6
  previous_composite: 55.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/p2flux-api/p2flux-api-2026-10-11T112252.png
security:
- kind: authentication
  name: P2Flux API Authentication
  slug: p2flux-api-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: P2Flux API Domain Security
  slug: p2flux-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: p2flux-recurring-subscription
  slug: p2flux-api-recurring-subscription
  url: https://artifacts.apis.io/p2flux-api/skills/p2flux-api-recurring-subscription.md
- name: p2flux-refund-payment
  slug: p2flux-api-refund-payment
  url: https://artifacts.apis.io/p2flux-api/skills/p2flux-api-refund-payment.md
- name: p2flux-take-one-time-payment
  slug: p2flux-api-take-one-time-payment
  url: https://artifacts.apis.io/p2flux-api/skills/p2flux-api-take-one-time-payment.md
slug: p2flux-api
tags:
- Payments
- Payment API
- Cryptocurrency
- Stablecoins
- USDC
- Base
- Recurring Payments
- Subscription
- Refunds
- Non-custodial
website: https://p2flux.com/
---
