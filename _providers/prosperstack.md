---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ProsperStack Agentic Access
  operation_count: 29
  slug: prosperstack-agentic-access
  summary_line: 29 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: The [customer portal](https://docs.prosperstack.com/customer-portal/enabling-the-customer-portal) allows customers to self-manage their subscriptions and billing details. Creating a portal session cre
  name: ProsperStack Customer Portal API
  phrasing_intents:
  - id: createCustomerPortalSession
    intent: Create a customer portal session
    question: How do I give a subscriber a link to manage their subscription?
  phrasing_ops: 1
  slug: prosperstack-customer-portal-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: An event represents a ProsperStack event that occurred in your account. These are the same events that are delivered via configured webhooks. The events endpoints can be used as an alternative or in a
  name: ProsperStack Events API
  phrasing_intents:
  - id: listEvents
    intent: List ProsperStack events
    question: What events have happened in my ProsperStack account?
  - id: retrieveEventById
    intent: Retrieve an event
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: prosperstack-events-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A flow session represents the session a cancelling subscriber took when going through the ProsperStack cancellation flow, including answers to survey questions and any offers presented or accepted.
  name: ProsperStack Flow Sessions API
  phrasing_intents:
  - id: listFlowSessions
    intent: List flow sessions
    question: Which flow sessions did a subscriber go through?
  - id: retrieveFlowSessionById
    intent: Get a flow session
    question: What did a specific flow session record?
  phrasing_ops: 2
  slug: prosperstack-flow-sessions-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A flow represents a ProsperStack cancellation flow.
  name: ProsperStack Flows API
  phrasing_intents:
  - id: listFlows
    intent: List flows
    question: Which flows are set up in ProsperStack?
  - id: retrieveFlowById
    intent: Get a flow
    question: What are the settings of one flow?
  phrasing_ops: 2
  slug: prosperstack-flows-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: An offer link is a unique URL associating a landing page offer with a particular subscription. [Learn more.](https://docs.prosperstack.com/offers/offer-links)
  name: ProsperStack Offer Links API
  phrasing_intents:
  - id: listOfferLinks
    intent: List offer links
    question: Which offer links have I created?
  - id: createOfferLink
    intent: Create an offer link
    question: How do I create an offer link for an offer?
  - id: retrieveOfferLinkById
    intent: Get an offer link
    question: How do I look up one offer link by ID?
  phrasing_ops: 3
  slug: prosperstack-offer-links-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: An offer represents a [ProsperStack offer](https://docs.prosperstack.com/offers/creating-an-offer). Offers can be of type `coupon`, `pause_subscription`, `trial_extension`, `change_plan` or `custom`.
  name: ProsperStack Offers API
  phrasing_intents:
  - id: listOffers
    intent: List offers
    question: Which offers are available to show on my site?
  - id: retrieveOfferById
    intent: Get an offer
    question: How do I fetch one offer by its ID?
  phrasing_ops: 2
  slug: prosperstack-offers-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A payment represents a retained payment made by a saved or deflected subscriber. Payments can be of type `saved` or `deflected`.
  name: ProsperStack Payments API
  phrasing_intents:
  - id: listPayments
    intent: List a subscriber's payments
    question: What payments has a subscriber made?
  - id: retrievePaymentById
    intent: Get a payment
    question: How do I look up one payment by its ID?
  phrasing_ops: 2
  slug: prosperstack-payments-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A property represents a [ProsperStack custom property](https://prosperstack.com/docs/custom-properties/) defined for subscribers or subscriptions. Properties can be used to store custom data with your
  name: ProsperStack Properties API
  phrasing_intents:
  - id: listProperties
    intent: List properties
    question: What properties have I defined for my entity?
  - id: createProperty
    intent: Create a property
    question: How do I add a new property to track subscriber data?
  - id: retrievePropertyById
    intent: Get a property
    question: How do I look up one property by ID?
  - id: deletePropertyById
    intent: Delete a property
    question: How do I stop a property from being used?
  phrasing_ops: 4
  slug: prosperstack-properties-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A subscriber represents a customer of your product.
  name: ProsperStack Subscribers API
  phrasing_intents:
  - id: listSubscribers
    intent: List subscribers
    question: Who are my subscribers?
  - id: retrieveSubscriberById
    intent: Get a subscriber
    question: What are the details of one subscriber?
  - id: updateSubscriberById
    intent: Update a subscriber's custom properties
    question: Can I change a subscriber's custom properties?
  - id: deleteSubscriberById
    intent: Delete a subscriber
    question: Can I remove a subscriber without affecting reporting?
  phrasing_ops: 4
  slug: prosperstack-subscribers-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A subscription represents a subscription belonging to a customer of your product.
  name: ProsperStack Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions exist on my platform?
  - id: retrieveSubscriptionById
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: updateSubscriptionById
    intent: Update a subscription's custom properties
    question: Can I change the custom properties on a subscription?
  phrasing_ops: 3
  slug: prosperstack-subscriptions-api
- baseURL: https://api.prosperstack.com/v1
  baseurl_source: declared
  description: A webhook represents a [ProsperStack webhook](https://prosperstack.com/docs/webhooks/) that delivers events to a specified endpoint. Supported events are `flow_session_started` and `flow_session_compl
  name: ProsperStack Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my ProsperStack account?
  - id: createWebhook
    intent: Register a webhook
    question: How do I get ProsperStack notifications sent to my own endpoint?
  - id: retrieveWebhookById
    intent: Get a webhook
    question: What URL and events does a particular webhook listen for?
  - id: deleteWebhookById
    intent: Delete a webhook
    question: How do I stop ProsperStack from sending events to an endpoint?
  phrasing_ops: 4
  slug: prosperstack-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Prosperstack Webhooks
  slug: prosperstack-webhooks
common:
- group: other
  href: https://artifacts.apis.io/prosperstack/capabilities/prosperstack-capability-edges.yml
  title: ProsperStack Business Capability Map
  type: CapabilityMap
  url: capabilities/prosperstack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prosperstack/agentic-access/prosperstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prosperstack-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prosperstack/plans/prosperstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prosperstack-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prosperstack/rules/prosperstack-rules.yml
  title: ''
  type: Spectral
  url: rules/prosperstack-rules.yml
- group: design
  href: https://artifacts.apis.io/prosperstack/json-ld/prosperstack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prosperstack-context.jsonld
- group: design
  href: https://artifacts.apis.io/prosperstack/vocabulary/prosperstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prosperstack-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prosperstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prosperstack/asyncapi/prosperstack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prosperstack-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prosperstack/data-model/prosperstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prosperstack-data-model.yml
- group: design
  href: https://artifacts.apis.io/prosperstack/errors/prosperstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prosperstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prosperstack/conformance/prosperstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prosperstack-conformance.yml
- group: other
  href: https://artifacts.apis.io/prosperstack/overlays/prosperstack-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prosperstack-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/prosperstack/llms/prosperstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosperstack-llms.txt
- group: other
  href: https://artifacts.apis.io/prosperstack/hosts/prosperstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prosperstack-hosts.yml
- group: other
  href: https://artifacts.apis.io/prosperstack/vendors/prosperstack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prosperstack-vendors.yml
- group: build
  href: https://artifacts.apis.io/prosperstack/packages/prosperstack-packages.yml
  title: ''
  type: SDKs
  url: packages/prosperstack-packages.yml
- group: build
  href: https://artifacts.apis.io/prosperstack/packages/prosperstack-packages.yml
  title: ''
  type: Packages
  url: packages/prosperstack-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prosperstack.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prosperstack.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://prosperstack.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://prosperstack.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.prosperstack.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prosperstack
- group: auth
  href: https://artifacts.apis.io/prosperstack/authentication/prosperstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prosperstack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prosperstack/security/prosperstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosperstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prosperstack.com/
- group: commercial
  href: https://artifacts.apis.io/prosperstack/terms/prosperstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prosperstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prosperstack/privacy/prosperstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prosperstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prosperstack/eligibility/prosperstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prosperstack-eligibility.yml
created: '2026-10-26'
description: ProsperStack provides a customer retention platform for subscription businesses, offering tools to measure, test, and optimize retention performance. The service includes analytics, automated experiments, and actionable insights to help businesses reduce churn and increase revenue.
finops:
- has_sources: true
  method: derived
  name: ProsperStack Finops
  primary_unit: subscription
  service_category: ''
  slug: prosperstack-finops
  template: false
image: https://prosperstack.com/logo.png
json_schemas:
- name: Cursor
  property_count: 0
  slug: prosperstack-cursor
- name: CustomerPortalSession
  property_count: 4
  slug: prosperstack-customer-portal-session
- name: Event
  property_count: 4
  slug: prosperstack-event
- name: Flow
  property_count: 4
  slug: prosperstack-flow
- name: FlowSession
  property_count: 18
  slug: prosperstack-flow-session
- name: OfferLink
  property_count: 8
  slug: prosperstack-offer-link
- name: Offer
  property_count: 9
  slug: prosperstack-offer
- name: Payment
  property_count: 10
  slug: prosperstack-payment
- name: Property
  property_count: 7
  slug: prosperstack-property
- name: Subscriber
  property_count: 9
  slug: prosperstack-subscriber
- name: Subscription
  property_count: 9
  slug: prosperstack-subscription
- name: Webhook
  property_count: 4
  slug: prosperstack-webhook
jsonld:
- class_count: 50
  name: Prosperstack Context
  property_count: 77
  slug: prosperstack-context
layout: provider
modified: '2026-10-26'
name: ProsperStack
nav: Providers
network: true
overview: 'ProsperStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Customer Portal API, Events API, Flow Sessions API, and 8 more. Tagged areas include Company, Retention, Subscription, Analytics, and Software-as-a-Service.


  The ProsperStack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ProsperStack''s developer surface includes pricing, engineering blog, documentation, authentication, and 25 more developer resources.'
plans:
- name: ProsperStack Plans Pricing
  plan_count: 3
  slug: prosperstack-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: ProsperStack API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: prosperstack-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.3
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prosperstack/prosperstack-2026-11-03T141648.png
security:
- kind: authentication
  name: ProsperStack Authentication
  slug: prosperstack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProsperStack Domain Security
  slug: prosperstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: prosperstack-offer-links-create-and-retrieve
  slug: prosperstack-offer-links-create-and-retrieve
  url: https://artifacts.apis.io/prosperstack/skills/prosperstack-offer-links-create-and-retrieve.md
- name: prosperstack-webhook-management
  slug: prosperstack-webhook-management
  url: https://artifacts.apis.io/prosperstack/skills/prosperstack-webhook-management.md
slug: prosperstack
tags:
- Company
- Retention
- Subscription
- Analytics
- Software-as-a-Service
website: https://prosperstack.com/
---
