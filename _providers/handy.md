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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: handy Agentic Access
  operation_count: 10
  slug: handy-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://partners.services.handy.com/api/v1
  baseurl_source: declared
  description: The Bookings API from handy — 1 operation(s) for bookings.
  name: handy Bookings API
  phrasing_intents:
  - id: getApiV1BookingsById
    intent: Get a scheduled service booking
    question: What are the details of a scheduled Angi service booking?
  phrasing_ops: 1
  slug: handy-bookings-api
- baseURL: https://partners.services.handy.com/api/v1
  baseurl_source: declared
  description: The Order Products API from handy — 2 operation(s) for order products.
  name: handy Order Products API
  phrasing_intents:
  - id: deleteApiV1OrdersProductsById
    intent: Cancel an order by its product external ID
    question: How do I cancel an order when I only have the product external ID?
  - id: postApiV1OrdersByPartnerOrderIdLineItemsByLineNoCancel
    intent: Cancel one line item of a partner order
    question: Can I cancel just one line item of a multi-line order?
  phrasing_ops: 2
  slug: handy-order-products-api
- baseURL: https://partners.services.handy.com/api/v1
  baseurl_source: declared
  description: The Orders API from handy — 2 operation(s) for orders.
  name: handy Orders API
  phrasing_intents:
  - id: postApiV1Orders
    intent: Create a partner order
    question: How do I create an order for a customer through the API?
  - id: getApiV1Orders
    intent: List partner orders
    question: What is the status of the orders I created through the API?
  - id: getApiV1OrdersByPartnerOrderId
    intent: Get a partner order
    question: Has a particular order I created been submitted yet?
  - id: patchApiV1OrdersByPartnerOrderId
    intent: Update an order's service date
    question: Can I reschedule the service date on an order?
  - id: deleteApiV1OrdersByPartnerOrderId
    intent: Cancel a partner order
    question: How do I cancel an order and its bookings?
  phrasing_ops: 5
  slug: handy-orders-api
- baseURL: https://partners.services.handy.com/api/v1
  baseurl_source: declared
  description: The Testing API from handy — 1 operation(s) for testing.
  name: handy Testing API
  slug: handy-testing-api
artifact_total: 15
asyncapis:
- description: ''
  name: Handy Webhooks
  slug: handy-webhooks
collections:
- collection_type: open
  name: Handy’s Partner Bookings API
  slug: open-handy-bookings-api
- collection_type: open
  name: Handy’s Partner Bookings Order Products API
  slug: open-handy-order-products-api
- collection_type: open
  name: Handy’s Partner Bookings Orders API
  slug: open-handy-orders-api
- collection_type: open
  name: Handy’s Partner Bookings Testing API
  slug: open-handy-testing-api
common:
- group: other
  href: https://artifacts.apis.io/handy/capabilities/handy-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/handy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/handy/agentic-access/handy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/handy-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.services.handy.com/docs/orders_api
- group: docs
  title: ''
  type: Documentation
  url: https://partners.services.handy.com/docs/orders_api
- group: docs
  title: ''
  type: APIReference
  url: https://partners.services.handy.com/docs/orders_api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Handybook
- group: operate
  title: ''
  type: Support
  url: https://help.handy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.handy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.handy.com/privacy
- group: auth
  href: https://artifacts.apis.io/handy/authentication/handy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/handy-authentication.yml
- group: design
  href: https://artifacts.apis.io/handy/conventions/handy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/handy-conventions.yml
- group: design
  href: https://artifacts.apis.io/handy/errors/handy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/handy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/handy/lifecycle/handy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/handy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/handy/data-model/handy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/handy-data-model.yml
- group: design
  href: https://artifacts.apis.io/handy/conformance/handy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handy-conformance.yml
- group: start
  href: https://artifacts.apis.io/handy/sandbox/handy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/handy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/handy/asyncapi/handy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/handy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/handy/mcp/handy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/handy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/handy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/handy/llms/handy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handy-llms.txt
- group: other
  href: https://artifacts.apis.io/handy/overlays/handy-orders-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/handy-orders-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/handy/well-known/handy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/handy/well-known/handy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/handy-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.handy.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/handy/security/handy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/handy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handy/security/handy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handy.com
- group: commercial
  href: https://artifacts.apis.io/handy/terms/handy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/handy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/handy/privacy/handy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/handy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/handy/eligibility/handy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/handy-eligibility.yml
created: '2026-07-17'
description: 'Handy is a home-services marketplace, now part of Angi (ANGI Homeservices), that connects customers with pre-screened independent professionals for house cleaning, handyman work, furniture assembly, and in-home installations. Handy''s Partner API lets retailers offer fixed-price installation and service bookings at eCommerce or in-store checkout: partners create and manage orders, products, and line items, retrieve bookings and their assigned providers, and receive booking-lifecycle webhooks. Requests are authenticated with a custom RSA-SHA256 signed-request scheme.'
image: https://www.handy.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: handy
nav: Providers
network: true
overview: 'handy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bookings API, Order Products API, Orders API, and 1 more. Tagged areas include Company, Home Services, Marketplace, Cleaning, and Handyman.


  The handy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  handy''s developer surface includes documentation, API reference, support, authentication, sandbox, and 25 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: handy API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: handy-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 42.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.17
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 59.6
    developer_ergonomics: 51.8
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/handy/handy-2026-07-25T220617.png
security:
- kind: authentication
  name: handy Authentication
  slug: handy-authentication
  summary_line: signed-request · 1 scheme
- kind: domain-security
  name: handy Domain Security
  slug: handy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: handy Vulnerability Disclosure
  slug: handy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Create and track a Handy installation order
  slug: handy-create-installation-order
slug: handy
tags:
- Company
- Home Services
- Marketplace
- Cleaning
- Handyman
- Installations
- On-Demand
- Gig Economy
- Order
- Webhook
- Retail
- Angi
website: https://handy.com
---
