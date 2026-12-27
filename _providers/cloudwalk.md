---
access_model:
  confidence: medium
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CloudWalk Agentic Access
  operation_count: 2
  slug: cloudwalk-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.checkout.infinitepay.io
  baseurl_source: declared
  description: Create InfinitePay-hosted checkout payment links.
  name: CloudWalk Checkout Links API
  phrasing_intents:
  - id: createCheckoutLink
    intent: Create a checkout payment link
    question: How do I send a customer a link to pay for a basket of items?
  phrasing_ops: 1
  slug: cloudwalk-checkout-links-api
- baseURL: https://api.checkout.infinitepay.io
  baseurl_source: declared
  description: The InfinitePay Checkout API API from CloudWalk — 0 operation(s) for infinitepay checkout api.
  name: CloudWalk InfinitePay Checkout API
  slug: cloudwalk-infinitepay-checkout-api-api
- baseURL: https://api.checkout.infinitepay.io
  baseurl_source: declared
  description: Query the payment status of a checkout link.
  name: CloudWalk Payments API
  phrasing_intents:
  - id: checkPaymentStatus
    intent: Check whether a checkout link was paid
    question: Has the customer paid the checkout link I sent them?
  phrasing_ops: 1
  slug: cloudwalk-payments-api
artifact_total: 15
asyncapis:
- description: ''
  name: Cloudwalk Infinitepay Webhooks
  slug: cloudwalk-infinitepay-webhooks
collections:
- collection_type: open
  name: InfinitePay Checkout API
  slug: open-cloudwalk-infinitepay-checkout
common:
- group: commercial
  href: https://artifacts.apis.io/cloudwalk/plans/cloudwalk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudwalk-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cloudwalk/capabilities/cloudwalk-capability-edges.yml
  title: CloudWalk Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudwalk-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudwalk/overlays/cloudwalk-infinitepay-checkout-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudwalk-infinitepay-checkout-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudwalk/mcp/cloudwalk-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cloudwalk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudwalk/agentic-access/cloudwalk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudwalk-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudwalk.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.infinitepay.io/desenvolvedores
- group: docs
  title: ''
  type: Documentation
  url: https://www.infinitepay.io/checkout-documentacao
- group: docs
  title: ''
  type: APIReference
  url: https://www.infinitepay.io/checkout-documentacao
- group: start
  title: ''
  type: GettingStarted
  url: https://www.infinitepay.io/checkout
- group: operate
  title: ''
  type: Support
  url: https://ajuda.infinitepay.io/pt-BR/
- group: company
  title: ''
  type: Blog
  url: https://www.infinitepay.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudwalk
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infinitepay.io/taxas
- group: start
  title: ''
  type: SignUp
  url: https://app.infinitepay.io
- group: start
  title: ''
  type: Login
  url: https://app.infinitepay.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinitepay.io/legal/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinitepay.io/legal/aviso-de-privacidade
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infinitepay.io/
- group: auth
  title: ''
  type: Security
  url: https://www.infinitepay.io/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.infinitepay.io/legal/politica-de-seguranca-cibernetica
- group: company
  title: ''
  type: Newsroom
  url: https://www.cloudwalk.io/newsroom
- group: build
  href: https://artifacts.apis.io/cloudwalk/packages/cloudwalk-packages.yml
  title: ''
  type: Packages
  url: packages/cloudwalk-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudwalk/packages/cloudwalk-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudwalk-packages.yml
- group: agent
  href: https://artifacts.apis.io/cloudwalk/well-known/cloudwalk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudwalk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cloudwalk/llms/cloudwalk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudwalk-llms.txt
- group: design
  href: https://artifacts.apis.io/cloudwalk/conformance/cloudwalk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudwalk-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudwalk/errors/cloudwalk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudwalk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudwalk/lifecycle/cloudwalk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudwalk-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cloudwalk/authentication/cloudwalk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudwalk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudwalk/security/cloudwalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudwalk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudwalk/security/cloudwalk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudwalk-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cloudwalk/conventions/cloudwalk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudwalk-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudwalk/components/cloudwalk-components.yml
  title: ''
  type: Components
  url: components/cloudwalk-components.yml
- group: design
  href: https://artifacts.apis.io/cloudwalk/data-model/cloudwalk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudwalk-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudwalk/asyncapi/cloudwalk-infinitepay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudwalk-infinitepay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cloudwalk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cloudwalk/terms/cloudwalk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudwalk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudwalk/privacy/cloudwalk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudwalk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudwalk/eligibility/cloudwalk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudwalk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudwalk/ai-preferences/cloudwalk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudwalk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudwalk/data-license/cloudwalk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudwalk-data-license.yml
created: '2026-08-01'
description: 'CloudWalk, Inc. is a Sunnyvale- and São Paulo-based payments and financial-infrastructure company that builds an AI-native transaction layer for small businesses. It operates three consumer-facing brands: InfinitePay, its Brazilian acquirer and digital-banking platform (card machines, Tap to Pay, hosted checkout, payment links, Pix, PJ accounts, credit and CDB); JIM, a phone-as-POS operating system for self-employed workers in the United States; and Pierre, a personal-finance intelligence product built on Brazilian Open Finance. Its public developer surface is deliberately small and integration-shaped rather than platform-shaped: an Integrated Checkout REST API on api.checkout.infinitepay.io that creates hosted payment links and checks their status, an approved-payment webhook, and an InfiniteTap deeplink contract that hands a Tap-to-Pay transaction from a third-party POS app to the InfinitePay mobile app and back. CloudWalk publishes no OpenAPI, no machine-readable discovery
  documents and no MCP or agent surface. The legal entity behind InfinitePay is CLOUDWALK INSTITUIÇÃO DE PAGAMENTO E SERVIÇOS LTDA (CNPJ 18.189.547/0001-42), a Brazilian payment institution supervised by the Banco Central do Brasil.'
finops:
- has_sources: true
  method: derived
  name: CloudWalk Finops
  primary_unit: por venda
  service_category: ''
  slug: cloudwalk-finops
  template: false
image: https://cdn.prod.website-files.com/6654b3697a9d140e0ca14dcc/6a0bb9e1bb37dcd08e538cc1_Cover-Profile%2044.webp
layout: provider
modified: '2026-08-01'
name: CloudWalk
nav: Providers
network: true
overview: 'CloudWalk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Checkout Links API, InfinitePay Checkout API, and Payments API. Tagged areas include Company, Payments, Financial Services, Fintech, and Checkout.


  The CloudWalk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CloudWalk''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: CloudWalk Plans Pricing
  plan_count: 7
  slug: cloudwalk-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: CloudWalk API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: cloudwalk-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.12
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudwalk/cloudwalk-2026-08-07T163513.png
security:
- kind: authentication
  name: CloudWalk Authentication
  slug: cloudwalk-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CloudWalk Domain Security
  slug: cloudwalk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CloudWalk Vulnerability Disclosure
  slug: cloudwalk-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Collect a payment with an InfinitePay checkout link
  slug: cloudwalk-collect-payment-with-checkout-link
  url: https://artifacts.apis.io/cloudwalk/skills/cloudwalk-collect-payment-with-checkout-link.md
- name: Reconcile an InfinitePay payment webhook
  slug: cloudwalk-reconcile-payment-webhook
  url: https://artifacts.apis.io/cloudwalk/skills/cloudwalk-reconcile-payment-webhook.md
- name: Take an in-person Tap to Pay payment with InfiniteTap
  slug: cloudwalk-take-tap-to-pay-payment
  url: https://artifacts.apis.io/cloudwalk/skills/cloudwalk-take-tap-to-pay-payment.md
slug: cloudwalk
tags:
- Company
- Payments
- Financial Services
- Fintech
- Checkout
- Point-of-Sale
- Acquiring
- Pix
- Brazil
- Banking
- Webhook
- Tap to Pay
website: https://www.cloudwalk.io/
---
