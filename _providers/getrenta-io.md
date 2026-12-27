---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.getrenta.io
  baseurl_source: declared
  description: 'Bearer-key REST API for a rental business: bookings, availability, fleet, customers, payments, deposits, coupons, waivers, pricing, calendar feeds, locations, reviews, maintenance, settings and tenant'
  name: Renta API
  slug: api-api
- baseURL: https://api.getrenta.io
  baseurl_source: declared
  description: Renta pricing-version endpoint and the documented webhook receiver example. Contract generated from the public documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Renta core API
  slug: core-api
- baseURL: https://api.getrenta.io
  baseurl_source: declared
  description: 'Publishable-key (renta_pk_) storefront endpoints for browsing a shop and inventory and taking a booking with its card payment on your own site. Contract generated from the public documentation by API '
  name: Renta Storefront API
  slug: storefront-api
- description: 'Remote Model Context Protocol server over HTTPS with OAuth 2.0 sign-in that lets Claude or ChatGPT read and, with approval, act inside a Renta account: bookings, availability, fleet, customers, quotes'
  name: Renta MCP Connector
  slug: mcp
artifact_total: 26
asyncapis:
- description: ''
  name: Getrenta Io Webhooks
  slug: getrenta-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/getrenta-io/asyncapi/getrenta-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getrenta-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/getrenta-io/mcp/getrenta-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getrenta-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/getrenta-io/rate-limits/getrenta-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getrenta-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getrenta-io/plans/getrenta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getrenta-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/rules/getrenta-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getrenta-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/json-ld/getrenta-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getrenta-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/getrenta-io/vocabulary/getrenta-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getrenta-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getrenta-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/data-model/getrenta-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getrenta-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/components/getrenta-io-components.yml
  title: ''
  type: Components
  url: components/getrenta-io-components.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/conventions/getrenta-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getrenta-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/conventions/getrenta-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getrenta-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/getrenta-io/sandbox/getrenta-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getrenta-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/getrenta-io/authentication/getrenta-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getrenta-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getrenta-io/scopes/getrenta-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getrenta-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/getrenta-io/lifecycle/getrenta-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/getrenta-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/lifecycle/getrenta-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getrenta-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/errors/getrenta-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getrenta-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getrenta-io/conformance/getrenta-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getrenta-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/getrenta-io/overlays/getrenta-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getrenta-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getrenta-io/llms/getrenta-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getrenta-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/getrenta-io/well-known/getrenta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getrenta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getrenta-io/hosts/getrenta-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getrenta-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getrenta-io/integrations/getrenta-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getrenta-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getrenta-io/vendors/getrenta-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getrenta-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://getrenta.io/help/settings-business-team/security
- group: auth
  href: https://artifacts.apis.io/getrenta-io/security/getrenta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrenta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrenta.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getrenta.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getrenta.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://getrenta.io/docs/guides/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://getrenta.io/docs/guides/authentication
- group: company
  title: ''
  type: Blog
  url: https://getrenta.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getrenta.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getrenta.io/signup
- group: start
  title: ''
  type: Login
  url: https://getrenta.io/login
- group: operate
  title: ''
  type: Support
  url: https://getrenta.io/help
- group: operate
  title: ''
  type: Contact
  url: https://getrenta.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrenta.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrenta.io/privacy
- group: company
  title: ''
  type: About
  url: https://getrenta.io/about
- group: design
  title: ''
  type: Webhooks
  url: https://getrenta.io/docs/webhooks/overview
- group: design
  title: ''
  type: ErrorCodes
  url: https://getrenta.io/docs/guides/error-handling
- group: build
  title: ''
  type: SDK
  url: https://getrenta.io/docs/sdk/quickstart
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getrenta.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://getrenta.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://getrenta.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.getrenta.io/api/mcp
  - status: 401
    url: https://getrenta.io/api/mcp
  - status: 200
    url: https://getrenta.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Renta (a Renta Labs company) is an all-in-one business suite for rental and outdoor recreation operators — boat, ATV, kayak, jet ski, bike, ski and RV rental shops. Operators use it for online bookings, fleet and availability management, Stripe payments, deposits and payouts, digital waivers and a branded storefront. Developers get a bearer-key REST API at api.getrenta.io/v1 covering bookings, fleet, customers, deposits, coupons, waivers and pricing, a publishable-key Storefront API, signed webhooks, a TypeScript SDK, an embeddable booking widget, and a remote OAuth MCP connector for Claude and ChatGPT.
image: https://getrenta.io/opengraph-image-nkrg6m?c421b4e14b7c5528
json_schemas:
- name: GetV1FleetItemsIdResponse
  property_count: 21
  slug: getrenta-io-get-v1-fleet-items-id-response
- name: GetV1PricingVersionResponse
  property_count: 1
  slug: getrenta-io-get-v1-pricing-version-response
- name: PatchV1FleetItemsIdRequest
  property_count: 25
  slug: getrenta-io-patch-v1-fleet-items-id-request
- name: PostApiStorefrontPaymentIntentRequest
  property_count: 2
  slug: getrenta-io-post-api-storefront-payment-intent-request
- name: PostApiStorefrontPaymentIntentResponse
  property_count: 3
  slug: getrenta-io-post-api-storefront-payment-intent-response
- name: PostV1BookingsResponse
  property_count: 3
  slug: getrenta-io-post-v1-bookings-response
- name: PostV1FleetItemsResponse
  property_count: 3
  slug: getrenta-io-post-v1-fleet-items-response
- name: PostV1LocationsResponse
  property_count: 3
  slug: getrenta-io-post-v1-locations-response
- name: PostV1PricingCalculateRequest
  property_count: 9
  slug: getrenta-io-post-v1-pricing-calculate-request
jsonld:
- class_count: 94
  name: Getrenta Io Context
  property_count: 134
  slug: getrenta-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at getrenta.io over streamable HTTP requiring OAuth.
  name: Renta connector
  slug: renta-connector
modified: '2026-12-25'
name: Renta
nav: Providers
network: true
overview: 'Renta is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, Storefront API, and 2 more. Tagged areas include Company, Rentals, Booking, Fleet Management, and Payments.


  The Renta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Renta''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Renta Plans Pricing
  plan_count: 1
  slug: getrenta-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Renta Rate Limits
  slug: getrenta-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Renta API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: getrenta-io-rules
scopes:
- name: Renta Scopes
  scope_count: 59
  slug: getrenta-io-scopes
  summary_line: 59 scopes
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 19.5
      score: 40.8
      weight: 0.15
    base: 49.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.45
  coverage:
    artifact_dirs: 29
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 33.3
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Renta Authentication
  slug: getrenta-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Renta Domain Security
  slug: getrenta-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: book-a-rental
  slug: getrenta-io-book-a-rental
  url: https://artifacts.apis.io/getrenta-io/skills/getrenta-io-book-a-rental.md
- name: cancel-or-extend-booking
  slug: getrenta-io-cancel-or-extend-booking
  url: https://artifacts.apis.io/getrenta-io/skills/getrenta-io-cancel-or-extend-booking.md
- name: manage-security-deposit
  slug: getrenta-io-manage-security-deposit
  url: https://artifacts.apis.io/getrenta-io/skills/getrenta-io-manage-security-deposit.md
- name: storefront-checkout
  slug: getrenta-io-storefront-checkout
  url: https://artifacts.apis.io/getrenta-io/skills/getrenta-io-storefront-checkout.md
slug: getrenta-io
tags:
- Company
- Rentals
- Booking
- Fleet Management
- Payments
- Waivers
- Outdoor Recreation
- MCP
- Webhook
website: https://getrenta.io/
---
