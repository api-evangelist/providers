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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for online checkout and credit-application flows: retrieve supported devices, begin a sale, and receive completion webhooks. Bearer-token authenticated plus a symmetric E-commerce key for enc'
  name: PayJoy E-commerce API
  slug: payjoy-e-commerce-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: Retrieve cart information.
  name: PayJoy Carts API
  slug: payjoy-carts-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: The Down Payments API from PayJoy — 1 operation(s) for down payments.
  name: PayJoy Down Payments API
  slug: payjoy-down-payments-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: Retrieve merchants information.
  name: PayJoy Merchants API
  slug: payjoy-merchants-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: The Reconciliation API from PayJoy — 1 operation(s) for reconciliation.
  name: PayJoy Reconciliation API
  slug: payjoy-reconciliation-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: The Repayments API from PayJoy — 3 operation(s) for repayments.
  name: PayJoy Repayments API
  slug: payjoy-repayments-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: Retrieve sales clerks information.
  name: PayJoy SalesClerks API
  slug: payjoy-salesclerks-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: Displays the status of the application.
  name: PayJoy Status API
  slug: payjoy-status-api
- baseURL: https://partner-integration.sandbox.payjoy.com/partner-api
  baseurl_source: declared
  description: Endpoints related to vouchers management
  name: PayJoy Vouchers API
  slug: payjoy-vouchers-api
artifact_total: 25
asyncapis:
- description: ''
  name: Payjoy Webhooks
  slug: payjoy-webhooks
collections:
- collection_type: open
  name: PayJoy Partner API V2 Carts API
  slug: open-payjoy-carts-api
- collection_type: open
  name: PayJoy Partner API V2 Carts Down Payments API
  slug: open-payjoy-down-payments-api
- collection_type: open
  name: PayJoy Partner API V2 Carts Merchants API
  slug: open-payjoy-merchants-api
- collection_type: open
  name: PayJoy Partner API V2 Carts Reconciliation API
  slug: open-payjoy-reconciliation-api
- collection_type: open
  name: PayJoy Partner API V2 Carts Repayments API
  slug: open-payjoy-repayments-api
- collection_type: open
  name: PayJoy Partner API V2 Carts SalesClerks API
  slug: open-payjoy-salesclerks-api
- collection_type: open
  name: PayJoy Partner API V2 Carts Status API
  slug: open-payjoy-status-api
- collection_type: open
  name: PayJoy Partner API V2 Carts Vouchers API
  slug: open-payjoy-vouchers-api
common:
- group: other
  href: https://artifacts.apis.io/payjoy/capabilities/payjoy-capability-edges.yml
  title: PayJoy Business Capability Map
  type: CapabilityMap
  url: capabilities/payjoy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/payjoy/overlays/payjoy-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payjoy-partner-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.payjoy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.payjoy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.payjoy.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.payjoy.com/sales-integration/quickstart/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://developers.payjoy.com/sales-integration/support/faq
- group: start
  title: ''
  type: SignUp
  url: https://app.payjoy.com/admin-console/login
- group: company
  title: ''
  type: Blog
  url: https://www.payjoy.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payjoy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payjoy.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payjoy
- group: agent
  href: https://artifacts.apis.io/payjoy/llms/payjoy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payjoy-llms.txt
- group: auth
  href: https://artifacts.apis.io/payjoy/authentication/payjoy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payjoy-authentication.yml
- group: design
  href: https://artifacts.apis.io/payjoy/conventions/payjoy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payjoy-conventions.yml
- group: design
  href: https://artifacts.apis.io/payjoy/conventions/payjoy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payjoy-conventions.yml
- group: design
  href: https://artifacts.apis.io/payjoy/errors/payjoy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payjoy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payjoy/lifecycle/payjoy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payjoy-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/payjoy/sandbox/payjoy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payjoy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/payjoy/conformance/payjoy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payjoy-conformance.yml
- group: design
  href: https://artifacts.apis.io/payjoy/data-model/payjoy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payjoy-data-model.yml
- group: design
  href: https://artifacts.apis.io/payjoy/asyncapi/payjoy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/payjoy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/payjoy/mcp/payjoy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/payjoy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/payjoy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/payjoy/security/payjoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payjoy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/payjoy/terms/payjoy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payjoy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payjoy/privacy/payjoy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payjoy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payjoy/eligibility/payjoy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payjoy-eligibility.yml
created: '2026-07-17'
description: 'PayJoy is a fintech that provides financial access to underserved consumers in emerging markets through smartphone financing and a secured credit card that requires only a government ID. Its Partner Developer Portal exposes a REST Partner API (Sales Integration) so retail and OEM partners can integrate PayJoy point-of-sale financing: retrieve cart and sale information, list merchants and sales clerks, offer and process customer repayments, create and pay payment references, redeem and cancel vouchers, pay down payments, and pull transaction history for reconciliation. A separate E-commerce API supports online checkout and credit-application flows. Authentication is by API key; webhooks are HMAC-SHA256 signed. Founded 2015; backed by Greylock and Union Square Ventures.'
image: https://avatars.githubusercontent.com/u/15761776?v=4
layout: provider
modified: '2026-07-20'
name: PayJoy
nav: Providers
network: true
overview: 'PayJoy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carts API, Down Payments API, Merchants API, and 6 more. Tagged areas include Company, Fintech, Payments, Lending, and Buy Now Pay Later.


  The PayJoy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PayJoy''s developer surface includes documentation, getting-started guide, support, signup flow, engineering blog, authentication, sandbox, and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: PayJoy API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: payjoy-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.97
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 57.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 45.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payjoy/payjoy-2026-08-07T191639.png
security:
- kind: authentication
  name: PayJoy Authentication
  slug: payjoy-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PayJoy Domain Security
  slug: payjoy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Look up a PayJoy cart / sale
  slug: payjoy-lookup-cart
  url: https://artifacts.apis.io/payjoy/skills/payjoy-lookup-cart.md
- name: Process a customer repayment
  slug: payjoy-process-repayment
  url: https://artifacts.apis.io/payjoy/skills/payjoy-process-repayment.md
- name: Reconcile PayJoy transactions
  slug: payjoy-reconcile-transactions
  url: https://artifacts.apis.io/payjoy/skills/payjoy-reconcile-transactions.md
- name: Redeem or cancel a PayJoy voucher
  slug: payjoy-redeem-voucher
  url: https://artifacts.apis.io/payjoy/skills/payjoy-redeem-voucher.md
slug: payjoy
tags:
- Company
- Fintech
- Payments
- Lending
- Buy Now Pay Later
- Point-of-Sale
- Emerging Markets
- Financial Inclusion
- Partner API
website: https://www.payjoy.com/
---
