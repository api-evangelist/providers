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
  - '{''url'': ''https://finaccel.co'', ''status'': 301, ''note'': ''declared website redirects to https://kredivocorp.com/ — a different registrable domain (finaccel.co -> kredivocorp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://sandbox.kredivo.com
  baseurl_source: declared
  description: Installment, interest and service-fee breakdown.
  name: Kredivo Calculator API
  slug: kredivo-calculator-api
- baseURL: https://sandbox.kredivo.com
  baseurl_source: declared
  description: Initiating a Kredivo installment checkout (2-click, 0-click, QR, EDC).
  name: Kredivo Checkout API
  slug: kredivo-checkout-api
- baseURL: https://sandbox.kredivo.com
  baseurl_source: declared
  description: Confirming a transaction after a push notification.
  name: Kredivo Confirmation API
  slug: kredivo-confirmation-api
- baseURL: https://sandbox.kredivo.com
  baseurl_source: declared
  description: Managing tokenized (0-click) shoppers and their credit limits.
  name: Kredivo Tokenization API
  slug: kredivo-tokenization-api
- baseURL: https://sandbox.kredivo.com
  baseurl_source: declared
  description: Status, cancellation and reversal of transactions.
  name: Kredivo Transactions API
  slug: kredivo-transactions-api
artifact_total: 19
asyncapis:
- description: ''
  name: Kredivo Checkout Webhooks
  slug: kredivo-checkout-webhooks
collections:
- collection_type: open
  name: Kredivo Checkout Calculator API
  slug: open-kredivo-calculator-api
- collection_type: open
  name: Kredivo Calculator Checkout API
  slug: open-kredivo-checkout-api
- collection_type: open
  name: Kredivo Checkout Calculator Confirmation API
  slug: open-kredivo-confirmation-api
- collection_type: open
  name: Kredivo Checkout Calculator Tokenization API
  slug: open-kredivo-tokenization-api
- collection_type: open
  name: Kredivo Checkout Calculator Transactions API
  slug: open-kredivo-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/kredivo/capabilities/kredivo-capability-edges.yml
  title: Kredivo Business Capability Map
  type: CapabilityMap
  url: capabilities/kredivo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kredivo/overlays/kredivo-checkout-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kredivo-checkout-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/kredivo/security/kredivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kredivo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kredivo/security/kredivo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kredivo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kredivo/security/kredivo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kredivo-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://finaccel.co
- group: company
  title: ''
  type: CorporateWebsite
  url: https://kredivocorp.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.kredivo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.kredivo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.kredivo.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.kredivo.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.kredivo.com/
- group: operate
  title: ''
  type: Support
  url: https://kredivo.com/faqs/
- group: start
  title: ''
  type: SignUp
  url: https://kredivo.com/merchant/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kredivo.com/p/in/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kredivo.com/p/in/privacy.html
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://kredivo.com/security-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kredivo.com/
- group: company
  title: ''
  type: Partners
  url: https://kredivo.com/p/partners.html
- group: build
  href: https://artifacts.apis.io/kredivo/packages/kredivo-packages.yml
  title: ''
  type: Packages
  url: packages/kredivo-packages.yml
- group: build
  href: https://artifacts.apis.io/kredivo/packages/kredivo-packages.yml
  title: ''
  type: SDKs
  url: packages/kredivo-packages.yml
- group: auth
  href: https://artifacts.apis.io/kredivo/authentication/kredivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kredivo-authentication.yml
- group: design
  href: https://artifacts.apis.io/kredivo/conventions/kredivo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kredivo-conventions.yml
- group: design
  href: https://artifacts.apis.io/kredivo/conventions/kredivo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kredivo-conventions.yml
- group: design
  href: https://artifacts.apis.io/kredivo/errors/kredivo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kredivo-error-codes.yml
- group: build
  href: https://artifacts.apis.io/kredivo/errors/kredivo-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/kredivo-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/kredivo/lifecycle/kredivo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kredivo-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/kredivo/sandbox/kredivo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kredivo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kredivo/data-model/kredivo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kredivo-data-model.yml
- group: design
  href: https://artifacts.apis.io/kredivo/conformance/kredivo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kredivo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kredivo/well-known/kredivo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kredivo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kredivo/llms/kredivo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kredivo-llms.txt
- group: agent
  href: https://artifacts.apis.io/kredivo/mcp/kredivo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kredivo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kredivo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kredivo/asyncapi/kredivo-checkout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kredivo-checkout-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/kredivo/terms/kredivo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kredivo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kredivo/privacy/kredivo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kredivo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kredivo/eligibility/kredivo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kredivo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kredivo/ai-preferences/kredivo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kredivo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kredivo/data-license/kredivo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kredivo-data-license.yml
created: '2026-07-17'
description: Kredivo is a Southeast Asian consumer credit platform operated by FinAccel (Kredivo Group), best known for its "Buy Now, Pay Later" product offering instant real-time credit decisioning for online and offline purchases across Indonesia, Vietnam, Thailand and the Philippines. For developers, Kredivo publishes the Kredivo Checkout API — a merchant-facing HTTP/JSON payment API that lets an ecommerce store, marketplace, POS or EDC terminal offer installment payment (30 days through 24 months) at checkout. The API covers 2-click redirect checkout, 0-click tokenized express checkout, dynamic and static QR checkout for physical stores, EDC terminal checkout, transaction status polling, full and partial cancellation, user credit-limit lookup, and an installment/interest calculator, with asynchronous push notifications to a merchant-supplied push_uri and a signature-key confirmation callback. Kredivo Group also operates KrediFazz (instant cash loans), Krom (digital bank), Timo and GajiGesa.
image: https://doc.kredivo.com/images/logo.png
layout: provider
modified: '2026-07-19'
name: Kredivo
nav: Providers
network: true
overview: 'Kredivo is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Calculator API, Checkout API, Confirmation API, and 2 more. Tagged areas include Company, Payments, Buy Now Pay Later, Lending, and Consumer Credit.


  The Kredivo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kredivo''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 33 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Kredivo API Rules
  rule_count: 70
  severity_counts:
    error: 67
    hint: 0
    info: 2
    warn: 1
  slug: kredivo-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.36
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 23.4
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 43.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kredivo/kredivo-2026-07-25T224258.png
security:
- kind: authentication
  name: Kredivo Authentication
  slug: kredivo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kredivo Domain Security
  slug: kredivo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kredivo Vulnerability Disclosure
  slug: kredivo-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: kredivo-cancellations-and-refunds
  slug: kredivo-cancellations-and-refunds
  url: https://artifacts.apis.io/kredivo/skills/kredivo-cancellations-and-refunds.md
- name: kredivo-offline-qr-edc-checkout
  slug: kredivo-offline-qr-edc-checkout
  url: https://artifacts.apis.io/kredivo/skills/kredivo-offline-qr-edc-checkout.md
- name: kredivo-online-checkout
  slug: kredivo-online-checkout
  url: https://artifacts.apis.io/kredivo/skills/kredivo-online-checkout.md
- name: kredivo-tokenized-express-checkout
  slug: kredivo-tokenized-express-checkout
  url: https://artifacts.apis.io/kredivo/skills/kredivo-tokenized-express-checkout.md
slug: kredivo
tags:
- Company
- Payments
- Buy Now Pay Later
- Lending
- Consumer Credit
- Checkout
- Fintech
- E-Commerce
- Indonesia
- Southeast Asia
- Financial Services
website: https://finaccel.co
---
