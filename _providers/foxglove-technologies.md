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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Foxglove Technologies Agentic Access
  operation_count: 73
  slug: foxglove-technologies-agentic-access
  summary_line: 73 operations · 39 acting
api_count: 1
apis:
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Coverage provides the ability to see which time spans are available within Foxglove.
  name: Foxglove Technologies Coverage API
  phrasing_intents:
  - id: getDataCoverage
    intent: List data coverage ranges
    question: Which time ranges does Foxglove have data for a device?
  phrasing_ops: 1
  slug: foxglove-technologies-coverage-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Custom properties are typed metadata which you can assign to devices. For example, you can create a device custom property identified with a key `locationId` and a type of `string`. This enables you t
  name: Foxglove Technologies Custom Properties API
  phrasing_intents:
  - id: getCustomProperties
    intent: List custom properties
    question: What custom properties have I defined for my resources?
  - id: postCustomProperties
    intent: Create a custom property
    question: How do I add a custom property to a resource type?
  - id: getCustomPropertiesById
    intent: Get a custom property
    question: What type and label does a given custom property have?
  - id: patchCustomPropertiesById
    intent: Edit a custom property
    question: Can I rename a custom property's label?
  - id: deleteCustomPropertiesById
    intent: Delete a custom property
    question: How do I remove a custom property from a device?
  phrasing_ops: 5
  slug: foxglove-technologies-custom-properties-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Device tokens authenticate a device to the API.
  name: Foxglove Technologies Device Tokens API
  phrasing_intents:
  - id: getDeviceTokens
    intent: List device tokens
    question: Which device tokens have been issued for a device?
  - id: postDeviceTokens
    intent: Create a device token
    question: How do I issue a token that a device can use to connect?
  - id: getDeviceTokensById
    intent: Get a device token
    question: What are the details of one device token?
  - id: patchDeviceTokensById
    intent: Enable or disable a device token
    question: How do I temporarily disable a device token without deleting it?
  - id: deleteDeviceTokensById
    intent: Delete a device token
    question: How do I revoke a device token?
  phrasing_ops: 5
  slug: foxglove-technologies-device-tokens-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Devices represent robots in your organization. It is common to have devices for both physical and virtual robots. Devices are referenced by other resources like recordings and events. A device may hav
  name: Foxglove Technologies Devices API
  phrasing_intents:
  - id: getDevices
    intent: List devices
    question: Which Foxglove devices are registered in my project?
  - id: postDevices
    intent: Create a device
    question: How do I register a new Foxglove device?
  - id: postActionsDevicesByNameOrIdUpdatePropertyTimeInterval
    intent: Record a property value over a past time range
    question: How do I correct a property value for a past time interval?
  - id: getDevicesByNameOrId
    intent: Get a device
    question: What are the details of a specific Foxglove device?
  - id: deleteDevicesByNameOrId
    intent: Delete a device
    question: How do I delete a Foxglove device?
  - id: patchDevicesByNameOrId
    intent: Update a device
    question: How do I rename a Foxglove device?
  - id: getDevicesByNameOrIdPropertyTimeIntervals
    intent: List a device's property time intervals
    question: When was a property value valid on a device?
  - id: getDevicesByNameOrIdPropertyTimeIntervalsById
    intent: Get one property time interval
    question: What value and time range does a specific property interval cover?
  phrasing_ops: 8
  slug: foxglove-technologies-devices-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Event types help ensure data quality through validation, enable better filtering and analytics, and provide visual distinctions between categories of events.
  name: Foxglove Technologies Event Types API
  phrasing_intents:
  - id: getEventTypes
    intent: List event types
    question: What event types are defined for my Foxglove account?
  - id: postEventTypes
    intent: Create an event type
    question: How do I define a new event type with its own color and custom properties?
  - id: getEventTypesById
    intent: Get an event type
    question: What color and custom properties does a particular event type have?
  - id: patchEventTypesById
    intent: Update an event type
    question: Can I change the color of an existing event type?
  - id: deleteEventTypesById
    intent: Delete an event type
    question: How do I remove an event type I no longer use?
  phrasing_ops: 5
  slug: foxglove-technologies-event-types-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: 'Adding events can help you quickly identify, categorize, and search for points of interest in your data. Each event is tied to a device and time span, and can contain metadata. You can list events by '
  name: Foxglove Technologies Events API
  phrasing_intents:
  - id: getEvents
    intent: List events
    question: How do I list events from a device?
  - id: postEvents
    intent: Create an event
    question: How do I record a new event for a device?
  - id: getEventsById
    intent: Get an event
    question: How do I look up one event by ID?
  - id: deleteEventsById
    intent: Delete an event
    question: How do I delete an event?
  - id: patchEventsById
    intent: Update an event
    question: How do I change an event's start and end times?
  phrasing_ops: 5
  slug: foxglove-technologies-events-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: The Extensions API from Foxglove Technologies — 3 operation(s) for extensions.
  name: Foxglove Technologies Extensions API
  phrasing_intents:
  - id: postExtensionUpload
    intent: Publish a Foxglove extension
    question: How do I publish a new Foxglove extension?
  - id: getExtensions
    intent: List Foxglove extensions
    question: Which Foxglove extensions are available in my organization?
  - id: getExtensionsById
    intent: Get a Foxglove extension
    question: What is the current version of a particular Foxglove extension?
  - id: deleteExtensionsById
    intent: Delete a Foxglove extension
    question: How do I remove a Foxglove extension from my organization?
  phrasing_ops: 4
  slug: foxglove-technologies-extensions-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: '**The Imports endpoints are deprecated. Use the [Recordings](#tag/Recordings) endpoints instead.** Imports are recordings that are available at a Primary Site.'
  name: Foxglove Technologies Imports API
  phrasing_intents:
  - id: getDataImports
    intent: List data imports (deprecated)
    question: Can I still list data imports by device or time range?
  - id: deleteDataImports
    intent: Delete several data imports
    question: Can I delete multiple data imports in one request?
  - id: deleteDataImportsByImportId
    intent: Delete a data import (deprecated)
    question: Is deleting a single data import permanent?
  phrasing_ops: 3
  slug: foxglove-technologies-imports-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: MCAP files stored in the lake bucket of a [self-hosted Primary Site](https://docs.foxglove.dev/docs/primary-sites#self-hosted). You must have an Enterprise account to use lake file endpoints.
  name: Foxglove Technologies Lake files API
  phrasing_intents:
  - id: getLakeFiles
    intent: List imported MCAP files in the lake
    question: Which MCAP files were imported for a recording?
  phrasing_ops: 1
  slug: foxglove-technologies-lake-files-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: The Layouts API from Foxglove Technologies — 3 operation(s) for layouts.
  name: Foxglove Technologies Layouts API
  phrasing_intents:
  - id: getLayouts
    intent: List shared layouts
    question: Which Foxglove layouts has my organization shared?
  - id: postLayouts
    intent: Create a shared layout
    question: How do I create a new shared layout for my organization?
  - id: getLayoutsById
    intent: Get a layout
    question: What does a particular shared layout contain?
  - id: deleteLayoutsById
    intent: Delete a layout
    question: How do I soft-delete a shared layout?
  - id: patchLayoutsById
    intent: Update a layout
    question: Can I rename a shared layout or change its folder?
  - id: postLayoutsByIdRestore
    intent: Restore a deleted layout
    question: How do I bring back a layout I soft-deleted?
  phrasing_ops: 6
  slug: foxglove-technologies-layouts-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: '[Projects](https://docs.foxglove.dev/docs/projects) are a container for organizing data and resources in Foxglove. Your plan must support managing projects.'
  name: Foxglove Technologies Projects API
  phrasing_intents:
  - id: getProjects
    intent: List my projects
    question: Which Foxglove projects do I have access to?
  phrasing_ops: 1
  slug: foxglove-technologies-projects-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: The Properties API from Foxglove Technologies — 3 operation(s) for properties.
  name: Foxglove Technologies Properties API
  phrasing_intents:
  - id: postActionsDevicesByNameOrIdUpdatePropertyTimeInterval
    intent: Record a property value over a past time range
    question: How do I backfill a custom property value for a device over a past time interval?
  - id: getDevicesByNameOrIdPropertyTimeIntervals
    intent: List a device's property time intervals
    question: What values has a custom property had over time on a device?
  - id: getDevicesByNameOrIdPropertyTimeIntervalsById
    intent: Get one device property time interval
    question: What value and time range does a specific property interval cover?
  phrasing_ops: 3
  slug: foxglove-technologies-properties-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: A recording attachment resource represents information about an MCAP attachment imported to Foxglove. Attachments are available for individual download or with their recording.
  name: Foxglove Technologies Recording Attachments API
  phrasing_intents:
  - id: getRecordingAttachments
    intent: List recording attachments
    question: Which attachments are attached to a recording?
  - id: getRecordingAttachmentsById
    intent: Get a recording attachment
    question: What are the details of one recording attachment?
  - id: getRecordingAttachmentsByIdDownload
    intent: Download a recording attachment
    question: How do I download a recording attachment?
  phrasing_ops: 3
  slug: foxglove-technologies-recording-attachments-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: A recording is a resource representing the content of an MCAP file or ROS bag managed by Data Platform.
  name: Foxglove Technologies Recordings API
  phrasing_intents:
  - id: getRecordings
    intent: List recordings
    question: Which recordings were captured by a device between two times?
  - id: getRecordingsByKeyOrId
    intent: Get a recording
    question: How do I see the details of one recording?
  - id: deleteRecordingsByKeyOrId
    intent: Delete a recording
    question: How do I delete a recording and its messages and metadata?
  - id: postRecordingsByKeyOrIdImport
    intent: Import a recording from an Edge Site
    question: How do I import a recording from an Edge Site into the Primary Site?
  - id: getDataPendingImports
    intent: List pending imports
    question: Which recordings are still importing?
  - id: getDataImportErrors
    intent: List import errors
    question: Which recordings failed to import?
  - id: postDataUpload
    intent: Upload a recording
    question: How do I upload a recording file to my Foxglove site?
  phrasing_ops: 7
  slug: foxglove-technologies-recordings-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Sessions are logical groupings of recordings from a single device. They allow you to manage and interact with recording data independent of how the recordings are stored.
  name: Foxglove Technologies Sessions API
  phrasing_intents:
  - id: getSessions
    intent: List recording sessions
    question: Which recording sessions were captured by a particular device?
  - id: postSessions
    intent: Create a recording session
    question: How do I create a session for a device that has recordings?
  - id: getSessionsByKeyOrId
    intent: Get a recording session
    question: What recordings are in a session?
  - id: patchSessionsByKeyOrId
    intent: Add or remove recordings in a session
    question: Can I add recordings to an existing session?
  - id: deleteSessionsByKeyOrId
    intent: Delete a recording session
    question: How do I unlink recordings from a session without deleting the recordings?
  phrasing_ops: 5
  slug: foxglove-technologies-sessions-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Site inbox notification tokens are credentials used to authenticate bucket notifications for a [Primary Site](https://docs.foxglove.dev/docs/primary-sites) (self-managed or BYOS) to the Foxglove API.
  name: Foxglove Technologies Site Inbox Notification Tokens API
  phrasing_intents:
  - id: getSiteInboxNotificationTokens
    intent: List inbox notification tokens
    question: Which bucket notification tokens exist for my site?
  - id: postSiteInboxNotificationTokens
    intent: Create a bucket notification token
    question: How do I get a token that can authenticate bucket notifications for my Primary Site?
  - id: deleteSiteInboxNotificationTokensById
    intent: Delete an inbox notification token
    question: Can I revoke a bucket notification token?
  phrasing_ops: 3
  slug: foxglove-technologies-site-inbox-notification-tokens-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Site tokens are credentials a [self-hosted Primary Site](https://docs.foxglove.dev/docs/primary-sites#self-hosted) or [Edge Site](https://docs.foxglove.dev/docs/edge-sites) use to communicate with the
  name: Foxglove Technologies Site Tokens API
  phrasing_intents:
  - id: getSiteTokens
    intent: List site tokens
    question: Which site tokens exist for a site?
  - id: postSiteTokens
    intent: Create a site token
    question: How do I generate a token for a site?
  - id: deleteSiteTokensById
    intent: Delete a site token
    question: How do I revoke a site token?
  phrasing_ops: 3
  slug: foxglove-technologies-site-tokens-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: A site is a logical grouping of storage and compute for storing Recording data.
  name: Foxglove Technologies Sites API
  phrasing_intents:
  - id: getSites
    intent: List sites
    question: Which Foxglove sites do I have?
  - id: postSites
    intent: Create a site
    question: How do I create a new site?
  - id: getSitesById
    intent: Get a site's details
    question: What type and retention does a site have?
  - id: patchSitesById
    intent: Update a site's name or retention
    question: Can I rename a site?
  - id: deleteSitesById
    intent: Delete a site
    question: How do I delete a site?
  - id: postSiteBucketNotifications
    intent: Notify a primary site of a new recording
    question: How do I tell my primary site about a recording in a bucket?
  phrasing_ops: 6
  slug: foxglove-technologies-sites-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: The Stream data API from Foxglove Technologies — 1 operation(s) for stream data.
  name: Foxglove Technologies Stream data API
  phrasing_intents:
  - id: postDataStream
    intent: Download streamed data as a bag or mcap file
    question: How do I download a recording as a .bag file?
  phrasing_ops: 1
  slug: foxglove-technologies-stream-data-api
- baseURL: https://api.foxglove.dev/v1
  baseurl_source: declared
  description: Topics provide schema information for messages in the data source.
  name: Foxglove Technologies Topics API
  phrasing_intents:
  - id: getDataTopics
    intent: List topics in a recording
    question: Which topics are available in a Foxglove recording?
  phrasing_ops: 1
  slug: foxglove-technologies-topics-api
artifact_total: 85
asyncapis:
- description: ''
  name: Foxglove Technologies Webhooks
  slug: foxglove-technologies-webhooks
common:
- group: other
  href: https://artifacts.apis.io/foxglove-technologies/overlays/foxglove-technologies-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/foxglove-technologies-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/foxglove-technologies/packages/foxglove-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/foxglove-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/foxglove-technologies/packages/foxglove-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/foxglove-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/foxglove-technologies/cli/foxglove-technologies-cli.yml
  title: ''
  type: CLI
  url: cli/foxglove-technologies-cli.yml
- group: design
  href: https://artifacts.apis.io/foxglove-technologies/components/foxglove-technologies-components.yml
  title: ''
  type: Components
  url: components/foxglove-technologies-components.yml
- group: agent
  href: https://artifacts.apis.io/foxglove-technologies/mcp/foxglove-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foxglove-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foxglove-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/foxglove-technologies/llms/foxglove-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxglove-technologies-llms.txt
- group: design
  href: https://artifacts.apis.io/foxglove-technologies/asyncapi/foxglove-technologies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/foxglove-technologies-webhooks.yml
- group: design
  href: https://artifacts.apis.io/foxglove-technologies/conventions/foxglove-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foxglove-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/foxglove-technologies/lifecycle/foxglove-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/foxglove-technologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/foxglove-technologies/conformance/foxglove-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxglove-technologies-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://foxglove.dev/security
- group: start
  href: https://artifacts.apis.io/foxglove-technologies/sandbox/foxglove-technologies-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/foxglove-technologies-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/foxglove-technologies/plans/foxglove-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foxglove-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/foxglove-technologies/rate-limits/foxglove-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foxglove-technologies-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/foxglove-technologies/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: other
  href: https://artifacts.apis.io/foxglove-technologies/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: other
  title: ''
  type: Download
  url: https://foxglove.dev/download
- group: agent
  href: https://artifacts.apis.io/foxglove-technologies/agentic-access/foxglove-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foxglove-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/foxglove-technologies/security/foxglove-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/foxglove-technologies-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/foxglove-technologies/security/foxglove-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxglove-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxglove.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.foxglove.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.foxglove.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.foxglove.dev/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.foxglove.dev/docs/getting-started-guide
- group: operate
  title: ''
  type: Support
  url: https://foxglove.dev/contact
- group: operate
  title: ''
  type: Community
  url: https://foxglove.dev/community
- group: company
  title: ''
  type: Blog
  url: https://foxglove.dev/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://foxglove.dev/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foxglove
- group: commercial
  title: ''
  type: Pricing
  url: https://foxglove.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.foxglove.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foxglove.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foxglove.dev/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.foxglove.dev/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.foxglove.dev/changelog
- group: operate
  href: https://artifacts.apis.io/foxglove-technologies/changelog/foxglove-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/foxglove-technologies-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/foxglove-technologies/terms/foxglove-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/foxglove-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/foxglove-technologies/privacy/foxglove-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foxglove-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/foxglove-technologies/compliance/foxglove-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/foxglove-technologies-compliance.yml
- group: other
  href: https://artifacts.apis.io/foxglove-technologies/eligibility/foxglove-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/foxglove-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/foxglove-technologies/ai-preferences/foxglove-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/foxglove-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/foxglove-technologies/data-license/foxglove-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/foxglove-technologies-data-license.yml
created: '2026-08-16'
description: Foxglove Technologies, Inc. (foxglove.dev) builds a multimodal data platform for robotics, autonomy and physical AI. Its products cover visualization and debugging of robot data (3D scenes, images, plots, logs, maps), cloud and self-hosted data infrastructure for recording ingest and retention, fleet and device management, and an agent layer that lets AI assistants inspect recordings. Foxglove publishes an OpenAPI 3.1 REST API at api.foxglove.dev/v1 for devices, recordings, sessions, events, event types, custom properties, sites, tokens, extensions and layouts; a webhook event surface; SDKs for Python, Rust, C++, C, Go and TypeScript; a Go CLI; and the open-source MCAP container format and Foxglove message schemas.
finops:
- has_sources: true
  method: derived
  name: Foxglove Technologies Finops
  primary_unit: subscription
  service_category: ''
  slug: foxglove-technologies-finops
  template: false
image: https://foxglove.dev/images/logo-icon-round.png
json_schemas:
- name: foxglove.ArrowPrimitive
  property_count: 6
  slug: foxglove-technologies-arrowprimitive
- name: foxglove.CameraCalibration
  property_count: 9
  slug: foxglove-technologies-cameracalibration
- name: foxglove.CircleAnnotation
  property_count: 7
  slug: foxglove-technologies-circleannotation
- name: foxglove.Color
  property_count: 4
  slug: foxglove-technologies-color
- name: foxglove.CompressedAudio
  property_count: 3
  slug: foxglove-technologies-compressedaudio
- name: foxglove.CompressedImage
  property_count: 4
  slug: foxglove-technologies-compressedimage
- name: foxglove.CompressedPointCloud
  property_count: 5
  slug: foxglove-technologies-compressedpointcloud
- name: foxglove.CompressedVideo
  property_count: 4
  slug: foxglove-technologies-compressedvideo
- name: foxglove.CubePrimitive
  property_count: 3
  slug: foxglove-technologies-cubeprimitive
- name: foxglove.CylinderPrimitive
  property_count: 5
  slug: foxglove-technologies-cylinderprimitive
- name: foxglove.Duration
  property_count: 2
  slug: foxglove-technologies-duration
- name: foxglove.Event
  property_count: 3
  slug: foxglove-technologies-event
- name: foxglove.FrameTransform
  property_count: 5
  slug: foxglove-technologies-frametransform
- name: foxglove.FrameTransforms
  property_count: 1
  slug: foxglove-technologies-frametransforms
- name: foxglove.GeoJSON
  property_count: 1
  slug: foxglove-technologies-geojson
- name: foxglove.Grid
  property_count: 9
  slug: foxglove-technologies-grid
- name: foxglove.ImageAnnotations
  property_count: 5
  slug: foxglove-technologies-imageannotations
- name: foxglove.JointState
  property_count: 5
  slug: foxglove-technologies-jointstate
- name: foxglove.JointStates
  property_count: 2
  slug: foxglove-technologies-jointstates
- name: foxglove.KeyValuePair
  property_count: 2
  slug: foxglove-technologies-keyvaluepair
- name: foxglove.LaserScan
  property_count: 7
  slug: foxglove-technologies-laserscan
- name: foxglove.LinePrimitive
  property_count: 8
  slug: foxglove-technologies-lineprimitive
- name: foxglove.LocationFix
  property_count: 11
  slug: foxglove-technologies-locationfix
- name: foxglove.LocationFixes
  property_count: 1
  slug: foxglove-technologies-locationfixes
- name: foxglove.Log
  property_count: 6
  slug: foxglove-technologies-log
- name: foxglove.ModelPrimitive
  property_count: 7
  slug: foxglove-technologies-modelprimitive
- name: foxglove.Odometry
  property_count: 9
  slug: foxglove-technologies-odometry
- name: foxglove.PackedElementField
  property_count: 3
  slug: foxglove-technologies-packedelementfield
- name: foxglove.Point2
  property_count: 2
  slug: foxglove-technologies-point2
- name: foxglove.Point3
  property_count: 3
  slug: foxglove-technologies-point3
- name: foxglove.Point3InFrame
  property_count: 3
  slug: foxglove-technologies-point3inframe
- name: foxglove.PointCloud
  property_count: 6
  slug: foxglove-technologies-pointcloud
- name: foxglove.PointsAnnotation
  property_count: 8
  slug: foxglove-technologies-pointsannotation
- name: foxglove.Pose
  property_count: 2
  slug: foxglove-technologies-pose
- name: foxglove.PoseInFrame
  property_count: 3
  slug: foxglove-technologies-poseinframe
- name: foxglove.PosesInFrame
  property_count: 3
  slug: foxglove-technologies-posesinframe
- name: foxglove.Quaternion
  property_count: 4
  slug: foxglove-technologies-quaternion
- name: foxglove.RawAudio
  property_count: 5
  slug: foxglove-technologies-rawaudio
- name: foxglove.RawImage
  property_count: 7
  slug: foxglove-technologies-rawimage
- name: foxglove.SceneEntity
  property_count: 14
  slug: foxglove-technologies-sceneentity
- name: foxglove.SceneEntityDeletion
  property_count: 3
  slug: foxglove-technologies-sceneentitydeletion
- name: foxglove.SceneUpdate
  property_count: 2
  slug: foxglove-technologies-sceneupdate
- name: foxglove.SpherePrimitive
  property_count: 3
  slug: foxglove-technologies-sphereprimitive
- name: foxglove.TextAnnotation
  property_count: 7
  slug: foxglove-technologies-textannotation
- name: foxglove.TextPrimitive
  property_count: 6
  slug: foxglove-technologies-textprimitive
- name: foxglove.Timestamp
  property_count: 2
  slug: foxglove-technologies-timestamp
- name: foxglove.TriangleListPrimitive
  property_count: 5
  slug: foxglove-technologies-trianglelistprimitive
- name: foxglove.Vector2
  property_count: 2
  slug: foxglove-technologies-vector2
- name: foxglove.Vector3
  property_count: 3
  slug: foxglove-technologies-vector3
- name: foxglove.VoxelGrid
  property_count: 11
  slug: foxglove-technologies-voxelgrid
layout: provider
mcp_servers:
- description: Foxglove Desktop can run a Model Context Protocol server so external agents (Claude Code, Cursor, Claude Desktop and other MCP clients) can see and control the running app. It is desktop-only — the we
  name: Foxglove Technologies MCP Server
  slug: foxglove
modified: '2026-08-16'
name: Foxglove Technologies
nav: Providers
network: true
overview: 'Foxglove Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Coverage API, Custom Properties API, Device Tokens API, and 17 more. Tagged areas include Robotics, Observability, Visualization, Data Platform, and Physical AI.


  The Foxglove Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Foxglove Technologies'' developer surface includes CLI, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 38 more developer resources.'
plans:
- name: Foxglove Technologies Plans Pricing
  plan_count: 4
  slug: foxglove-technologies-plans-pricing
- name: Foxglove Technologies Price Estimates
  plan_count: 0
  slug: foxglove-technologies-price-estimates
random_paper: 3
rate_limits:
- limit_count: 0
  name: Foxglove Technologies Rate Limits
  slug: foxglove-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Foxglove Technologies API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 11
  slug: foxglove-technologies-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.81
  coverage:
    artifact_dirs: 44
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 57.7
    developer_ergonomics: 80.8
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/foxglove-technologies/foxglove-technologies-2026-08-17T080933.png
security:
- kind: authentication
  name: Foxglove Technologies Authentication
  slug: foxglove-technologies-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Foxglove Technologies Domain Security
  slug: foxglove-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Foxglove Technologies Trust Center
  slug: foxglove-technologies-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: Annotate Foxglove data with typed events
  slug: foxglove-technologies-annotate-data-with-events
  url: https://artifacts.apis.io/foxglove-technologies/skills/foxglove-technologies-annotate-data-with-events.md
- name: Consume Foxglove webhooks safely
  slug: foxglove-technologies-consume-webhooks-safely
  url: https://artifacts.apis.io/foxglove-technologies/skills/foxglove-technologies-consume-webhooks-safely.md
- name: Onboard a Foxglove device and issue its tokens
  slug: foxglove-technologies-onboard-a-device-and-issue-tokens
  url: https://artifacts.apis.io/foxglove-technologies/skills/foxglove-technologies-onboard-a-device-and-issue-tokens.md
- name: Upload and track a Foxglove recording
  slug: foxglove-technologies-upload-and-track-a-recording
  url: https://artifacts.apis.io/foxglove-technologies/skills/foxglove-technologies-upload-and-track-a-recording.md
slug: foxglove-technologies
tags:
- Robotics
- Observability
- Visualization
- Data Platform
- Physical AI
- Autonomy
- Fleet Management
- Developer Tools
- MCAP
- ROS
website: https://foxglove.dev
---
