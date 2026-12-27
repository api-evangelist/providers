---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Actions API from Pypestream — 2 operation(s) for actions.
  name: Pypestream Actions API
  phrasing_intents:
  - id: actions_list
    intent: List actions in a dataset
    question: What user behaviors are defined as actions in my dataset?
  - id: actions_retrieve
    intent: Get one action from a dataset
    question: How do I look up a single action by its ID?
  phrasing_ops: 2
  slug: pypestream-actions-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: Advanced SDK features
  name: Pypestream Advanced API
  phrasing_intents:
  - id: registerForEvents
    intent: Register custom event listeners
    question: How do I listen for my own custom events in the chat widget?
  phrasing_ops: 1
  slug: pypestream-advanced-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: The Agent API from Pypestream — 2 operation(s) for agent.
  name: Pypestream Agent API
  phrasing_intents:
  - id: getSingleAgentByAgentId
    intent: Get one agent's report
    question: How do I report on a single agent's activity over a date range?
  - id: getMultiAgent
    intent: Report on many agents
    question: Can I report on several agents' activity in a single 24-hour window?
  phrasing_ops: 2
  slug: pypestream-agent-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Annotations API from Pypestream — 2 operation(s) for annotations.
  name: Pypestream Annotations API
  phrasing_intents:
  - id: annotations_list
    intent: List annotations on a dataset
    question: What notes or comments have been attached to events on a dataset's charts?
  - id: annotations_retrieve
    intent: Get one annotation on a dataset
    question: Can I read a single annotation on a dataset by its ID?
  phrasing_ops: 2
  slug: pypestream-annotations-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Batch Exports API from Pypestream — 7 operation(s) for batch exports.
  name: Pypestream Batch Exports API
  phrasing_intents:
  - id: batch_exports_list
    intent: List batch exports for a dataset
    question: Which batch exports are configured for my dataset?
  - id: batch_exports_create
    intent: Create a batch export
    question: How do I export my dataset to S3 or Snowflake on a schedule?
  - id: batch_exports_runs_list
    intent: List runs of a batch export
    question: Did my batch export runs succeed in the past?
  - id: batch_exports_runs_retrieve
    intent: Get one batch export run
    question: What happened in a specific batch export run?
  - id: batch_exports_retrieve
    intent: Get a batch export configuration
    question: What destination and interval is a batch export configured with?
  - id: batch_exports_update
    intent: Replace a batch export configuration
    question: How do I fully replace a batch export's settings?
  - id: batch_exports_partial_update
    intent: Change fields of a batch export
    question: Can I pause a batch export without resending its full settings?
  - id: batch_exports_destroy
    intent: Delete a batch export
    question: How do I permanently remove a batch export?
  phrasing_ops: 11
  slug: pypestream-batch-exports-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Cohorts API from Pypestream — 3 operation(s) for cohorts.
  name: Pypestream Cohorts API
  phrasing_intents:
  - id: cohorts_list
    intent: List cohorts in a dataset
    question: What cohorts have been defined in my dataset?
  - id: cohorts_retrieve
    intent: Get a cohort
    question: How do I see the definition of one cohort?
  - id: cohorts_persons_retrieve
    intent: List people in a cohort
    question: Who are the people in a cohort?
  phrasing_ops: 3
  slug: pypestream-cohorts-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: SDK configuration methods
  name: Pypestream Configuration API
  phrasing_intents:
  - id: config
    intent: Configure the chat SDK before booting
    question: How do I set up the chat widget before calling boot?
  - id: updatePypestreamConfig
    intent: Change the chat configuration after boot
    question: Can I change the chat display mode after the iframe is mounted?
  phrasing_ops: 2
  slug: pypestream-configuration-api
- baseURL: http://middleware.pypestream.com
  baseurl_source: contract
  description: Use the Conversation API after the escalate request
  name: Pypestream Conversations API
  phrasing_intents:
  - id: sendEnd
    intent: End a chat conversation
    question: How do I end a contact center chat conversation?
  - id: conversationHistory
    intent: Get a chat's history (v2)
    question: Can I read the full history of a contact center chat?
  - id: sendMessage
    intent: Send a message to a chat
    question: How do I send a message to an end-user in a chat?
  - id: getMetadata
    intent: Get a chat's metadata
    question: What metadata is stored on a contact center chat?
  - id: updateMetadata
    intent: Update a chat's metadata
    question: Can I update the metadata stored on a chat?
  - id: sendTypingIndicator
    intent: Send a typing status
    question: How do I show a user is typing in a chat?
  - id: getContactCenterV1ConversationsByConversationIdHistory
    intent: Get a chat's history (v1)
    question: Can I read the older v1 chat history endpoint?
  phrasing_ops: 7
  slug: pypestream-conversations-api-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Dashboards API from Pypestream — 2 operation(s) for dashboards.
  name: Pypestream Dashboards API
  phrasing_intents:
  - id: dashboards_list
    intent: List dashboards in a dataset
    question: Which dashboards are available in my analytics dataset?
  - id: dashboards_retrieve
    intent: Get one dashboard from a dataset
    question: How do I view a single dashboard in my dataset?
  phrasing_ops: 2
  slug: pypestream-dashboards-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Datasets API from Pypestream — 2 operation(s) for datasets.
  name: Pypestream Datasets API
  phrasing_intents:
  - id: list
    intent: List analytics datasets
    question: Which analytics datasets do I have access to?
  - id: retrieve
    intent: Get an analytics dataset
    question: How do I look up one analytics dataset by ID?
  phrasing_ops: 2
  slug: pypestream-datasets-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: Control chat visibility
  name: Pypestream Display Control API
  phrasing_intents:
  - id: show
    intent: Show the inline chat interface
    question: How do I make the inline chat pop up on my site?
  - id: hide
    intent: Hide the inline chat interface
    question: How do I hide the chat interface on my site?
  - id: toggle
    intent: Toggle the inline chat visibility
    question: Can I switch the chat interface on and off with one call?
  - id: isVisible
    intent: Check whether the chat is visible
    question: Is the chat interface currently visible?
  phrasing_ops: 4
  slug: pypestream-display-control-api
- baseURL: https://engagement-api.pypestream.com
  baseurl_source: contract
  description: API to be consumed by the 3rd party apps.
  name: Pypestream Endpoints API
  phrasing_intents:
  - id: anonymous_session
    intent: Create an anonymous user session
    question: How do I create a user session before starting a chat?
  - id: start
    intent: Start a chat engagement
    question: How do I start a chat once the user session is created?
  - id: message
    intent: Send a message in a chat
    question: How do I send a text message to a chat?
  - id: ping
    intent: Keep a chat connection alive
    question: How do I keep a chat connection alive?
  - id: type
    intent: Send a typing indicator
    question: How do I tell the chat partner I'm typing?
  - id: snapshot
    intent: Generate a chat snapshot
    question: How do I get a snapshot of a chat's conversation history?
  - id: end
    intent: End a chat engagement
    question: How do I end a chat engagement?
  phrasing_ops: 7
  slug: pypestream-endpoints-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Event Definitions API from Pypestream — 2 operation(s) for event definitions.
  name: Pypestream Event Definitions API
  phrasing_intents:
  - id: event_definitions_list
    intent: List event definitions in a dataset
    question: What events are defined for a dataset?
  - id: event_definitions_retrieve
    intent: Get one event definition
    question: How do I look up a single event definition by ID?
  phrasing_ops: 2
  slug: pypestream-event-definitions-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: Register event callbacks
  name: Pypestream Event Handlers API
  phrasing_intents:
  - id: onShow
    intent: Run code when the chat opens
    question: How do I run a function every time the chat interface is shown?
  - id: onHide
    intent: Run code when the chat closes
    question: How do I know when the chat interface is hidden?
  - id: onChatEnd
    intent: Run code when a chat session ends
    question: How do I run a function when a chat session ends?
  - id: onChatRestart
    intent: Run code when a chat is restarted
    question: How do I detect when a visitor restarts the chat?
  - id: onSetupComplete
    intent: Run code after the chat is set up
    question: How do I know when the chat setup is finished?
  - id: onFirstMessage
    intent: Run code when the first message arrives
    question: How do I run a function the first time the chat receives a message?
  - id: onMount
    intent: Run code when the chat iframe is mounted
    question: How do I run a function once the chat iframe is mounted in the DOM?
  phrasing_ops: 7
  slug: pypestream-event-handlers-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Events API from Pypestream — 2 operation(s) for events.
  name: Pypestream Events API
  phrasing_intents:
  - id: events_list
    intent: List events in a dataset
    question: What actions have users taken in a dataset?
  - id: events_retrieve
    intent: Get one event from a dataset
    question: How do I look up a single event by ID?
  phrasing_ops: 2
  slug: pypestream-events-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Insights API from Pypestream — 7 operation(s) for insights.
  name: Pypestream Insights API
  phrasing_intents:
  - id: insights_list
    intent: List insights in a dataset
    question: What insights are defined in a dataset?
  - id: insights_retrieve
    intent: Get a specific insight
    question: How do I fetch one insight by its ID?
  - id: insights_funnel_retrieve
    intent: Get a funnel insight
    question: How do I see the funnel insight for a dataset?
  - id: insights_path_retrieve
    intent: Get a path insight
    question: How do I see the user path insight?
  - id: insights_retention_retrieve
    intent: Get a retention insight
    question: How do I see the retention insight?
  - id: insights_trend_retrieve
    intent: Get a trend insight
    question: How do I see the trend insight?
  - id: getInsights
    intent: Get insights for a time period
    question: How do I get insights for a specific time period?
  phrasing_ops: 7
  slug: pypestream-insights-api
- baseURL: http://middleware.pypestream.com
  baseurl_source: contract
  description: (NEW) Enhanced version of the previous Settings API
  name: Pypestream Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are configured in my contact center?
  - id: createIntegration
    intent: Create an integration
    question: How do I add a new integration with a callback URL?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I remove an integration?
  - id: getIntegration
    intent: Get an integration
    question: What fields are configured on one integration?
  - id: patchIntegration
    intent: Patch an integration
    question: Can I change just the callback URL of an integration?
  - id: updateIntegration
    intent: Replace an integration
    question: How do I overwrite an integration's fields and callback URL?
  phrasing_ops: 6
  slug: pypestream-integrations-api-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The KPIs API from Pypestream — 2 operation(s) for kpis.
  name: Pypestream KP Is API
  phrasing_intents:
  - id: kpis_list
    intent: List KPIs in a dataset
    question: What KPIs are available in a dataset?
  - id: kpis_retrieve
    intent: Get one KPI from a dataset
    question: How do I fetch a single KPI by its ID?
  phrasing_ops: 2
  slug: pypestream-kpis-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: SDK lifecycle management
  name: Pypestream Lifecycle API
  phrasing_intents:
  - id: boot
    intent: Initialize and start the chat interface
    question: How do I start the chat widget in my web app?
  - id: shutdown
    intent: Shut down and remove the chat interface
    question: How do I close the chat widget and remove it from the page?
  - id: restartChat
    intent: Restart the current chat session
    question: How do I clear the current conversation and start a new chat session?
  phrasing_ops: 3
  slug: pypestream-lifecycle-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: The Metadata API from Pypestream — 2 operation(s) for metadata.
  name: Pypestream Metadata API
  phrasing_intents:
  - id: getSingleChatByChatId
    intent: Get one chat session's metadata
    question: Can I fetch the metadata for a single chat session by its session ID?
  - id: getMultiChat
    intent: List multiple chat sessions in a time window
    question: Can I pull metadata for several conversations that happened within a time window?
  phrasing_ops: 2
  slug: pypestream-metadata-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Organization API from Pypestream — 2 operation(s) for organization.
  name: Pypestream Organization API
  phrasing_intents:
  - id: organization_list
    intent: List organizations
    question: Which organizations exist in my Pypestream account?
  - id: organization_retrieve
    intent: Get an organization
    question: What are the details of one organization?
  phrasing_ops: 2
  slug: pypestream-organization-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Persons API from Pypestream — 2 operation(s) for persons.
  name: Pypestream Persons API
  phrasing_intents:
  - id: persons_list
    intent: List people tracked in a dataset
    question: Who are the people tracked in my Analytics dataset?
  - id: persons_retrieve
    intent: Get a tracked person's profile
    question: What properties and event history does one tracked person have?
  phrasing_ops: 2
  slug: pypestream-persons-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Projects API from Pypestream — 2 operation(s) for projects.
  name: Pypestream Projects API
  phrasing_intents:
  - id: list_2
    intent: List analytics projects
    question: Which analytics projects exist in my organization?
  - id: retrieve_2
    intent: Get an analytics project
    question: What are the details of one analytics project?
  phrasing_ops: 2
  slug: pypestream-projects-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Property Definitions API from Pypestream — 2 operation(s) for property definitions.
  name: Pypestream Property Definitions API
  phrasing_intents:
  - id: property_definitions_retrieve
    intent: List property definitions for a dataset
    question: What data types and usage frequency are tracked for each property in a dataset?
  - id: property_definitions_retrieve_2
    intent: Get one property definition
    question: How do I look up a single property definition by ID?
  phrasing_ops: 2
  slug: pypestream-property-definitions-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: (DEPRECATED) Please use the new Integrations API
  name: Pypestream Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get the contact center integration settings
    question: What callback URL and token are configured for my contact center integration?
  - id: setSettings
    intent: Configure the contact center integration
    question: How do I set the callback URL and token for my contact center integration?
  phrasing_ops: 2
  slug: pypestream-settings-api-api
- baseURL: http://middleware.pypestream.com
  baseurl_source: contract
  description: The Settings API from Pypestream — 1 operation(s) for settings.
  name: Pypestream Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get contact center settings
    question: What callback URL and token are configured for my contact center?
  - id: setSettings
    intent: Configure contact center settings
    question: How do I set the callback URL and token for my contact center?
  phrasing_ops: 2
  slug: pypestream-settings-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: The Transcript API from Pypestream — 2 operation(s) for transcript.
  name: Pypestream Transcript API
  phrasing_intents:
  - id: getSingleChatTranscriptByChatId
    intent: Get one chat transcript by session ID
    question: How do I get the transcript of a single chat session?
  - id: getMultiChatTranscript
    intent: Get transcripts for several chats in a time window
    question: How do I pull transcripts from many chats that happened within a time frame?
  phrasing_ops: 2
  slug: pypestream-transcript-api
artifact_total: 42
asyncapis:
- description: ''
  name: Pypestream Contact Center Webhooks
  slug: pypestream-contact-center-webhooks
- description: Bidirectional event stream backing the Pypestream Engagement API. The client creates an anonymous user, opens a WebSocket, joins the chat channel `chat:{CHAT_ID}`, starts the engagement over REST, and
  name: Pypestream Engagement API WebSocket
  slug: pypestream-engagement-api-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/pypestream/capabilities/pypestream-capability-edges.yml
  title: Pypestream Business Capability Map
  type: CapabilityMap
  url: capabilities/pypestream-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-reporting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-reporting-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-contact-center-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-contact-center-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-middleware-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-middleware-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-engagement-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-engagement-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-analytics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-analytics-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.pypestream.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pypestream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pypestream.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pypestream.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.pypestream.com/reference/overview
- group: auth
  href: https://artifacts.apis.io/pypestream/authentication/pypestream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pypestream-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://support.pypestream.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pypestream.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pypestream
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pypestream.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pypestream.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://platform.pypestream.com/
- group: agent
  href: https://artifacts.apis.io/pypestream/llms/pypestream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pypestream-llms.txt
- group: agent
  href: https://artifacts.apis.io/pypestream/mcp/pypestream-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pypestream-mcp.yml
- group: build
  href: https://artifacts.apis.io/pypestream/mcp/pypestream-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pypestream-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/pypestream/packages/pypestream-packages.yml
  title: ''
  type: Packages
  url: packages/pypestream-packages.yml
- group: build
  href: https://artifacts.apis.io/pypestream/packages/pypestream-packages.yml
  title: ''
  type: SDKs
  url: packages/pypestream-packages.yml
- group: design
  href: https://artifacts.apis.io/pypestream/components/pypestream-components.yml
  title: ''
  type: Components
  url: components/pypestream-components.yml
- group: agent
  href: https://artifacts.apis.io/pypestream/well-known/pypestream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pypestream-well-known.yml
- group: design
  href: https://artifacts.apis.io/pypestream/conformance/pypestream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pypestream-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pypestream/security/pypestream-trust-center.yml
  title: ''
  type: Compliance
  url: security/pypestream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pypestream/security/pypestream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pypestream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pypestream/security/pypestream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pypestream-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pypestream/errors/pypestream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pypestream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pypestream/lifecycle/pypestream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pypestream-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pypestream/conventions/pypestream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pypestream-conventions.yml
- group: start
  href: https://artifacts.apis.io/pypestream/sandbox/pypestream-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pypestream-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pypestream/data-model/pypestream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pypestream-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pypestream/rate-limits/pypestream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pypestream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pypestream/plans/pypestream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pypestream-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pypestream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pypestream/privacy/pypestream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pypestream-privacy-policy.yml
created: '2026-08-26'
description: Pypestream is a New York based enterprise conversational and agentic AI company, founded in 2015, whose platform deploys voice and chat AI agents ("Pypes" and microapps) into Fortune 500 contact centers across insurance, health insurance, telecom and travel. Pypestream publishes a self-serve developer portal at developers.pypestream.com carrying six distinct OpenAPI-described surfaces -- a Reporting API for conversation and agent data, a Contact Center API and Middleware API for live agent escalation, an Engagement API with a Phoenix Channels WebSocket event stream for embedding chat in any channel, an Analytics API for product analytics and warehouse batch exports, and an OpenAPI-documented client-side JavaScript SDK for embedding the chat widget.
finops:
- has_sources: true
  method: derived
  name: Pypestream Finops
  primary_unit: ''
  service_category: ''
  slug: pypestream-finops
  template: true
image: https://www.pypestream.ai/pypestream-logo-black.webp
layout: provider
mcp_servers:
- description: Remote MCP server at developers.pypestream.com.
  name: Pypestream Documentation MCP Server
  slug: pypestream-documentation-mcp-server
modified: '2026-08-26'
name: Pypestream
nav: Providers
network: true
overview: 'Pypestream publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Actions API, Advanced API, Agent API, and 24 more. Tagged areas include Company, Conversational AI, AI Agents, Contact Center, and Customer Service.


  The Pypestream catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Pypestream''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: Pypestream Plans Pricing
  plan_count: 0
  slug: pypestream-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Pypestream Rate Limits
  slug: pypestream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Pypestream API Rules
  rule_count: 55
  severity_counts:
    error: 37
    hint: 0
    info: 7
    warn: 11
  slug: pypestream-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 17.9
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.63
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 96.3
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pypestream/pypestream-2026-09-02T152407.png
security:
- kind: authentication
  name: Pypestream Authentication
  slug: pypestream-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Pypestream Domain Security
  slug: pypestream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pypestream Vulnerability Disclosure
  slug: pypestream-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Pypestream Trust Center
  slug: pypestream-trust-center
  summary_line: read_from_source, claims, note
skill_count: 4
skills:
- name: pypestream-embed-and-run-a-chat
  slug: pypestream-embed-and-run-a-chat
  url: https://artifacts.apis.io/pypestream/skills/pypestream-embed-and-run-a-chat.md
- name: pypestream-escalate-to-a-live-agent
  slug: pypestream-escalate-to-a-live-agent
  url: https://artifacts.apis.io/pypestream/skills/pypestream-escalate-to-a-live-agent.md
- name: pypestream-export-analytics-to-a-warehouse
  slug: pypestream-export-analytics-to-a-warehouse
  url: https://artifacts.apis.io/pypestream/skills/pypestream-export-analytics-to-a-warehouse.md
- name: pypestream-pull-conversation-and-agent-reporting
  slug: pypestream-pull-conversation-and-agent-reporting
  url: https://artifacts.apis.io/pypestream/skills/pypestream-pull-conversation-and-agent-reporting.md
slug: pypestream
tags:
- Company
- Conversational AI
- AI Agents
- Contact Center
- Customer Service
- Customer Engagement
- Chatbots
- Voice AI
- Messaging
- Analytics
- Enterprise Software
- Real-Time
website: https://www.pypestream.ai/
---
