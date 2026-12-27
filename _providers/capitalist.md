---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Capitalist Agentic Access
  operation_count: 7
  slug: capitalist-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.capitalist.net
  baseurl_source: declared
  description: 'The first generation of the Capitalist API: a single HTTP POST endpoint at https://api.capitalist.net where an `operation` form field selects the call (get_accounts, import_batch_advanced, process_bat'
  name: Capitalist Payments API (v1, deprecated)
  phrasing_intents:
  - id: postRoot
    intent: Send a Capitalist API request
    question: How do I call any Capitalist API operation through the single entrypoint?
  phrasing_ops: 1
  slug: capitalist-capitalist-payments-api-api
- baseURL: https://api2.capitalist.net
  baseurl_source: declared
  description: The account API from Capitalist — 1 operation(s) for account.
  name: Capitalist Account API
  phrasing_intents:
  - id: getV1AccountList
    intent: List my accounts
    question: Which accounts do I have in Capitalist?
  phrasing_ops: 1
  slug: capitalist-account-api
- baseURL: https://api2.capitalist.net
  baseurl_source: declared
  description: The exchange API from Capitalist — 1 operation(s) for exchange.
  name: Capitalist Exchange API
  phrasing_intents:
  - id: postV1Exchange
    intent: Exchange funds between accounts
    question: How do I move funds from one account to another?
  phrasing_ops: 1
  slug: capitalist-exchange-api
- baseURL: https://api2.capitalist.net
  baseurl_source: declared
  description: The payment API from Capitalist — 3 operation(s) for payment.
  name: Capitalist Payment API
  phrasing_intents:
  - id: postV1Payment
    intent: Pay a user request
    question: How do I pay a user request through the payment API?
  - id: getV1PaymentDocumentByDocumentId
    intent: Get a payment document
    question: Can I fetch a payment document by its document ID?
  - id: getV1PaymentByUserRequestId
    intent: Get a payment by user request ID
    question: How do I look up a payment by the user request ID?
  phrasing_ops: 3
  slug: capitalist-payment-api
- baseURL: https://api2.capitalist.net
  baseurl_source: declared
  description: The rate API from Capitalist — 1 operation(s) for rate.
  name: Capitalist Rate API
  phrasing_intents:
  - id: getV1Rate
    intent: Get a currency conversion rate
    question: What is the exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: capitalist-rate-api
artifact_total: 18
asyncapis:
- description: ''
  name: Capitalist Webhooks
  slug: capitalist-webhooks
collections:
- collection_type: open
  name: Capitalist Payments Capitalist Payments API API
  slug: open-capitalist-capitalist-payments-api-api
- collection_type: open
  name: Capitalist Payments API
  slug: open-capitalist
common:
- group: other
  href: https://artifacts.apis.io/capitalist/capabilities/capitalist-capability-edges.yml
  title: Capitalist Business Capability Map
  type: CapabilityMap
  url: capabilities/capitalist-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/capitalist/overlays/capitalist-integration-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capitalist-integration-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/capitalist/agentic-access/capitalist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capitalist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/capitalist/security/capitalist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capitalist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/capitalist/authentication/capitalist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capitalist-authentication.yml
- group: design
  href: https://artifacts.apis.io/capitalist/conventions/capitalist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capitalist-conventions.yml
- group: design
  href: https://artifacts.apis.io/capitalist/conventions/capitalist-conventions.yml
  title: Idempotency and reversibility semantics
  type: Idempotency
  url: conventions/capitalist-conventions.yml
- group: design
  href: https://artifacts.apis.io/capitalist/data-model/capitalist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capitalist-data-model.yml
- group: design
  href: https://artifacts.apis.io/capitalist/errors/capitalist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/capitalist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/capitalist/conformance/capitalist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capitalist-conformance.yml
- group: design
  href: https://artifacts.apis.io/capitalist/lifecycle/capitalist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capitalist-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/capitalist/rate-limits/capitalist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capitalist-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capitalist/plans/capitalist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capitalist-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/capitalist/finops/capitalist-finops.yml
  title: ''
  type: FinOps
  url: finops/capitalist-finops.yml
- group: design
  href: https://artifacts.apis.io/capitalist/asyncapi/capitalist-webhooks.yml
  title: Capitalist payment and KYC callbacks
  type: Webhooks
  url: asyncapi/capitalist-webhooks.yml
- group: build
  href: https://artifacts.apis.io/capitalist/packages/capitalist-packages.yml
  title: ''
  type: Packages
  url: packages/capitalist-packages.yml
- group: build
  href: https://artifacts.apis.io/capitalist/packages/capitalist-packages.yml
  title: Capitalist first-party client libraries
  type: SDKs
  url: packages/capitalist-packages.yml
- group: agent
  href: https://artifacts.apis.io/capitalist/skills/_index.yml
  title: Capitalist Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/capitalist/llms/capitalist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capitalist-llms.txt
- group: agent
  href: https://artifacts.apis.io/capitalist/mcp/capitalist-mcp.yml
  title: Derived MCP tool candidate
  type: X-MCPServerCandidate
  url: mcp/capitalist-mcp.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capitalist-net
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capitalist-inc
- group: company
  title: ''
  type: Website
  url: https://capitalist.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://capitalist.net/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://capitalist.net/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.capitalist.net/api/integration-api.html
- group: operate
  title: ''
  type: Support
  url: https://capitalist.net/support
- group: company
  title: ''
  type: Blog
  url: https://capitalist.net/news
- group: start
  title: ''
  type: Signup
  url: https://capitalist.net/reg
- group: start
  title: ''
  type: Login
  url: https://capitalist.net/login
- group: commercial
  title: ''
  type: Pricing
  url: https://capitalist.net/fees
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capitalist.net/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capitalist.net/useragreement
- group: commercial
  href: https://artifacts.apis.io/capitalist/terms/capitalist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capitalist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capitalist/privacy/capitalist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capitalist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capitalist/eligibility/capitalist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capitalist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/capitalist/ai-preferences/capitalist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/capitalist-ai-preferences.yml
created: '2024-11-05'
description: Capitalist is a payment platform that lets businesses make mass payouts and receive money across multiple payment systems and cryptocurrencies without having to open separate accounts with each. The Capitalist Integration API automates bulk payouts to cards, bank transfers, mobile operators, fast payment systems, e-wallets and cryptocurrencies, converts between fiat and digital-asset balances, reads exchange rates and account balances, retrieves transaction and merchant-order history, and runs end-user KYC — for fintech, affiliate-network, and marketplace use cases operating across the CIS region and globally.
finops:
- has_sources: true
  method: derived
  name: Capitalist Finops
  primary_unit: ''
  service_category: ''
  slug: capitalist-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/capitalist.png
layout: provider
modified: '2026-09-05'
name: Capitalist
nav: Providers
network: true
overview: 'Capitalist publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Payments API (v1, deprecated), Account API, Exchange API, and 2 more. Tagged areas include Bulk Payouts, Cryptocurrency, Finance, Mass Payments, and Payment Platform.


  The Capitalist catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Capitalist''s developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, pricing, and 30 more developer resources.'
plans:
- name: Capitalist Plans Pricing
  plan_count: 0
  slug: capitalist-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Capitalist Rate Limits
  slug: capitalist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Capitalist API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 5
  slug: capitalist-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.34
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 58.1
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/capitalist/capitalist-2026-06-20T173944.png
security:
- kind: authentication
  name: Capitalist Authentication
  slug: capitalist-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Capitalist Domain Security
  slug: capitalist-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: capitalist-create-payout
  slug: capitalist-create-payout
  url: https://artifacts.apis.io/capitalist/skills/capitalist-create-payout.md
- name: capitalist-reconcile-payouts
  slug: capitalist-reconcile-payouts
  url: https://artifacts.apis.io/capitalist/skills/capitalist-reconcile-payouts.md
- name: capitalist-treasury-exchange
  slug: capitalist-treasury-exchange
  url: https://artifacts.apis.io/capitalist/skills/capitalist-treasury-exchange.md
slug: capitalist
tags:
- Bulk Payouts
- Cryptocurrency
- Finance
- Mass Payments
- Payment Platform
- Payments
- Payouts
- Remittances
website: https://capitalist.net/
---
