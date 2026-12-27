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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Public Gateway API for the Agentic Storefront product: conversational discovery and chat, catalog/collection browsing, cart and checkout sessions, virtual try-on, orders and shipments, user profile an'
  name: Swap Agentic Storefront API
  slug: swap-agentic-storefront-api
- description: 'Public API for Swap Global: the cross-border checkout flow of classify (HS codes) then optional shipping rates, calculate (taxes and duties), and order completion reporting.'
  name: Swap Global API
  slug: swap-global-api
- description: 'Public API for the Swap Protect product: enroll protected orders and manage claim activity (create/update orders, retrieve claims, send claim messages, fetch delivery declarations).'
  name: Swap Protect API
  slug: swap-protect-api
- description: 'Public API for Swap Returns reverse logistics: list external returns (V1 and V2) and update quality-control status, with per-store JWT-signed webhooks for return lifecycle events.'
  name: Swap Returns API
  slug: swap-returns-api
- description: 'Public Shipping / Swap Values API: enrich a Shipment Intent into a customs-correct Compliance Pack (declared values, HS codes, commercial-invoice fields), create and cancel carrier shipping labels, an'
  name: Swap Shipping API
  slug: swap-shipping-api
- description: 'Public Total Landed Cost API: compute guaranteed landed cost (duties, taxes, import fees) for single or bulk cross-border shipments, request HS-code classification, and report shipped or voided transa'
  name: Swap TLC API
  slug: swap-tlc-api
artifact_total: 14
asyncapis:
- description: ''
  name: Swap Webhooks
  slug: swap-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/swap/security/swap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swap-commerce.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api-swap-os.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api-swap-os.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api-swap-os.com/products/choosing-an-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api-swap-os.com/quickstart/make-first-request/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.api-swap-os.com/quickstart/authentication/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.swap-commerce.com/
- group: operate
  title: ''
  type: Support
  url: mailto:contact@swap-commerce.com
- group: company
  title: ''
  type: Blog
  url: https://www.swap-commerce.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swap-commerce
- group: start
  title: ''
  type: SignUp
  url: https://www.swap-commerce.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://swap-os.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swap-commerce.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swap-commerce.com/terms-conditions
- group: auth
  title: ''
  type: Compliance
  url: https://www.swap-commerce.com/security-compliance
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.swap-commerce.com/security-compliance
- group: build
  title: ''
  type: Integrations
  url: https://help.swap-commerce.com/en/collections/16620862-integrations
- group: agent
  href: https://artifacts.apis.io/swap/llms/swap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swap-llms.txt
- group: auth
  href: https://artifacts.apis.io/swap/authentication/swap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swap-authentication.yml
- group: design
  href: https://artifacts.apis.io/swap/conventions/swap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swap-conventions.yml
- group: design
  href: https://artifacts.apis.io/swap/conventions/swap-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/swap-conventions.yml
- group: design
  href: https://artifacts.apis.io/swap/errors/swap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swap/lifecycle/swap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/swap/changelog/swap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swap-changelog.yml
- group: design
  href: https://artifacts.apis.io/swap/asyncapi/swap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swap-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swap/conformance/swap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swap-conformance.yml
- group: start
  href: https://artifacts.apis.io/swap/sandbox/swap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swap-sandbox.yml
- group: design
  href: https://artifacts.apis.io/swap/data-model/swap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/swap/mcp/swap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/swap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/swap/terms/swap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swap/privacy/swap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swap/compliance/swap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/swap-compliance.yml
- group: other
  href: https://artifacts.apis.io/swap/eligibility/swap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swap/ai-preferences/swap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swap/data-license/swap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swap-data-license.yml
created: '2026-07-17'
description: 'Swap (Swap Commerce, Inc.) is an agentic commerce platform that helps merchants sell, ship, and scale globally, powering 700+ brands across AI-led product discovery, cross-border checkout, fulfillment, and returns on a shared per-store data layer. Swap exposes six independent public API surfaces: the Agentic Storefront API (conversational discovery, chat, virtual try-on, and checkout), the Global API (cross-border classify, shipping rates, tax and duty calculation, and order reporting), the Protect API (package-protection order enrollment and claims), the Returns API (reverse logistics and quality control), the Shipping API / Swap Values API (customs-correct declared values and commercial-invoice enrichment for any carrier label stack), and the TLC API (guaranteed total landed cost and HS-code classification). Every surface authenticates with a per-API, per-environment API key plus a store identifier, and several ship JWT- or HMAC-signed webhooks.'
image: https://cdn.sanity.io/images/yqjhv3kv/production/8a30678bcf375982957978b1f5b4bd4c4eb1c3d1-1200x630.png
layout: provider
modified: '2026-07-21'
name: Swap
nav: Providers
network: true
overview: 'Swap is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Cross-Border, Customs, and Shipping.


  The Swap catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Swap''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, signup flow, and 30 more developer resources.'
random_paper: 3
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 48.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.46
  coverage:
    artifact_dirs: 25
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 48.5
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swap/swap-2026-08-17T082210.png
security:
- kind: authentication
  name: Swap Authentication
  slug: swap-authentication
  summary_line: apiKey/http · 8 schemes
- kind: domain-security
  name: Swap Domain Security
  slug: swap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Swap Trust Center
  slug: swap-trust-center
  summary_line: ISO 27001:2022
skill_count: 4
skills:
- name: Swap Global cross-border checkout
  slug: swap-global-checkout
  url: https://artifacts.apis.io/swap/skills/swap-global-checkout.md
- name: Swap Returns and quality control
  slug: swap-returns-processing
  url: https://artifacts.apis.io/swap/skills/swap-returns-processing.md
- name: Swap Shipping customs-correct values and labels
  slug: swap-shipping-values
  url: https://artifacts.apis.io/swap/skills/swap-shipping-values.md
- name: Swap TLC guaranteed landed cost
  slug: swap-tlc-landed-cost
  url: https://artifacts.apis.io/swap/skills/swap-tlc-landed-cost.md
slug: swap
tags:
- Company
- E-Commerce
- Cross-Border
- Customs
- Shipping
- Returns
- Tax
- Duties
- Agentic Commerce
- Checkout
- Package Protection
- Landed Cost
website: https://www.swap-commerce.com/
---
