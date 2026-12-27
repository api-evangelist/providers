---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Beyond Pricing Agentic Access
  operation_count: 45
  slug: beyond-pricing-agentic-access
  summary_line: 45 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Accounts API from Beyond Pricing — 3 operation(s) for accounts.
  name: Beyond Pricing Accounts API
  phrasing_intents:
  - id: list_accounts
    intent: List a user's channel connections
    question: Which channel connections does a user have set up?
  - id: create_account
    intent: Add a channel connection for a user
    question: How do I connect a new channel for a user?
  - id: get_account
    intent: Get one account for a user
    question: What are the details of a single channel connection?
  - id: delete_account
    intent: Delete a channel connection
    question: How do I disconnect a channel for a user?
  - id: refresh_account
    intent: Refresh a channel connection's listings
    question: How do I force a full refresh of a channel's listings?
  phrasing_ops: 5
  slug: beyond-pricing-accounts-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Compsets API from Beyond Pricing — 2 operation(s) for compsets.
  name: Beyond Pricing Compsets API
  phrasing_intents:
  - id: list_compsets
    intent: List comp sets
    question: Which comp sets do I have access to?
  - id: get_compset
    intent: Get a comp set with performance
    question: How is my listing performing against its comp set?
  phrasing_ops: 2
  slug: beyond-pricing-compsets-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Customizations API from Beyond Pricing — 6 operation(s) for customizations.
  name: Beyond Pricing Customizations API
  phrasing_intents:
  - id: get_listing_all_customizations
    intent: List all price customizations for a listing
    question: What price customizations are supported for a listing?
  - id: get_listing_base_price_customization
    intent: Get a listing's base price customization
    question: What base price customization does a listing have?
  - id: patch_listing_base_price_customization
    intent: Update a listing's base price customization
    question: How do I change the base price customization on a listing?
  - id: get_listing_checkin_checkout_days_customization
    intent: Get a listing's check-in and check-out days customization
    question: Which days can guests check in and out on a listing?
  - id: patch_listing_checkin_checkout_days_customization
    intent: Update a listing's check-in and check-out days customization
    question: How do I change the check-in and check-out days on a listing?
  - id: get_listing_extra_guest_fee_customization
    intent: Get a listing's extra guest fee customization
    question: What extra guest fee customization does a listing have?
  - id: patch_listing_extra_guest_fee_customization
    intent: Update a listing's extra guest fee customization
    question: How do I change the extra guest fee on a listing?
  - id: get_listing_gap_price_adjustments_customization
    intent: Get a listing's gap price adjustments customization
    question: What gap price adjustments are set on a listing?
  phrasing_ops: 19
  slug: beyond-pricing-customizations-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Insights API from Beyond Pricing — 1 operation(s) for insights.
  name: Beyond Pricing Insights API
  phrasing_intents:
  - id: get_listing_market_insights
    intent: Compare a listing's performance to its market
    question: How is my listing priced compared with the rest of the market?
  phrasing_ops: 1
  slug: beyond-pricing-insights-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Listings API from Beyond Pricing — 6 operation(s) for listings.
  name: Beyond Pricing Listings API
  phrasing_intents:
  - id: list_listings
    intent: List listings
    question: Which listings does my app have access to?
  - id: get_listing
    intent: Get a listing
    question: What are the details of one listing?
  - id: patch_listing_activation
    intent: Enable or disable price syncing
    question: How do I stop price syncing for a listing?
  - id: list_listing_calendar
    intent: Get a listing's pricing calendar
    question: What are the nightly prices for a listing over the next year?
  - id: list_listing_changes
    intent: List a listing's change history
    question: Who changed a listing's settings and when?
  - id: list_listing_recommendations
    intent: Get recommendations for a listing
    question: What recommendations does the pricing engine have for a listing?
  - id: refresh_listing_reservations
    intent: Refresh a listing's details and reservations
    question: How do I force a listing to sync its details and reservations?
  phrasing_ops: 7
  slug: beyond-pricing-listings-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Users API from Beyond Pricing — 3 operation(s) for users.
  name: Beyond Pricing Users API
  phrasing_intents:
  - id: list_users
    intent: List users managed by my app
    question: How do I get every user my OAuth2 app manages?
  - id: create_user
    intent: Create a user managed by my app
    question: Can my OAuth2 app create a user who cannot log in with a password?
  - id: get_user
    intent: Retrieve a managed user
    question: How do I look up one user by ID?
  - id: delete_user
    intent: Soft-delete a managed user
    question: How do I delete a user my app manages?
  - id: list_user_credentials
    intent: List credentials for a managed user
    question: Which credentials are visible for a managed user?
  phrasing_ops: 5
  slug: beyond-pricing-users-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Beyond Pricing — 0 operation(s) for webhooks.
  name: Beyond Pricing Webhooks API
  phrasing_intents:
  - id: get_webhook_configuration
    intent: Get my webhook destination and events
    question: Where are my webhooks delivered and which events do I receive?
  - id: patch_webhook_configuration
    intent: Change my webhook destination or events
    question: How do I point my webhooks at a new URL?
  - id: list_webhook_events
    intent: List delivered webhook events
    question: Which webhook events has Beyond delivered to my app?
  - id: get_webhook_event
    intent: Get one delivered webhook event
    question: What did a specific webhook event contain?
  phrasing_ops: 4
  slug: beyond-pricing-webhooks-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The OAuth2 API from Beyond Pricing — 1 operation(s) for oauth2.
  name: Beyond Pricing O Auth2 API
  phrasing_intents:
  - id: create_token
    intent: Request an OAuth2 access token
    question: How do I get an access token for my app to call the Beyond API?
  phrasing_ops: 1
  slug: beyond-pricing-oauth2-api
- baseURL: https://developers.beyondpricing.com/api/v1
  baseurl_source: declared
  description: The Reservations API from Beyond Pricing — 1 operation(s) for reservations.
  name: Beyond Pricing Reservations API
  phrasing_intents:
  - id: list_reservations
    intent: List reservations for my listings
    question: Which reservations are booked on my listings?
  phrasing_ops: 1
  slug: beyond-pricing-reservations-api
artifact_total: 58
asyncapis:
- description: ''
  name: Beyond Pricing Webhooks
  slug: beyond-pricing-webhooks
collections:
- collection_type: open
  name: Beyond Pricing Public Accounts API
  slug: open-beyond-pricing-accounts-api
- collection_type: open
  name: Beyond Pricing Public Accounts Compsets API
  slug: open-beyond-pricing-compsets-api
- collection_type: open
  name: Beyond Pricing Public Accounts Customizations API
  slug: open-beyond-pricing-customizations-api
- collection_type: open
  name: Beyond Pricing Public Accounts Insights API
  slug: open-beyond-pricing-insights-api
- collection_type: open
  name: Beyond Pricing Public Accounts Listings API
  slug: open-beyond-pricing-listings-api
- collection_type: open
  name: Beyond Pricing Public Accounts OAuth2 API
  slug: open-beyond-pricing-oauth2-api
- collection_type: open
  name: Beyond Pricing Public Accounts Users API
  slug: open-beyond-pricing-users-api
common:
- group: operate
  href: https://artifacts.apis.io/beyond-pricing/rate-limits/beyond-pricing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beyond-pricing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-pricing/finops/beyond-pricing-finops.yml
  title: ''
  type: FinOps
  url: finops/beyond-pricing-finops.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/rules/beyond-pricing-rules.yml
  title: ''
  type: Spectral
  url: rules/beyond-pricing-rules.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/json-ld/beyond-pricing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beyond-pricing-context.jsonld
- group: design
  href: https://artifacts.apis.io/beyond-pricing/vocabulary/beyond-pricing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beyond-pricing-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/beyond-pricing/hosts/beyond-pricing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beyond-pricing-hosts.yml
- group: build
  href: https://artifacts.apis.io/beyond-pricing/integrations/beyond-pricing-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/beyond-pricing-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/beyond-pricing/vendors/beyond-pricing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beyond-pricing-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://beyondpricing.com/about/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beyondpricing
- group: commercial
  href: https://artifacts.apis.io/beyond-pricing/plans/beyond-pricing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beyond-pricing-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/conventions/beyond-pricing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beyond-pricing-conventions.yml
- group: agent
  href: https://artifacts.apis.io/beyond-pricing/mcp/beyond-pricing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beyond-pricing-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://beyondpricing.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://beyondpricing.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/beyond-pricing/capabilities/beyond-pricing-capability-edges.yml
  title: Beyond Pricing Business Capability Map
  type: CapabilityMap
  url: capabilities/beyond-pricing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beyond-pricing/agentic-access/beyond-pricing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beyond-pricing-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/beyond-pricing/well-known/beyond-pricing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beyond-pricing-well-known.yml
- group: agent
  href: https://artifacts.apis.io/beyond-pricing/mcp/beyond-pricing-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/beyond-pricing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beyond-pricing/llms/beyond-pricing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyond-pricing-llms.txt
- group: other
  href: https://artifacts.apis.io/beyond-pricing/overlays/beyond-pricing-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beyond-pricing-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/conformance/beyond-pricing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beyond-pricing-conformance.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/errors/beyond-pricing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beyond-pricing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/lifecycle/beyond-pricing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beyond-pricing-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.beyondpricing.com/guides/versioning/
- group: design
  href: https://artifacts.apis.io/beyond-pricing/conventions/beyond-pricing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beyond-pricing-conventions.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/data-model/beyond-pricing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beyond-pricing-data-model.yml
- group: design
  href: https://artifacts.apis.io/beyond-pricing/asyncapi/beyond-pricing-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beyond-pricing-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/beyond-pricing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/beyond-pricing/changelog/beyond-pricing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beyond-pricing-changelog.yml
- group: auth
  href: https://artifacts.apis.io/beyond-pricing/security/beyond-pricing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyond-pricing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beyond-pricing/scopes/beyond-pricing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beyond-pricing-scopes.yml
- group: auth
  href: https://artifacts.apis.io/beyond-pricing/authentication/beyond-pricing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyond-pricing-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.beyondpricing.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.beyondpricing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.beyondpricing.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.beyondpricing.com/api/v1/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.beyondpricing.com/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.beyondpricing.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.beyondpricing.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beyondpricing.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://v2.beyondpricing.com/create-account/pricing
- group: start
  title: ''
  type: Login
  url: https://v2.beyondpricing.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beyondpricing.com/legal/terms-of-service-2025
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beyondpricing.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.beyondpricing.com/release-notes/
- group: commercial
  href: https://artifacts.apis.io/beyond-pricing/terms/beyond-pricing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyond-pricing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyond-pricing/privacy/beyond-pricing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyond-pricing-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/beyond-pricing/deprecation/beyond-pricing-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/beyond-pricing-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/beyond-pricing/eligibility/beyond-pricing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyond-pricing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beyond-pricing/ai-preferences/beyond-pricing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beyond-pricing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-pricing/data-license/beyond-pricing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beyond-pricing-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: API documentation is served via Redoc with no machine‑readable OpenAPI spec accessible.
  evidence:
  - status: 200
    url: https://developers.beyondpricing.com/api/v1/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'Beyond (formerly Beyond Pricing) is a revenue management platform for short-term and vacation rental businesses. Its dynamic pricing engine automatically adjusts nightly rates against real-time market demand across Airbnb, Vrbo, Booking.com and dozens of property management systems, and the platform adds market insights, direct-booking sites (Signal), payment processing (Tally), an AI pricing assistant (Neyoba) and owner reporting. The Beyond Partners API is a Bearer-protected, JSON:API (v1.1) REST API for third-party integrations: partners authenticate with OAuth2 client credentials on a confidential client (optionally narrowed to a single user or credential), while individual users automate their own accounts with personal access tokens (bpat_...). The API exposes listings, pricing calendars, listing customizations, competitive sets, recommendations, managed channel accounts, users, and market insights, with signed Standard Webhooks for real-time events, transparent rate-limit
  headers, URL-path versioning and a published deprecation policy.'
finops:
- has_sources: true
  method: derived
  name: Beyond Pricing Finops
  primary_unit: bookings
  service_category: ''
  slug: beyond-pricing-finops
  template: false
image: https://www.beyondpricing.com/favicon.ico
json_schemas:
- name: AccountCreateRequest
  property_count: 1
  slug: beyond-pricing-account-create-request
- name: AccountResponse
  property_count: 1
  slug: beyond-pricing-account-response
- name: CompsetResponse
  property_count: 1
  slug: beyond-pricing-compset-response
- name: ListingActivationResponse
  property_count: 1
  slug: beyond-pricing-listing-activation-response
- name: PaginatedAccountList
  property_count: 3
  slug: beyond-pricing-paginated-account-list
- name: PaginatedCalendarEntryList
  property_count: 3
  slug: beyond-pricing-paginated-calendar-entry-list
- name: PaginatedCompsetSummaryList
  property_count: 3
  slug: beyond-pricing-paginated-compset-summary-list
- name: PaginatedListingChangeList
  property_count: 3
  slug: beyond-pricing-paginated-listing-change-list
- name: PaginatedListingList
  property_count: 3
  slug: beyond-pricing-paginated-listing-list
- name: PaginatedMarketInsightsList
  property_count: 3
  slug: beyond-pricing-paginated-market-insights-list
- name: PaginatedRecommendationList
  property_count: 3
  slug: beyond-pricing-paginated-recommendation-list
- name: PaginatedReservationList
  property_count: 3
  slug: beyond-pricing-paginated-reservation-list
- name: PaginatedUserCredentialList
  property_count: 3
  slug: beyond-pricing-paginated-user-credential-list
- name: PaginatedUserList
  property_count: 3
  slug: beyond-pricing-paginated-user-list
- name: PaginatedWebhookEventList
  property_count: 3
  slug: beyond-pricing-paginated-webhook-event-list
- name: PatchedCheckinCheckoutDaysCustomizationRequest
  property_count: 1
  slug: beyond-pricing-patched-checkin-checkout-days-customization-request
- name: PatchedGapPriceAdjustmentsCustomizationRequest
  property_count: 1
  slug: beyond-pricing-patched-gap-price-adjustments-customization-request
- name: PatchedListingActivationRequest
  property_count: 1
  slug: beyond-pricing-patched-listing-activation-request
- name: PatchedMinMaxPricesCustomizationRequest
  property_count: 1
  slug: beyond-pricing-patched-min-max-prices-customization-request
- name: PatchedMinStaysCustomizationRequest
  property_count: 1
  slug: beyond-pricing-patched-min-stays-customization-request
- name: PatchedOccupancyBasedPricingCustomizationRequest
  property_count: 1
  slug: beyond-pricing-patched-occupancy-based-pricing-customization-request
- name: PatchedTimeBasedAdjustmentsCustomizationRequest
  property_count: 1
  slug: beyond-pricing-patched-time-based-adjustments-customization-request
- name: PatchedWebhookConfigurationRequest
  property_count: 1
  slug: beyond-pricing-patched-webhook-configuration-request
- name: UserRequest
  property_count: 1
  slug: beyond-pricing-user-request
- name: UserResponse
  property_count: 1
  slug: beyond-pricing-user-response
- name: WebhookConfigurationResponse
  property_count: 1
  slug: beyond-pricing-webhook-configuration-response
- name: WebhookEventDetailResponse
  property_count: 1
  slug: beyond-pricing-webhook-event-detail-response
jsonld:
- class_count: 120
  name: Beyond Pricing Context
  property_count: 123
  slug: beyond-pricing-context
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 20 tools listed. A candidate, not confirmed as published by the provider.
  name: Beyond Pricing MCP Server
  slug: beyond-pricing
modified: '2026-10-06'
name: Beyond Pricing
nav: Providers
network: true
overview: 'Beyond Pricing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Compsets API, Customizations API, and 6 more. Tagged areas include Company, Short-Term Rental, Vacation Rentals, Revenue Management, and Dynamic Pricing.


  The Beyond Pricing catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Beyond Pricing''s developer surface includes engineering blog, changelog, authentication, documentation, API reference, getting-started guide, support, and 45 more developer resources.'
plans:
- name: Beyond Pricing Plans Pricing
  plan_count: 10
  slug: beyond-pricing-plans-pricing
- name: Beyond Pricing Price Estimates
  plan_count: 0
  slug: beyond-pricing-price-estimates
random_paper: 34
rate_limits:
- limit_count: 1
  name: Beyond Pricing Rate Limits
  slug: beyond-pricing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Beyond Pricing API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: beyond-pricing-rules
scopes:
- name: Beyond Pricing Scopes
  scope_count: 9
  slug: beyond-pricing-scopes
  summary_line: 9 scopes · clientCredentials
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.8
  coverage:
    artifact_dirs: 47
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beyond-pricing/beyond-pricing-2026-07-25T202840.png
security:
- kind: authentication
  name: Beyond Pricing Authentication
  slug: beyond-pricing-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Beyond Pricing Domain Security
  slug: beyond-pricing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: list-compsets
  slug: beyond-pricing-list-compsets
  url: https://artifacts.apis.io/beyond-pricing/skills/beyond-pricing-list-compsets.md
- name: onboard-a-beyond-user-and-connect-a-managed-account
  slug: beyond-pricing-onboard-managed-account
  url: https://artifacts.apis.io/beyond-pricing/skills/beyond-pricing-onboard-managed-account.md
- name: tune-a-listing-s-dynamic-pricing
  slug: beyond-pricing-tune-listing-pricing
  url: https://artifacts.apis.io/beyond-pricing/skills/beyond-pricing-tune-listing-pricing.md
slug: beyond-pricing
tags:
- Company
- Short-Term Rental
- Vacation Rentals
- Revenue Management
- Dynamic Pricing
- Hospitality
- Property Management
- Travel
- Pricing
- JSON:API
website: https://www.beyondpricing.com
---
