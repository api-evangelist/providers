---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 70.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 274
  human_in_the_loop: 2
  name: Repull Agentic Access
  operation_count: 507
  slug: repull-dev-agentic-access
  summary_line: 507 operations · 274 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP, OAuth 2.1 sign-in) at https://repull.dev/mcp with read and write tools for reservations, listings, calendars, prices and guest messaging, plus the @repull/mc
  name: Repull MCP Server
  slug: repull-mcp
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Direct Airbnb channel management — listings, pricing, availability, messaging, reviews
  name: Repull Airbnb API
  slug: repull-dev-airbnb-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: 'Per-listing Atlas intelligence — comp set with daily nightly pricing, and Atlas DNA segment intelligence (quality tiers, design styles, ADR uplift recommendations). Sourced from Atlas''s comp database '
  name: Repull Atlas API
  slug: repull-dev-atlas-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Check and update property availability and pricing
  name: Repull Availability API
  slug: repull-dev-availability-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Plan info, usage, and checkout
  name: Repull Billing API
  slug: repull-dev-billing-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Direct Booking.com channel management — properties, rates, content, messaging
  name: Repull Booking.com API
  slug: repull-dev-booking-com-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Manage PMS/OTA connections. Supports 50+ platforms.
  name: Repull Connect API
  slug: repull-dev-connect-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: The Connections API from Repull, for connections.
  name: Repull Connections API
  slug: repull-dev-connections-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Guest messaging across platforms
  name: Repull Conversations API
  slug: repull-dev-conversations-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Expedia Partner Central (host sign-in, beta) — create and edit properties, room types, photos, policies and compliance, rates & availability sync, reservations, messages and reviews. Properties with 2
  name: Repull Expedia API
  slug: repull-dev-expedia-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Guest profiles and contact information
  name: Repull Guests API
  slug: repull-dev-guests-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: The Health API from Repull, for health.
  name: Repull Health API
  slug: repull-dev-health-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: The Hotels API from Repull, for hotels.
  name: Repull Hotels API
  slug: repull-dev-hotels-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Project-scoped key-value store. Persist user preferences, feature flags, and small JSON state from customer-built mini-apps without standing up a separate database. 64 KiB per key, 1 MiB per customer.
  name: Repull KV API
  slug: repull-dev-kv-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Create native Repull listings, generate AI content, and publish to multiple channels (Airbnb, Booking.com, Vrbo) from one API.
  name: Repull Listings API
  slug: repull-dev-listings-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Atlas market intelligence — per-city KPIs, comp distributions, calendar-level demand, and events. Sourced from Atlas market data merged with the customer's own listing data.
  name: Repull Markets API
  slug: repull-dev-markets-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: 'Repull Migrate — move a property manager''s data out of their old PMS: import, report, channel links, cutover.'
  name: Repull Migrate API
  slug: repull-dev-migrate-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Atlas-powered pricing recommendations and per-listing strategy. Recommendations are pre-computed by the Atlas pricing model from comp data, demand signals, and event calendars; this surface lets you r
  name: Repull Pricing API
  slug: repull-dev-pricing-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: 'Airbnb and Booking.com promotions on a listing, in one model: Airbnb’s discount programmes (top-rated guests, mobile-only, new listing) and Booking.com deals, mobile and country rates and seasonal cam'
  name: Repull Promotions API
  slug: repull-dev-promotions-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: List and manage vacation rental properties across all connected PMS platforms
  name: Repull Properties API
  slug: repull-dev-properties-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: The Quotes API from Repull, for quotes.
  name: Repull Quotes API
  slug: repull-dev-quotes-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: 'Booking.com and Expedia rate plans of a listing, in one model: create standalone or derived plans (a percentage off or on top of a parent), with a meal plan and a cancellation policy, link them to roo'
  name: Repull Rate plans API
  slug: repull-dev-rate-plans-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Query, create, update, and cancel reservations
  name: Repull Reservations API
  slug: repull-dev-reservations-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Airbnb Resolution Center cases (AirCover / damage, extra-guest, refund and change requests) — read-only visibility on open and closed resolutions. The money a resolution moved is in the transactions l
  name: Repull Resolutions API
  slug: repull-dev-resolutions-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Guest reviews and responses
  name: Repull Reviews API
  slug: repull-dev-reviews-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Custom field-mapping schemas to reshape response payloads to your app's data model. Built-in schemas (`native`, `calry`, `calry-v1`) ship out of the box; create custom schemas with `POST /v1/schema/cu
  name: Repull Schema API
  slug: repull-dev-schema-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Health checks and API status
  name: Repull System API
  slug: repull-dev-system-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: tiket.com channel management — properties and room types, rates, availability and restrictions (read back after every write), reservations as tiket.com sent them, content publishing and property setup
  name: Repull Tiket API
  slug: repull-dev-tiket-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Unified transactions & payments ledger across channels — payouts, reservation charges, refunds. `booking` covers Booking.com however it was connected.
  name: Repull Transactions API
  slug: repull-dev-transactions-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Vrbo channel management — the listing, its content on the same paths and verbs as Airbnb (descriptions, details, photos, rooms, amenities, house rules, fees, rates, …), listing actions and reservation
  name: Repull VRBO API
  slug: repull-dev-vrbo-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: Subscribe to real-time events (reservation changes, messages, etc.)
  name: Repull Webhooks API
  slug: repull-dev-webhooks-api
- baseURL: https://api.repull.dev
  baseurl_source: declared
  description: 'Sub-workspaces — one per customer of yours. Open one with `POST /v1/connect` and `workspace`, then read and write its data with `X-Workspace-Id`. Also your demo sandbox (`POST /v1/sandbox`): read-only'
  name: Repull Workspaces API
  slug: repull-dev-workspaces-api
artifact_total: 52
asyncapis:
- description: ''
  name: Repull Dev Webhooks
  slug: repull-dev-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.repull.dev`
- group: agent
  href: https://artifacts.apis.io/repull-dev/agentic-access/repull-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/repull-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/repull-dev/rate-limits/repull-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/repull-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/repull-dev/plans/repull-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repull-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/rules/repull-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/repull-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/json-ld/repull-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repull-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/repull-dev/vocabulary/repull-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repull-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/repull-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/asyncapi/repull-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/repull-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/data-model/repull-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repull-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/repull-dev/changelog/repull-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/repull-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/conventions/repull-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/repull-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/conventions/repull-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/repull-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/repull-dev/sandbox/repull-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/repull-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/repull-dev/scopes/repull-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/repull-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://repull.dev/docs/channel-endpoints-migration.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.repull.dev/
- group: design
  href: https://artifacts.apis.io/repull-dev/lifecycle/repull-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/repull-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/errors/repull-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/repull-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/errors/repull-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/repull-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/repull-dev/conformance/repull-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repull-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repull-dev/llms/repull-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repull-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/repull-dev/mcp/repull-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/repull-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/repull-dev/mcp/repull-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/repull-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/repull-dev/well-known/repull-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repull-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/repull-dev/hosts/repull-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repull-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/repull-dev/integrations/repull-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/repull-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/repull-dev/vendors/repull-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repull-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/repull-dev/packages/repull-dev-packages.yml
  title: ''
  type: Packages
  url: packages/repull-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://repull.dev/docs/sdks
- group: company
  title: ''
  type: Website
  url: https://repull.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://repull.dev/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://repull.dev/docs/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://repull.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://repull.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://repull.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://repull.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://repull.dev/register
- group: start
  title: ''
  type: Login
  url: https://repull.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repull.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repull.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ivannikolovbg
- group: other
  title: ''
  type: Subprocessors
  url: https://repull.dev/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://repull.dev/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://repull.dev/privacy
- group: auth
  href: https://artifacts.apis.io/repull-dev/authentication/repull-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/repull-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/repull-dev/security/repull-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repull-dev-domain-security.yml
created: '2026-12-24'
description: 'Repull (Divanova Inc.) is a unified API for vacation rental software: one REST API for Airbnb, Booking.com, Vrbo, Expedia and tiket.com plus the property management systems hosts already use (Hostaway, Guesty, OwnerRez, Smoobu, Beds24, Cloudbeds, Mews and others). It can act as the channel manager or run alongside a host''s PMS for reservations, listings, pricing and availability, guest messaging, reviews and payouts, with signed webhooks, published SDKs, a hosted OAuth MCP server and an npx MCP package. Built by the team behind FantasticStay and Vreasy.'
image: https://repull.dev/opengraph-image
json_schemas:
- name: AirbnbTransaction
  property_count: 25
  slug: repull-dev-airbnb-transaction
- name: ConnectStatus
  property_count: 16
  slug: repull-dev-connect-status
- name: ListingContentUpdateRequest
  property_count: 25
  slug: repull-dev-listing-content-update-request
- name: Listing
  property_count: 29
  slug: repull-dev-listing
- name: Reservation
  property_count: 43
  slug: repull-dev-reservation
- name: Transaction
  property_count: 20
  slug: repull-dev-transaction
jsonld:
- class_count: 120
  name: Repull Dev Context
  property_count: 400
  slug: repull-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at repull.dev over streamable HTTP requiring OAuth; 18 tools listed.
  name: Repull MCP
  slug: repull-mcp
modified: '2026-12-24'
name: Repull
nav: Providers
network: true
overview: 'Repull publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Airbnb API, Atlas API, Availability API, and 29 more. Tagged areas include Company, Vacation Rentals, Short-Term Rental, Channel Manager, and Property Management.


  The Repull catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Repull''s developer surface includes changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Repull Plans Pricing
  plan_count: 4
  slug: repull-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 10
  name: Repull Rate Limits
  slug: repull-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Repull API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 16
  slug: repull-dev-rules
scopes:
- name: Repull Scopes
  scope_count: 9
  slug: repull-dev-scopes
  summary_line: 9 scopes
score:
  band: exemplar
  composite: 76.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 65.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.22
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Repull Authentication
  slug: repull-dev-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Repull Domain Security
  slug: repull-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: repull-dev-create-and-cancel-reservation
  slug: repull-dev-create-and-cancel-reservation
  url: https://artifacts.apis.io/repull-dev/skills/repull-dev-create-and-cancel-reservation.md
- name: repull-dev-guest-messaging
  slug: repull-dev-guest-messaging
  url: https://artifacts.apis.io/repull-dev/skills/repull-dev-guest-messaging.md
- name: repull-dev-manage-webhooks
  slug: repull-dev-manage-webhooks
  url: https://artifacts.apis.io/repull-dev/skills/repull-dev-manage-webhooks.md
- name: repull-dev-sync-reservations
  slug: repull-dev-sync-reservations
  url: https://artifacts.apis.io/repull-dev/skills/repull-dev-sync-reservations.md
slug: repull-dev
tags:
- Company
- Vacation Rentals
- Short-Term Rental
- Channel Manager
- Property Management
- Hospitality
- Unified API
- Travel
- MCP
website: https://repull.dev/
---
