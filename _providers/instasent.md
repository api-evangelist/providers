---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Instasent Agentic Access
  operation_count: 113
  slug: instasent-agentic-access
  summary_line: 113 operations · 32 acting
api_count: 4
apis:
- baseURL: https://api.instasent.com
  baseurl_source: declared
  description: Account related operations
  name: Instasent Account API
  phrasing_intents:
  - id: account-balance
    intent: Get my organization's account balance
    question: How much money is in my organization's Instasent account?
  phrasing_ops: 1
  slug: instasent-account-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Curated Analytics & Reporting endpoints. A small, bounded, strongly-typed reporting surface over the same engines that power the dashboard. Reports come in two shapes — **values** (aggregate totals ov
  name: Instasent Analytics API
  phrasing_intents:
  - id: getProjectByProjectAnalyticsOverview
    intent: Get a project's performance summary
    question: How has my project performed overall in the last month?
  - id: getProjectByProjectAnalyticsOverviewSeries
    intent: Get a project's performance over time
    question: How has my project's performance trended day by day?
  - id: getProjectByProjectAnalyticsCampaignByCampaign
    intent: Get a campaign's lifetime performance
    question: What are the lifetime totals for a campaign?
  - id: getProjectByProjectAnalyticsCampaignByCampaignSeries
    intent: Get a campaign's performance over time
    question: How did a campaign perform each day?
  - id: postProjectByProjectAnalyticsCampaignCompare
    intent: Compare several campaigns
    question: Which of several campaigns performed best?
  - id: getProjectByProjectAnalyticsAutomationByAutomation
    intent: Get an automation's performance
    question: What are the totals for an automation?
  - id: getProjectByProjectAnalyticsAutomationByAutomationSeries
    intent: Get an automation's performance over time
    question: How has an automation performed each day?
  - id: getProjectByProjectAnalyticsFlowByFlowSeries
    intent: Get time-series stats for a flow
    question: How has a single flow performed over time in Instasent?
  phrasing_ops: 11
  slug: instasent-analytics-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: 'What has broken, or is about to, for a project and the organization behind it. The counterpart of readiness: readiness answers what is left to configure, this answers what is wrong. One fact has one o'
  name: Instasent Attention API
  phrasing_intents:
  - id: getProjectByProjectAttention
    intent: See what needs attention in a project
    question: What has broken or is about to break in my project?
  - id: getProjectRecommendations
    intent: See what to do next in a project
    question: What should I do next in my project?
  phrasing_ops: 2
  slug: instasent-attention-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Audience contact management, search, and filtering endpoints
  name: Instasent Audience API
  phrasing_intents:
  - id: getProjectByProjectAudienceOverview
    intent: See how many contacts a project can reach
    question: How many people in my project would actually receive a message?
  - id: getProjectByProjectAudienceContext
    intent: Get a snapshot of a project's audience
    question: What does my project's audience currently hold?
  - id: getProjectByProjectAudienceUserByUserId
    intent: Look up an audience contact by user ID
    question: Can I find a contact in my audience by email or phone?
  - id: getProjectByProjectAudienceSearchPhoneByUserPhone
    intent: Search audience contacts by phone number
    question: How do I find audience contacts matching a phone number?
  - id: getProjectByProjectAudienceSearchEmailByUserEmail
    intent: Find an audience contact by email
    question: How do I look up a contact in my audience by email address?
  - id: getProjectByProjectAudienceByAudienceId
    intent: Get an audience contact by ID
    question: How do I fetch a single audience contact by its internal ID?
  - id: getProjectByProjectAudienceByAudienceIdEvents
    intent: List recent events for an audience contact
    question: What are the latest events for a specific audience contact?
  - id: postProjectByProjectAudienceSearch
    intent: Search audience contacts with a filter
    question: How do I search my audience contacts with a query filter?
  phrasing_ops: 20
  slug: instasent-audience-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Automation management endpoints for viewing automation details
  name: Instasent Automation API
  phrasing_intents:
  - id: getProjectByProjectAutomation
    intent: List automations for a project
    question: Which automation workflows are set up in my Instasent project?
  - id: getProjectByProjectAutomationById
    intent: View one automation
    question: How do I see the details of a single automation?
  phrasing_ops: 2
  slug: instasent-automation-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Campaign management endpoints for viewing campaign details
  name: Instasent Campaign API
  phrasing_intents:
  - id: getProjectByProjectCampaign
    intent: List campaigns in a project
    question: What campaigns have been run within a project?
  - id: postProjectByProjectCampaign
    intent: Create a campaign draft
    question: How do I draft a campaign without sending it?
  - id: getProjectByProjectCampaignSummary
    intent: Summarize a project's campaign activity
    question: How many campaigns has a project sent in the last 30 and 90 days?
  - id: getProjectByProjectCampaignById
    intent: View a campaign
    question: What are the details of one campaign?
  - id: deleteProjectByProjectCampaignById
    intent: Delete a campaign
    question: How do I permanently delete a campaign?
  - id: patchProjectByProjectCampaignByIdEstimate
    intent: Estimate a campaign's cost and reach
    question: How many contacts would a campaign reach and what would it cost?
  phrasing_ops: 6
  slug: instasent-campaign-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: The contacts API from Instasent — 2 operation(s) for contacts.
  name: Instasent Contacts API
  phrasing_intents:
  - id: postStreamContacts
    intent: Create or update contacts
    question: How do I load a batch of contacts into my Instasent project?
  - id: deleteStreamContactsByUserId
    intent: Delete a contact
    question: How do I permanently remove a contact from my audience?
  phrasing_ops: 2
  slug: instasent-contacts-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Data source management endpoints for creating and managing data sources
  name: Instasent Datasource API
  phrasing_intents:
  - id: getProjectByProjectDatasource
    intent: List a project's data sources
    question: Which data sources feed a particular Instasent project?
  - id: postProjectByProjectDatasource
    intent: Create an API data source
    question: How do I create an API data source to ingest contacts and events?
  - id: getProjectByProjectDatasourceById
    intent: View a project data source
    question: What are the details of a specific data source?
  phrasing_ops: 3
  slug: instasent-datasource-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: The events API from Instasent — 1 operation(s) for events.
  name: Instasent Events API
  phrasing_intents:
  - id: postStreamEvents
    intent: Record a past, present or future event for a contact
    question: How do I log a past event for a contact?
  phrasing_ops: 1
  slug: instasent-events-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: 'Flow discovery endpoints (read-only): list flows and their versions to find the ids the flow analytics endpoints take. Flows are built and managed in the dashboard; this surface exists so analytics co'
  name: Instasent Flow API
  phrasing_intents:
  - id: getProjectByProjectFlow
    intent: List a project's flows
    question: Which automation flows exist in my project?
  - id: postProjectByProjectFlow
    intent: Create a flow draft
    question: How do I create a new automation flow without sending anything yet?
  - id: getProjectByProjectFlowTemplates
    intent: List a project's flow templates
    question: What ready-made automation templates are available for my project?
  - id: getProjectByProjectFlowById
    intent: View a flow
    question: What are the details of a specific flow in my project?
  - id: getProjectByProjectFlowByIdVersions
    intent: List a flow's versions
    question: Which versions of a flow exist, newest first?
  - id: getProjectByProjectFlowByIdDraft
    intent: View a flow's draft
    question: What does the draft of a flow look like before it's published?
  - id: putProjectByProjectFlowByIdDraft
    intent: Replace a flow's draft
    question: How do I overwrite a flow's draft with a new graph?
  - id: postProjectByProjectFlowByIdDraftValidate
    intent: Validate a flow draft
    question: Can I check a flow draft for errors without saving it?
  phrasing_ops: 8
  slug: instasent-flow-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: General API endpoints for authentication and organization information
  name: Instasent General API
  phrasing_intents:
  - id: getRoot
    intent: Get organization info and list projects
    question: Which projects does my API token have access to?
  phrasing_ops: 1
  slug: instasent-general-api
- baseURL: https://api.instasent.com
  baseurl_source: declared
  description: Lookup related operations
  name: Instasent Lookup API
  phrasing_intents:
  - id: lookup-list
    intent: List phone number lookups
    question: Which phone number lookups have I run?
  - id: lookup-create
    intent: Look up a phone number
    question: How do I look up a phone number to see its carrier and country?
  - id: lookup-view
    intent: Get a phone number lookup
    question: What carrier and country did a lookup return for a number?
  - id: lookup-price-country
    intent: Get lookup prices by country
    question: How much does a phone number lookup cost in each country?
  phrasing_ops: 4
  slug: instasent-lookup-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: 'OAuth 2.1 endpoints — Dynamic Client Registration, the token endpoint, and the discovery metadata that lets a client find them. They exist so a third-party application (or an MCP client) can obtain a '
  name: Instasent OAuth API
  phrasing_intents:
  - id: postOauthRegister
    intent: Register a public OAuth client
    question: How do I register a public OAuth client for my app without a client secret?
  - id: getOauthAuthorize
    intent: Start the OAuth authorization flow
    question: How do I send a user to the consent screen to authorize my app?
  - id: postOauthToken
    intent: Exchange an authorization code or refresh a token
    question: How do I exchange an authorization code for an access token?
  - id: getWellKnownOauthProtectedResource
    intent: Get protected resource metadata
    question: Which authorization server protects this API and what permissions does it use?
  - id: getWellKnownOauthAuthorizationServer
    intent: Get the authorization server metadata
    question: Where are the authorization, token and registration endpoints for the OAuth flow?
  - id: getWellKnownOpenidConfiguration
    intent: Get OpenID Connect discovery metadata
    question: Is there an OpenID Connect discovery document at the well-known path?
  phrasing_ops: 6
  slug: instasent-oauth-api
- baseURL: https://api.instasent.com
  baseurl_source: declared
  description: Price related operations
  name: Instasent Price API
  phrasing_intents:
  - id: sms-price-country
    intent: Get SMS prices by country
    question: How much does sending an SMS cost in each country?
  - id: lookup-price-country
    intent: Get lookup prices by country
    question: How much does a phone number lookup cost in each country?
  phrasing_ops: 2
  slug: instasent-price-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Project management and configuration endpoints
  name: Instasent Project API
  phrasing_intents:
  - id: getProjectByProject
    intent: Get a project's details
    question: What type and status is a particular project?
  - id: getProjectByProjectSpecsAttributes
    intent: List a project's contact attributes
    question: Which attributes can I set on contacts in a project?
  - id: getProjectByProjectSpecsEvents
    intent: List a project's event types
    question: Which event types can I send to a project?
  - id: getProjectByProjectSpecsEventsByEventType
    intent: Get the parameters for an event type
    question: What parameters does a specific event type expect?
  phrasing_ops: 4
  slug: instasent-project-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: RCS sender (agent) management endpoints
  name: Instasent Rcs Sender API
  phrasing_intents:
  - id: getProjectByProjectChannelRcsSender
    intent: List RCS senders in a project
    question: Which RCS senders are set up in my RCS project?
  - id: postProjectByProjectChannelRcsSender
    intent: Create an RCS sender
    question: How do I add an RCS sender to my RCS project?
  phrasing_ops: 2
  slug: instasent-rcs-sender-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Setup readiness endpoints — "what's left to configure" and "what needs attention" for a project or one of its channels, plus the real per-country send capability. Always recomputed from current data (
  name: Instasent Readiness API
  phrasing_intents:
  - id: getProjectByProjectReadiness
    intent: Check a project's setup readiness
    question: What onboarding steps are still missing for my project home?
  - id: getProjectByProjectReadinessChannelByChannel
    intent: Check one channel's setup readiness
    question: What's left to configure for one channel of my project?
  phrasing_ops: 2
  slug: instasent-readiness-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: 'A country''s registration paperwork for one sender: sign a letter, allowlist a verifier, email an operator. Not the setup checklist, which is product configuration and lives under `readiness` — a proje'
  name: Instasent Registration API
  phrasing_intents:
  - id: getProjectByProjectChannelByChannelSenderByIdRegisterByCountryChecklist
    intent: Check a sender's registration progress per country
    question: What still needs doing for one sender's registration in a country?
  - id: getProjectByProjectChannelRegistrationProgress
    intent: See registration progress across a project
    question: Which countries have registration paperwork recorded for this project?
  phrasing_ops: 2
  slug: instasent-registration-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Segment management endpoints for creating and managing audience segments
  name: Instasent Segment API
  phrasing_intents:
  - id: getProjectByProjectSegment
    intent: List all segments in a project
    question: What segments exist for a project?
  - id: postProjectByProjectSegment
    intent: Save an audience segment
    question: How do I save a reusable audience filter as a segment?
  - id: getProjectByProjectSegmentDynamic
    intent: List a project's dynamic segments
    question: What dynamic segments does my project have?
  - id: getProjectByProjectSegmentUsage
    intent: Audit where segments are used
    question: Which segments are actually used in campaigns or automations?
  - id: getProjectByProjectSegmentByUid
    intent: View a segment
    question: What conditions does a specific segment use?
  phrasing_ops: 5
  slug: instasent-segment-api
- baseURL: https://api.instasent.com
  baseurl_source: declared
  description: Sms related operations
  name: Instasent Sms API
  phrasing_intents:
  - id: sms-list
    intent: List SMS messages sent recently
    question: Which SMS messages have I sent in the last 21 days?
  - id: sms-create
    intent: Send an SMS message
    question: How do I send a text message to a phone number?
  - id: sms-view
    intent: Get one SMS message
    question: What did a specific SMS say and how did it deliver?
  - id: sms-create-bulk
    intent: Send many SMS messages at once
    question: Can I send a batch of text messages in one call?
  - id: sms-metrics
    intent: Get SMS usage and cost metrics
    question: How many SMS messages have I sent and how much did it cost?
  - id: sms-price-country
    intent: Get SMS prices by country
    question: What does it cost to send an SMS to each country?
  - id: getProjectByProjectChannelSmsSmsById
    intent: Get a project SMS message by ID
    question: Can I fetch a single SMS message from a project by its ID?
  - id: getProjectByProjectChannelSmsSmsAudienceByAudienceId
    intent: List SMS messages sent to an audience contact
    question: Which SMS messages have I sent to a particular contact?
  phrasing_ops: 15
  slug: instasent-sms-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: SMS sender management endpoints
  name: Instasent Sms Sender API
  phrasing_intents:
  - id: getProjectByProjectChannelSmsSender
    intent: List SMS senders in a project
    question: Which sender names are set up for SMS in my project?
  - id: postProjectByProjectChannelSmsSender
    intent: Create an SMS sender
    question: How do I add a sender name for SMS messages in a project?
  phrasing_ops: 2
  slug: instasent-sms-sender-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: The specifications API from Instasent — 4 operation(s) for specifications.
  name: Instasent Specifications API
  phrasing_intents:
  - id: getStream
    intent: Get the ingest stream's details
    question: Which organization, project and data source does my ingest stream belong to?
  - id: getStreamSpecsAttributes
    intent: List contact attributes available for ingestion
    question: What contact attributes can I set when sending people to Instasent?
  - id: getStreamSpecsEvents
    intent: List event types available for ingestion
    question: Which event types can I track for contacts?
  - id: getStreamSpecsEventParametersByEventType
    intent: Get parameters for an event type
    question: What parameters does a given event type expect?
  phrasing_ops: 4
  slug: instasent-specifications-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Stream endpoints for ingesting contacts and events into data sources
  name: Instasent Stream API
  phrasing_intents:
  - id: getProjectByProjectDatasourceByDatasourceStream
    intent: View a datasource's active stream
    question: Which stream is currently active for a datasource?
  - id: getProjectByProjectDatasourceByDatasourceStreamSpecsBySpec
    intent: View stream specifications
    question: What attributes, events and event parameters does a datasource stream have?
  - id: getProjectByProjectDatasourceByDatasourceStreamSpecsBySpecByType
    intent: View stream specs filtered by type
    question: Can I see only the attributes or events of a certain type in a stream?
  - id: getProjectByProjectDatasourceByDatasourceStats
    intent: View datasource stream statistics
    question: How many contacts has a datasource stream processed?
  - id: getProjectByProjectDatasourceByDatasourceStreamContactsByUserId
    intent: Get a contact from a datasource stream
    question: Can I look up a single contact's profile from a datasource stream?
  - id: postProjectByProjectDatasourceByDatasourceStreamByAction
    intent: Push contacts or events to a datasource stream
    question: How do I send a batch of contacts or events into a datasource stream?
  - id: deleteProjectByProjectDatasourceByDatasourceStreamByActionByUserId
    intent: Delete a user from a datasource stream
    question: Can I remove a user from a datasource stream?
  phrasing_ops: 7
  slug: instasent-stream-api
- baseURL: https://api.instasent.com/v1
  baseurl_source: declared
  description: Other endpoints intendend for external services integration
  name: Instasent Third Party API
  phrasing_intents:
  - id: getProjectByProjectHybridAuth
    intent: Verify hybrid auth for a project
    question: How do I verify hybrid authentication for a project?
  phrasing_ops: 1
  slug: instasent-third-party-api
artifact_total: 62
common:
- group: other
  href: https://artifacts.apis.io/instasent/capabilities/instasent-capability-edges.yml
  title: Instasent Business Capability Map
  type: CapabilityMap
  url: capabilities/instasent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instasent/agentic-access/instasent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instasent-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/instasent/rate-limits/instasent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instasent-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/instasent/rules/instasent-rules.yml
  title: ''
  type: Spectral
  url: rules/instasent-rules.yml
- group: design
  href: https://artifacts.apis.io/instasent/json-ld/instasent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instasent-context.jsonld
- group: design
  href: https://artifacts.apis.io/instasent/vocabulary/instasent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instasent-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instasent/data-model/instasent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instasent-data-model.yml
- group: design
  href: https://artifacts.apis.io/instasent/errors/instasent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instasent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instasent/conformance/instasent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instasent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instasent/llms/instasent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instasent-llms.txt
- group: auth
  href: https://artifacts.apis.io/instasent/well-known/instasent-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instasent-help-security.txt
- group: agent
  href: https://artifacts.apis.io/instasent/well-known/instasent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instasent-well-known.yml
- group: other
  href: https://artifacts.apis.io/instasent/hosts/instasent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instasent-hosts.yml
- group: other
  href: https://artifacts.apis.io/instasent/vendors/instasent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instasent-vendors.yml
- group: build
  href: https://artifacts.apis.io/instasent/packages/instasent-packages.yml
  title: ''
  type: SDKs
  url: packages/instasent-packages.yml
- group: build
  href: https://artifacts.apis.io/instasent/packages/instasent-packages.yml
  title: ''
  type: Packages
  url: packages/instasent-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instasent.com/en/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.instasent.com/es/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instasent.com/en/legal/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.instasent.com\\\
- group: auth
  href: https://artifacts.apis.io/instasent/authentication/instasent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instasent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instasent/scopes/instasent-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/instasent-scopes.yml
- group: auth
  href: https://artifacts.apis.io/instasent/security/instasent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instasent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instasent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instasent.com/platform/en/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.instasent.com/platform-api/getting-started/choose-your-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.instasent.com/platform-api/getting-started/introduction/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instasent.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.instasent.com/en/blog/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.instasent.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instasent
- group: other
  title: ''
  type: Image
  url: https://www.instasent.com/favicon.ico
- group: commercial
  href: https://artifacts.apis.io/instasent/terms/instasent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instasent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instasent/privacy/instasent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instasent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instasent/eligibility/instasent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instasent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/instasent/data-license/instasent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instasent-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.instasent.com/.well-known/skills/index.json
created: '2026-10-28'
description: Instasent offers a cloud‑based messaging platform that enables businesses to send SMS, RCS and WhatsApp messages. It combines a customer data platform with AI agents that help create segments, draft campaigns and automate flows, while providing a robust API and extensive integrations for developers.
image: https://www.instasent.com/og/en/home.png
json_schemas:
- name: AnalyticsCompareResponse
  property_count: 1
  slug: instasent-analytics-compare-response
- name: Series report (grouped)
  property_count: 13
  slug: instasent-analytics-series-grouped-report
- name: Series report
  property_count: 10
  slug: instasent-analytics-series-report
- name: AnalyticsValuesResponse
  property_count: 1
  slug: instasent-analytics-values-response
- name: Attention report
  property_count: 4
  slug: instasent-attention-response
- name: AttributeSpec
  property_count: 21
  slug: instasent-attribute-spec
- name: AudienceContext
  property_count: 7
  slug: instasent-audience-context
- name: CampaignSummary
  property_count: 6
  slug: instasent-campaign-summary
- name: FlowTemplate
  property_count: 23
  slug: instasent-flow-template
- name: ListMetadata
  property_count: 4
  slug: instasent-list-metadata
- name: Authorization server metadata
  property_count: 9
  slug: instasent-oauth-authorization-server-metadata
- name: OAuth client registration request
  property_count: 5
  slug: instasent-oauth-client-registration-request
- name: OAuth client registration response
  property_count: 7
  slug: instasent-oauth-client-registration-response
- name: Protected resource metadata
  property_count: 4
  slug: instasent-oauth-protected-resource-metadata
- name: OAuth token request
  property_count: 6
  slug: instasent-oauth-token-request
- name: OAuth token response
  property_count: 5
  slug: instasent-oauth-token-response
- name: ReadinessReport
  property_count: 9
  slug: instasent-readiness-report
- name: Recommendation report
  property_count: 4
  slug: instasent-recommendation-response
- name: ResponseAutomationItem
  property_count: 0
  slug: instasent-response-automation-item
- name: ResponseCreateDetail
  property_count: 12
  slug: instasent-response-create-detail
- name: ResponseDatasourceItem
  property_count: 18
  slug: instasent-response-datasource-item
- name: ResponseLookupItem
  property_count: 16
  slug: instasent-response-lookup-item
- name: ResponseMetadata
  property_count: 3
  slug: instasent-response-metadata
- name: ResponseProjectItem
  property_count: 15
  slug: instasent-response-project-item
- name: ResponseRcsSenderItem
  property_count: 1
  slug: instasent-response-rcs-sender-item
- name: ResponseRegistrationChecklist
  property_count: 5
  slug: instasent-response-registration-checklist
- name: ResponseRegistrationProgressItem
  property_count: 9
  slug: instasent-response-registration-progress-item
- name: ResponseSegmentItem
  property_count: 2
  slug: instasent-response-segment-item
- name: ResponseSenderItem
  property_count: 1
  slug: instasent-response-sender-item
- name: ResponseSmsItem
  property_count: 23
  slug: instasent-response-sms-item
- name: SegmentUsage
  property_count: 2
  slug: instasent-segment-usage
jsonld:
- class_count: 102
  name: Instasent Context
  property_count: 386
  slug: instasent-context
layout: provider
modified: '2026-10-28'
name: Instasent
nav: Providers
network: true
overview: 'Instasent publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, Analytics API, Attention API, and 21 more. Tagged areas include Company, Messaging, SMS, RCS, and WhatsApp.


  The Instasent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Instasent''s developer surface includes support, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 30 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 3
  name: Instasent Rate Limits
  slug: instasent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Instasent API Rules
  rule_count: 18
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 8
  slug: instasent-rules
scopes:
- name: Instasent Scopes
  scope_count: 16
  slug: instasent-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 20.4
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.51
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.6
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 64.4
    discoverability: 89.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/instasent/instasent-2026-11-03T133853.png
security:
- kind: authentication
  name: Instasent Authentication
  slug: instasent-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Instasent Domain Security
  slug: instasent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instasent
tags:
- Company
- Messaging
- SMS
- RCS
- WhatsApp
- Artificial Intelligence
- Marketing
website: https://instasent.com/
---
