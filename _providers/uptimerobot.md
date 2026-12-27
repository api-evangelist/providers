---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: UptimeRobot Agentic Access
  operation_count: 64
  slug: uptimerobot-agentic-access
  summary_line: 64 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Alert Contacts API from UptimeRobot — 2 operation(s) for alert contacts.
  name: UptimeRobot Alert Contacts API
  phrasing_intents:
  - id: AlertContactsController_list
    intent: List personal alert contacts
    question: Which email and push alert contacts do I have set up?
  - id: AlertContactsController_create
    intent: Create a personal alert contact
    question: How do I add an email address to get alert notifications?
  - id: AlertContactsController_get
    intent: Get a personal alert contact
    question: What are the details of one of my alert contacts?
  - id: AlertContactsController_update
    intent: Update a personal alert contact
    question: Can I pause an alert contact without deleting it?
  - id: AlertContactsController_delete
    intent: Delete a personal alert contact
    question: How do I remove an email alert contact?
  phrasing_ops: 5
  slug: uptimerobot-alert-contacts-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Incidents API from UptimeRobot — 6 operation(s) for incidents.
  name: UptimeRobot Incidents API
  phrasing_intents:
  - id: IncidentsController_list
    intent: List incidents
    question: What incidents have happened on my monitors recently?
  - id: IncidentsController_get
    intent: Get an incident's details
    question: What root cause did UptimeRobot find for a specific incident?
  - id: IncidentsController_listComments
    intent: List comments on an incident
    question: What comments have been left on an incident?
  - id: IncidentsController_createComment
    intent: Comment on an incident
    question: How do I add a comment to an incident?
  - id: IncidentsController_getActivityLog
    intent: Get an incident's activity log
    question: What status changes and notifications happened during an incident?
  - id: IncidentsController_getAlerts
    intent: List alerts sent for an incident
    question: Which recipients were alerted during an incident?
  - id: IncidentsController_updateComment
    intent: Update an incident comment
    question: Can I edit a comment I already posted on an incident?
  - id: IncidentsController_deleteComment
    intent: Delete an incident comment
    question: How do I remove a comment from an incident?
  phrasing_ops: 8
  slug: uptimerobot-incidents-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Integrations API from UptimeRobot — 2 operation(s) for integrations.
  name: UptimeRobot Integrations API
  phrasing_intents:
  - id: IntegrationsController_list
    intent: List integrations
    question: Which integrations are set up in my account?
  - id: IntegrationsController_create
    intent: Create an integration
    question: How do I add a new integration?
  - id: IntegrationsController_get
    intent: Get an integration
    question: What are the details of one integration?
  - id: IntegrationsController_update
    intent: Update an integration
    question: Can I change an existing integration?
  - id: IntegrationsController_delete
    intent: Delete an integration
    question: How do I remove an integration?
  phrasing_ops: 5
  slug: uptimerobot-integrations-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Maintenance Windows API from UptimeRobot — 2 operation(s) for maintenance windows.
  name: UptimeRobot Maintenance Windows API
  phrasing_intents:
  - id: MaintenanceWindowsController_list
    intent: List maintenance windows
    question: Which maintenance windows are scheduled on my monitors?
  - id: MaintenanceWindowsController_create
    intent: Create a maintenance window
    question: How do I schedule a recurring maintenance window for my monitors?
  - id: MaintenanceWindowsController_get
    intent: Get a maintenance window
    question: What date and time does a specific maintenance window run?
  - id: MaintenanceWindowsController_update
    intent: Update a maintenance window
    question: Can I change the duration of an existing maintenance window?
  - id: MaintenanceWindowsController_delete
    intent: Delete a maintenance window
    question: How do I remove a maintenance window I no longer need?
  phrasing_ops: 5
  slug: uptimerobot-maintenance-windows-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Monitor Groups API from UptimeRobot — 2 operation(s) for monitor groups.
  name: UptimeRobot Monitor Groups API
  phrasing_intents:
  - id: MonitorGroupsController_create
    intent: Create a monitor group
    question: How do I group monitors together?
  - id: MonitorGroupsController_list
    intent: List monitor groups
    question: Which monitor groups exist in my account?
  - id: MonitorGroupsController_get
    intent: Get a monitor group
    question: What monitors are in a particular group?
  - id: MonitorGroupsController_update
    intent: Rename a monitor group
    question: Can I rename an existing monitor group?
  - id: MonitorGroupsController_delete
    intent: Delete a monitor group
    question: How do I remove a monitor group?
  phrasing_ops: 5
  slug: uptimerobot-monitor-groups-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Monitors API from UptimeRobot — 11 operation(s) for monitors.
  name: UptimeRobot Monitors API
  phrasing_intents:
  - id: MonitorsController_list
    intent: List monitors
    question: Which of my monitors are down right now?
  - id: MonitorsController_create
    intent: Create a monitor
    question: How do I add a new uptime monitor for my website?
  - id: MonitorsController_getUptimeStats
    intent: Get aggregated uptime stats
    question: What is my overall uptime across all monitors for the last month?
  - id: MonitorsController_getMonitorUptimeStats
    intent: Get a monitor's uptime stats
    question: How much uptime has one specific monitor had in the last 24 hours?
  - id: MonitorsController_getMonitorResponseTimeStatsByRegion
    intent: Get a monitor's response time by region
    question: Which regions are my monitor's response times worst in?
  - id: MonitorsController_getMonitorResponseTimeStats
    intent: Get a monitor's response time
    question: What is the average response time of a monitor over the last day?
  - id: MonitorsController_getDependencyStatus
    intent: Get a dependency monitor's status
    question: Is my dependency monitor reporting operational, minor or major?
  - id: MonitorsController_getDependencyIncidents
    intent: Get a dependency monitor's incident history
    question: What incidents has my dependency monitor recorded?
  phrasing_ops: 14
  slug: uptimerobot-monitors-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Monitors - Bulk Operations API from UptimeRobot — 3 operation(s) for monitors - bulk operations.
  name: UptimeRobot Monitors - Bulk Operations API
  phrasing_intents:
  - id: BulkMonitorsController_bulkPause
    intent: Pause monitors in a group or tag
    question: How do I pause all monitors in a group?
  - id: BulkMonitorsController_bulkStart
    intent: Start paused monitors in a group or tag
    question: How do I wake up all paused monitors in a group?
  - id: BulkMonitorsController_bulkUpdate
    intent: Update settings of monitors in a group or tag
    question: How do I change the check interval for all monitors in a group?
  phrasing_ops: 3
  slug: uptimerobot-monitors-bulk-operations-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The PSP Announcements API from UptimeRobot — 4 operation(s) for psp announcements.
  name: UptimeRobot PSP Announcements API
  phrasing_intents:
  - id: PspAnnouncementsController_list
    intent: List announcements on a status page
    question: What announcements have been posted on my status page?
  - id: PspAnnouncementsController_create
    intent: Create an announcement on a status page
    question: How do I post a maintenance notice on my status page?
  - id: PspAnnouncementsController_get
    intent: Get one announcement on a status page
    question: What does a specific announcement on my status page say?
  - id: PspAnnouncementsController_update
    intent: Update an announcement on a status page
    question: How do I edit the text of an existing status page announcement?
  - id: PspAnnouncementsController_delete
    intent: Delete an announcement from a status page
    question: Can I permanently remove an old announcement from my status page?
  - id: PspAnnouncementsController_pin
    intent: Pin an announcement to a status page
    question: How do I pin an important announcement to the top of my status page?
  - id: PspAnnouncementsController_unpin
    intent: Unpin an announcement from a status page
    question: How do I unpin an announcement so it drops off the top of my status page?
  phrasing_ops: 7
  slug: uptimerobot-psp-announcements-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Public Status Pages API from UptimeRobot — 2 operation(s) for public status pages.
  name: UptimeRobot Public Status Pages API
  phrasing_intents:
  - id: PspController_list
    intent: List public status pages
    question: Which public status pages do I have?
  - id: PspController_create
    intent: Create a public status page
    question: How do I create a public status page for my monitors?
  - id: PspController_get
    intent: Get a public status page
    question: What monitors and settings does a status page have?
  - id: PspController_update
    intent: Update a public status page
    question: How do I change the monitors on an existing status page?
  - id: PspController_delete
    intent: Delete a public status page
    question: How do I delete a public status page?
  phrasing_ops: 5
  slug: uptimerobot-public-status-pages-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Storm Protection API from UptimeRobot — 1 operation(s) for storm protection.
  name: UptimeRobot Storm Protection API
  phrasing_intents:
  - id: StormProtectionController_get
    intent: Get storm protection settings
    question: Is alert storm protection enabled for my account?
  - id: StormProtectionController_update
    intent: Update storm protection settings
    question: How do I turn on alert storm protection?
  phrasing_ops: 2
  slug: uptimerobot-storm-protection-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The Tags API from UptimeRobot — 2 operation(s) for tags.
  name: UptimeRobot Tags API
  phrasing_intents:
  - id: TagsController_getTags
    intent: List my tags
    question: What tags have I defined for my monitors?
  - id: TagsController_deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 2
  slug: uptimerobot-tags-api
- baseURL: https://api.uptimerobot.com/v3
  baseurl_source: declared
  description: The User API from UptimeRobot — 3 operation(s) for user.
  name: UptimeRobot User API
  phrasing_intents:
  - id: UserController_getMe
    intent: Get my own user account
    question: Which user account am I signed in as?
  - id: UserController_getAlertContacts
    intent: List alert contacts
    question: What alert contacts are set up for my account?
  - id: UserController_getAllAlertContacts
    intent: List all alert contacts across the account
    question: Which alert contacts exist across my whole account, including organization members?
  phrasing_ops: 3
  slug: uptimerobot-user-api
artifact_total: 70
asyncapis:
- description: ''
  name: Uptimerobot Webhooks
  slug: uptimerobot-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/uptimerobot/mcp/uptimerobot-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/uptimerobot-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/uptimerobot/capabilities/uptimerobot-capability-edges.yml
  title: UptimeRobot Business Capability Map
  type: CapabilityMap
  url: capabilities/uptimerobot-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uptimerobot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uptimerobot.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://uptimerobot.com/quick-monitor-setup
- group: agent
  href: https://artifacts.apis.io/uptimerobot/agentic-access/uptimerobot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uptimerobot-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/uptimerobot/plans/uptimerobot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uptimerobot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uptimerobot/rules/uptimerobot-rules.yml
  title: ''
  type: Spectral
  url: rules/uptimerobot-rules.yml
- group: design
  href: https://artifacts.apis.io/uptimerobot/json-ld/uptimerobot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uptimerobot-context.jsonld
- group: design
  href: https://artifacts.apis.io/uptimerobot/vocabulary/uptimerobot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uptimerobot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uptimerobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uptimerobot/asyncapi/uptimerobot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uptimerobot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uptimerobot/data-model/uptimerobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uptimerobot-data-model.yml
- group: design
  href: https://artifacts.apis.io/uptimerobot/errors/uptimerobot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uptimerobot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uptimerobot/conformance/uptimerobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uptimerobot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uptimerobot/llms/uptimerobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uptimerobot-llms.txt
- group: auth
  href: https://artifacts.apis.io/uptimerobot/well-known/uptimerobot-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uptimerobot-help-security.txt
- group: agent
  href: https://artifacts.apis.io/uptimerobot/well-known/uptimerobot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uptimerobot-well-known.yml
- group: other
  href: https://artifacts.apis.io/uptimerobot/hosts/uptimerobot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uptimerobot-hosts.yml
- group: other
  href: https://artifacts.apis.io/uptimerobot/vendors/uptimerobot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uptimerobot-vendors.yml
- group: build
  href: https://artifacts.apis.io/uptimerobot/packages/uptimerobot-packages.yml
  title: ''
  type: SDKs
  url: packages/uptimerobot-packages.yml
- group: build
  href: https://artifacts.apis.io/uptimerobot/packages/uptimerobot-packages.yml
  title: ''
  type: Packages
  url: packages/uptimerobot-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uptimerobot.com/
- group: auth
  title: ''
  type: Security
  url: https://uptimerobot.com/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uptimerobot
- group: auth
  href: https://artifacts.apis.io/uptimerobot/authentication/uptimerobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptimerobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uptimerobot/security/uptimerobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptimerobot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uptimerobot.com
- group: docs
  title: ''
  type: Documentation
  url: https://uptimerobot.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://uptimerobot.com/api/
- group: operate
  title: ''
  type: Support
  url: https://uptimerobot.com/help/
- group: company
  title: ''
  type: Blog
  url: https://uptimerobot.com/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://uptimerobot.com/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://uptimerobot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.uptimerobot.com/sign-up
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/uptimerobot/workspace/uptimerobot-api
- group: commercial
  href: https://artifacts.apis.io/uptimerobot/terms/uptimerobot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uptimerobot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uptimerobot/privacy/uptimerobot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uptimerobot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uptimerobot/eligibility/uptimerobot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uptimerobot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/uptimerobot/data-license/uptimerobot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uptimerobot-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uptimerobot/ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://uptimerobot.com/.well-known/agent-skills/index.json
created: '2026-10-13'
description: UptimeRobot provides free and paid website monitoring services, offering uptime, SSL, DNS, and keyword monitoring, as well as a robust API for developers to integrate monitoring into their applications. With over 3.4 million users, it supports multi-location checks, real‑time alerts, status pages, and extensive integrations, catering to developers, DevOps teams, marketers, and businesses.
finops:
- has_sources: true
  method: derived
  name: UptimeRobot Finops
  primary_unit: subscription
  service_category: ''
  slug: uptimerobot-finops
  template: false
image: https://uptimerobot.com/_astro/ogimage.VdCGQqWN.png
json_schemas:
- name: ActivityLogResponseDto
  property_count: 2
  slug: uptimerobot-activity-log-response-dto
- name: AlertContactDto
  property_count: 15
  slug: uptimerobot-alert-contact-dto
- name: AlertContactPaginationDto
  property_count: 2
  slug: uptimerobot-alert-contact-pagination-dto
- name: AllAlertContactDto
  property_count: 4
  slug: uptimerobot-all-alert-contact-dto
- name: BulkOperationResponseDto
  property_count: 3
  slug: uptimerobot-bulk-operation-response-dto
- name: CreateApiMonitorDto
  property_count: 26
  slug: uptimerobot-create-api-monitor-dto
- name: CreateKeywordMonitorDto
  property_count: 29
  slug: uptimerobot-create-keyword-monitor-dto
- name: CreateMaintenanceWindowDto
  property_count: 8
  slug: uptimerobot-create-maintenance-window-dto
- name: CreateMonitorGroupDto
  property_count: 3
  slug: uptimerobot-create-monitor-group-dto
- name: CreatePagerdutyIntegrationDto
  property_count: 2
  slug: uptimerobot-create-pagerduty-integration-dto
- name: CreatePersonalAlertContactDto
  property_count: 11
  slug: uptimerobot-create-personal-alert-contact-dto
- name: CreatePsPDto
  property_count: 19
  slug: uptimerobot-create-ps-pdto
- name: CreatePspAnnouncementRequestDto
  property_count: 6
  slug: uptimerobot-create-psp-announcement-request-dto
- name: IncidentCommentDto
  property_count: 5
  slug: uptimerobot-incident-comment-dto
- name: IncidentDetailDto
  property_count: 8
  slug: uptimerobot-incident-detail-dto
- name: IncidentSummaryPaginationDto
  property_count: 2
  slug: uptimerobot-incident-summary-pagination-dto
- name: IntegrationDto
  property_count: 12
  slug: uptimerobot-integration-dto
- name: IntegrationPaginationDto
  property_count: 2
  slug: uptimerobot-integration-pagination-dto
- name: MaintenanceWindowDto
  property_count: 12
  slug: uptimerobot-maintenance-window-dto
- name: MaintenanceWindowPaginationDto
  property_count: 2
  slug: uptimerobot-maintenance-window-pagination-dto
- name: MonitorDto
  property_count: 45
  slug: uptimerobot-monitor-dto
- name: MonitorGroupDto
  property_count: 4
  slug: uptimerobot-monitor-group-dto
- name: MonitorGroupPaginationDto
  property_count: 2
  slug: uptimerobot-monitor-group-pagination-dto
- name: MonitorPaginationDto
  property_count: 2
  slug: uptimerobot-monitor-pagination-dto
- name: MonitorResponseTimeStatsByRegionDto
  property_count: 7
  slug: uptimerobot-monitor-response-time-stats-by-region-dto
- name: PspAnnouncementPaginationResponseDto
  property_count: 2
  slug: uptimerobot-psp-announcement-pagination-response-dto
- name: PspAnnouncementResponseDto
  property_count: 13
  slug: uptimerobot-psp-announcement-response-dto
- name: PspDto
  property_count: 21
  slug: uptimerobot-psp-dto
- name: PspPaginationDto
  property_count: 2
  slug: uptimerobot-psp-pagination-dto
- name: PublicBulkPauseDto
  property_count: 2
  slug: uptimerobot-public-bulk-pause-dto
- name: PublicBulkStartDto
  property_count: 2
  slug: uptimerobot-public-bulk-start-dto
- name: PublicBulkUpdateDto
  property_count: 11
  slug: uptimerobot-public-bulk-update-dto
- name: PublicIncidentCommentsPaginationDto
  property_count: 2
  slug: uptimerobot-public-incident-comments-pagination-dto
- name: PublicSentAlertsResponseDto
  property_count: 2
  slug: uptimerobot-public-sent-alerts-response-dto
- name: SimpleTagPaginationDto
  property_count: 2
  slug: uptimerobot-simple-tag-pagination-dto
- name: StormProtectionSettingsResponseDto
  property_count: 5
  slug: uptimerobot-storm-protection-settings-response-dto
- name: UpdateGoogleChatIntegrationDto
  property_count: 2
  slug: uptimerobot-update-google-chat-integration-dto
- name: UpdateMaintenanceWindowDto
  property_count: 8
  slug: uptimerobot-update-maintenance-window-dto
- name: UpdateMattermostIntegrationDto
  property_count: 2
  slug: uptimerobot-update-mattermost-integration-dto
- name: UpdateMonitorDto
  property_count: 32
  slug: uptimerobot-update-monitor-dto
- name: UpdateMonitorGroupDto
  property_count: 1
  slug: uptimerobot-update-monitor-group-dto
- name: UpdatePersonalAlertContactDto
  property_count: 4
  slug: uptimerobot-update-personal-alert-contact-dto
- name: UpdatePspAnnouncementRequestDto
  property_count: 6
  slug: uptimerobot-update-psp-announcement-request-dto
- name: UpdatePspDto
  property_count: 20
  slug: uptimerobot-update-psp-dto
- name: UpdatePushBulletIntegrationDto
  property_count: 2
  slug: uptimerobot-update-push-bullet-integration-dto
- name: UpdateStormProtectionDto
  property_count: 5
  slug: uptimerobot-update-storm-protection-dto
- name: UserDto
  property_count: 8
  slug: uptimerobot-user-dto
jsonld:
- class_count: 120
  name: Uptimerobot Context
  property_count: 227
  slug: uptimerobot-context
layout: provider
modified: '2026-10-13'
name: UptimeRobot
nav: Providers
network: true
overview: 'UptimeRobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Alert Contacts API, Incidents API, Integrations API, and 9 more. Tagged areas include Uptime Monitoring, Status Pages, Incident Management, DevOps, and Monitoring Integrations.


  The UptimeRobot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  UptimeRobot''s developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: UptimeRobot Plans Pricing
  plan_count: 2
  slug: uptimerobot-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: UptimeRobot API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 2
  slug: uptimerobot-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.8
  coverage:
    artifact_dirs: 37
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - slovakia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uptimerobot/uptimerobot-2026-11-03T145510.png
security:
- kind: authentication
  name: UptimeRobot Authentication
  slug: uptimerobot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UptimeRobot Domain Security
  slug: uptimerobot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: uptimerobot-manage-alert-contacts
  slug: uptimerobot-manage-alert-contacts
  url: https://artifacts.apis.io/uptimerobot/skills/uptimerobot-manage-alert-contacts.md
- name: uptimerobot-manage-incident-comments
  slug: uptimerobot-manage-incident-comments
  url: https://artifacts.apis.io/uptimerobot/skills/uptimerobot-manage-incident-comments.md
- name: uptimerobot-monitor-management
  slug: uptimerobot-monitor-management
  url: https://artifacts.apis.io/uptimerobot/skills/uptimerobot-monitor-management.md
slug: uptimerobot
tags:
- Uptime Monitoring
- Status Pages
- Incident Management
- DevOps
- Monitoring Integrations
website: https://uptimerobot.com
---
