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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Thumbtack Agentic Access
  operation_count: 21
  slug: thumbtack-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 2
apis:
- baseURL: https://pro-api.thumbtack.com
  baseurl_source: contract
  description: The Authentication API from Thumbtack — 1 operation(s) for authentication.
  name: Thumbtack Authentication API
  phrasing_intents:
  - id: exchangeToken
    intent: Exchange an authorization code for an access token
    question: How do I turn an OAuth authorization code into an access token?
  phrasing_ops: 1
  slug: thumbtack-authentication-api
- baseURL: https://api.thumbtack.com
  baseurl_source: declared
  description: The Autocomplete API from Thumbtack — 1 operation(s) for autocomplete.
  name: Thumbtack Autocomplete API
  phrasing_intents:
  - id: getAutocomplete
    intent: Autocomplete a search query
    question: How do I suggest search terms as a user types?
  phrasing_ops: 1
  slug: thumbtack-autocomplete-api
- baseURL: https://api.thumbtack.com
  baseurl_source: declared
  description: The Categories API from Thumbtack — 2 operation(s) for categories.
  name: Thumbtack Categories API
  phrasing_intents:
  - id: getHomecareChecklist
    intent: Get home care tasks and categories for a zip code
    question: What home care tasks and categories are recommended for a zip code?
  - id: getCategoryRecommendation
    intent: Get recommended service categories for a zip code
    question: Which service categories are recommended for a zip code?
  phrasing_ops: 2
  slug: thumbtack-categories-api
- baseURL: https://pro-api.thumbtack.com
  baseurl_source: contract
  description: The Leads API from Thumbtack — 2 operation(s) for leads.
  name: Thumbtack Leads API
  phrasing_intents:
  - id: receiveLead
    intent: Receive a new lead notification
    question: How does Thumbtack send new leads to my partner system?
  - id: receiveLeadUpdate
    intent: Receive a lead status update
    question: How do I get notified when a lead's status changes?
  phrasing_ops: 2
  slug: thumbtack-leads-api
- baseURL: https://pro-api.thumbtack.com
  baseurl_source: contract
  description: The Messages API from Thumbtack — 2 operation(s) for messages.
  name: Thumbtack Messages API
  phrasing_intents:
  - id: sendLeadMessage
    intent: Send a message to a customer on a lead
    question: How do I reply to a customer's lead inquiry from my workflow platform?
  - id: receiveMessage
    intent: Receive a new message notification
    question: How does my platform get notified when a customer messages a lead?
  phrasing_ops: 2
  slug: thumbtack-messages-api
- baseURL: https://api.thumbtack.com
  baseurl_source: declared
  description: The Orders API from Thumbtack — 2 operation(s) for orders.
  name: Thumbtack Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place an on-demand service order
    question: How do I place a service request for a category in a zip code?
  - id: listOrders
    intent: List on-demand service orders
    question: What on-demand service orders have been placed?
  - id: getOrder
    intent: Check an on-demand service order's status
    question: Has my service order been accepted yet?
  - id: updateOrder
    intent: Change an on-demand service order
    question: Can I change the category or zip code of a service order?
  - id: cancelOrder
    intent: Cancel an on-demand service order
    question: Can I cancel a service order I placed?
  phrasing_ops: 5
  slug: thumbtack-orders-api
- baseURL: https://pro-api.thumbtack.com
  baseurl_source: contract
  description: The Pro Profiles API from Thumbtack — 4 operation(s) for pro profiles.
  name: Thumbtack Pro Profiles API
  phrasing_intents:
  - id: getThumbtackInfo
    intent: Get a pro's Thumbtack profile info
    question: What account and profile info does the connected pro have on Thumbtack?
  - id: disconnectPartner
    intent: Disconnect a partner integration
    question: How do I disconnect my partner integration from a pro's Thumbtack account?
  - id: updateServiceTargetingPreferences
    intent: Turn lead targeting on or off for a service
    question: How do I stop a pro from getting leads for a particular service?
  - id: updateCategoryTargetingPreferences
    intent: Turn lead targeting on or off for a service category
    question: Can I stop a pro from getting leads for one category of a service?
  phrasing_ops: 4
  slug: thumbtack-pro-profiles-api
- baseURL: https://api.thumbtack.com
  baseurl_source: declared
  description: The Pros API from Thumbtack — 2 operation(s) for pros.
  name: Thumbtack Pros API
  phrasing_intents:
  - id: getPros
    intent: Find pros by zip code or category
    question: Which pros are available in a given zip code?
  - id: getFilteredPros
    intent: Find pros matching a project query
    question: How do I find pros who match a customer's project description?
  phrasing_ops: 2
  slug: thumbtack-pros-api
- baseURL: https://pro-api.thumbtack.com
  baseurl_source: contract
  description: The Reviews API from Thumbtack — 1 operation(s) for reviews.
  name: Thumbtack Reviews API
  phrasing_intents:
  - id: receiveReview
    intent: Receive a new review notification
    question: How does a partner receive a new review notification from Thumbtack?
  phrasing_ops: 1
  slug: thumbtack-reviews-api
- baseURL: https://pro-api.thumbtack.com
  baseurl_source: contract
  description: The Testing API from Thumbtack — 1 operation(s) for testing.
  name: Thumbtack Testing API
  slug: thumbtack-testing-api
artifact_total: 28
collections:
- collection_type: open
  name: Thumbtack Demand Authentication API
  slug: open-thumbtack-authentication-api
- collection_type: open
  name: Thumbtack Demand Authentication Autocomplete API
  slug: open-thumbtack-autocomplete-api
- collection_type: open
  name: Thumbtack Demand Authentication Categories API
  slug: open-thumbtack-categories-api
- collection_type: open
  name: Thumbtack Demand Authentication Leads API
  slug: open-thumbtack-leads-api
- collection_type: open
  name: Thumbtack Demand Authentication Messages API
  slug: open-thumbtack-messages-api
- collection_type: open
  name: Thumbtack Demand Authentication Orders API
  slug: open-thumbtack-orders-api
- collection_type: open
  name: Thumbtack Demand Authentication Pro Profiles API
  slug: open-thumbtack-pro-profiles-api
- collection_type: open
  name: Thumbtack Demand Authentication Pros API
  slug: open-thumbtack-pros-api
- collection_type: open
  name: Thumbtack Demand Authentication Testing API
  slug: open-thumbtack-testing-api
common:
- group: other
  href: https://artifacts.apis.io/thumbtack/capabilities/thumbtack-capability-edges.yml
  title: Thumbtack Business Capability Map
  type: CapabilityMap
  url: capabilities/thumbtack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thumbtack/agentic-access/thumbtack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thumbtack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thumbtack/security/thumbtack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thumbtack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thumbtack/security/thumbtack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thumbtack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thumbtack/authentication/thumbtack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thumbtack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thumbtack/scopes/thumbtack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thumbtack-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thumbtack-inc.
- group: company
  title: ''
  type: Website
  url: https://www.thumbtack.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.thumbtack.com/
- group: commercial
  href: https://artifacts.apis.io/thumbtack/plans/thumbtack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thumbtack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thumbtack/rate-limits/thumbtack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thumbtack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thumbtack/finops/thumbtack-finops.yml
  title: ''
  type: FinOps
  url: finops/thumbtack-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://thumbtack.com/blog/feed/
created: '2026-07-03'
description: Thumbtack is a local services marketplace connecting homeowners with local service professionals (cleaning, home improvement, events, wellness, and more). There is no self-serve public API - Thumbtack operates an approval-gated Partner Platform (developers.thumbtack.com) with two documented API surfaces - a Demand API for marketplace integrations (pro search, categories, autocomplete, requests) and a Pro API for supply-side integrations (leads, messages, pro profiles, reviews) - plus low-code embeddable widgets. Access requires Thumbtack to approve a partner and issue OAuth 2.0 credentials; there is no public signup or API key self-service.
finops:
- has_sources: true
  method: generated
  name: Thumbtack Finops
  primary_unit: ''
  service_category: Local Services Marketplace
  slug: thumbtack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thumbtack.png
layout: provider
modified: '2026-07-03'
name: Thumbtack
nav: Providers
network: true
overview: 'Thumbtack publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Autocomplete API, Categories API, and 7 more. Tagged areas include Local Services, Marketplace, Home Services, Leads, and Partner API.


  The Thumbtack catalog on APIs.io includes 1 Spectral governance ruleset.


  Thumbtack''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Thumbtack Plans Pricing
  plan_count: 3
  slug: thumbtack-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Thumbtack Rate Limits
  slug: thumbtack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Thumbtack API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 1
  slug: thumbtack-rules
scopes:
- name: Thumbtack Scopes
  scope_count: 21
  slug: thumbtack-scopes
  summary_line: 21 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thumbtack/thumbtack-2026-09-02T163644.png
security:
- kind: authentication
  name: Thumbtack Authentication
  slug: thumbtack-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Thumbtack Domain Security
  slug: thumbtack-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Thumbtack Vulnerability Disclosure
  slug: thumbtack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thumbtack
tags:
- Local Services
- Marketplace
- Home Services
- Leads
- Partner API
website: https://www.thumbtack.com
---
