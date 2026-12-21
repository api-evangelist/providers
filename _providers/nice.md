---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 343
  human_in_the_loop: 10
  name: NiCE Agentic Access
  operation_count: 652
  slug: nice-agentic-access
  summary_line: 652 operations · 343 acting · 10 human-in-the-loop
api_count: 152
apis:
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Access Keys Management'
  name: NiCE Access Keys API
  slug: nice-accesskeys-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Agent Messages'
  name: NiCE Agent Messaging API
  slug: nice-agentmessaging-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Agent Phone Management'
  name: NiCE Agent Phone API
  slug: nice-agentphone-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: Updated in v34.0 Agent Management
  name: NiCE Agents API
  slug: nice-agents-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Interaction Analytics Reporting APIs'
  name: NiCE Analyzed Interaction Segments API
  slug: nice-analyzed-interaction-segments-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Applications API from NiCE — 4 operation(s) for applications.
  name: NiCE Applications API
  slug: nice-applications-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Association API from NiCE — 1 operation(s) for association.
  name: NiCE Association API
  slug: nice-association-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Manage Attachment'
  name: NiCE Attachment API
  slug: nice-attachment-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Authentication Management'
  name: NiCE Authenticate API
  slug: nice-authenticate-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Authorization Management'
  name: NiCE Authorization Management API
  slug: nice-authorizationmanagement-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Authorize API from NiCE — 1 operation(s) for authorize.
  name: NiCE Authorize API
  slug: nice-authorize-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Billing - ProductUsage API from NiCE — 2 operation(s) for billing - productusage.
  name: NiCE Billing - ProductUsage API
  slug: nice-billing-productusage-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Business data update on a live call'
  name: NiCE Business Data API
  slug: nice-businessdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': The Business Data API lets you access business data microservice APIs.'
  name: NiCE Business Data API
  slug: nice-businessdataapi-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Callback API'
  name: NiCE Callback API
  slug: nice-callback-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Point of Contact Management'
  name: NiCE Channel (Point of Contact) API
  slug: nice-channel-point-of-contact-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Chat Contact Management'
  name: NiCE Chat Requests API
  slug: nice-chatrequests-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Updated in v33.0 Scheduled Callback Management'
  name: NiCE Commitments API
  slug: nice-commitments-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Contact Management'
  name: NiCE Contact API
  slug: nice-contact-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': General Contact Management'
  name: NiCE Contacts API
  slug: nice-contacts-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': New in 26.2 Correlation management to ensure consistent entity synchronization'
  name: NiCE Correlation Management API
  slug: nice-correlationmanagement-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Custom Field Definitions Management'
  name: NiCE Custom field definitions API
  slug: nice-custom-field-definitions-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Customer Management'
  name: NiCE Customer API
  slug: nice-customer-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Manage Agent Profiles'
  name: NiCE Desktop Profiles API
  slug: nice-desktopprofiles-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Discovery API from NiCE — 2 operation(s) for discovery.
  name: NiCE Discovery API
  slug: nice-discovery-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': New in 26.1 release - Segmentation based on division'
  name: NiCE Division Management API
  slug: nice-divisionmanagement-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Knowledge hub Custom connector document ingestion operations'
  name: NiCE Documents API
  slug: nice-documents-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Manage Disaster Recovery configurations for tenants, including secondary tenant mappings and entity sync configurations'
  name: NiCE DR Management API
  slug: nice-dr-management-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Generate and retrieve edited summaries for interactions.'
  name: NiCE Edited Summary API
  slug: nice-edited-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Email Contact Management'
  name: NiCE Emails API
  slug: nice-emails-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Export Summary Information'
  name: NiCE Export Summary API
  slug: nice-export-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': The Data Extraction API let you extract data from CXone.'
  name: NiCE Extracting Data API
  slug: nice-extractingdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Search and export survey feedback records.'
  name: NiCE Feedback Export API
  slug: nice-feedback-export-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Generate and retrieve final summaries for interactions.'
  name: NiCE Final Summary API
  slug: nice-final-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Erasure Request for Contact info Phone and Email'
  name: NiCE Gdpr Manager Request Controller API
  slug: nice-gdpr-manager-request-controller-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Updated in v33.0 General Admin Management'
  name: NiCE General API
  slug: nice-general-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Group Management'
  name: NiCE Groups API
  slug: nice-groups-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Monitor service health'
  name: NiCE Health Check API
  slug: nice-health-check-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Import Allotments Information'
  name: NiCE Import Allotments API
  slug: nice-import-allotments-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: Create and retrieve custom informational cards for interactions.
  name: NiCE Insights - Custom Card API
  slug: nice-insights-custom-card-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Retrieve context information for interactions.'
  name: NiCE Insights - Interaction Context API
  slug: nice-insights-interaction-context-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Generate and retrieve self-service summaries for interactions.'
  name: NiCE Insights - Self Service Summary API
  slug: nice-insights-self-service-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Search and export survey invitation records.'
  name: NiCE Invitation Export API
  slug: nice-invitation-export-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The JWKS API from NiCE — 1 operation(s) for jwks.
  name: NiCE JWKS API
  slug: nice-jwks-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Calling/DNC Group Management'
  name: NiCE List API
  slug: nice-list-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Logout API from NiCE — 1 operation(s) for logout.
  name: NiCE Logout API
  slug: nice-logout-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Recording Masking management'
  name: NiCE Masking API
  slug: nice-masking-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Operations for submitting and tracking bulk media download requests'
  name: NiCE Media Download Service API
  slug: nice-media-download-service-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Message Management'
  name: NiCE Message API
  slug: nice-message-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Personal Connection Management'
  name: NiCE Personal Con API
  slug: nice-personalcon-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Phone Call Management'
  name: NiCE Phone Calls API
  slug: nice-phonecalls-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Platform Analytics API from NiCE — 1 operation(s) for platform analytics.
  name: NiCE Platform Analytics API
  slug: nice-platform-analytics-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Data Policy Instance APIs'
  name: NiCE Policy Instance Services API
  slug: nice-policy-instance-services-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Data Policy APIs'
  name: NiCE Policy Services API
  slug: nice-policy-services-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Real Time Reporting'
  name: NiCE Real Time API
  slug: nice-realtime-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Return interaction metadata, a link to the media file, or the interaction metadata and transcript for call segments or contacts.'
  name: NiCE Recording Media Playback API
  slug: nice-recording-media-playback-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Recording control management'
  name: NiCE Recording Control API
  slug: nice-recordingcontrol-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Call Recording Status'
  name: NiCE Recording Status API
  slug: nice-recordingstatus-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Historical Reporting (DL)'
  name: NiCE Reporting DL API
  slug: nice-reporting-dl-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Historical Reporting (DW)'
  name: NiCE Reporting DW API
  slug: nice-reporting-dw-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Retrieve voice biometric operation results'
  name: NiCE Results API
  slug: nice-results-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Routing Attributes API Documentation'
  name: NiCE Routing Attributes API
  slug: nice-routingattributes-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Routing Queue Management'
  name: NiCE Routing Queue API
  slug: nice-routingqueue-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Scheduled Callbacks Management'
  name: NiCE Scheduled Callbacks API
  slug: nice-scheduledcallbacks-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Schedules Information'
  name: NiCE Schedules API
  slug: nice-schedules-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': System for Cross domain Identity Management'
  name: NiCE SCIM API
  slug: nice-scim-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Screen interaction recording management'
  name: NiCE Screen Interaction API
  slug: nice-screeninteraction-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Script Schedules'
  name: NiCE Script Schedules API
  slug: nice-scriptschedules-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Agent Session Management'
  name: NiCE Sessions API
  slug: nice-sessions-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Updated in v33.0 Skill/Campaign Management'
  name: NiCE Skills API
  slug: nice-skills-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Station Profile Management'
  name: NiCE Station Profiles API
  slug: nice-stationprofiles-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: Station Management
  name: NiCE Stations API
  slug: nice-stations-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': New in 26.4. Store and Forward generic ingestion operations'
  name: NiCE Store And Forward Generic API
  slug: nice-storeandforwardgeneric-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Supervisor Management'
  name: NiCE Supervisor API
  slug: nice-supervisor-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Query survey structural metadata.'
  name: NiCE Survey Metadata API
  slug: nice-survey-metadata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Export table data for observability dashboard analytics'
  name: NiCE Table Export API
  slug: nice-tableexport-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Tag Management'
  name: NiCE Tag API
  slug: nice-tag-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Thread Management'
  name: NiCE Thread API
  slug: nice-thread-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Token API from NiCE — 1 operation(s) for token.
  name: NiCE Token API
  slug: nice-token-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Unavailable Codes Management'
  name: NiCE Unavailable Codes API
  slug: nice-unavailablecodes-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The UniversalApplication API from NiCE — 2 operation(s) for universalapplication.
  name: NiCE Universal Application API
  slug: nice-universalapplication-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': One time verification token'
  name: NiCE Verification Token API
  slug: nice-verificationtoken-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Perform voice biometric actions (enrollment, authentication, opt-out)'
  name: NiCE Voice Biometric Actions API
  slug: nice-voice-biometric-actions-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Check voice biometric enrollment status'
  name: NiCE Voice Print Status API
  slug: nice-voice-print-status-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Voicemail Contact Management'
  name: NiCE Voicemails API
  slug: nice-voicemails-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': WFM Management'
  name: NiCE WFM Data API
  slug: nice-wfmdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Management of Workflow Data Profiles'
  name: NiCE Workflow Data API
  slug: nice-workflowdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Work Item API'
  name: NiCE Work Item API
  slug: nice-workitem-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Address Book Management'
  name: NiCE Address Book API
  slug: nice-address-book-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The User Info API from NiCE — 1 operation(s) for user info.
  name: NiCE User Info API
  slug: nice-user-info-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': User Management'
  name: NiCE User Management API
  slug: nice-user-management-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Work Items Contact Management'
  name: NiCE Work Items API
  slug: nice-work-items-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Channels API from NiCE, for channels.
  name: NiCE Channels API
  slug: nice-channels-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Incontactapi API from NiCE, for incontactapi.
  name: NiCE Incontactapi API
  slug: nice-incontactapi-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Perform Action API from NiCE, for perform action.
  name: NiCE Perform Action API
  slug: nice-perform-action-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Result API from NiCE, for result.
  name: NiCE Result API
  slug: nice-result-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Segments API from NiCE, for segments.
  name: NiCE Segments API
  slug: nice-segments-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Status API from NiCE, for status.
  name: NiCE Status API
  slug: nice-status-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The .well Known API from NiCE, for .well known.
  name: NiCE .well Known API
  slug: nice-well-known-api
artifact_total: 174
asyncapis:
- description: ''
  name: Nice Webhooks
  slug: nice-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nice/agentic-access/nice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nice-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nice/finops/nice-finops.yml
  title: ''
  type: FinOps
  url: finops/nice-finops.yml
- group: operate
  href: https://artifacts.apis.io/nice/rate-limits/nice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nice-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nice/components/nice-components.yml
  title: ''
  type: Components
  url: components/nice-components.yml
- group: operate
  href: https://artifacts.apis.io/nice/changelog/nice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nice-changelog.yml
- group: design
  href: https://artifacts.apis.io/nice/conventions/nice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nice-conventions.yml
- group: operate
  href: https://artifacts.apis.io/nice/lifecycle/nice-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nice/lifecycle/nice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nice/errors/nice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nice-problem-types.yml
- group: other
  href: https://artifacts.apis.io/nice/overlays/nice-admin-addressbook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nice-admin-addressbook-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nice/mcp/nice-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nice-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nice/mcp/nice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nice-mcp.yml
- group: build
  href: https://artifacts.apis.io/nice/integrations/nice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nice-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/nice/packages/nice-packages.yml
  title: ''
  type: Packages
  url: packages/nice-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nice/plans/nice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nice/rules/nice-rules.yml
  title: ''
  type: Spectral
  url: rules/nice-rules.yml
- group: design
  href: https://artifacts.apis.io/nice/json-ld/nice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nice-context.jsonld
- group: design
  href: https://artifacts.apis.io/nice/vocabulary/nice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nice/asyncapi/nice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nice-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nice/data-model/nice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nice-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nice.com/company/trust-center
- group: auth
  href: https://artifacts.apis.io/nice/authentication/nice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nice-authentication.yml
- group: design
  href: https://artifacts.apis.io/nice/conformance/nice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nice/llms/nice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nice-llms.txt
- group: auth
  href: https://artifacts.apis.io/nice/well-known/nice-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nice-help-security.txt
- group: agent
  href: https://artifacts.apis.io/nice/well-known/nice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nice-well-known.yml
- group: other
  href: https://artifacts.apis.io/nice/hosts/nice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nice-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nice.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nice.com/company/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/nice/security/nice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nice/security/nice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nice.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.niceincontact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.niceincontact.com/Documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.niceincontact.com/Documentation/GettingStarted
- group: company
  title: ''
  type: Blog
  url: https://www.nice.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nice.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.nice-incontact.com/Content/Home.htm
- group: docs
  title: ''
  type: APIReference
  url: https://developer.niceincontact.com/API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nice-devone
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.niceincontact.com/WhatsNew
- group: operate
  title: ''
  type: FAQ
  url: https://developer.niceincontact.com/FAQ
- group: build
  title: ''
  type: SDKs
  url: https://developer.niceincontact.com/Content/sdk-docs/index.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.nice.com/company/trust-center/availability-uptime
- group: other
  title: ''
  type: Marketplace
  url: https://cxexchange.niceincontact.com/en-US/home
- group: other
  href: https://artifacts.apis.io/nice/privacy/nice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nice-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/nice/terms/nice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nice/compliance/nice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nice-compliance.yml
- group: other
  href: https://artifacts.apis.io/nice/eligibility/nice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nice/ai-preferences/nice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nice-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nice/data-license/nice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nice-data-license.yml
created: '2026-10-14'
description: NiCE (NICE Ltd., formerly styled NICE and NICE inContact) provides a Customer Experience (CX) AI platform that orchestrates human and AI agents, automates service, and empowers workforces. Its CXone cloud contact center platform spans agent assist, automation, CX analytics, digital self-service, journey orchestration and workforce engagement. Developers build on CXone through the DEVone developer portal (developer.niceincontact.com), which documents REST APIs including Admin, Agent, Authentication, Reporting, Real-Time Data, Recording, Digital Engagement and WFM, alongside SDKs and the CXexchange integration marketplace.
finops:
- has_sources: true
  method: derived
  name: NiCE Finops
  primary_unit: agent per month / per session
  service_category: ''
  slug: nice-finops
  template: false
image: https://resources.nice.com/wp-content/uploads/2025/08/NiCE-logo.jpg
json_schemas:
- name: body_1
  property_count: 1
  slug: nice-body-1
- name: body
  property_count: 2
  slug: nice-body
- name: contactActive
  property_count: 3
  slug: nice-contact-active
- name: contactCompeleted
  property_count: 3
  slug: nice-contact-compeleted
- name: Contact
  property_count: 11
  slug: nice-contact
- name: contactsActive
  property_count: 5
  slug: nice-contacts-active
- name: contactsCompeleted
  property_count: 5
  slug: nice-contacts-compeleted
- name: CreateJobResponse
  property_count: 9
  slug: nice-create-job-response
- name: CustomCardRequest
  property_count: 4
  slug: nice-custom-card-request
- name: exportRequest
  property_count: 4
  slug: nice-export-request
- name: ExportScheduleRequest
  property_count: 3
  slug: nice-export-schedule-request
- name: ExportScheduleResponse
  property_count: 3
  slug: nice-export-schedule-response
- name: ExportStatusResponse
  property_count: 4
  slug: nice-export-status-response
- name: GdprErasureRequestAdmin
  property_count: 3
  slug: nice-gdpr-erasure-request-admin
- name: GdprErasureRequestResponse
  property_count: 1
  slug: nice-gdpr-erasure-request-response
- name: GdprErasureRequest
  property_count: 2
  slug: nice-gdpr-erasure-request
- name: accessKey
  property_count: 1
  slug: nice-get-access-key-idresponse
- name: getAccessKeysResponse
  property_count: 3
  slug: nice-get-access-keys-response
- name: response
  property_count: 1
  slug: nice-get-address-books-response
- name: response
  property_count: 2
  slug: nice-get-campaign-address-books-response
- name: GetCustomCardResponse
  property_count: 2
  slug: nice-get-custom-card-response
- name: response
  property_count: 4
  slug: nice-get-skill-address-books-response
- name: GetStatusRequestidResponse
  property_count: 2
  slug: nice-get-status-requestid-response
- name: response
  property_count: 2
  slug: nice-get-team-address-books-response
- name: GetWellKnownOpenidConfigurationResponse
  property_count: 16
  slug: nice-get-well-known-openid-configuration-response
- name: HealthCheckResponse
  property_count: 2
  slug: nice-health-check-response
- name: InitiateExportRequest
  property_count: 3
  slug: nice-initiate-export-request
- name: InteractionContextDataRequest
  property_count: 5
  slug: nice-interaction-context-data-request
- name: InteractionContextRequest
  property_count: 4
  slug: nice-interaction-context-request
- name: InteractionWrapper
  property_count: 3
  slug: nice-interaction-wrapper
- name: JobInteractionsPage
  property_count: 3
  slug: nice-job-interactions-page
- name: jobResponse
  property_count: 1
  slug: nice-job-response
- name: Job
  property_count: 6
  slug: nice-job
- name: jobsResponse
  property_count: 1
  slug: nice-jobs-response
- name: MediaDownloadRequestIdResponse
  property_count: 1
  slug: nice-media-download-request-id-response
- name: MediaDownloadRequest
  property_count: 1
  slug: nice-media-download-request
- name: MediaDownloadResponse
  property_count: 6
  slug: nice-media-download-response
- name: PolicyCreationRequest
  property_count: 9
  slug: nice-policy-creation-request
- name: PolicyCreationResponse
  property_count: 5
  slug: nice-policy-creation-response
- name: PolicyInstanceRetrievalResponse
  property_count: 26
  slug: nice-policy-instance-retrieval-response
- name: PolicyInstancesActivitySearchRequest
  property_count: 2
  slug: nice-policy-instances-activity-search-request
- name: PolicyInstancesActivitySearchResponse
  property_count: 3
  slug: nice-policy-instances-activity-search-response
- name: PolicyRetrievalResponse
  property_count: 17
  slug: nice-policy-retrieval-response
- name: accessKey
  property_count: 1
  slug: nice-post-access-keys-response
- name: PostChannelsRequest
  property_count: 1
  slug: nice-post-channels-request
- name: PostContactsResponse
  property_count: 1
  slug: nice-post-contacts-response
- name: PostSegmentsResponse
  property_count: 1
  slug: nice-post-segments-response
- name: request
  property_count: 1
  slug: nice-put-address-book-dynamic-entries-request
- name: request
  property_count: 1
  slug: nice-put-address-book-entries-request
- name: SearchExportRequest
  property_count: 2
  slug: nice-search-export-request
- name: SearchExportResponse
  property_count: 5
  slug: nice-search-export-response
- name: SegmentsResponse
  property_count: 2
  slug: nice-segments-response
- name: SelfServiceSummaryGenerateRequest
  property_count: 8
  slug: nice-self-service-summary-generate-request
- name: SelfServiceSummaryRetrieveRequest
  property_count: 4
  slug: nice-self-service-summary-retrieve-request
- name: VoiceBiometricAuthActionRequest
  property_count: 4
  slug: nice-voice-biometric-auth-action-request
- name: VoiceBiometricAuthActionResponse
  property_count: 5
  slug: nice-voice-biometric-auth-action-response
- name: VoiceBiometricPrintStatusResponse
  property_count: 6
  slug: nice-voice-biometric-print-status-response
- name: VoiceBiometricResultResponse
  property_count: 7
  slug: nice-voice-biometric-result-response
jsonld:
- class_count: 5
  name: Nice Context
  property_count: 20
  slug: nice-context
layout: provider
mcp_servers:
- description: NiCE documents a Model Context Protocol endpoint for NiCE Knowledge Management (KM, the "Expert" knowledge base product). Each customer KM site exposes its own endpoint at https://<your-site>/@api/dek
  name: NiCE Knowledge Management MCP endpoint
  slug: nice-knowledge-management-mcp-endpoint
modified: '2026-11-11'
name: NiCE
nav: Providers
network: true
overview: 'NiCE publishes 152 API contracts, indexed on the [APIs.io](https://apis.io/) network as 99 APIs, including Access Keys API, Agent Messaging API, Agent Phone API, and 96 more. Tagged areas include Company, Customer Experience, Artificial Intelligence, Cloud, and Integration.


  The NiCE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NiCE''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 45 more developer resources.'
plans:
- name: NiCE Plans Pricing
  plan_count: 10
  slug: nice-plans-pricing
- name: NiCE Price Estimates
  plan_count: 0
  slug: nice-price-estimates
random_paper: 15
rate_limits:
- limit_count: 1
  name: NiCE Rate Limits
  slug: nice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NiCE API Rules
  rule_count: 56
  severity_counts:
    error: 25
    hint: 0
    info: 3
    warn: 28
  slug: nice-rules
score:
  band: exemplar
  composite: 79.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 67.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.95
  coverage:
    artifact_dirs: 44
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 61.8
    developer_ergonomics: 64.5
    discoverability: 73.3
    operational_transparency: 76.2
  previous_composite: 78.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 8.3
      derived: 8
      marker_coverage: 8.0
      total: 100
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/nice/nice-2026-11-03T140215.png
security:
- kind: authentication
  name: NiCE Authentication
  slug: nice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NiCE Domain Security
  slug: nice-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: NiCE Trust Center
  slug: nice-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP
skill_count: 5
skills:
- name: handle-agent-work-item
  slug: nice-handle-agent-work-item
- name: manage-skill-agent-assignments
  slug: nice-manage-skill-agent-assignments
- name: monitor-realtime-contact-center
  slug: nice-monitor-realtime-contact-center
- name: run-custom-report
  slug: nice-run-custom-report
- name: send-digital-outbound-message
  slug: nice-send-digital-outbound-message
slug: nice
tags:
- Company
- Customer Experience
- Artificial Intelligence
- Cloud
- Integration
- Contact Center
- CCaaS
- Workforce Engagement
website: https://www.nice.com
---
