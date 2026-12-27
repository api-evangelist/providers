---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 6
  name: Total Parks Agentic Access
  operation_count: 112
  slug: totalparks-com-au-agentic-access
  summary_line: 112 operations · 60 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Auth API from Total Parks — 22 operation(s) for auth.
  name: Total Parks Auth API
  slug: totalparks-com-au-auth-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Availability API from Total Parks — 2 operation(s) for availability.
  name: Total Parks Availability API
  slug: totalparks-com-au-availability-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Bookings API from Total Parks — 6 operation(s) for bookings.
  name: Total Parks Bookings API
  slug: totalparks-com-au-bookings-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Carts API from Total Parks — 13 operation(s) for carts.
  name: Total Parks Carts API
  slug: totalparks-com-au-carts-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Embed Integrators API from Total Parks — 2 operation(s) for embed integrators.
  name: Total Parks Embed Integrators API
  slug: totalparks-com-au-embed-integrators-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The health API from Total Parks — 1 operation(s) for health.
  name: Total Parks Health API
  slug: totalparks-com-au-health-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The OAuth API from Total Parks — 5 operation(s) for oauth.
  name: Total Parks OAuth API
  slug: totalparks-com-au-oauth-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Park Claim Requests API from Total Parks — 2 operation(s) for park claim requests.
  name: Total Parks Park Claim Requests API
  slug: totalparks-com-au-park-claim-requests-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Property Features API from Total Parks — 1 operation(s) for property features.
  name: Total Parks Property Features API
  slug: totalparks-com-au-property-features-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Property Highlights API from Total Parks — 1 operation(s) for property highlights.
  name: Total Parks Property Highlights API
  slug: totalparks-com-au-property-highlights-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Property Images API from Total Parks — 1 operation(s) for property images.
  name: Total Parks Property Images API
  slug: totalparks-com-au-property-images-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Property Managements API from Total Parks — 1 operation(s) for property managements.
  name: Total Parks Property Managements API
  slug: totalparks-com-au-property-managements-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Propertys API from Total Parks — 24 operation(s) for propertys.
  name: Total Parks Propertys API
  slug: totalparks-com-au-propertys-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Tokens API from Total Parks — 4 operation(s) for tokens.
  name: Total Parks Tokens API
  slug: totalparks-com-au-tokens-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The Trips API from Total Parks — 10 operation(s) for trips.
  name: Total Parks Trips API
  slug: totalparks-com-au-trips-api
- baseURL: https://api.totalparks.com.au
  baseurl_source: declared
  description: The .well-known API from Total Parks — 4 operation(s) for .well-known.
  name: Total Parks .well Known API
  slug: totalparks-com-au-well-known-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/totalparks-com-au/capabilities/totalparks-com-au-capability-edges.yml
  title: Total Parks Business Capability Map
  type: CapabilityMap
  url: capabilities/totalparks-com-au-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/totalparks-com-au/agentic-access/totalparks-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/totalparks-com-au-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/totalparks-com-au/rate-limits/totalparks-com-au-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/totalparks-com-au-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/rules/totalparks-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/totalparks-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/json-ld/totalparks-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/totalparks-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/vocabulary/totalparks-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/totalparks-com-au-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/totalparks-com-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/data-model/totalparks-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/totalparks-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/conventions/totalparks-com-au-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/totalparks-com-au-conventions.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/conventions/totalparks-com-au-conventions.yml
  title: ''
  type: Conventions
  url: conventions/totalparks-com-au-conventions.yml
- group: auth
  href: https://artifacts.apis.io/totalparks-com-au/authentication/totalparks-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/totalparks-com-au-authentication.yml
- group: operate
  href: https://artifacts.apis.io/totalparks-com-au/lifecycle/totalparks-com-au-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/totalparks-com-au-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/lifecycle/totalparks-com-au-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/totalparks-com-au-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/errors/totalparks-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/totalparks-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/totalparks-com-au/conformance/totalparks-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/totalparks-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/totalparks-com-au/llms/totalparks-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/totalparks-com-au-llms.txt
- group: other
  href: https://artifacts.apis.io/totalparks-com-au/a2a/totalparks-com-au-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/totalparks-com-au-a2a.yml
- group: agent
  href: https://artifacts.apis.io/totalparks-com-au/well-known/totalparks-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/totalparks-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/totalparks-com-au/hosts/totalparks-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/totalparks-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/totalparks-com-au/vendors/totalparks-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/totalparks-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://totalparks.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://totalparks.com.au/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://totalparks.com.au/news
- group: start
  title: ''
  type: Login
  url: https://totalparks.com.au/login
- group: start
  title: ''
  type: GettingStarted
  url: https://totalparks.com.au/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://totalparks.com.au/guides
- group: docs
  title: ''
  type: APIReference
  url: https://totalparks.com.au/developers
- group: auth
  href: https://artifacts.apis.io/totalparks-com-au/scopes/totalparks-com-au-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/totalparks-com-au-scopes.yml
- group: auth
  href: https://artifacts.apis.io/totalparks-com-au/security/totalparks-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totalparks-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://totalparks.com.au/
created: '2026-11-26'
description: Total Parks is an Australian holiday‑park booking platform that aggregates over 1,700 parks, caravan parks and campgrounds. It offers a single‑profile search across NewBook and RMS Cloud PMS integrations, providing real‑time availability, rates and bookings. The service is operated by park owners and includes developer resources for API access, widgets and AI discovery.
image: https://totalparks.com.au/total-parks.png
json_schemas:
- name: BookingDetailResponse
  property_count: 43
  slug: totalparks-com-au-booking-detail-response
- name: BookingRequestCreate
  property_count: 19
  slug: totalparks-com-au-booking-request-create
- name: CartConfirmProgressResponse
  property_count: 9
  slug: totalparks-com-au-cart-confirm-progress-response
- name: ClaimRequestCreate
  property_count: 12
  slug: totalparks-com-au-claim-request-create
- name: CreateCartRequest
  property_count: 7
  slug: totalparks-com-au-create-cart-request
- name: InviteAcceptedResponse
  property_count: 16
  slug: totalparks-com-au-invite-accepted-response
jsonld:
- class_count: 120
  name: Totalparks Com Au Context
  property_count: 335
  slug: totalparks-com-au-context
layout: provider
modified: '2026-11-26'
name: Total Parks
nav: Providers
network: true
overview: 'Total Parks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Auth API, Availability API, Bookings API, and 13 more. Tagged areas include Holiday Parks, Caravan Parks, and Pet Friendly.


  The Total Parks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Total Parks'' developer surface includes authentication, getting-started guide, documentation, API reference, and 26 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: Total Parks Rate Limits
  slug: totalparks-com-au-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Total Parks API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 9
  slug: totalparks-com-au-rules
scopes:
- name: Total Parks Scopes
  scope_count: 6
  slug: totalparks-com-au-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 46.3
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
    base: 45.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 41.3
    discoverability: 76.8
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: unknown
    skills: derived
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
security:
- kind: authentication
  name: Total Parks Authentication
  slug: totalparks-com-au-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Total Parks Domain Security
  slug: totalparks-com-au-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: totalparks-com-au-create-and-confirm-cart
  slug: totalparks-com-au-create-and-confirm-cart
  url: https://artifacts.apis.io/totalparks-com-au/skills/totalparks-com-au-create-and-confirm-cart.md
- name: totalparks-com-au-create-share-trip
  slug: totalparks-com-au-create-share-trip
  url: https://artifacts.apis.io/totalparks-com-au/skills/totalparks-com-au-create-share-trip.md
- name: totalparks-com-au-manage-user-tokens
  slug: totalparks-com-au-manage-user-tokens
  url: https://artifacts.apis.io/totalparks-com-au/skills/totalparks-com-au-manage-user-tokens.md
- name: totalparks-com-au-submit-booking
  slug: totalparks-com-au-submit-booking
  url: https://artifacts.apis.io/totalparks-com-au/skills/totalparks-com-au-submit-booking.md
slug: totalparks-com-au
tags:
- Holiday Parks
- Caravan Parks
- Pet Friendly
website: https://totalparks.com.au/
---
