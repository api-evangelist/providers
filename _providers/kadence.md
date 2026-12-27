---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Kadence Agentic Access
  operation_count: 27
  slug: kadence-agentic-access
  summary_line: 27 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Bookable Day API from Kadence — 2 operation(s) for bookable day.
  name: Kadence Bookable Day API
  phrasing_intents:
  - id: api_v1publicbookable-days_get_collection
    intent: List bookable days for a user
    question: Which days can a user book a room in a specific building?
  - id: api_v1publicbookable-days_id_get
    intent: Get a bookable day
    question: What are the details of one bookable day?
  phrasing_ops: 2
  slug: kadence-bookable-day-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Bookable Onsite Pass API from Kadence — 1 operation(s) for bookable onsite pass.
  name: Kadence Bookable Onsite Pass API
  phrasing_intents:
  - id: api_v1publicbookable-onsite-passes_get
    intent: Check onsite pass availability for a time period
    question: How many onsite passes are still available for a meeting room in a building?
  phrasing_ops: 1
  slug: kadence-bookable-onsite-pass-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Bookable Space API from Kadence — 1 operation(s) for bookable space.
  name: Kadence Bookable Space API
  phrasing_intents:
  - id: api_v1publicbookable-spaces_get_collection
    intent: List bookable spaces on a floor
    question: Which desks or meeting rooms on a floor are free for a user during a time window?
  phrasing_ops: 1
  slug: kadence-bookable-space-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Booking API from Kadence — 6 operation(s) for booking.
  name: Kadence Booking API
  phrasing_intents:
  - id: api_v1publicbookings_get_collection
    intent: List public bookings
    question: Which desks or rooms are booked in a building this week?
  - id: api_v1publicbookings_post
    intent: Book a desk or room
    question: How do I book a desk for a colleague?
  - id: api_v1publicbookings_id_get
    intent: Get a public booking
    question: What are the details of a public booking?
  - id: api_v1publicbookings_idcancel_post
    intent: Cancel a public booking
    question: How do I cancel a public booking?
  - id: api_v1publicbookings_idcheck-in_post
    intent: Check in to a public booking
    question: How do I check in to a public booking?
  - id: api_v1publicbookings_idcheck-out_post
    intent: Check out of a public booking
    question: How do I check out of a public booking?
  - id: api_v1publicusers_idbookings_get_collection
    intent: List a user's bookings
    question: Which bookings has a user made?
  phrasing_ops: 7
  slug: kadence-booking-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Building API from Kadence — 2 operation(s) for building.
  name: Kadence Building API
  phrasing_intents:
  - id: api_v1publicbuildings_get_collection
    intent: List public buildings
    question: Which company buildings are available to everyone?
  - id: api_v1publicbuildings_id_get
    intent: Get a public building
    question: How do I look up one public building by its identifier?
  phrasing_ops: 2
  slug: kadence-building-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Floor API from Kadence — 2 operation(s) for floor.
  name: Kadence Floor API
  phrasing_intents:
  - id: api_v1publicfloors_get_collection
    intent: List company floors across all buildings
    question: Which floors exist across my company's buildings?
  - id: api_v1publicfloors_id_get
    intent: Get a single floor by identifier
    question: How do I look up one floor when I know its ID?
  phrasing_ops: 2
  slug: kadence-floor-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Neighborhood API from Kadence — 2 operation(s) for neighborhood.
  name: Kadence Neighborhood API
  phrasing_intents:
  - id: api_v1publicneighborhoods_get_collection
    intent: List company neighborhoods
    question: Which office neighborhoods exist across the company?
  - id: api_v1publicneighborhoods_id_get
    intent: Get a company neighborhood
    question: How do I look up a single neighborhood by ID?
  phrasing_ops: 2
  slug: kadence-neighborhood-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Space API from Kadence — 2 operation(s) for space.
  name: Kadence Space API
  phrasing_intents:
  - id: api_v1publicspaces_get_collection
    intent: List company meeting spaces
    question: Which meeting rooms are available across our buildings?
  - id: api_v1publicspaces_id_get
    intent: Get a meeting space
    question: How do I look up one meeting room by its identifier?
  phrasing_ops: 2
  slug: kadence-space-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The User API from Kadence — 3 operation(s) for user.
  name: Kadence User API
  phrasing_intents:
  - id: api_v1publicusers_get_collection
    intent: List company users
    question: Who are the people in my company?
  - id: api_v1publicusers_id_get
    intent: Get a company user
    question: What job title and location does a specific user have?
  - id: api_v1publicusers_id_patch
    intent: Update a company user
    question: How do I change a user's job title or location?
  - id: api_v1publicusers_idphoto_post
    intent: Upload a user profile picture
    question: How do I set a person's profile photo?
  phrasing_ops: 4
  slug: kadence-user-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Visit API from Kadence — 2 operation(s) for visit.
  name: Kadence Visit API
  phrasing_intents:
  - id: api_v1publicvisits_get_collection
    intent: List guest bookings
    question: Which guests are visiting my building this week?
  - id: api_v1publicvisits_id_get
    intent: Get a guest visit
    question: How do I look up one guest booking by its identifier?
  phrasing_ops: 2
  slug: kadence-visit-api
- baseURL: https://api.onkadence.co
  baseurl_source: declared
  description: The Visitor API from Kadence — 2 operation(s) for visitor.
  name: Kadence Visitor API
  phrasing_intents:
  - id: api_v1publicvisitors_get_collection
    intent: List guest visitors
    question: Who has visited our office as a guest?
  - id: api_v1publicvisitors_id_get
    intent: Look up a guest by visit ID
    question: How do I look up a guest when I only have a visit ID?
  phrasing_ops: 2
  slug: kadence-visitor-api
artifact_total: 33
collections:
- collection_type: open
  name: Kadence Public Bookable Day API
  slug: open-kadence-bookable-day-api
- collection_type: open
  name: Kadence Public Bookable Day Bookable Onsite Pass API
  slug: open-kadence-bookable-onsite-pass-api
- collection_type: open
  name: Kadence Public Bookable Day Bookable Space API
  slug: open-kadence-bookable-space-api
- collection_type: open
  name: Kadence Public Bookable Day Booking API
  slug: open-kadence-booking-api
- collection_type: open
  name: Kadence Public Bookable Day Building API
  slug: open-kadence-building-api
- collection_type: open
  name: Kadence Public Bookable Day Floor API
  slug: open-kadence-floor-api
- collection_type: open
  name: Kadence Public Bookable Day Neighborhood API
  slug: open-kadence-neighborhood-api
- collection_type: open
  name: Kadence Public Bookable Day Space API
  slug: open-kadence-space-api
- collection_type: open
  name: Kadence Public Bookable Day User API
  slug: open-kadence-user-api
- collection_type: open
  name: Kadence Public Bookable Day Visit API
  slug: open-kadence-visit-api
- collection_type: open
  name: Kadence Public Bookable Day Visitor API
  slug: open-kadence-visitor-api
common:
- group: commercial
  href: https://artifacts.apis.io/kadence/plans/kadence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kadence-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://kadence.co/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://kadence.co/feed/
- group: other
  href: https://artifacts.apis.io/kadence/capabilities/kadence-capability-edges.yml
  title: Kadence Business Capability Map
  type: CapabilityMap
  url: capabilities/kadence-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kadence/overlays/kadence-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kadence-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://kadence.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.kadence.co/kb/en/api-318752
- group: docs
  title: ''
  type: Documentation
  url: https://help.kadence.co/kb/en/api-318752
- group: docs
  title: ''
  type: APIReference
  url: https://api.kadence.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.kadence.co/kb/en/guide/api-getting-started-developer-guide-yUYh7DBxBW/
- group: operate
  title: ''
  type: Support
  url: https://help.kadence.co
- group: company
  title: ''
  type: Blog
  url: https://kadence.co/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wearekadence
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/wearekadence/kadence-public-api-examples
- group: build
  title: ''
  type: Integrations
  url: https://kadence.co/hybrid-workplace-integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://kadence.co/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.onkadence.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kadence.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kadence.co/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kadence.co
- group: auth
  title: ''
  type: Compliance
  url: https://kadence.co/security/
- group: auth
  href: https://artifacts.apis.io/kadence/security/kadence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kadence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kadence/authentication/kadence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kadence-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kadence/scopes/kadence-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kadence-scopes.yml
- group: design
  href: https://artifacts.apis.io/kadence/conventions/kadence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kadence-conventions.yml
- group: design
  href: https://artifacts.apis.io/kadence/errors/kadence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kadence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kadence/conformance/kadence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kadence-conformance.yml
- group: design
  href: https://artifacts.apis.io/kadence/lifecycle/kadence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kadence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kadence/data-model/kadence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kadence-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kadence/mcp/kadence-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kadence-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kadence/llms/kadence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kadence-llms.txt
- group: agent
  href: https://artifacts.apis.io/kadence/well-known/kadence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kadence-well-known.yml
- group: build
  href: https://artifacts.apis.io/kadence/packages/kadence-packages.yml
  title: ''
  type: Packages
  url: packages/kadence-packages.yml
- group: agent
  href: https://artifacts.apis.io/kadence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kadence/agentic-access/kadence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kadence-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kadence/security/kadence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kadence-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kadence/compliance/kadence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kadence-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kadence.co/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Kadence is a workplace management platform for hybrid work, helping organizations coordinate people, spaces, and workplace strategy through desk and room booking, visitor management, space management, and workplace analytics. Its Public API (OpenAPI 3.1, v1.2.0) lets applications read and manage buildings, floors, neighborhoods, spaces, bookings, check-ins and check-outs, users, visits, and visitors. The API is an API Platform (Hydra / JSON-LD) service secured with OAuth 2.0 client-credentials (scope "public"), with production hosts at api.onkadence.co and api.us.onkadence.co. Kadence was surfaced as a Techstars portfolio company and enriched into the API Evangelist network from its public developer surface.
finops:
- has_sources: true
  method: derived
  name: Kadence Finops
  primary_unit: ''
  service_category: ''
  slug: kadence-finops
  template: true
image: https://kadence.co/wp-content/uploads/2025/05/kadence-social-share-image.png
layout: provider
modified: '2026-10-06'
name: Kadence
nav: Providers
network: true
overview: 'Kadence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Bookable Day API, Bookable Onsite Pass API, Bookable Space API, and 8 more. Tagged areas include Company, Workplace, Hybrid Work, Desk Booking, and Room Booking.


  The Kadence catalog on APIs.io includes 1 Spectral governance ruleset.


  Kadence''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Kadence Plans Pricing
  plan_count: 4
  slug: kadence-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Kadence API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: kadence-rules
scopes:
- name: Kadence Scopes
  scope_count: 1
  slug: kadence-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.54
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kadence/kadence-2026-07-25T223408.png
security:
- kind: authentication
  name: Kadence Authentication
  slug: kadence-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Kadence Domain Security
  slug: kadence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kadence Trust Center
  slug: kadence-trust-center
  summary_line: SOC 2 Type II, ISO 27001, Cyber Essentials, GDPR, CCPA, OWASP MASVS
skill_count: 3
skills:
- name: Check a user into their desk booking
  slug: kadence-check-in-user
  url: https://artifacts.apis.io/kadence/skills/kadence-check-in-user.md
- name: Create and cancel a desk booking
  slug: kadence-manage-booking
  url: https://artifacts.apis.io/kadence/skills/kadence-manage-booking.md
- name: Read workplace occupancy and space inventory
  slug: kadence-workplace-occupancy
  url: https://artifacts.apis.io/kadence/skills/kadence-workplace-occupancy.md
slug: kadence
tags:
- Company
- Workplace
- Hybrid Work
- Desk Booking
- Room Booking
- Space Management
- Visitor Management
- Workplace Analytics
- Facilities
- OAuth
- Authentication
website: https://kadence.co/
---
