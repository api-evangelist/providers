---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Swoop Agentic Access
  operation_count: 14
  slug: swoop-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.swoop.com.ng
  baseurl_source: declared
  description: A checkout session is a payment page for one order. Create it on your server and redirect your customer to `checkout_url`. A session has no status of its own. Its `status` is its payment's status.
  name: Swoop Checkout sessions API
  slug: swoop-checkout-sessions-api
- baseURL: https://api.swoop.com.ng
  baseurl_source: declared
  description: Optional. Keep a record of your customers and attach one to a checkout session. Create the customer first; a checkout session never creates one.
  name: Swoop Customers API
  slug: swoop-customers-api
- baseURL: https://api.swoop.com.ng
  baseurl_source: declared
  description: Each checkout session has one payment. Read it to confirm it was paid and to see the fee, the VAT and the amount you receive. You can also create a payment directly and show the bank account on your o
  name: Swoop Payments API
  slug: swoop-payments-api
- baseURL: https://api.swoop.com.ng
  baseurl_source: declared
  description: Swoop sends a `POST` to your endpoint when something happens to a payment. You have one endpoint. It must be an `https://` URL with a hostname, on port 443, with no query string. Answer with any `2xx`
  name: Swoop Webhooks API
  slug: swoop-webhooks-api
- baseURL: https://api.swooppayments.com
  baseurl_source: declared
  description: Send money back to the customer who paid, from your server. A payment can be refunded once, and the refund is paid from your Swoop Balance. These endpoints do not work with a test key yet; in test mod
  name: Swoop Refunds API
  slug: swoop-refunds-api
artifact_total: 23
asyncapis:
- description: ''
  name: Swoop Webhooks
  slug: swoop-webhooks
common:
- group: other
  href: https://artifacts.apis.io/swoop/capabilities/swoop-capability-edges.yml
  title: Swoop Business Capability Map
  type: CapabilityMap
  url: capabilities/swoop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/swoop/agentic-access/swoop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swoop-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/swoop/plans/swoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swoop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swoop/rules/swoop-rules.yml
  title: ''
  type: Spectral
  url: rules/swoop-rules.yml
- group: design
  href: https://artifacts.apis.io/swoop/json-ld/swoop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swoop-context.jsonld
- group: design
  href: https://artifacts.apis.io/swoop/vocabulary/swoop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swoop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swoop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swoop/asyncapi/swoop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swoop-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swoop/data-model/swoop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swoop-data-model.yml
- group: design
  href: https://artifacts.apis.io/swoop/conventions/swoop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/swoop-conventions.yml
- group: design
  href: https://artifacts.apis.io/swoop/conventions/swoop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swoop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/swoop/authentication/swoop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swoop-authentication.yml
- group: design
  href: https://artifacts.apis.io/swoop/errors/swoop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swoop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swoop/conformance/swoop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swoop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swoop/llms/swoop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swoop-llms.txt
- group: other
  href: https://artifacts.apis.io/swoop/hosts/swoop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swoop-hosts.yml
- group: other
  href: https://artifacts.apis.io/swoop/vendors/swoop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swoop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swoop.com.ng/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swoop.com.ng/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://swoop.com.ng/payments/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://swoop.com.ng/payments/docs/
- group: company
  title: ''
  type: Blog
  url: https://swoop.com.ng/blog
- group: auth
  href: https://artifacts.apis.io/swoop/security/swoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swoop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swoop.com.ng/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://swoop.com.ng/payments/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://swoop.com.ng/payments/docs/
- group: operate
  title: ''
  type: Support
  url: https://swoop.com.ng/contact
coverage:
  checked: '2026-12-13'
  detail: Docs site renders a JavaScript shell; the OpenAPI spec points to an external API host not owned by Swoop.
  evidence:
  - status: 200
    url: https://swoop.com.ng/payments/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Swoop (formerly Thumo) is an African super-app building toward a single consumer platform for everyday commerce, starting with same-day food delivery and online shopping in Lagos, Nigeria (Yaba, Surulere, Gbagada and surrounding areas) and Eswatini, where it launched in 2025 and became the country's largest ecommerce platform. The app offers real-time order tracking, transparent upfront pricing, in-app support, and payments via card, bank transfer and OPay, with plans to add a payments app and further services on the road to a pan-African super-app. Founded by Thiel Fellow Aubrey Niederhoffer and Edwin Ruiz, Swoop raised a $7.3M seed round in 2026 with participation from Version One Ventures, Long Journey, Variant, Soma Capital and Dune. Swoop is a consumer-facing mobile and web platform; it does not currently publish a public developer API, OpenAPI specification, SDKs, or developer documentation. This profile was surfaced as a Version One Ventures portfolio company and enriched
  as an identity-only lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swoop.png
json_schemas:
- name: CheckoutSession
  property_count: 14
  slug: swoop-checkout-session
- name: Customer
  property_count: 10
  slug: swoop-customer
- name: EventPage
  property_count: 4
  slug: swoop-event-page
- name: PaymentMethods
  property_count: 0
  slug: swoop-payment-methods
- name: Payment
  property_count: 19
  slug: swoop-payment
- name: RefundReason
  property_count: 0
  slug: swoop-refund-reason
- name: Refund
  property_count: 16
  slug: swoop-refund
- name: ReturnUrl
  property_count: 0
  slug: swoop-return-url
jsonld:
- class_count: 13
  name: Swoop Context
  property_count: 44
  slug: swoop-context
layout: provider
modified: '2026-10-06'
name: Swoop
nav: Providers
network: true
overview: 'Swoop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Checkout sessions API, Customers API, Payments API, and 2 more. Tagged areas include Company, Food Delivery, E-Commerce, Payments, and Africa.


  The Swoop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Swoop''s developer surface includes authentication, pricing, documentation, engineering blog, API reference, support, and 21 more developer resources.'
plans:
- name: Swoop Plans Pricing
  plan_count: 1
  slug: swoop-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Swoop API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: swoop-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swoop/swoop-2026-09-02T161422.png
security:
- kind: authentication
  name: Swoop Authentication
  slug: swoop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Swoop Domain Security
  slug: swoop-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: swoop-create-checkout-session
  slug: swoop-create-checkout-session
  url: https://artifacts.apis.io/swoop/skills/swoop-create-checkout-session.md
- name: swoop-manage-customer
  slug: swoop-manage-customer
  url: https://artifacts.apis.io/swoop/skills/swoop-manage-customer.md
- name: swoop-payments-create-retrieve-cancel
  slug: swoop-payments-create-retrieve-cancel
  url: https://artifacts.apis.io/swoop/skills/swoop-payments-create-retrieve-cancel.md
slug: swoop
tags:
- Company
- Food Delivery
- E-Commerce
- Payments
- Africa
- Nigeria
- Super App
- Mobile App
- Consumer
website: https://www.swoop.com.ng/
---
