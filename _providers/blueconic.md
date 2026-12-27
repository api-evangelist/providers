---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: BlueConic Agentic Access
  operation_count: 64
  slug: blueconic-agentic-access
  summary_line: 64 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: 'The Audit Event API allows users to connect BlueConic to a SIEM system. We recommend using this API to periodically receive security-related activities based on a rolling window. The API has a 30-day '
  name: BlueConic Audit Events API
  phrasing_intents:
  - id: getAuditEvents
    intent: Review the audit trail of account changes
    question: Who changed what in our BlueConic account recently?
  phrasing_ops: 1
  slug: blueconic-audit-events-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The Channel API allows you to retrieve information about [channels in BlueConic](https://support.blueconic.com/hc/en-us/articles/200472632-Overview-What-are-channels-in-BlueConic).
  name: BlueConic Channels API
  phrasing_intents:
  - id: getAllChannels
    intent: List all channels
    question: Which channels (websites, apps, email) are set up in BlueConic?
  - id: getOneChannel
    intent: Look up a single channel
    question: What are the settings of one specific channel?
  phrasing_ops: 2
  slug: blueconic-channels-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: BlueConic Connections lets you connect with other systems to synchronize customer data. The following methods allow you to retrieve the connection configuration and run history. [Read more](https://su
  name: BlueConic Connections API
  phrasing_intents:
  - id: getAllConnections
    intent: List all connections
    question: Which data connections and integrations do we have set up?
  - id: getOneConnection
    intent: Look up a single connection
    question: What is configured on one particular connection?
  - id: getConnectionRuns
    intent: Review the run history of a batch connection
    question: When did my batch connection last run, and did it succeed?
  phrasing_ops: 3
  slug: blueconic-connections-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: A Dialogue is an online (personalized) conversation with a visitor to a channel. [Read more](https://support.blueconic.com/hc/en-us/articles/200456521-What-are-dialogues-)
  name: BlueConic Dialogues API
  phrasing_intents:
  - id: getAllDialogues
    intent: List all dialogues
    question: Which dialogues (pop-ups, banners, inline content) exist in BlueConic?
  - id: getOneDialogue
    intent: Look up a single dialogue
    question: What is the setup of one specific dialogue?
  phrasing_ops: 2
  slug: blueconic-dialogues-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Retrieve all types of groups, such as “Househould” or “Account”. Each group type has its own properties that can be used for segmentation. <a href="https://support.blueconic.com/hc/en-us/articles/3600
  name: BlueConic Group Types API
  phrasing_intents:
  - id: getAllGroupTypes
    intent: List the available group types
    question: What kinds of groups (households, companies, accounts) are defined in BlueConic?
  phrasing_ops: 1
  slug: blueconic-group-types-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The following methods allow you to create, modify, retrieve, and delete BlueConic groups. To manage group properties, use the [Properties endpoints](https://rest.apidoc.blueconic.com/#tag--Properties)
  name: BlueConic Groups API
  phrasing_intents:
  - id: getOneGroupOfGroupType
    intent: Look up a single group
    question: What are the property values of one specific group, like a household or company?
  - id: getAllGroupsByGroupType
    intent: List the groups of a group type
    question: Which groups exist for a given group type?
  - id: createUpdateDeleteGroups
    intent: Create, update or delete groups in bulk
    question: How do I create or update several groups in one request?
  phrasing_ops: 3
  slug: blueconic-groups-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Used to track an interaction (view, click, or conversion) with a BlueConic Dialogue. See [Tracking metrics for views, clicks, and conversions](https://support.blueconic.com/hc/en-us/articles/360020105
  name: BlueConic Interaction events API
  phrasing_intents:
  - id: createEvent
    intent: Record a view, click or conversion on an interaction
    question: How do I tell BlueConic a visitor viewed or clicked a dialogue variant?
  phrasing_ops: 1
  slug: blueconic-interaction-events-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Get the interactions (i.e. listeners and/or dialogues) that must be executed for a given profile that visits a certain web page (for web channels), a screen (on mobile or CTV channels) or a campaign I
  name: BlueConic Interactions API
  phrasing_intents:
  - id: getInteractions
    intent: Get the interactions to show a visitor
    question: Which dialogues or interactions should be shown to a visitor on a given page?
  phrasing_ops: 1
  slug: blueconic-interactions-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The following methods allow you to retrieve information about lifecycles. See [Lifecycles](https://support.blueconic.com/en/articles/247909-lifecycles-overview).
  name: BlueConic Lifecycles API
  phrasing_intents:
  - id: getAllLifecycles
    intent: List all lifecycles
    question: Which customer lifecycles are defined in BlueConic?
  - id: getOneLifecycle
    intent: Look up a single lifecycle
    question: What stages make up one particular lifecycle?
  phrasing_ops: 2
  slug: blueconic-lifecycles-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Listeners add information about visitors to their profile, based on their online behavior or provided input. Use this endpoint to retrieve listener configuration. [Read more](https://support.blueconic
  name: BlueConic Listeners API
  phrasing_intents:
  - id: getAllListeners
    intent: List all listeners
    question: Which listeners are collecting data into profiles right now?
  - id: getOneListener
    intent: Look up a single listener
    question: What rules does one specific listener use?
  phrasing_ops: 2
  slug: blueconic-listeners-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The following methods allow you to create, modify, retrieve, and delete machine learning Models in ONNX format. See [Models](https://support.blueconic.com/en/articles/307965-real-time-models).
  name: BlueConic Models API
  phrasing_intents:
  - id: getAllModels
    intent: List all machine learning models
    question: Which models have been uploaded to BlueConic?
  - id: createModel
    intent: Upload a new model
    question: How do I upload a new machine learning model?
  - id: getOneModelMetadata
    intent: Look up a model's metadata
    question: What metadata is stored for one particular model?
  - id: updateModel
    intent: Replace a model's metadata or binary
    question: Can I swap in a retrained binary for an existing model?
  - id: deleteModel
    intent: Delete a model
    question: How do I remove a model we no longer use?
  - id: getModelONNXBinary
    intent: Download a model's ONNX binary
    question: Can I download the ONNX file of a model?
  phrasing_ops: 6
  slug: blueconic-models-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The following methods allow you to retrieve AI Workbench notebooks and their run history. See [AI Workbench Overview](https://support.blueconic.com/en/articles/247838-ai-workbench-overview).
  name: BlueConic Notebooks API
  phrasing_intents:
  - id: getAllNotebooks
    intent: List all notebooks
    question: Which notebooks exist in our BlueConic account?
  - id: getOneNotebook
    intent: Look up a single notebook
    question: What's configured on one specific notebook?
  - id: getNotebookRunHistory
    intent: Review a notebook's batch run history
    question: When did a notebook last run in batch, and did it succeed?
  phrasing_ops: 3
  slug: blueconic-notebooks-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The OAuth 2.0 API allows external applications to be authenticated and authorized to access the public BlueConic API. The OAuth 2.0 specification is implemented according to [RFC 6749](https://www.rfc
  name: BlueConic OAuth 2.0 API
  phrasing_intents:
  - id: startAuthorizationCodeFlow
    intent: Start the OAuth authorization code flow
    question: How do I send a user to grant my app access to their BlueConic account?
  - id: revokeToken
    intent: Revoke an access or refresh token
    question: How do I invalidate a refresh token when a user disconnects?
  - id: getToken
    intent: Exchange a grant for an access token
    question: What's the call to exchange an authorization code for an access token?
  phrasing_ops: 3
  slug: blueconic-oauth-2-0-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Objectives are used to group items needed for your marketing objectives. When consent is required, items in the objective only get access to profiles that have given consent to the objective. [Read mo
  name: BlueConic Objectives API
  phrasing_intents:
  - id: getAllObjectives
    intent: List all objectives
    question: Which consent objectives are defined in BlueConic?
  - id: getOneObjective
    intent: Look up a single objective
    question: What does one particular objective cover?
  phrasing_ops: 2
  slug: blueconic-objectives-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Pageview events are used to track page views by profiles. This is used by BlueConic Listeners. See [Listeners and Trackers](https://support.blueconic.com/hc/en-us/sections/200913331-Listeners-and-Trac
  name: BlueConic Pageview events API
  phrasing_intents:
  - id: createPageviewEvent
    intent: Record a page view for a visitor
    question: How do I log that a visitor viewed a page from my server?
  phrasing_ops: 1
  slug: blueconic-pageview-events-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Retrieve plugins from the gallery, or limit results to installed plugins only. See [Plugins](https://support.blueconic.com/en/articles/248049-plugins-overview).
  name: BlueConic Plugins API
  phrasing_intents:
  - id: getOnePlugin
    intent: Look up a single plugin
    question: What does one specific plugin do and how is it set up?
  - id: getAllPlugins
    intent: List installed plugins
    question: Which plugins are installed in our account?
  phrasing_ops: 2
  slug: blueconic-plugins-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Consent management events for a profile; consent changed or permission level changed. [Read more about using Objectives for privacy and consent](https://support.blueconic.com/hc/en-us/articles/3600021
  name: BlueConic Profile events API
  phrasing_intents:
  - id: getProfileEvents
    intent: Review a profile's consent change history
    question: When did a visitor change their consent or permission level?
  phrasing_ops: 1
  slug: blueconic-profile-events-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: 'The following methods allow you to create, modify, retrieve properties from, and delete [BlueConic Profiles](https://support.blueconic.com/hc/en-us/articles/115001671965-Overview-BlueConic-Profiles), '
  name: BlueConic Profiles API
  phrasing_intents:
  - id: searchProfiles
    intent: Find profiles by a unique property value
    question: How do I find a visitor's profile by their email address?
  - id: createUpdateDeleteProfiles
    intent: Create, update or delete profiles in bulk
    question: What's the recommended way to upsert many profiles at once?
  - id: getOneProfile
    intent: Retrieve a visitor's full profile
    question: What do we know about a specific visitor, including their segments?
  phrasing_ops: 3
  slug: blueconic-profiles-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The following methods allow you to retrieve and update [Profile Properties](https://support.blueconic.com/hc/en-us/articles/202608231-Capturing-customer-data-in-Profile-Properties) and [Group Properti
  name: BlueConic Properties API
  phrasing_intents:
  - id: getOneProfileOrGroupProperty
    intent: Look up a profile or group property
    question: How is one profile property defined?
  - id: createUpdateProfileOrGroupProperty
    intent: Create or update a profile or group property
    question: How do I add a new custom profile property?
  - id: deleteProfileOrGroupProperty
    intent: Delete a profile or group property
    question: How do I remove a property we no longer use?
  - id: getAllProfileOrGroupProperties
    intent: List profile or group properties
    question: Which profile properties exist in our account?
  phrasing_ops: 4
  slug: blueconic-properties-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Generate individualized content and product recommendations for a given profile. [Read more](https://support.blueconic.com/hc/en-us/articles/115005971169-Overview-Content-and-Product-Recommendations).
  name: BlueConic Recommendations API
  phrasing_intents:
  - id: getRecommendationsPostJsonpAsync
    intent: Generate content recommendations for a visitor
    question: How do I get personalized product or article recommendations for a visitor?
  phrasing_ops: 1
  slug: blueconic-recommendations-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: All reporting related endpoints.
  name: BlueConic Reporting API
  phrasing_intents:
  - id: getDialogueStatistics
    intent: Get performance statistics for dialogues
    question: How are my dialogues performing in views, clicks and conversions?
  phrasing_ops: 1
  slug: blueconic-reporting-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: A role contains a collection of data privacy and feature access permissions that you can assign to a user. Every BlueConic user is assigned to at least one role. A user can only access the features th
  name: BlueConic Roles API
  phrasing_intents:
  - id: getAllRoles
    intent: List all user roles
    question: Which user roles are defined in BlueConic?
  - id: getOneRole
    intent: Look up a single role
    question: What permissions does one specific role grant?
  phrasing_ops: 2
  slug: blueconic-roles-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: A segment is a group of profiles characterized by a defined set of attributes & properties. The following methods allow you to retrieve information from segments and the profiles within a given segmen
  name: BlueConic Segments API
  phrasing_intents:
  - id: getProfilesInSegment
    intent: Export the profiles in a segment
    question: How do I export every profile that belongs to a segment?
  - id: getAllSegments
    intent: List all segments
    question: Which segments are defined in our account?
  phrasing_ops: 2
  slug: blueconic-segments-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: A store is a database for managing metadata about products or articles. You can populate it using a Product collector or Content collector, which scrapes data from your website. This metadata powers f
  name: BlueConic Stores API
  phrasing_intents:
  - id: getContentItemsFromStore
    intent: List or filter items in a content store
    question: Which items are in one of my content stores?
  - id: addContentItemsToStore
    intent: Add items to a content store
    question: How do I load products or articles into a content store?
  - id: getAllContentStores
    intent: List all content stores
    question: Which content stores do we have?
  - id: createContentStore
    intent: Create a content store
    question: What's needed to set up a new content store for recommendations?
  - id: deleteContentItemsFromStore
    intent: Bulk delete items from a content store
    question: How do I remove several items from a content store at once?
  - id: updateContentStore
    intent: Update a content store's settings
    question: Can I rename an existing content store?
  phrasing_ops: 6
  slug: blueconic-stores-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Roll up BlueConic timeline event data and store the results in a profile property. You can use that profile property for segmentation, reporting, and activation. [Read more](https://support.blueconic.
  name: BlueConic Timeline event rollups API
  phrasing_intents:
  - id: getAllRollups
    intent: List all timeline event rollups
    question: Which timeline event rollups are configured?
  - id: getOneRollup
    intent: Look up a timeline event rollup
    question: How is one particular timeline event rollup configured?
  phrasing_ops: 2
  slug: blueconic-timeline-event-rollups-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Timeline events store time-based data on events that occur for a profile, such as product orders or page views. In BlueConic, a Timeline event type defines how events are stored in a profile. For exam
  name: BlueConic Timeline Event Types API
  phrasing_intents:
  - id: getOneTimelineEventType
    intent: Look up a timeline event type
    question: What fields does one specific timeline event type have?
  - id: getTimelineEventTypes
    intent: List all timeline event types
    question: Which timeline event types are defined, like orders or email clicks?
  phrasing_ops: 2
  slug: blueconic-timeline-event-types-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: The following methods allow you to create, modify, and retrieve URL mappings (tracking pixel or shortened URL). These can be created via the External tracker tab, but can also be created as a separate
  name: BlueConic URL mappings API
  phrasing_intents:
  - id: createURLMapping
    intent: Create a URL mapping
    question: How do I map a URL so visits to it set profile properties?
  - id: getOneURLMapping
    intent: Look up a URL mapping
    question: Which properties does an existing URL mapping set?
  - id: updateURLMapping
    intent: Update an existing URL mapping
    question: Can I change the URL or properties of a mapping I already created?
  phrasing_ops: 3
  slug: blueconic-url-mappings-api
- baseURL: https://{tenantname}.blueconic.net/rest/v2
  baseurl_source: declared
  description: Users are the people who have access to the BlueConic environment. [Read more](https://support.blueconic.com/hc/en-us/articles/360000013785-Users)
  name: BlueConic Users API
  phrasing_intents:
  - id: getAllUsers
    intent: List all BlueConic users
    question: Who has a user account in our BlueConic tenant?
  - id: getOneUser
    intent: Look up a single user
    question: What roles and details does one specific user have?
  phrasing_ops: 2
  slug: blueconic-users-api
artifact_total: 167
asyncapis:
- description: ''
  name: Blueconic Webhooks
  slug: blueconic-webhooks
collections:
- collection_type: open
  name: BlueConic REST API v2 Audit Events API
  slug: open-blueconic-audit-events-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Channels API
  slug: open-blueconic-channels-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Connections API
  slug: open-blueconic-connections-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Dialogues API
  slug: open-blueconic-dialogues-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Group Types API
  slug: open-blueconic-group-types-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Groups API
  slug: open-blueconic-groups-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Interaction events API
  slug: open-blueconic-interaction-events-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Interactions API
  slug: open-blueconic-interactions-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Lifecycles API
  slug: open-blueconic-lifecycles-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Listeners API
  slug: open-blueconic-listeners-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Models API
  slug: open-blueconic-models-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Notebooks API
  slug: open-blueconic-notebooks-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events OAuth 2.0 API
  slug: open-blueconic-oauth-2-0-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Objectives API
  slug: open-blueconic-objectives-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Pageview events API
  slug: open-blueconic-pageview-events-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Plugins API
  slug: open-blueconic-plugins-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Profile events API
  slug: open-blueconic-profile-events-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Profiles API
  slug: open-blueconic-profiles-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Properties API
  slug: open-blueconic-properties-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Recommendations API
  slug: open-blueconic-recommendations-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Reporting API
  slug: open-blueconic-reporting-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Roles API
  slug: open-blueconic-roles-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Segments API
  slug: open-blueconic-segments-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Stores API
  slug: open-blueconic-stores-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Timeline event rollups API
  slug: open-blueconic-timeline-event-rollups-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Timeline Event Types API
  slug: open-blueconic-timeline-event-types-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events URL mappings API
  slug: open-blueconic-url-mappings-api
- collection_type: open
  name: BlueConic REST API v2 Audit Events Users API
  slug: open-blueconic-users-api
common:
- group: other
  href: https://artifacts.apis.io/blueconic/capabilities/blueconic-capability-edges.yml
  title: BlueConic Business Capability Map
  type: CapabilityMap
  url: capabilities/blueconic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blueconic/agentic-access/blueconic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blueconic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blueconic/security/blueconic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueconic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blueconic/authentication/blueconic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blueconic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blueconic/scopes/blueconic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blueconic-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.blueconic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.blueconic.com/en/collections/609503-developer-tools
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/blueconic
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/blueconic/openapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blueconic
- group: other
  title: ''
  type: X
  url: https://twitter.com/blueconic
- group: company
  title: ''
  type: Blog
  url: https://www.blueconic.com/resources/category/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blueconic.com/request-demo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blueconic.com
- group: operate
  title: ''
  type: Support
  url: https://support.blueconic.com/en/
- group: build
  title: ''
  type: iOSSDK
  url: https://github.com/blueconic/blueconic-ios-sdk
- group: build
  title: ''
  type: RokuSDK
  url: https://github.com/blueconic/blueconic-roku-sdk
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/blueconic/blueconic-mcp
- group: commercial
  href: https://artifacts.apis.io/blueconic/plans/blueconic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blueconic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blueconic/rate-limits/blueconic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blueconic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blueconic/finops/blueconic-finops.yml
  title: ''
  type: FinOps
  url: finops/blueconic-finops.yml
- group: build
  href: https://artifacts.apis.io/blueconic/packages/blueconic-packages.yml
  title: ''
  type: Packages
  url: packages/blueconic-packages.yml
- group: build
  href: https://artifacts.apis.io/blueconic/packages/blueconic-packages.yml
  title: ''
  type: SDKs
  url: packages/blueconic-packages.yml
- group: agent
  href: https://artifacts.apis.io/blueconic/mcp/blueconic-mcp.yml
  title: BlueConic MCP server manifest
  type: MCPServer
  url: mcp/blueconic-mcp.yml
- group: build
  href: https://artifacts.apis.io/blueconic/mcp/blueconic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/blueconic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blueconic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blueconic/llms/blueconic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueconic-llms.txt
- group: design
  href: https://artifacts.apis.io/blueconic/conformance/blueconic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blueconic-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.blueconic.com/trust-center
- group: auth
  href: https://artifacts.apis.io/blueconic/security/blueconic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blueconic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blueconic/security/blueconic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blueconic-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://support.blueconic.com/en/articles/266965-guidelines-for-penetration-tests
- group: design
  href: https://artifacts.apis.io/blueconic/errors/blueconic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blueconic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blueconic/lifecycle/blueconic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blueconic-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://support.blueconic.com/en/articles/248010-blueconic-rest-api-migration
- group: operate
  href: https://artifacts.apis.io/blueconic/changelog/blueconic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blueconic-changelog.yml
- group: operate
  title: BlueConic product updates
  type: ChangeLog
  url: https://announcekit.co/blueconic-changelog/blueconic-product-updates
- group: design
  href: https://artifacts.apis.io/blueconic/conventions/blueconic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blueconic-conventions.yml
- group: design
  href: https://artifacts.apis.io/blueconic/data-model/blueconic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blueconic-data-model.yml
- group: start
  href: https://artifacts.apis.io/blueconic/sandbox/blueconic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blueconic-sandbox.yml
- group: design
  href: https://artifacts.apis.io/blueconic/asyncapi/blueconic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blueconic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blueconic/vocabulary/blueconic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blueconic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blueconic/rules/blueconic-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/blueconic-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/blueconic/examples/getOneProfile-response-200.json
  title: ''
  type: Examples
  url: examples/getOneProfile-response-200.json
- group: build
  href: https://artifacts.apis.io/blueconic/examples/createUpdateDeleteProfiles-request.json
  title: ''
  type: Examples
  url: examples/createUpdateDeleteProfiles-request.json
- group: build
  href: https://artifacts.apis.io/blueconic/examples/getProfilesInSegment-response-200.json
  title: ''
  type: Examples
  url: examples/getProfilesInSegment-response-200.json
- group: build
  href: https://artifacts.apis.io/blueconic/examples/getAuditEvents-response-200.json
  title: ''
  type: Examples
  url: examples/getAuditEvents-response-200.json
- group: docs
  href: https://artifacts.apis.io/blueconic/json-schema/profile.json
  title: ''
  type: JSONSchema
  url: json-schema/profile.json
- group: docs
  href: https://artifacts.apis.io/blueconic/json-schema/segment.json
  title: ''
  type: JSONSchema
  url: json-schema/segment.json
- group: design
  href: https://artifacts.apis.io/blueconic/json-ld/blueconic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blueconic-context.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.blueconic.com/en/collections/609503-developer-tools
- group: docs
  title: ''
  type: APIReference
  url: https://rest.apidoc.blueconic.com
- group: start
  title: ''
  type: GettingStarted
  url: https://support.blueconic.com/en/articles/248009-using-the-blueconic-rest-api-v2
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueconic.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueconic.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/blueconic/terms/blueconic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blueconic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blueconic/privacy/blueconic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blueconic-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/blueconic/deprecation/blueconic-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/blueconic-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/blueconic/compliance/blueconic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blueconic-compliance.yml
- group: other
  href: https://artifacts.apis.io/blueconic/eligibility/blueconic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blueconic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blueconic/ai-preferences/blueconic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blueconic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blueconic/data-license/blueconic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blueconic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blueconic/blueconic-sdk-ai-integration
created: '2026-06-13'
description: BlueConic is a customer data platform (CDP) with a REST API for managing unified customer profiles, lifecycle stages, segments, connections, and permissions-based data activation. The API provides OAuth 2.0-secured access to visitor profiles, segments, interactions, and audit events via an OpenAPI-compliant interface.
examples:
- key_count: 3
  name: Addcontentitemstostore Request
  slug: addContentItemsToStore-request
- key_count: 3
  name: Createcontentstore Request
  slug: createContentStore-request
- key_count: 3
  name: Createcontentstore Response 200
  slug: createContentStore-response-200
- key_count: 3
  name: Createmodel Response 200
  slug: createModel-response-200
- key_count: 3
  name: Createurlmapping Request
  slug: createURLMapping-request
- key_count: 3
  name: Createurlmapping Response 200
  slug: createURLMapping-response-200
- key_count: 3
  name: Createupdatedeletegroups Request
  slug: createUpdateDeleteGroups-request
- key_count: 3
  name: Createupdatedeletegroups Response 200
  slug: createUpdateDeleteGroups-response-200
- key_count: 3
  name: Createupdatedeleteprofiles Request
  slug: createUpdateDeleteProfiles-request
- key_count: 3
  name: Createupdatedeleteprofiles Response 200
  slug: createUpdateDeleteProfiles-response-200
- key_count: 3
  name: Createupdateprofileorgroupproperty Request
  slug: createUpdateProfileOrGroupProperty-request
- key_count: 3
  name: Createupdateprofileorgroupproperty Response 200
  slug: createUpdateProfileOrGroupProperty-response-200
- key_count: 3
  name: Deletecontentitemsfromstore Request
  slug: deleteContentItemsFromStore-request
- key_count: 3
  name: Deletemodel Response 200
  slug: deleteModel-response-200
- key_count: 3
  name: Deleteprofileorgroupproperty Response 200
  slug: deleteProfileOrGroupProperty-response-200
- key_count: 3
  name: Getallchannels Response 200
  slug: getAllChannels-response-200
- key_count: 3
  name: Getallconnections Response 200
  slug: getAllConnections-response-200
- key_count: 3
  name: Getallcontentstores Response 200
  slug: getAllContentStores-response-200
- key_count: 3
  name: Getalldialogues Response 200
  slug: getAllDialogues-response-200
- key_count: 3
  name: Getallgrouptypes Response 200
  slug: getAllGroupTypes-response-200
- key_count: 3
  name: Getallgroupsbygrouptype Response 200
  slug: getAllGroupsByGroupType-response-200
- key_count: 3
  name: Getalllifecycles Response 200
  slug: getAllLifecycles-response-200
- key_count: 3
  name: Getalllisteners Response 200
  slug: getAllListeners-response-200
- key_count: 3
  name: Getallmodels Response 200
  slug: getAllModels-response-200
- key_count: 3
  name: Getallnotebooks Response 200
  slug: getAllNotebooks-response-200
- key_count: 3
  name: Getallobjectives Response 200
  slug: getAllObjectives-response-200
- key_count: 3
  name: Getallplugins Response 200
  slug: getAllPlugins-response-200
- key_count: 3
  name: Getallprofileorgroupproperties Response 200
  slug: getAllProfileOrGroupProperties-response-200
- key_count: 3
  name: Getallroles Response 200
  slug: getAllRoles-response-200
- key_count: 3
  name: Getallrollups Response 200
  slug: getAllRollups-response-200
- key_count: 3
  name: Getallsegments Response 200
  slug: getAllSegments-response-200
- key_count: 3
  name: Getallusers Response 200
  slug: getAllUsers-response-200
- key_count: 3
  name: Getauditevents Response 200
  slug: getAuditEvents-response-200
- key_count: 3
  name: Getconnectionruns Response 200
  slug: getConnectionRuns-response-200
- key_count: 3
  name: Getcontentitemsfromstore Response 200
  slug: getContentItemsFromStore-response-200
- key_count: 3
  name: Getdialoguestatistics Response 200
  slug: getDialogueStatistics-response-200
- key_count: 3
  name: Getinteractions Response 200
  slug: getInteractions-response-200
- key_count: 3
  name: Getnotebookrunhistory Response 200
  slug: getNotebookRunHistory-response-200
- key_count: 3
  name: Getonechannel Response 200
  slug: getOneChannel-response-200
- key_count: 3
  name: Getoneconnection Response 200
  slug: getOneConnection-response-200
- key_count: 3
  name: Getonedialogue Response 200
  slug: getOneDialogue-response-200
- key_count: 3
  name: Getonegroupofgrouptype Response 200
  slug: getOneGroupOfGroupType-response-200
- key_count: 3
  name: Getonelifecycle Response 200
  slug: getOneLifecycle-response-200
- key_count: 3
  name: Getonelistener Response 200
  slug: getOneListener-response-200
- key_count: 3
  name: Getonemodelmetadata Response 200
  slug: getOneModelMetadata-response-200
- key_count: 3
  name: Getonenotebook Response 200
  slug: getOneNotebook-response-200
- key_count: 3
  name: Getoneobjective Response 200
  slug: getOneObjective-response-200
- key_count: 3
  name: Getoneplugin Response 200
  slug: getOnePlugin-response-200
- key_count: 3
  name: Getoneprofile Response 200
  slug: getOneProfile-response-200
- key_count: 3
  name: Getoneprofileorgroupproperty Response 200
  slug: getOneProfileOrGroupProperty-response-200
- key_count: 3
  name: Getonerole Response 200
  slug: getOneRole-response-200
- key_count: 3
  name: Getonerollup Response 200
  slug: getOneRollup-response-200
- key_count: 3
  name: Getonetimelineeventtype Response 200
  slug: getOneTimelineEventType-response-200
- key_count: 3
  name: Getoneurlmapping Response 200
  slug: getOneURLMapping-response-200
- key_count: 3
  name: Getoneuser Response 200
  slug: getOneUser-response-200
- key_count: 3
  name: Getprofileevents Response 200
  slug: getProfileEvents-response-200
- key_count: 3
  name: Getprofilesinsegment Response 200
  slug: getProfilesInSegment-response-200
- key_count: 3
  name: Getrecommendationspostjsonpasync Request
  slug: getRecommendationsPostJsonpAsync-request
- key_count: 3
  name: Getrecommendationspostjsonpasync Response 200
  slug: getRecommendationsPostJsonpAsync-response-200
- key_count: 3
  name: Gettimelineeventtypes Response 200
  slug: getTimelineEventTypes-response-200
- key_count: 3
  name: Gettoken Response 200
  slug: getToken-response-200
- key_count: 3
  name: Searchprofiles Response 200
  slug: searchProfiles-response-200
- key_count: 3
  name: Updatecontentstore Request
  slug: updateContentStore-request
- key_count: 3
  name: Updatecontentstore Response 200
  slug: updateContentStore-response-200
- key_count: 3
  name: Updatemodel Response 200
  slug: updateModel-response-200
- key_count: 3
  name: Updateurlmapping Request
  slug: updateURLMapping-request
- key_count: 3
  name: Updateurlmapping Response 200
  slug: updateURLMapping-response-200
finops:
- has_sources: true
  method: derived
  name: BlueConic Finops
  primary_unit: ''
  service_category: ''
  slug: blueconic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blueconic.png
json_schemas:
- name: AuditEntryBean
  property_count: 7
  slug: auditentrybean
- name: AuditEventsBean
  property_count: 1
  slug: auditeventsbean
- name: BlueConicUserBean
  property_count: 14
  slug: blueconicuserbean
- name: channel
  property_count: 15
  slug: channel
- name: Connection
  property_count: 17
  slug: connection
- name: contentStore
  property_count: 11
  slug: contentstore
- name: dialogue
  property_count: 13
  slug: dialogue
- name: group
  property_count: 5
  slug: group
- name: interactions
  property_count: 1
  slug: interactions
- name: lifecycle
  property_count: 12
  slug: lifecycle
- name: ModelBean
  property_count: 16
  slug: modelbean
- name: notebook
  property_count: 11
  slug: notebook
- name: objective
  property_count: 17
  slug: objective
- name: profile
  property_count: 14
  slug: profile
- name: profileProperties
  property_count: 6
  slug: profileproperties
- name: profileProperty
  property_count: 31
  slug: profileproperty
- name: profiles
  property_count: 5
  slug: profiles
- name: RecommendationRequest
  property_count: 4
  slug: recommendationrequest
- name: RecommendationResponse
  property_count: 3
  slug: recommendationresponse
- name: RoleBean
  property_count: 10
  slug: rolebean
- name: segment
  property_count: 11
  slug: segment
- name: segments
  property_count: 5
  slug: segments
- name: stage
  property_count: 3
  slug: stage
- name: timelineEventType
  property_count: 14
  slug: timelineeventtype
- name: UserBean
  property_count: 2
  slug: userbean
jsonld:
- class_count: 47
  name: Blueconic Context
  property_count: 3
  slug: blueconic-context
layout: provider
mcp_servers:
- description: ''
  name: BlueConic MCP Server
  slug: blueconic-mcp
- description: BlueConic ships an official MCP surface in two shapes. Every BlueConic tenant serves a hosted HTTP MCP endpoint at https://{tenantname}.blueconic.net/mcp, and a local stdio server ships as the npm pac
  name: BlueConic MCP server manifest
  slug: blueconic
modified: '2026-08-13'
name: BlueConic
nav: Providers
network: true
overview: 'BlueConic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Audit Events API, Channels API, Connections API, and 25 more. Tagged areas include Customer Data Platform, CDP, Customer Profiles, Segments, and Data Activation.


  The BlueConic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BlueConic''s developer surface includes authentication, documentation, engineering blog, pricing, support, changelog, sandbox, and 56 more developer resources.'
plans:
- name: BlueConic Plans Pricing
  plan_count: 0
  slug: blueconic-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: BlueConic Rate Limits
  slug: blueconic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BlueConic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: blueconic-jsonschema-spectral-rules
scopes:
- name: BlueConic Scopes
  scope_count: 27
  slug: blueconic-scopes
  summary_line: 27 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.15
  coverage:
    artifact_dirs: 46
    catalog_earned: 61.5
    catalog_earned_first_party: 12.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 66.8
    developer_ergonomics: 76.7
    discoverability: 68.3
    operational_transparency: 90.5
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blueconic/blueconic-2026-06-20T173532.png
security:
- kind: authentication
  name: BlueConic Authentication
  slug: blueconic-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: BlueConic Domain Security
  slug: blueconic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BlueConic Vulnerability Disclosure
  slug: blueconic-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: BlueConic Trust Center
  slug: blueconic-trust-center
  summary_line: SOC 2 Type 2, TRUSTe Verified Privacy Seal, TRUSTe Verified International Privacy Seal, EU-U.S. Data Privacy Framework (incl. UK Extension and Swiss-U.S. DPF)
skill_count: 5
skills:
- name: blueconic-audit-tenant-governance
  slug: blueconic-audit-tenant-governance
  url: https://artifacts.apis.io/blueconic/skills/blueconic-audit-tenant-governance.md
- name: blueconic-authenticate-rest-api
  slug: blueconic-authenticate-rest-api
  url: https://artifacts.apis.io/blueconic/skills/blueconic-authenticate-rest-api.md
- name: blueconic-bulk-upsert-profiles
  slug: blueconic-bulk-upsert-profiles
  url: https://artifacts.apis.io/blueconic/skills/blueconic-bulk-upsert-profiles.md
- name: blueconic-read-segment-audience
  slug: blueconic-read-segment-audience
  url: https://artifacts.apis.io/blueconic/skills/blueconic-read-segment-audience.md
- name: blueconic-sdk-integration
  slug: blueconic-sdk-integration
  url: https://artifacts.apis.io/blueconic/skills/blueconic-sdk-integration.md
slug: blueconic
tags:
- Customer Data Platform
- CDP
- Customer Profiles
- Segments
- Data Activation
- First-Party Data
- Lifecycle Stages
- Connections
- Privacy
website: https://www.blueconic.com/
---
