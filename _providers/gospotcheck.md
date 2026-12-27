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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: GoSpotCheck Agentic Access
  operation_count: 53
  slug: gospotcheck-agentic-access
  summary_line: 53 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The AsyncJobs API from GoSpotCheck — 1 operation(s) for asyncjobs.
  name: GoSpotCheck AsyncJobs API
  phrasing_intents:
  - id: getAsyncCsvExportStatus
    intent: Check a CSV export job's status
    question: Has my CSV export finished yet?
  phrasing_ops: 1
  slug: gospotcheck-asyncjobs-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Catalogs API from GoSpotCheck — 2 operation(s) for catalogs.
  name: GoSpotCheck Catalogs API
  phrasing_intents:
  - id: listCatalogs
    intent: List external catalogs
    question: Which external catalogs have been set up for my account?
  - id: createCatalog
    intent: Create an external catalog
    question: How do I add a new external catalog for my items?
  - id: getCatalog
    intent: Get an external catalog with its items
    question: What items are in a specific external catalog?
  - id: updateCatalog
    intent: Update an external catalog
    question: How do I edit an existing external catalog?
  phrasing_ops: 4
  slug: gospotcheck-catalogs-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The CustomViews API from GoSpotCheck — 3 operation(s) for customviews.
  name: GoSpotCheck CustomViews API
  phrasing_intents:
  - id: listCustomViews
    intent: List custom views
    question: Which custom views are defined in my account?
  - id: getCustomView
    intent: Get a custom view
    question: How do I fetch the definition of one custom view?
  - id: getCustomViewMetadata
    intent: Get a custom view's metadata
    question: What metadata is stored for a custom view?
  phrasing_ops: 3
  slug: gospotcheck-customviews-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The MissionResponses API from GoSpotCheck — 2 operation(s) for missionresponses.
  name: GoSpotCheck MissionResponses API
  phrasing_intents:
  - id: listMissionResponses
    intent: List mission responses
    question: How do I pull every mission response submitted in my account?
  - id: getMissionResponse
    intent: Get a mission response
    question: How do I see the answers a store team gave on a visit?
  phrasing_ops: 2
  slug: gospotcheck-missionresponses-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Missions API from GoSpotCheck — 2 operation(s) for missions.
  name: GoSpotCheck Missions API
  phrasing_intents:
  - id: listMissions
    intent: List missions
    question: Which missions exist in my account?
  - id: createMission
    intent: Create a mission
    question: How do I create a new mission?
  - id: getMission
    intent: Get a mission
    question: What are the details of one mission?
  - id: updateMission
    intent: Update a mission
    question: How do I change an existing mission?
  phrasing_ops: 4
  slug: gospotcheck-missions-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The PlaceGroups API from GoSpotCheck — 4 operation(s) for placegroups.
  name: GoSpotCheck PlaceGroups API
  phrasing_intents:
  - id: listPlaceGroups
    intent: List place groups
    question: Which place groups exist in my company account?
  - id: createPlaceGroup
    intent: Create a place group
    question: How do I group places together as a place group?
  - id: getPlaceGroup
    intent: Get a place group
    question: What are the details of one place group?
  - id: updatePlaceGroup
    intent: Update a place group
    question: Can I rename an existing place group?
  - id: deletePlaceGroup
    intent: Delete a place group
    question: How do I delete a place group?
  - id: addPlacesToPlaceGroup
    intent: Add places to a place group
    question: How do I add places to an existing place group?
  - id: removePlacesFromPlaceGroup
    intent: Remove places from a place group
    question: How do I take places out of a place group?
  phrasing_ops: 7
  slug: gospotcheck-placegroups-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Places API from GoSpotCheck — 2 operation(s) for places.
  name: GoSpotCheck Places API
  phrasing_intents:
  - id: listPlaces
    intent: List places in the company account
    question: Which places are set up in my company account?
  - id: createPlaces
    intent: Create places
    question: How do I add new places to the company account?
  - id: getPlace
    intent: Get a place
    question: What address and status does one place have?
  - id: updatePlace
    intent: Update a place
    question: How do I change a place's address or status?
  - id: disablePlace
    intent: Disable a place
    question: How do I disable a place so it stops receiving inspections?
  phrasing_ops: 5
  slug: gospotcheck-places-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The TaskResponses API from GoSpotCheck — 2 operation(s) for taskresponses.
  name: GoSpotCheck TaskResponses API
  phrasing_intents:
  - id: listTaskResponses
    intent: List task completion responses
    question: What did field agents complete on my store checks?
  - id: getTaskResponse
    intent: Get a task response
    question: What did a specific employee report on a task?
  phrasing_ops: 2
  slug: gospotcheck-taskresponses-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Tasks API from GoSpotCheck — 2 operation(s) for tasks.
  name: GoSpotCheck Tasks API
  phrasing_intents:
  - id: listMissionTasks
    intent: List tasks on a mission
    question: What tasks are on a given inspection mission?
  - id: createMissionTasks
    intent: Add tasks and sections to a mission
    question: How do I add new tasks to an inspection mission?
  - id: updateMissionTask
    intent: Update a task on a mission
    question: How do I edit an existing task on a mission?
  phrasing_ops: 3
  slug: gospotcheck-tasks-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Teams API from GoSpotCheck — 4 operation(s) for teams.
  name: GoSpotCheck Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams in the company
    question: Which teams exist in our company account?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: updateTeam
    intent: Update a team
    question: How do I rename an existing team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: addUsersToTeam
    intent: Add users to a team
    question: How do I add users to a team?
  - id: removeUsersFromTeam
    intent: Remove users from a team
    question: How do I take users off a team?
  phrasing_ops: 7
  slug: gospotcheck-teams-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The UserPlaceAssignments API from GoSpotCheck — 2 operation(s) for userplaceassignments.
  name: GoSpotCheck UserPlaceAssignments API
  phrasing_intents:
  - id: listUserPlaceAssignments
    intent: List user-place assignments
    question: Which users are assigned to which places?
  - id: createUserPlaceAssignments
    intent: Assign users to places
    question: How do I assign a user to a place?
  - id: getUserPlaceAssignment
    intent: Get a user-place assignment
    question: Which place is a particular user assigned to?
  - id: deleteUserPlaceAssignment
    intent: Remove a user from a place
    question: How do I unassign a user from a location they were assigned to?
  phrasing_ops: 4
  slug: gospotcheck-userplaceassignments-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Users API from GoSpotCheck — 4 operation(s) for users.
  name: GoSpotCheck Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the company account
    question: Which users are set up in my GoSpotCheck company account?
  - id: createUsers
    intent: Create users in the company account
    question: How do I add new employees to the company account?
  - id: getCurrentUser
    intent: Get the authenticated user
    question: Who am I logged in as in the company account?
  - id: getUser
    intent: Get a single user
    question: What are the details of one specific user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's email or phone number?
  - id: getUserPermissions
    intent: View a user's manager permissions
    question: What manager permissions does a user have?
  - id: updateUserPermissions
    intent: Update a user's manager permissions
    question: How do I change what a user is allowed to manage?
  phrasing_ops: 7
  slug: gospotcheck-users-api
- baseURL: https://api.gospotcheck.com
  baseurl_source: declared
  description: The Catalog Items API from GoSpotCheck — 2 operation(s) for catalog items.
  name: GoSpotCheck Catalog Items API
  phrasing_intents:
  - id: listCatalogItems
    intent: List items in an external catalog
    question: What items are in an external catalog I manage?
  - id: createCatalogItems
    intent: Add items to an external catalog
    question: How do I add new items to an external catalog?
  - id: updateCatalogItem
    intent: Update an item in an external catalog
    question: How do I edit an item in an external catalog?
  - id: deleteCatalogItem
    intent: Delete an item from an external catalog
    question: How do I remove an item from an external catalog?
  phrasing_ops: 4
  slug: gospotcheck-catalog-items-api
artifact_total: 38
collections:
- collection_type: open
  name: GoSpotCheck External AsyncJobs API
  slug: open-gospotcheck-asyncjobs-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs CatalogItems API
  slug: open-gospotcheck-catalogitems-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs Catalogs API
  slug: open-gospotcheck-catalogs-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs CustomViews API
  slug: open-gospotcheck-customviews-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs MissionResponses API
  slug: open-gospotcheck-missionresponses-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs Missions API
  slug: open-gospotcheck-missions-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs PlaceGroups API
  slug: open-gospotcheck-placegroups-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs Places API
  slug: open-gospotcheck-places-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs TaskResponses API
  slug: open-gospotcheck-taskresponses-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs Tasks API
  slug: open-gospotcheck-tasks-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs Teams API
  slug: open-gospotcheck-teams-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs UserPlaceAssignments API
  slug: open-gospotcheck-userplaceassignments-api
- collection_type: open
  name: GoSpotCheck External AsyncJobs Users API
  slug: open-gospotcheck-users-api
common:
- group: other
  href: https://artifacts.apis.io/gospotcheck/capabilities/gospotcheck-capability-edges.yml
  title: GoSpotCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/gospotcheck-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gospotcheck/plans/gospotcheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gospotcheck-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://gospotcheck.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gsc.docs.apiary.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gsc.docs.apiary.io/
- group: docs
  title: ''
  type: APIReference
  url: https://gsc.docs.apiary.io/
- group: operate
  title: ''
  type: Support
  url: https://support.gospotcheck.com
- group: company
  title: ''
  type: Blog
  url: https://www.gospotcheck.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gospotcheck
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gospotcheck.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admin.gospotcheck.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gospotcheck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gospotcheck.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gospotcheck.com/
- group: auth
  href: https://artifacts.apis.io/gospotcheck/authentication/gospotcheck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gospotcheck-authentication.yml
- group: docs
  href: https://artifacts.apis.io/gospotcheck/openapi/_original/gospotcheck-external-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/gospotcheck-external-openapi.yml
- group: other
  href: https://artifacts.apis.io/gospotcheck/overlays/gospotcheck-external-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gospotcheck-external-overlay.yaml
- group: design
  href: https://artifacts.apis.io/gospotcheck/conventions/gospotcheck-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gospotcheck-conventions.yml
- group: design
  href: https://artifacts.apis.io/gospotcheck/errors/gospotcheck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gospotcheck-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/gospotcheck/rate-limits/gospotcheck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gospotcheck-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gospotcheck/lifecycle/gospotcheck-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gospotcheck-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gospotcheck/lifecycle/gospotcheck-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gospotcheck-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gospotcheck/data-model/gospotcheck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gospotcheck-data-model.yml
- group: design
  href: https://artifacts.apis.io/gospotcheck/conformance/gospotcheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gospotcheck-conformance.yml
- group: build
  href: https://artifacts.apis.io/gospotcheck/packages/gospotcheck-packages.yml
  title: ''
  type: Packages
  url: packages/gospotcheck-packages.yml
- group: agent
  href: https://artifacts.apis.io/gospotcheck/mcp/gospotcheck-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gospotcheck-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gospotcheck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gospotcheck/agentic-access/gospotcheck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gospotcheck-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/gospotcheck/llms/gospotcheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gospotcheck-llms.txt
- group: agent
  href: https://artifacts.apis.io/gospotcheck/well-known/gospotcheck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gospotcheck-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gospotcheck/well-known/gospotcheck-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gospotcheck-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.gospotcheck.com/about/disclosure-program
- group: auth
  href: https://artifacts.apis.io/gospotcheck/security/gospotcheck-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gospotcheck-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gospotcheck/security/gospotcheck-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gospotcheck-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gospotcheck/security/gospotcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gospotcheck-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gospotcheck/terms/gospotcheck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gospotcheck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gospotcheck/privacy/gospotcheck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gospotcheck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gospotcheck/eligibility/gospotcheck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gospotcheck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gospotcheck/ai-preferences/gospotcheck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gospotcheck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gospotcheck/data-license/gospotcheck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gospotcheck-data-license.yml
created: '2026-07-17'
description: GoSpotCheck (by FORM) is a mobile field-execution and retail-execution platform used by field teams to collect store-level data, complete surveys and tasks ("missions") at places, and audit merchandising and compliance. Its External API lets developers sync people, places, place groups, teams, catalogs, and catalog items, and pull MissionResponse and TaskResponse data out of GoSpotCheck to build custom reports and integrations. The API is REST over HTTPS with OAuth2 bearer authentication, a standard response envelope (request/paging/data/errors), page-number pagination, field-operator filtering, related-resource includes, and asynchronous CSV export for large datasets.
finops:
- has_sources: true
  method: derived
  name: GoSpotCheck Finops
  primary_unit: user
  service_category: ''
  slug: gospotcheck-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gospotcheck.png
layout: provider
modified: '2026-07-19'
name: GoSpotCheck
nav: Providers
network: true
overview: 'GoSpotCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including AsyncJobs API, Catalogs API, CustomViews API, and 10 more. Tagged areas include Company, Retail Execution, Field Service Management, Data Collection, and Surveys.


  The GoSpotCheck catalog on APIs.io includes 1 Spectral governance ruleset.


  GoSpotCheck''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 33 more developer resources.'
plans:
- name: GoSpotCheck Plans Pricing
  plan_count: 2
  slug: gospotcheck-plans-pricing
- name: GoSpotCheck Price Estimates
  plan_count: 0
  slug: gospotcheck-price-estimates
random_paper: 18
rate_limits:
- limit_count: 3
  name: GoSpotCheck Rate Limits
  slug: gospotcheck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: GoSpotCheck API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: gospotcheck-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.94
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 59.9
    developer_ergonomics: 33.1
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gospotcheck/gospotcheck-2026-07-25T220116.png
security:
- kind: authentication
  name: GoSpotCheck Authentication
  slug: gospotcheck-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GoSpotCheck Domain Security
  slug: gospotcheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GoSpotCheck Vulnerability Disclosure
  slug: gospotcheck-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GoSpotCheck Trust Center
  slug: gospotcheck-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Export mission and task response data
  slug: gospotcheck-export-mission-responses
  url: https://artifacts.apis.io/gospotcheck/skills/gospotcheck-export-mission-responses.md
- name: Sync places into GoSpotCheck
  slug: gospotcheck-sync-places
  url: https://artifacts.apis.io/gospotcheck/skills/gospotcheck-sync-places.md
slug: gospotcheck
tags:
- Company
- Retail Execution
- Field Service Management
- Data Collection
- Surveys
- Merchandising
- Consumer Packaged Goods
- Mobile
website: https://gospotcheck.com
---
