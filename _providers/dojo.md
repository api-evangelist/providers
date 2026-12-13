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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Dojo Agentic Access
  operation_count: 75
  slug: dojo-agentic-access
  summary_line: 75 operations · 45 acting
api_count: 5
apis:
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Areas API from Dojo — 1 operation(s) for areas.
  name: Dojo Areas API
  slug: dojo-areas-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Register your REST and WebSockets endpoints.
  name: Dojo Capabilities API
  slug: dojo-capabilities-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to capture the full payment amount or part of the amount. **Documentation**: [Captures](../../payments/manage-payments/capture)'
  name: Dojo Captures API
  slug: dojo-captures-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows to create and manage a customer of your business.
  name: Dojo Customers API
  slug: dojo-customers-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Events API from Dojo — 1 operation(s) for events.
  name: Dojo Events API
  slug: dojo-events-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Flows API from Dojo — 2 operation(s) for flows.
  name: Dojo Flows API
  slug: dojo-flows-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Orders API from Dojo — 7 operation(s) for orders.
  name: Dojo Orders API
  slug: dojo-orders-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Parties API from Dojo — 3 operation(s) for parties.
  name: Dojo Parties API
  slug: dojo-parties-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to take and manage payments. **Documentation**: [Payment intents](../../payments/manage-payments/payment-intent)'
  name: Dojo Payment intents API
  slug: dojo-payment-intents-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to create a refund for a captured payment. **Documentation**: [Refunds](/payments/manage-payments/cancelling-payments/refund)'
  name: Dojo Refunds API
  slug: dojo-refunds-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Reservations API from Dojo — 3 operation(s) for reservations.
  name: Dojo Reservations API
  slug: dojo-reservations-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to create a reversal for payments. **Documentation**: [Reversal](../../payments/manage-payments/cancelling-payments/reversal)'
  name: Dojo Reversal API
  slug: dojo-reversal-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to setup a card for future payments. **Documentation**: [Setup intent](../payments/manage-payments/setup-intent)'
  name: Dojo Setup intents API
  slug: dojo-setup-intents-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Tables API from Dojo — 1 operation(s) for tables.
  name: Dojo Tables API
  slug: dojo-tables-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows you to create a terminal secret value.
  name: Dojo Tap to Pay on iPhone API
  slug: dojo-tap-to-pay-on-iphone-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows you to manage sessions on the terminal.
  name: Dojo Terminal sessions API
  slug: dojo-terminal-sessions-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to manage payments on the terminal. **Documentation**: [Terminals](../payments/accept-payments/in-person-payments/pay-at-counter/terminals)'
  name: Dojo Terminals API
  slug: dojo-terminals-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows you to take and manage payments.
  name: Dojo Transactions API
  slug: dojo-transactions-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Webhooks notify you when a specific event has occurred. **Documentation**: [Webhooks](../../development-resources/webhooks)'
  name: Dojo Webhooks API
  slug: dojo-webhooks-api
artifact_total: 33
asyncapis:
- description: 'The Async Websocket API to enable Dojo integrated products. Core modules: - Tables - Areas - Orders - Parties - Reservations API modules can generally be implemented independently, with a small number'
  name: EPOS Data API (WebSockets)
  slug: dojo-epos-data-asyncapi
collections:
- collection_type: open
  name: Dojo API
  slug: open-dojo-api
- collection_type: open
  name: EPOS Data API (REST)
  slug: open-dojo-epos-data-api
- collection_type: open
  name: EPOS Tester
  slug: open-dojo-epos-tester-tool-api
- collection_type: open
  name: Tap to Pay on iPhone
  slug: open-dojo-tap-to-pay-on-iphone-api
- collection_type: open
  name: Transaction API
  slug: open-dojo-transactions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dojo/overview
- group: other
  href: https://artifacts.apis.io/dojo/capabilities/dojo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dojo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dojo/agentic-access/dojo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dojo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dojo/security/dojo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dojo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dojo/security/dojo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dojo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dojo/authentication/dojo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dojo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://dojo.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dojo.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dojo.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dojo.tech/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dojo.tech/get-started
- group: build
  title: ''
  type: Postman
  url: https://docs.dojo.tech/development-resources/postman
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dojo.tech/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dojo.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dojo-engineering
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dojo-tech
- group: build
  href: https://artifacts.apis.io/dojo/packages/dojo-packages.yml
  title: ''
  type: SDKs
  url: packages/dojo-packages.yml
- group: build
  href: https://artifacts.apis.io/dojo/packages/dojo-packages.yml
  title: ''
  type: Packages
  url: packages/dojo-packages.yml
- group: design
  href: https://artifacts.apis.io/dojo/conventions/dojo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dojo-conventions.yml
- group: design
  href: https://artifacts.apis.io/dojo/conventions/dojo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dojo-conventions.yml
- group: design
  href: https://artifacts.apis.io/dojo/errors/dojo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dojo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dojo/lifecycle/dojo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dojo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dojo/mcp/dojo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dojo-mcp.yml
- group: other
  href: https://artifacts.apis.io/dojo/overlays/dojo-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dojo-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dojo/conformance/dojo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dojo-conformance.yml
- group: start
  href: https://artifacts.apis.io/dojo/sandbox/dojo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dojo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dojo/data-model/dojo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dojo-data-model.yml
- group: design
  href: https://artifacts.apis.io/dojo/components/dojo-components.yml
  title: ''
  type: Components
  url: components/dojo-components.yml
- group: agent
  href: https://artifacts.apis.io/dojo/llms/dojo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dojo-llms.txt
- group: agent
  href: https://artifacts.apis.io/dojo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/dojo/asyncapi/dojo-epos-data-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/dojo-epos-data-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/dojo/security/dojo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dojo-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/dojo/changelog/dojo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dojo-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://dojo.tech/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.dojo.tech/hc/en-gb
- group: start
  title: ''
  type: SignUp
  url: https://developer.dojo.tech/signup
- group: start
  title: ''
  type: Login
  url: https://developer.dojo.tech/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.dojo.tech/development-resources/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dojo.tech/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://dojo.tech/pricing/
- group: commercial
  href: https://artifacts.apis.io/dojo/terms/dojo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dojo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dojo/eligibility/dojo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dojo-eligibility.yml
created: '2026-07-24'
description: Dojo is a United Kingdom payments company (Paymentsense trading as Dojo, headquartered in London) that provides card acquiring and payment processing for in-person, online, and omnichannel merchants. It combines Dojo card machines and terminals, a payment gateway, and merchant tooling (bookings, EPOS integrations, business banking-style accounts) into a single acquirer-processor stack aimed at UK small and mid-market businesses and hospitality. Dojo is genuinely API-native and publishes a public developer portal at docs.dojo.tech with a REST API for payment intents, customers, refunds, captures, terminals, and webhooks, alongside separate specs for transactions, EPOS data ingestion, and Tap to Pay on iPhone. Authentication is a secret API key sent in the Authorization header (sandbox sk_sandbox_ and production sk_prod_ prefixes), and the platform supports webhook event subscriptions. Positioned within the UK's dense card-acquiring and PSP cluster alongside players like Checkout.com
  and SumUp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Dojo
nav: Providers
network: true
overview: 'Dojo publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Areas API, Capabilities API, Captures API, and 16 more. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and Acquiring.


  The Dojo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dojo''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, sandbox, engineering blog, and 35 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Dojo API Rules
  rule_count: 54
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 11
  slug: dojo-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 50.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.68
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 68.4
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/dojo/dojo-2026-07-25T212236.png
security:
- kind: authentication
  name: Dojo Authentication
  slug: dojo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dojo Domain Security
  slug: dojo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dojo Vulnerability Disclosure
  slug: dojo-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: Create and charge a Dojo payment
  slug: dojo-create-and-charge-payment
- name: Refund a Dojo payment
  slug: dojo-refund-a-payment
- name: Subscribe to Dojo webhooks
  slug: dojo-subscribe-to-webhooks
slug: dojo
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- Acquiring
- Card Payments
- In-Person Payments
- Point-of-Sale
- Webhook
- Real-Time
- Payment Terminals
website: https://dojo.tech/
---
