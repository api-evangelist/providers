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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Loop Returns Agentic Access
  operation_count: 32
  slug: loop-returns-agentic-access
  summary_line: 32 operations · 22 acting
api_count: 6
apis:
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Cart API from Loop Returns — 2 operation(s) for cart.
  name: Loop Returns Cart API
  phrasing_intents:
  - id: createCart
    intent: Create a cart with product variants
    question: How do I start a new cart for a customer?
  - id: getCart
    intent: Get a cart by token
    question: What's in a customer's cart?
  - id: updateCart
    intent: Replace a cart's contents
    question: How do I change what's in a cart?
  - id: deleteCart
    intent: Delete a cart
    question: How do I clear a customer's cart?
  phrasing_ops: 4
  slug: loop-returns-cart-api
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Destinations API from Loop Returns — 2 operation(s) for destinations.
  name: Loop Returns Destinations API
  phrasing_intents:
  - id: getAllDestinations
    intent: List return destinations
    question: Which warehouses and donation centers can I send returns to?
  - id: createDestination
    intent: Create a return destination
    question: How do I add a new warehouse for returns?
  - id: getDestinationDetails
    intent: Get a return destination
    question: What address and status does a specific return destination have?
  - id: updateDestination
    intent: Update a return destination
    question: How do I change the address of an existing return destination?
  - id: deleteDestination
    intent: Delete a return destination
    question: How do I remove a warehouse from my return destinations?
  phrasing_ops: 5
  slug: loop-returns-destinations-api
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Fraud Reports API from Loop Returns — 1 operation(s) for fraud reports.
  name: Loop Returns Fraud Reports API
  phrasing_intents:
  - id: createFraudReport
    intent: Flag a return as fraudulent
    question: How do I mark a return as fraudulent?
  phrasing_ops: 1
  slug: loop-returns-fraud-reports-api
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Label Requests API from Loop Returns — 6 operation(s) for label requests.
  name: Loop Returns Label Requests API
  phrasing_intents:
  - id: list-label-requests
    intent: List return label requests
    question: Which return label requests have been created recently?
  - id: get-label-request
    intent: Get a return label request
    question: What carrier and tracking number does a label request have?
  - id: create-label-request-error
    intent: Report an error generating a label
    question: How do I tell Loop about a problem generating a label?
  - id: create-label-request-label
    intent: Create a label for a label request
    question: How do I record the tracking number and carrier of a label?
  - id: update-label-status
    intent: Update a label's status
    question: How do I mark a label as shipped or voided?
  - id: generate-label
    intent: Queue label generation for a return
    question: How do I trigger label generation for a return?
  phrasing_ops: 6
  slug: loop-returns-label-requests-api
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Programmatic Webhooks API from Loop Returns — 2 operation(s) for programmatic webhooks.
  name: Loop Returns Programmatic Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist on my account?
  - id: createWebhook
    intent: Create a webhook subscription
    question: How do I subscribe a URL to a topic and trigger?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from firing?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL or trigger of an existing webhook?
  phrasing_ops: 4
  slug: loop-returns-programmatic-webhooks-api
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Return Actions API from Loop Returns — 9 operation(s) for return actions.
  name: Loop Returns Return Actions API
  phrasing_intents:
  - id: processReturn
    intent: Process a return
    question: How do I process a return so its outcomes like exchanges or gift cards are fulfilled?
  - id: removeLineItems
    intent: Remove line items from a return
    question: How do I remove a line item from a return and process it?
  - id: cancelReturn
    intent: Cancel a return
    question: How do I cancel a return so the customer can return the same items again?
  - id: flagReturn
    intent: Flag a return for review
    question: How do I flag a return so it gets reviewed by a human?
  - id: closeReturn
    intent: Close a return
    question: How do I close a return without fulfilling its exchanges or gift cards?
  - id: getReturnNotes
    intent: Get notes on a return
    question: What notes have been added to a specific return?
  - id: createReturnNote
    intent: Add a note to a return
    question: How do I add a note to a return?
  - id: createReturnDeepLink
    intent: Create a return link for a customer
    question: How do I generate a link a customer can use to start a return?
  phrasing_ops: 9
  slug: loop-returns-return-actions-api
- baseURL: https://api.loopreturns.com
  baseurl_source: declared
  description: The Return Data API from Loop Returns — 3 operation(s) for return data.
  name: Loop Returns Return Data API
  phrasing_intents:
  - id: getDetailedReturnsList
    intent: List returns created in a date range
    question: Which returns were created between two dates?
  - id: getReturnDetails
    intent: Get a return's details
    question: What are the details of a specific return?
  - id: getAdvancedShippingNotice
    intent: Get the ASN report for a date range
    question: Which packages shipped in a given timeframe?
  phrasing_ops: 3
  slug: loop-returns-return-data-api
artifact_total: 38
collections:
- collection_type: postman
  name: Loop Returns Cart API
  slug: postman-loop-returns-cart-api
- collection_type: postman
  name: Loop Returns Cart Destinations API
  slug: postman-loop-returns-destinations-api
- collection_type: postman
  name: Loop Returns Cart Fraud Reports API
  slug: postman-loop-returns-fraud-reports-api
- collection_type: postman
  name: Loop Returns Cart Label Requests API
  slug: postman-loop-returns-label-requests-api
- collection_type: postman
  name: Loop Returns Cart Programmatic Webhooks API
  slug: postman-loop-returns-programmatic-webhooks-api
- collection_type: postman
  name: Loop Returns Cart Return Actions API
  slug: postman-loop-returns-return-actions-api
- collection_type: postman
  name: Loop Returns Cart Return Data API
  slug: postman-loop-returns-return-data-api
- collection_type: open
  name: Loop Returns Cart API
  slug: open-loop-returns-cart-api
- collection_type: open
  name: Loop Returns Cart Destinations API
  slug: open-loop-returns-destinations-api
- collection_type: open
  name: Loop Returns Cart Fraud Reports API
  slug: open-loop-returns-fraud-reports-api
- collection_type: open
  name: Loop Returns Cart Label Requests API
  slug: open-loop-returns-label-requests-api
- collection_type: open
  name: Loop Returns Cart Programmatic Webhooks API
  slug: open-loop-returns-programmatic-webhooks-api
- collection_type: open
  name: Loop Returns Cart Return Actions API
  slug: open-loop-returns-return-actions-api
- collection_type: open
  name: Loop Returns Cart Return Data API
  slug: open-loop-returns-return-data-api
common:
- group: other
  href: https://artifacts.apis.io/loop-returns/capabilities/loop-returns-capability-edges.yml
  title: Loop Returns Business Capability Map
  type: CapabilityMap
  url: capabilities/loop-returns-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/loop-returns/overview
- group: agent
  href: https://artifacts.apis.io/loop-returns/agentic-access/loop-returns-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loop-returns-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loop-returns/security/loop-returns-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/loop-returns-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/loop-returns/security/loop-returns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loop-returns-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/loop-returns/authentication/loop-returns-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loop-returns-authentication.yml
- group: auth
  href: https://artifacts.apis.io/loop-returns/scopes/loop-returns-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/loop-returns-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.loopreturns.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.loopreturns.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loopreturns.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.loopreturns.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.loopreturns.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loopreturns.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.loopreturns.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LoopReturns
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loop-returns
- group: other
  title: ''
  type: X
  url: https://x.com/loop
- group: commercial
  href: https://artifacts.apis.io/loop-returns/plans/loop-returns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loop-returns-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loop-returns/rate-limits/loop-returns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loop-returns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loop-returns/finops/loop-returns-finops.yml
  title: ''
  type: FinOps
  url: finops/loop-returns-finops.yml
- group: design
  href: https://artifacts.apis.io/loop-returns/vocabulary/loop-returns-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loop-returns-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loop-returns/json-ld/loop-returns-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/loop-returns-context.jsonld
- group: other
  href: https://artifacts.apis.io/loop-returns/compliance/loop-returns-compliance.yml
  title: ''
  type: Attestations
  url: compliance/loop-returns-compliance.yml
created: '2026-06-12'
description: Loop Returns is an AI-powered post-purchase operations platform built for e-commerce retention that unites tracking, returns, exchanges, fraud prevention, and shipping into a single platform. Originally built for Shopify, Loop now supports all e-commerce platforms and enables brands to transform returns into revenue-retaining exchanges. The platform provides a REST API for creating return authorizations, tracking return status, managing exchange workflows, generating labels, and triggering refunds. Developers can also configure programmatic webhooks to receive real-time event notifications for returns, shipments, labels, and gift cards. API access is gated by scoped API keys passed via the X-Authorization header, with OAuth 2.0 required for the Label and Webhooks APIs.
examples:
- key_count: 9
  name: Loop Returns Label Request Example
  slug: loop-returns-label-request-example
- key_count: 35
  name: Loop Returns Return Example
  slug: loop-returns-return-example
- key_count: 6
  name: Loop Returns Webhook Example
  slug: loop-returns-webhook-example
finops:
- has_sources: true
  method: derived
  name: Loop Returns Finops
  primary_unit: subscription
  service_category: ''
  slug: loop-returns-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loop-returns.png
json_schemas:
- name: Loop Returns - Label Request
  property_count: 9
  slug: loop-returns-label-request
- name: Loop Returns - Return
  property_count: 24
  slug: loop-returns-return
- name: Loop Returns - Webhook
  property_count: 6
  slug: loop-returns-webhook
jsonld:
- class_count: 9
  name: Loop Returns Context
  property_count: 49
  slug: loop-returns-context
layout: provider
modified: '2026-06-12'
name: Loop Returns
nav: Providers
network: true
overview: 'Loop Returns publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cart API, Destinations API, Fraud Reports API, and 4 more. Tagged areas include Returns, E-Commerce, Refunds, Shipping, and Post-Purchase.


  The Loop Returns catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loop Returns'' developer surface includes authentication, documentation, pricing, engineering blog, changelog, and 18 more developer resources.'
plans:
- name: Loop Returns Plans Pricing
  plan_count: 3
  slug: loop-returns-plans-pricing
- name: Loop Returns Price Estimates
  plan_count: 0
  slug: loop-returns-price-estimates
random_paper: 34
rate_limits:
- limit_count: 1
  name: Loop Returns Rate Limits
  slug: loop-returns-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Loop Returns — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: loop-returns-jsonschema-spectral-rules
scopes:
- name: Loop Returns Scopes
  scope_count: 6
  slug: loop-returns-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 71.9
    developer_ergonomics: 29.1
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loop-returns/loop-returns-2026-06-20T184717.png
security:
- kind: authentication
  name: Loop Returns Authentication
  slug: loop-returns-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Loop Returns Domain Security
  slug: loop-returns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Loop Returns Trust Center
  slug: loop-returns-trust-center
  summary_line: SOC 2, GDPR
slug: loop-returns
tags:
- Returns
- E-Commerce
- Refunds
- Shipping
- Post-Purchase
- Shopify
- Fraud Prevention
- Retail
website: https://www.loopreturns.com/
---
