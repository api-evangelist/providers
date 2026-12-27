---
access_model:
  confidence: high
  label: Enterprise · Contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 0
  name: Google Display & Video 360 Agentic Access
  operation_count: 183
  slug: google-display-video-360-agentic-access
  summary_line: 183 operations · 96 acting
api_count: 17
apis:
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The Advertisers API from Google Display & Video 360 — 64 operation(s) for advertisers.
  name: Google Display & Video 360 Advertisers API
  slug: google-display-video-360-advertisers-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The CombinedAudiences API from Google Display & Video 360 — 2 operation(s) for combinedaudiences.
  name: Google Display & Video 360 Combined Audiences API
  phrasing_intents:
  - id: displayvideo.combinedAudiences.get
    intent: Get a combined audience
    question: How do I look up one combined audience by ID?
  - id: displayvideo.combinedAudiences.list
    intent: List combined audiences
    question: Which combined audiences exist in my advertiser?
  phrasing_ops: 2
  slug: google-display-video-360-combinedaudiences-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The CustomBiddingAlgorithms API from Google Display & Video 360 — 8 operation(s) for custombiddingalgorithms.
  name: Google Display & Video 360 Custom Bidding Algorithms API
  phrasing_intents:
  - id: displayvideo.customBiddingAlgorithms.uploadRules
    intent: Get a file upload path for a custom bidding rules file
    question: How do I get a path to upload the rules file for a custom bidding algorithm?
  - id: displayvideo.customBiddingAlgorithms.patch
    intent: Update a custom bidding algorithm
    question: Can I change the status of a custom bidding algorithm?
  - id: displayvideo.customBiddingAlgorithms.get
    intent: Get a custom bidding algorithm
    question: What type and status does a custom bidding algorithm have?
  - id: displayvideo.customBiddingAlgorithms.create
    intent: Create a custom bidding algorithm
    question: How do I create a new custom bidding algorithm?
  - id: displayvideo.customBiddingAlgorithms.list
    intent: List custom bidding algorithms
    question: Which custom bidding algorithms can I use in bidding strategies?
  - id: displayvideo.customBiddingAlgorithms.uploadScript
    intent: Prepare a script upload for a custom bidding algorithm
    question: How do I upload a script for a custom bidding algorithm?
  - id: displayvideo.customBiddingAlgorithms.rules.get
    intent: Get a custom bidding rules resource
    question: What does a specific custom bidding rules resource contain?
  - id: displayvideo.customBiddingAlgorithms.rules.list
    intent: List custom bidding rules resources
    question: Which rules files belong to a custom bidding algorithm?
  phrasing_ops: 12
  slug: google-display-video-360-custombiddingalgorithms-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The CustomLists API from Google Display & Video 360 — 2 operation(s) for customlists.
  name: Google Display & Video 360 Custom Lists API
  phrasing_intents:
  - id: displayvideo.customLists.list
    intent: List custom lists
    question: Which custom lists exist in my Display & Video 360 account?
  - id: displayvideo.customLists.get
    intent: Get a custom list
    question: What are the details of one custom list?
  phrasing_ops: 2
  slug: google-display-video-360-customlists-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The FirstPartyAndPartnerAudiences API from Google Display & Video 360 — 2 operation(s) for firstpartyandpartneraudiences.
  name: Google Display & Video 360 First Party And Partner Audiences API
  phrasing_intents:
  - id: displayvideo.firstPartyAndPartnerAudiences.list
    intent: List first party and partner audiences
    question: Which first party and partner audiences exist in Display & Video 360?
  - id: displayvideo.firstPartyAndPartnerAudiences.get
    intent: Get a first party or partner audience
    question: How do I look up one partner audience by ID?
  phrasing_ops: 2
  slug: google-display-video-360-firstpartyandpartneraudiences-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The FloodlightGroups API from Google Display & Video 360 — 3 operation(s) for floodlightgroups.
  name: Google Display & Video 360 Floodlight Groups API
  phrasing_intents:
  - id: displayvideo.floodlightGroups.get
    intent: Get a Floodlight group
    question: How do I look up a Floodlight group by ID?
  - id: displayvideo.floodlightGroups.patch
    intent: Update a Floodlight group
    question: How do I change the web tag type on a Floodlight group?
  - id: displayvideo.floodlightGroups.floodlightActivities.get
    intent: Get a Floodlight activity
    question: How do I fetch one Floodlight activity in a group?
  - id: displayvideo.floodlightGroups.floodlightActivities.list
    intent: List Floodlight activities in a group
    question: Which Floodlight activities are in a given Floodlight group?
  phrasing_ops: 4
  slug: google-display-video-360-floodlightgroups-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The GoogleAudiences API from Google Display & Video 360 — 2 operation(s) for googleaudiences.
  name: Google Display & Video 360 Google Audiences API
  phrasing_intents:
  - id: displayvideo.googleAudiences.get
    intent: Get a Google audience
    question: How do I look up a Google audience by its ID?
  - id: displayvideo.googleAudiences.list
    intent: List Google audiences
    question: Which Google audiences exist in my Display & Video 360 account?
  phrasing_ops: 2
  slug: google-display-video-360-googleaudiences-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The GuaranteedOrders API from Google Display & Video 360 — 3 operation(s) for guaranteedorders.
  name: Google Display & Video 360 Guaranteed Orders API
  phrasing_intents:
  - id: displayvideo.guaranteedOrders.create
    intent: Create a guaranteed order
    question: How do I create a guaranteed order for a publisher?
  - id: displayvideo.guaranteedOrders.list
    intent: List guaranteed orders
    question: Which guaranteed orders does my partner have access to?
  - id: displayvideo.guaranteedOrders.patch
    intent: Update a guaranteed order
    question: Can I rename an existing guaranteed order?
  - id: displayvideo.guaranteedOrders.get
    intent: Get a guaranteed order
    question: What are the details of a guaranteed order?
  - id: displayvideo.guaranteedOrders.editGuaranteedOrderReadAccessors
    intent: Change read access to a guaranteed order
    question: How do I give another advertiser read access to a guaranteed order?
  phrasing_ops: 5
  slug: google-display-video-360-guaranteedorders-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The InventorySourceGroups API from Google Display & Video 360 — 5 operation(s) for inventorysourcegroups.
  name: Google Display & Video 360 Inventory Source Groups API
  phrasing_intents:
  - id: displayvideo.inventorySourceGroups.patch
    intent: Rename or update an inventory source group
    question: How do I rename an inventory source group?
  - id: displayvideo.inventorySourceGroups.delete
    intent: Delete an inventory source group
    question: How do I delete an inventory source group I no longer need?
  - id: displayvideo.inventorySourceGroups.get
    intent: Get an inventory source group
    question: How do I look up one inventory source group by its ID?
  - id: displayvideo.inventorySourceGroups.create
    intent: Create an inventory source group
    question: How do I create a new inventory source group?
  - id: displayvideo.inventorySourceGroups.list
    intent: List inventory source groups
    question: Which inventory source groups can I access?
  - id: displayvideo.inventorySourceGroups.assignedInventorySources.bulkEdit
    intent: Bulk add and remove inventory source assignments
    question: How do I assign many inventory sources to a group in one request?
  - id: displayvideo.inventorySourceGroups.assignedInventorySources.create
    intent: Assign an inventory source to a group
    question: How do I assign an inventory source to an inventory source group?
  - id: displayvideo.inventorySourceGroups.assignedInventorySources.list
    intent: List inventory sources assigned to a group
    question: Which inventory sources belong to a given inventory source group?
  phrasing_ops: 9
  slug: google-display-video-360-inventorysourcegroups-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The LookalikeAudiences API from Google Display & Video 360 — 2 operation(s) for lookalikeaudiences.
  name: Google Display & Video 360 Lookalike Audiences API
  phrasing_intents:
  - id: displayvideo.lookalikeAudiences.list
    intent: List lookalike audiences
    question: Which lookalike audiences exist in my Display & Video 360 advertiser?
  - id: displayvideo.lookalikeAudiences.create
    intent: Create a lookalike audience
    question: How do I create a lookalike audience from seed audiences?
  - id: displayvideo.lookalikeAudiences.get
    intent: Get a lookalike audience
    question: What are the settings of one lookalike audience?
  phrasing_ops: 3
  slug: google-display-video-360-lookalikeaudiences-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The Media API from Google Display & Video 360 — 2 operation(s) for media.
  name: Google Display & Video 360 Media API
  phrasing_intents:
  - id: displayvideo.media.upload
    intent: Upload media for a creative
    question: How do I upload a video or image file for a creative?
  - id: displayvideo.media.download
    intent: Download a media file
    question: How do I download a video or image file I uploaded?
  phrasing_ops: 2
  slug: google-display-video-360-media-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The Partners API from Google Display & Video 360 — 13 operation(s) for partners.
  name: Google Display & Video 360 Partners API
  phrasing_intents:
  - id: displayvideo.partners.list
    intent: List partners
    question: Which partners can I access in Display & Video 360?
  - id: displayvideo.partners.get
    intent: Get a partner
    question: What details are stored for one partner?
  - id: displayvideo.partners.editAssignedTargetingOptions
    intent: Edit a partner's targeting options
    question: How do I remove and add targeting options for a partner in one request?
  - id: displayvideo.partners.inventorySources.list
    intent: List a partner's inventory source deals
    question: Which inventory source deals does a partner have?
  - id: displayvideo.partners.inventorySources.get
    intent: Get a single inventory source deal
    question: How do I look up one specific inventory source deal by its ID?
  - id: displayvideo.partners.targetingTypes.assignedTargetingOptions.delete
    intent: Remove an assigned targeting option
    question: How do I remove a targeting option from a partner?
  - id: displayvideo.partners.targetingTypes.assignedTargetingOptions.get
    intent: Get an assigned targeting option
    question: What are the details of one targeting option assigned to a partner?
  - id: displayvideo.partners.targetingTypes.assignedTargetingOptions.create
    intent: Assign a targeting option to a partner
    question: How do I assign a language or age-range targeting option to a partner?
  phrasing_ops: 18
  slug: google-display-video-360-partners-api
- baseURL: https://doubleclickbidmanager.googleapis.com
  baseurl_source: declared
  description: The Queries API from Google Display & Video 360 — 5 operation(s) for queries.
  name: Google Display & Video 360 Queries API
  phrasing_intents:
  - id: doubleclickbidmanager.queries.delete
    intent: Delete a saved query and its reports
    question: Can I delete a saved query along with all the reports it generated?
  - id: doubleclickbidmanager.queries.get
    intent: Get a saved query
    question: How do I look up a saved report query by its ID?
  - id: doubleclickbidmanager.queries.create
    intent: Create a saved query
    question: How do I save a report query for later?
  - id: doubleclickbidmanager.queries.list
    intent: List my saved queries
    question: Which saved queries have I created?
  - id: doubleclickbidmanager.queries.run
    intent: Run a saved query
    question: How do I generate a report from a saved query right now?
  - id: doubleclickbidmanager.queries.reports.get
    intent: Get a report from a query
    question: How do I download a report generated by a saved query?
  - id: doubleclickbidmanager.queries.reports.list
    intent: List reports from a query
    question: Which reports has a saved query generated?
  phrasing_ops: 7
  slug: google-display-video-360-queries-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The Sdfdownloadtasks API from Google Display & Video 360 — 2 operation(s) for sdfdownloadtasks.
  name: Google Display & Video 360 Sdfdownloadtasks API
  phrasing_intents:
  - id: displayvideo.sdfdownloadtasks.create
    intent: Request an SDF download task
    question: How do I download the SDF file for an advertiser?
  - id: displayvideo.sdfdownloadtasks.operations.get
    intent: Check an SDF download task's status
    question: Has my SDF download finished?
  phrasing_ops: 2
  slug: google-display-video-360-sdfdownloadtasks-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The Sdfuploadtasks API from Google Display & Video 360 — 1 operation(s) for sdfuploadtasks.
  name: Google Display & Video 360 Sdfuploadtasks API
  phrasing_intents:
  - id: displayvideo.sdfuploadtasks.operations.get
    intent: Check an SDF download task
    question: Has my SDF upload task finished?
  phrasing_ops: 1
  slug: google-display-video-360-sdfuploadtasks-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The TargetingTypes API from Google Display & Video 360 — 3 operation(s) for targetingtypes.
  name: Google Display & Video 360 Targeting Types API
  phrasing_intents:
  - id: displayvideo.targetingTypes.targetingOptions.search
    intent: Search targeting options of a type
    question: How do I find location targeting options matching a city name?
  - id: displayvideo.targetingTypes.targetingOptions.get
    intent: Get a targeting option
    question: How do I look up one targeting option by its ID?
  - id: displayvideo.targetingTypes.targetingOptions.list
    intent: List targeting options of a type
    question: Which targeting options exist for a given type?
  phrasing_ops: 3
  slug: google-display-video-360-targetingtypes-api
- baseURL: https://displayvideo.googleapis.com
  baseurl_source: declared
  description: The Users API from Google Display & Video 360 — 3 operation(s) for users.
  name: Google Display & Video 360 Users API
  phrasing_intents:
  - id: displayvideo.users.delete
    intent: Delete a user
    question: How do I remove a user from Display & Video 360?
  - id: displayvideo.users.patch
    intent: Update a user's roles and email
    question: How do I change a user's display name or email?
  - id: displayvideo.users.get
    intent: Get a user
    question: How do I look up a user's profile by ID?
  - id: displayvideo.users.bulkEditAssignedUserRoles
    intent: Bulk edit a user's roles
    question: How do I add and remove several roles for a user at once?
  - id: displayvideo.users.list
    intent: List users
    question: Which users can I access in Display & Video 360?
  - id: displayvideo.users.create
    intent: Create a user
    question: How do I invite a new user to Display & Video 360?
  phrasing_ops: 6
  slug: google-display-video-360-users-api
artifact_total: 36
collections:
- collection_type: postman
  name: Google Display & Video 360 Advertisers API
  slug: postman-google-display-video-360-advertisers-api
- collection_type: open
  name: Google Display & Video 360 Advertisers API
  slug: open-google-display-video-360-advertisers-api
- collection_type: open
  name: Google Display & Video 360 API
  slug: open-google-display-video-360-api
- collection_type: open
  name: Google Display & Video 360 API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-display-video-360/rules/google-display-video-360-rules.yml
  title: ''
  type: Spectral
  url: rules/google-display-video-360-rules.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/rules/google-display-video-360-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-display-video-360-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/json-ld/google-display-video-360-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-display-video-360-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-display-video-360/vocabulary/google-display-video-360-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-display-video-360-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-display-video-360/hosts/google-display-video-360-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-display-video-360-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-display-video-360/integrations/google-display-video-360-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-display-video-360-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-display-video-360/overlays/google-display-video-360-advertisers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-display-video-360-advertisers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-display-video-360/capabilities/google-display-video-360-capability-edges.yml
  title: Google Display & Video 360 Business Capability Map
  type: CapabilityMap
  url: capabilities/google-display-video-360-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-display-video-360/overlays/google-display-video-360-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-display-video-360-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-display--video-360/overview
- group: agent
  href: https://artifacts.apis.io/google-display-video-360/agentic-access/google-display-video-360-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-display-video-360-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-display-video-360/security/google-display-video-360-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-display-video-360-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: auth
  href: https://artifacts.apis.io/google-display-video-360/security/google-display-video-360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-display-video-360-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-display-video-360/authentication/google-display-video-360-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-display-video-360-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-display-video-360/scopes/google-display-video-360-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-display-video-360-scopes.yml
- group: agent
  href: https://artifacts.apis.io/google-display-video-360/well-known/google-display-video-360-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-display-video-360-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-display-video-360/well-known/google-display-video-360-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-display-video-360-security.txt
- group: build
  href: https://artifacts.apis.io/google-display-video-360/packages/google-display-video-360-packages.yml
  title: ''
  type: Packages
  url: packages/google-display-video-360-packages.yml
- group: build
  href: https://artifacts.apis.io/google-display-video-360/packages/google-display-video-360-packages.yml
  title: ''
  type: SDKs
  url: packages/google-display-video-360-packages.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/conventions/google-display-video-360-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-display-video-360-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/errors/google-display-video-360-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-display-video-360-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/conformance/google-display-video-360-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-display-video-360-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/lifecycle/google-display-video-360-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-display-video-360-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/display-video/api/deprecations
- group: operate
  href: https://artifacts.apis.io/google-display-video-360/changelog/google-display-video-360-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-display-video-360-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developers.google.com/display-video/api/release-notes
- group: design
  href: https://artifacts.apis.io/google-display-video-360/data-model/google-display-video-360-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-display-video-360-data-model.yml
- group: agent
  href: https://artifacts.apis.io/google-display-video-360/mcp/google-display-video-360-mcp.yml
  title: ''
  type: MCP
  url: mcp/google-display-video-360-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/google-display-video-360/plans/google-display-video-360-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-display-video-360-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-display-video-360/rate-limits/google-display-video-360-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-display-video-360-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-display-video-360/finops/google-display-video-360-finops.yml
  title: ''
  type: FinOps
  url: finops/google-display-video-360-finops.yml
- group: design
  href: https://artifacts.apis.io/google-display-video-360/rules/google-display-video-360-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/google-display-video-360-jsonschema-spectral-rules.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleads
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/display-video
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/display-video/api/guides/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/display-video/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/display-video/api/reference/rest
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/display-video/api/guides/how-tos/authorizing
- group: company
  title: ''
  type: Blog
  url: https://ads-developers.googleblog.com/search/label/display_video_360
- group: start
  title: ''
  type: Login
  url: https://displayvideo.google.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://marketingplatform.google.com/about/display-video-360/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/display-video/api/support
- group: design
  href: https://artifacts.apis.io/google-display-video-360/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
- group: commercial
  href: https://artifacts.apis.io/google-display-video-360/terms/google-display-video-360-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-display-video-360-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-display-video-360/eligibility/google-display-video-360-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-display-video-360-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-display-video-360/ai-preferences/google-display-video-360-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-display-video-360-ai-preferences.yml
created: '2026-03-13'
description: Display & Video 360 is Google's enterprise demand-side platform for programmatic media buying, sold through Google Marketing Platform. Its API automates the whole buying structure — partners and advertisers, campaigns, insertion orders, line items, ad groups and ads, creatives and ad assets, first-party and Customer Match audiences, guaranteed orders and inventory sources, and the assigned targeting options that decide what a line item actually buys — plus Structured Data File bulk export and import. One REST surface at displayvideo.googleapis.com, version v4, 179 operations across 16 resource families, described by a first-party Google API Discovery Document. Google OAuth 2.0 only; there is no API key, and an access token is not sufficient on its own — the calling Google Account must also hold a Display & Video 360 user profile with permission on the partner or advertiser being addressed.
finops:
- has_sources: true
  method: derived
  name: Google Display & Video 360 Finops
  primary_unit: ''
  service_category: ''
  slug: google-display-video-360-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-display-video-360.png
jsonld:
- class_count: 120
  name: Google Display Video 360 Context
  property_count: 401
  slug: google-display-video-360-context
layout: provider
modified: '2026-11-12'
name: Google Display & Video 360
nav: Providers
network: true
overview: 'Google Display & Video 360 publishes 17 API contracts indexed on the [APIs.io](https://apis.io/) network, including Advertisers API, Combined Audiences API, Custom Bidding Algorithms API, and 14 more. Tagged areas include Campaign Management, Display Ads, DV360, Programmatic Advertising, and Targeting.


  The Google Display & Video 360 catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Display & Video 360''s developer surface includes authentication, changelog, release notes, developer portal, getting-started guide, documentation, API reference, and 43 more developer resources.'
plans:
- name: Google Display & Video 360 Plans Pricing
  plan_count: 1
  slug: google-display-video-360-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Google Display & Video 360 Rate Limits
  slug: google-display-video-360-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Display & Video 360 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-display-video-360-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Google Display & Video 360 API Rules
  rule_count: 67
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 10
  slug: google-display-video-360-rules
scopes:
- name: Google Display & Video 360 Scopes
  scope_count: 4
  slug: google-display-video-360-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.72
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 64.0
    discoverability: 82.1
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.7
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
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-display-video-360/google-display-video-360-2026-06-20T182156.png
security:
- kind: authentication
  name: Google Display & Video 360 Authentication
  slug: google-display-video-360-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Display & Video 360 Domain Security
  slug: google-display-video-360-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Display & Video 360 Vulnerability Disclosure
  slug: google-display-video-360-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: audit-line-item-targeting-across-an-advertiser
  slug: google-display-video-360-audit-line-item-targeting
  url: https://artifacts.apis.io/google-display-video-360/skills/google-display-video-360-audit-line-item-targeting.md
- name: export-a-structured-data-file
  slug: google-display-video-360-export-structured-data-file
  url: https://artifacts.apis.io/google-display-video-360/skills/google-display-video-360-export-structured-data-file.md
- name: launch-a-display-video-360-display-campaign
  slug: google-display-video-360-launch-a-display-campaign
  url: https://artifacts.apis.io/google-display-video-360/skills/google-display-video-360-launch-a-display-campaign.md
- name: create-and-maintain-a-customer-match-audience
  slug: google-display-video-360-manage-customer-match-audience
  url: https://artifacts.apis.io/google-display-video-360/skills/google-display-video-360-manage-customer-match-audience.md
slug: google-display-video-360
tags:
- Campaign Management
- Display Ads
- DV360
- Programmatic Advertising
- Targeting
- Video Ads
- Advertising
- AdTech
- DSP
- Media Buying
- Audiences
- Google Marketing Platform
website: https://www.google.com/
---
