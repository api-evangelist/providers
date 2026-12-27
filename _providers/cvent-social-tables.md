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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Cvent Social Tables Agentic Access
  operation_count: 90
  slug: cvent-social-tables-agentic-access
  summary_line: 90 operations · 58 acting
api_count: 1
apis:
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Authentication API from Cvent Social Tables — 1 operation(s) for authentication.
  name: Cvent Social Tables Authentication API
  phrasing_intents:
  - id: post40OauthToken
    intent: Request an OAuth bearer token
    question: How do I get an access token for the Social Tables API?
  - id: get40OauthToken
    intent: Inspect the bearer token in the request
    question: Which OAuth client and scopes does the bearer token in my request carry?
  phrasing_ops: 2
  slug: cvent-social-tables-authentication-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Diagram Favorites API from Cvent Social Tables — 3 operation(s) for diagram favorites.
  name: Cvent Social Tables Diagram Favorites API
  phrasing_intents:
  - id: get40Favorites
    intent: List saved diagram favorites
    question: Which saved diagram favorites do I have?
  - id: post40Favorites
    intent: Save a diagram favorite
    question: How do I save a favorite diagram layout?
  - id: patch40Favorites
    intent: Update a diagram favorite
    question: Can I rename or reposition an existing favorite?
  - id: get40FavoritesById
    intent: Get a diagram favorite
    question: What are the details of one saved favorite?
  - id: delete40FavoritesById
    intent: Delete a diagram favorite
    question: How do I remove a saved favorite?
  phrasing_ops: 5
  slug: cvent-social-tables-diagram-favorites-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Diagram Layouts API from Cvent Social Tables — 3 operation(s) for diagram layouts.
  name: Cvent Social Tables Diagram Layouts API
  phrasing_intents:
  - id: get40Layouts
    intent: List floor layouts
    question: Which floor layouts are available for a given space template?
  - id: post40Layouts
    intent: Create a floor layout
    question: How do I create a new floor layout for a space?
  - id: get40LayoutsById
    intent: Get a floor layout
    question: What are the dimensions and rotation of a specific layout?
  - id: delete40LayoutsById
    intent: Delete a floor layout
    question: How do I delete a floor layout?
  - id: patch40LayoutsById
    intent: Update a floor layout
    question: Can I change the rotation or dimensions of an existing layout?
  phrasing_ops: 5
  slug: cvent-social-tables-diagram-layouts-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Diagram Template Presets API from Cvent Social Tables — 2 operation(s) for diagram template presets.
  name: Cvent Social Tables Diagram Template Presets API
  phrasing_intents:
  - id: get40TemplatePresets
    intent: List diagram template presets
    question: Which diagram presets are available for my layout team?
  - id: post40TemplatePresets
    intent: Create a diagram template preset
    question: How do I save a new diagram template preset?
  - id: get40TemplatePresetsById
    intent: Get a diagram template preset
    question: What does one template preset contain?
  - id: delete40TemplatePresetsById
    intent: Delete a diagram template preset
    question: How do I remove a diagram template preset?
  - id: patch40TemplatePresetsById
    intent: Update a diagram template preset
    question: Can I change the definition of an existing template preset?
  phrasing_ops: 5
  slug: cvent-social-tables-diagram-template-presets-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Diagrams API from Cvent Social Tables — 6 operation(s) for diagrams.
  name: Cvent Social Tables Diagrams API
  phrasing_intents:
  - id: get40Diagrams
    intent: List seating diagrams
    question: Which seating diagrams exist for an event?
  - id: get40DiagramsById
    intent: Get a seating diagram
    question: What are the details of one seating diagram?
  - id: delete40DiagramsById
    intent: Delete a seating diagram
    question: How do I delete a seating diagram?
  - id: patch40DiagramsByIdAutoSeat
    intent: Automatically seat guests at a diagram
    question: Can I seat guests automatically at empty chairs in a diagram?
  - id: get40DiagramsByIdGuests
    intent: List guests seated in a diagram
    question: Which guests are seated in a diagram?
  - id: delete40DiagramsByIdGuests
    intent: Detach a diagram's guestlist and unseat guests
    question: How do I detach a guestlist from a diagram?
  - id: patch40DiagramsByIdSeat
    intent: Seat guests at specific floor elements
    question: Can I seat guests at specific chairs in a diagram?
  - id: get40DiagramsGuestlistByGuestlistId
    intent: Get a diagram by its guestlist ID
    question: Which diagram is linked to a guestlist?
  phrasing_ops: 8
  slug: cvent-social-tables-diagrams-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Events API from Cvent Social Tables — 3 operation(s) for events.
  name: Cvent Social Tables Events API
  phrasing_intents:
  - id: get40Events
    intent: List events I can access
    question: Which events can I see in my team?
  - id: post40Events
    intent: Create an event
    question: How do I create a new event?
  - id: delete40EventsByEvent
    intent: Delete an event
    question: How do I delete an event?
  - id: get40EventsByEvent
    intent: Get an event by ID
    question: What are the details of one event?
  - id: put40EventsByEvent
    intent: Update an event
    question: How do I change an event's name or dates?
  - id: get40EventsPage
    intent: Search events
    question: Which events are coming up?
  phrasing_ops: 6
  slug: cvent-social-tables-events-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Guest Checkin API from Cvent Social Tables — 4 operation(s) for guest checkin.
  name: Cvent Social Tables Guest Checkin API
  phrasing_intents:
  - id: get40GuestlistsByGuestlistIdCheckin
    intent: List checked-in guests for a guest list
    question: Who has checked in to my event's guest list?
  - id: post40GuestlistsByGuestlistIdGuestsCheckin
    intent: Check in or out many guests at once
    question: How do I check in a whole group of guests on a guest list?
  - id: post40GuestlistsByGuestlistIdGuestsUpdateCheckinStatus
    intent: Update check-in status for several guests
    question: Can I set different check-in statuses for different guests on a guest list?
  - id: post40GuestlistsByGuestlistIdGuestsByGuestIdCheckin
    intent: Check in or out one guest
    question: How do I check a single attendee in or out at the door?
  phrasing_ops: 4
  slug: cvent-social-tables-guest-checkin-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Guest Groups API from Cvent Social Tables — 7 operation(s) for guest groups.
  name: Cvent Social Tables Guest Groups API
  phrasing_intents:
  - id: post40GuestlistsByGuestlistIdGroups
    intent: Create a group
    question: How do I create a new group on a guest list?
  - id: get40GuestlistsByGuestlistIdGroupsByGroupId
    intent: Get a group
    question: What guests are in a particular group?
  - id: delete40GuestlistsByGuestlistIdGroupsByGroupId
    intent: Delete a group
    question: How do I remove a group from a guest list?
  - id: post40GuestlistsByGuestlistIdGroupsByGroupIdGuestsBulk
    intent: Add or remove guests from a group in bulk
    question: How do I add many guests to a group at once?
  - id: post40GuestlistsByGuestlistIdGroupsByGroupIdGuestsBulkCreate
    intent: Bulk add guests to a group
    question: How do I add a batch of guests to a group?
  - id: post40GuestlistsByGuestlistIdGroupsByGroupIdGuestsBulkDelete
    intent: Bulk remove guests from a group
    question: How do I remove a batch of guests from a group?
  - id: delete40GuestlistsByGuestlistIdGroupsByGroupIdName
    intent: Clear a group's name
    question: How do I clear the name of a group?
  - id: put40GuestlistsByGuestlistIdGroupsByGroupIdNameByName
    intent: Rename a group
    question: How do I rename a group?
  phrasing_ops: 8
  slug: cvent-social-tables-guest-groups-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Guest Lists API from Cvent Social Tables — 6 operation(s) for guest lists.
  name: Cvent Social Tables Guest Lists API
  phrasing_intents:
  - id: get40Guestlists
    intent: List guest lists for an event or session
    question: How do I get all the guest lists set up for an event?
  - id: post40Guestlists
    intent: Create a guest list
    question: How do I create a new guest list for a seating diagram?
  - id: get40GuestlistsByGuestlistId
    intent: Get one guest list
    question: What are the details of a specific guest list?
  - id: put40GuestlistsByGuestlistId
    intent: Replace a guest list
    question: How do I overwrite a guest list's name and session?
  - id: patch40GuestlistsByGuestlistId
    intent: Update a guest list
    question: How do I rename a guest list?
  - id: delete40GuestlistsByGuestlistId
    intent: Delete a guest list
    question: How do I delete a guest list?
  - id: post40GuestlistsByGuestlistIdClone
    intent: Clone a guest list
    question: How do I duplicate a guest list?
  - id: get40GuestlistsByGuestlistIdColumnMapping
    intent: Get a guest list's column mapping
    question: Which columns in a guest list map to which fields?
  phrasing_ops: 10
  slug: cvent-social-tables-guest-lists-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Guest Meals API from Cvent Social Tables — 3 operation(s) for guest meals.
  name: Cvent Social Tables Guest Meals API
  phrasing_intents:
  - id: post40GuestlistsByGuestlistIdGuestsMeals
    intent: Assign or remove guests' meals
    question: How do I assign a meal to several guests on a guest list?
  - id: post40GuestlistsByGuestlistIdMeals
    intent: Create a meal on a guest list
    question: How do I add a new meal to a guest list?
  - id: put40GuestlistsByGuestlistIdMealsByMealTitle
    intent: Edit a meal on a guest list
    question: How do I change the details of an existing meal on a guest list?
  - id: delete40GuestlistsByGuestlistIdMealsByMealTitle
    intent: Delete a meal from a guest list
    question: How do I remove a meal from a guest list?
  phrasing_ops: 4
  slug: cvent-social-tables-guest-meals-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Guest Tags API from Cvent Social Tables — 3 operation(s) for guest tags.
  name: Cvent Social Tables Guest Tags API
  phrasing_intents:
  - id: post40GuestlistsByGuestlistIdGuestsTags
    intent: Assign or remove guests from tags
    question: How do I tag several guests on a guest list at once?
  - id: get40GuestlistsByGuestlistIdTags
    intent: List tags on a guest list
    question: Which tags are set on a guest list?
  - id: post40GuestlistsByGuestlistIdTags
    intent: Create a tag on a guest list
    question: How do I create a new tag on a guest list?
  - id: get40GuestlistsByGuestlistIdTagsByTagTitleOrId
    intent: Get a tag on a guest list
    question: How do I look up one tag on a guest list?
  - id: put40GuestlistsByGuestlistIdTagsByTagTitleOrId
    intent: Edit a tag on a guest list
    question: How do I rename or edit an existing tag on a guest list?
  - id: delete40GuestlistsByGuestlistIdTagsByTagTitleOrId
    intent: Delete a tag from a guest list
    question: How do I delete a tag from a guest list?
  phrasing_ops: 6
  slug: cvent-social-tables-guest-tags-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Guests API from Cvent Social Tables — 12 operation(s) for guests.
  name: Cvent Social Tables Guests API
  phrasing_intents:
  - id: post40GuestlistsByGuestlistIdGuestsMeals
    intent: Assign or remove meal choices for guests
    question: How do I set or clear meal choices for several guests on a guest list?
  - id: post40GuestlistsByGuestlistIdGuestsTags
    intent: Assign or remove tags from guests
    question: How do I tag several guests on a guest list at once?
  - id: post40GuestlistsByGuestlistIdGuests
    intent: Add one guest to a guest list
    question: How do I add a single person to a guest list?
  - id: get40GuestlistsByGuestlistIdGuests
    intent: List all guests on a guest list
    question: Who is on a particular guest list?
  - id: post40GuestlistsByGuestlistIdGuestsBulk
    intent: Add or update many guests on a guest list
    question: How do I add a batch of new guests to a guest list?
  - id: post40GuestlistsByGuestlistIdGuestsDedupe
    intent: Deduplicate a new guest against existing guests
    question: How do I check a new guest against the guest list before adding them?
  - id: post40GuestlistsByGuestlistIdGuestsReplace
    intent: Replace a guest list with a new batch
    question: How do I replace the whole guest list with a new batch of guests?
  - id: get40GuestlistsByGuestlistIdGuestsByGuestId
    intent: Get one guest on a guest list
    question: What are the details of a single guest on a guest list?
  phrasing_ops: 17
  slug: cvent-social-tables-guests-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Layout Automation API from Cvent Social Tables — 2 operation(s) for layout automation.
  name: Cvent Social Tables Layout Automation API
  phrasing_intents:
  - id: post40LayoutAutomation
    intent: Automatically lay out a social event
    question: How do I auto-layout a social event's floor plan?
  - id: delete40LayoutAutomation
    intent: Clear automated layouts from spaces
    question: How do I wipe the auto-layout from a social event's spaces?
  - id: post40LayoutAutomationCustomSetup
    intent: Automatically lay out a room from preset settings
    question: How do I auto-generate a room layout using a Home Team Setup Preset?
  phrasing_ops: 3
  slug: cvent-social-tables-layout-automation-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Properties API from Cvent Social Tables — 2 operation(s) for properties.
  name: Cvent Social Tables Properties API
  phrasing_intents:
  - id: get40Properties
    intent: List properties owned by my team
    question: Which properties does my team own?
  - id: get40PropertiesByPropertyId
    intent: Get one property by ID
    question: How do I fetch a single property by its ID?
  phrasing_ops: 2
  slug: cvent-social-tables-properties-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Rooms API from Cvent Social Tables — 2 operation(s) for rooms.
  name: Cvent Social Tables Rooms API
  phrasing_intents:
  - id: get40PropertiesByPropertyIdRooms
    intent: List rooms for a property
    question: What rooms are set up for a venue?
  - id: get40Rooms
    intent: List rooms I have access to
    question: Which meeting rooms can I see?
  - id: get40RoomsByRoomId
    intent: Get a room by ID
    question: What are the details of one room?
  phrasing_ops: 3
  slug: cvent-social-tables-rooms-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The SNC Event Integration API from Cvent Social Tables — 1 operation(s) for snc event integration.
  name: Cvent Social Tables SNC Event Integration API
  phrasing_intents:
  - id: post40V1IntegrationsBySncType
    intent: Create a diagram for an external event
    question: How do I create a diagram in a Social Tables room from an external booking?
  phrasing_ops: 1
  slug: cvent-social-tables-snc-event-integration-api
- baseURL: https://api.socialtables.com
  baseurl_source: declared
  description: The Users API from Cvent Social Tables — 1 operation(s) for users.
  name: Cvent Social Tables Users API
  phrasing_intents:
  - id: get40TeamsByTeamIdUsers
    intent: List users on a team
    question: Who are the members of a particular team?
  phrasing_ops: 1
  slug: cvent-social-tables-users-api
artifact_total: 49
collections:
- collection_type: open
  name: Social Tables API Gateway Authentication API
  slug: open-cvent-social-tables-authentication-api
- collection_type: open
  name: Social Tables API Gateway Authentication Diagram Favorites API
  slug: open-cvent-social-tables-diagram-favorites-api
- collection_type: open
  name: Social Tables API Gateway Authentication Diagram Layouts API
  slug: open-cvent-social-tables-diagram-layouts-api
- collection_type: open
  name: Social Tables API Gateway Authentication Diagram Template Presets API
  slug: open-cvent-social-tables-diagram-template-presets-api
- collection_type: open
  name: Social Tables API Gateway Authentication Diagrams API
  slug: open-cvent-social-tables-diagrams-api
- collection_type: open
  name: Social Tables API Gateway Authentication Events API
  slug: open-cvent-social-tables-events-api
- collection_type: open
  name: Social Tables API Gateway Authentication Guest Checkin API
  slug: open-cvent-social-tables-guest-checkin-api
- collection_type: open
  name: Social Tables API Gateway Authentication Guest Groups API
  slug: open-cvent-social-tables-guest-groups-api
- collection_type: open
  name: Social Tables API Gateway Authentication Guest Lists API
  slug: open-cvent-social-tables-guest-lists-api
- collection_type: open
  name: Social Tables API Gateway Authentication Guest Meals API
  slug: open-cvent-social-tables-guest-meals-api
- collection_type: open
  name: Social Tables API Gateway Authentication Guest Tags API
  slug: open-cvent-social-tables-guest-tags-api
- collection_type: open
  name: Social Tables API Gateway Authentication Guests API
  slug: open-cvent-social-tables-guests-api
- collection_type: open
  name: Social Tables API Gateway Authentication Layout Automation API
  slug: open-cvent-social-tables-layout-automation-api
- collection_type: open
  name: Social Tables API Gateway Authentication Properties API
  slug: open-cvent-social-tables-properties-api
- collection_type: open
  name: Social Tables API Gateway Authentication Rooms API
  slug: open-cvent-social-tables-rooms-api
- collection_type: open
  name: Social Tables API Gateway Authentication SNC Event Integration API
  slug: open-cvent-social-tables-snc-event-integration-api
- collection_type: open
  name: Social Tables API Gateway Authentication Users API
  slug: open-cvent-social-tables-users-api
- collection_type: open
  name: Social Tables API Gateway
  slug: open-cvent-social-tables
common:
- group: other
  href: https://artifacts.apis.io/cvent-social-tables/capabilities/cvent-social-tables-capability-edges.yml
  title: Cvent Social Tables Business Capability Map
  type: CapabilityMap
  url: capabilities/cvent-social-tables-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cvent-social-tables/agentic-access/cvent-social-tables-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cvent-social-tables-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/security/cvent-social-tables-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cvent-social-tables-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/authentication/cvent-social-tables-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cvent-social-tables-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/scopes/cvent-social-tables-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cvent-social-tables-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/socialtables
- group: company
  title: ''
  type: Website
  url: https://www.socialtables.com
- group: other
  title: ''
  type: ProductPage
  url: https://www.socialtables.com/product/diagram/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.socialtables.com
- group: start
  title: ''
  type: ParentDeveloperPortal
  url: https://developers.cvent.com/
- group: start
  title: ''
  type: Login
  url: https://login.socialtables.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.cvent.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cvent.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cvent.com/en/product-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cvent.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.socialtables.com/blog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/socialtables
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/social-tables/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.socialtables.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.socialtables.com/api-console
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.socialtables.com/docs/apps/tutorial
- group: start
  title: ''
  type: SignUp
  url: https://login.socialtables.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.socialtables.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/cvent-social-tables/plans/cvent-social-tables-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cvent-social-tables-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cvent-social-tables/rate-limits/cvent-social-tables-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cvent-social-tables-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cvent-social-tables/finops/cvent-social-tables-finops.yml
  title: ''
  type: FinOps
  url: finops/cvent-social-tables-finops.yml
- group: agent
  href: https://artifacts.apis.io/cvent-social-tables/llms/cvent-social-tables-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cvent-social-tables-llms.txt
- group: build
  href: https://artifacts.apis.io/cvent-social-tables/packages/cvent-social-tables-packages.yml
  title: ''
  type: Packages
  url: packages/cvent-social-tables-packages.yml
- group: agent
  href: https://artifacts.apis.io/cvent-social-tables/mcp/cvent-social-tables-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cvent-social-tables-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cvent-social-tables/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cvent-social-tables/conventions/cvent-social-tables-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cvent-social-tables-conventions.yml
- group: design
  href: https://artifacts.apis.io/cvent-social-tables/errors/cvent-social-tables-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cvent-social-tables-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cvent-social-tables/data-model/cvent-social-tables-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cvent-social-tables-data-model.yml
- group: design
  href: https://artifacts.apis.io/cvent-social-tables/lifecycle/cvent-social-tables-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cvent-social-tables-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cvent-social-tables/sandbox/cvent-social-tables-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cvent-social-tables-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cvent-social-tables/conformance/cvent-social-tables-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cvent-social-tables-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/security/cvent-social-tables-trust-center.yml
  title: ''
  type: Compliance
  url: security/cvent-social-tables-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/security/cvent-social-tables-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cvent-social-tables-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/security/cvent-social-tables-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cvent-social-tables-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cvent-social-tables/security/cvent-social-tables-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cvent-social-tables-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cvent-social-tables/compliance/cvent-social-tables-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cvent-social-tables-compliance.yml
created: '2025-03-14'
description: Social Tables, a Cvent product, is event diagramming, room-design, and seating software for hospitality venues, hotels, and meeting planners. Planners design 2D / 3D floor plans, manage seating arrangements, build attendee guest lists, and collaborate with venues. Social Tables has been integrated into the Cvent Hospitality Cloud and Diagramming product line. The legacy Social Tables developer portal exposed a REST API for events, floor plans, and diagrams; new programmatic integration is generally delivered through the Cvent Platform REST API and the Cvent Diagramming product.
finops:
- has_sources: true
  method: derived
  name: Cvent Social Tables Finops
  primary_unit: user account
  service_category: ''
  slug: cvent-social-tables-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cvent-social-tables.png
layout: provider
modified: '2026-09-07'
name: Cvent Social Tables
nav: Providers
network: true
overview: 'Cvent Social Tables publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Authentication API, Diagram Favorites API, Diagram Layouts API, and 14 more. Tagged areas include 3D Design, Catering, Diagramming, Event Design, and Event Management.


  The Cvent Social Tables catalog on APIs.io includes 1 Spectral governance ruleset.


  Cvent Social Tables'' developer surface includes authentication, support, engineering blog, documentation, API reference, getting-started guide, signup flow, and 34 more developer resources.'
plans:
- name: Cvent Social Tables Plans Pricing
  plan_count: 5
  slug: cvent-social-tables-plans-pricing
- name: Cvent Social Tables Price Estimates
  plan_count: 0
  slug: cvent-social-tables-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Cvent Social Tables Rate Limits
  slug: cvent-social-tables-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Cvent Social Tables API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 9
  slug: cvent-social-tables-rules
scopes:
- name: Cvent Social Tables Scopes
  scope_count: 3
  slug: cvent-social-tables-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.08
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/cvent-social-tables/cvent-social-tables-2026-06-20T175404.png
security:
- kind: authentication
  name: Cvent Social Tables Authentication
  slug: cvent-social-tables-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Cvent Social Tables Domain Security
  slug: cvent-social-tables-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cvent Social Tables Vulnerability Disclosure
  slug: cvent-social-tables-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Cvent Social Tables Trust Center
  slug: cvent-social-tables-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, SOC 3, PCI DSS, ISO/IEC 27001:2022, ISO/IEC 27701, Cyber Essentials Plus, TX-RAMP, VPAT, SIG (Standardized Information Gathering questionnaire)
skill_count: 3
skills:
- name: cvent-social-tables-authenticate-and-identify
  slug: cvent-social-tables-authenticate-and-identify
  url: https://artifacts.apis.io/cvent-social-tables/skills/cvent-social-tables-authenticate-and-identify.md
- name: cvent-social-tables-build-event-diagram
  slug: cvent-social-tables-build-event-diagram
  url: https://artifacts.apis.io/cvent-social-tables/skills/cvent-social-tables-build-event-diagram.md
- name: cvent-social-tables-manage-guest-list-and-seating
  slug: cvent-social-tables-manage-guest-list-and-seating
  url: https://artifacts.apis.io/cvent-social-tables/skills/cvent-social-tables-manage-guest-list-and-seating.md
slug: cvent-social-tables
tags:
- 3D Design
- Catering
- Diagramming
- Event Design
- Event Management
- Event
- Floor Plans
- Hospitality
- Hotels
- Meetings
- Seating
- Seating Charts
- Venues
website: https://www.socialtables.com
---
