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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 6
  name: OpsGenie Agentic Access
  operation_count: 105
  slug: opsgenie-agentic-access
  summary_line: 105 operations · 61 acting · 6 human-in-the-loop
api_count: 12
apis:
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for retrieving account information and configuration.
  name: OpsGenie Account API
  phrasing_intents:
  - id: getAccount
    intent: Get account plan and user count
    question: Which plan is my account on and how many users are on it?
  phrasing_ops: 1
  slug: opsgenie-account-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and managing alerts within the OpsGenie platform.
  name: OpsGenie Alerts API
  phrasing_intents:
  - id: createAlert
    intent: Create an alert
    question: How do I send an alert into OpsGenie from my monitoring system?
  - id: listAlerts
    intent: List alerts
    question: Which alerts are open in OpsGenie right now?
  - id: getAlert
    intent: Get an alert
    question: What are the details of a specific alert?
  - id: deleteAlert
    intent: Delete an alert
    question: How do I delete an alert that was sent by mistake?
  - id: closeAlert
    intent: Close an alert
    question: How do I close an alert once the incident is resolved?
  - id: acknowledgeAlert
    intent: Acknowledge an alert
    question: How do I acknowledge an alert so it stops pinging?
  - id: unacknowledgeAlert
    intent: Unacknowledge an alert
    question: How do I undo an acknowledgment on an alert?
  - id: snoozeAlert
    intent: Snooze an alert
    question: How do I snooze an alert until a later time?
  phrasing_ops: 22
  slug: opsgenie-alerts-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting escalation policies.
  name: OpsGenie Escalations API
  phrasing_intents:
  - id: createEscalation
    intent: Create an escalation policy
    question: How do I define a sequence of notifications that go to users or schedules?
  - id: listEscalations
    intent: List escalation policies
    question: Which escalation policies are configured in my account?
  - id: getEscalation
    intent: Get an escalation policy
    question: What rules does a particular escalation policy use?
  - id: updateEscalation
    intent: Update an escalation policy
    question: Can I change the rules of an existing escalation?
  - id: deleteEscalation
    intent: Delete an escalation policy
    question: How do I remove an escalation policy I no longer need?
  phrasing_ops: 5
  slug: opsgenie-escalations-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, managing, and pinging heartbeat monitors.
  name: OpsGenie Heartbeats API
  phrasing_intents:
  - id: createHeartbeat
    intent: Create a heartbeat monitor
    question: How do I set up a heartbeat that pings every 5 minutes?
  - id: listHeartbeats
    intent: List heartbeat monitors
    question: Which heartbeat monitors are set up in my account?
  - id: getHeartbeat
    intent: Get a heartbeat monitor
    question: What interval and alert settings does a specific heartbeat have?
  - id: updateHeartbeat
    intent: Update a heartbeat monitor
    question: Can I change the interval of an existing heartbeat?
  - id: deleteHeartbeat
    intent: Delete a heartbeat monitor
    question: How do I remove a heartbeat I no longer monitor?
  - id: pingHeartbeat
    intent: Send a ping to a heartbeat
    question: How do I tell OpsGenie my service is still up?
  - id: enableHeartbeat
    intent: Enable a heartbeat monitor
    question: How do I turn an existing heartbeat back on?
  - id: disableHeartbeat
    intent: Disable a heartbeat monitor
    question: How do I pause a heartbeat without deleting it?
  phrasing_ops: 8
  slug: opsgenie-heartbeats-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, closing, and resolving incidents within the OpsGenie platform.
  name: OpsGenie Incidents API
  phrasing_intents:
  - id: createIncident
    intent: Create an incident
    question: How do I open a new incident from a monitoring alert?
  - id: listIncidents
    intent: List incidents
    question: Which incidents are still open?
  - id: getIncident
    intent: Get an incident
    question: What are the details of a specific incident?
  - id: deleteIncident
    intent: Delete an incident
    question: How do I delete an incident?
  - id: closeIncident
    intent: Close an incident
    question: How do I close an incident?
  - id: resolveIncident
    intent: Resolve an incident
    question: How do I mark an incident as resolved?
  - id: getIncidentRequestStatus
    intent: Check an incident request
    question: How do I check whether an incident creation request succeeded?
  phrasing_ops: 7
  slug: opsgenie-incidents-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, enabling, disabling, and managing integrations.
  name: OpsGenie Integrations API
  phrasing_intents:
  - id: createIntegration
    intent: Create an integration
    question: How do I create a new API integration to receive alerts from a monitoring tool?
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are configured in my OpsGenie account?
  - id: getIntegration
    intent: Get an integration
    question: What are the details of a specific integration?
  - id: updateIntegration
    intent: Update an integration
    question: How do I change the default responders on an existing integration?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I remove an integration we no longer use?
  - id: enableIntegration
    intent: Enable an integration
    question: How do I turn on an integration so it starts processing events?
  - id: disableIntegration
    intent: Disable an integration
    question: How do I pause an integration without deleting it?
  - id: authenticateIntegration
    intent: Authenticate an integration
    question: How do I verify an integration API key is valid?
  phrasing_ops: 8
  slug: opsgenie-integrations-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, listing, retrieving, and deleting maintenance windows.
  name: OpsGenie Maintenance API
  phrasing_intents:
  - id: createMaintenance
    intent: Create a maintenance window
    question: How do I suppress alert notifications during planned maintenance?
  - id: listMaintenances
    intent: List maintenance windows
    question: Which maintenance windows are active or scheduled?
  - id: getMaintenance
    intent: Get a maintenance window
    question: When does a specific maintenance window start and end?
  - id: deleteMaintenance
    intent: Delete a maintenance window
    question: How do I permanently remove a maintenance window?
  - id: cancelMaintenance
    intent: Cancel a maintenance window
    question: How do I end a maintenance window early?
  phrasing_ops: 5
  slug: opsgenie-maintenance-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for managing user notification rules and their steps.
  name: OpsGenie Notification Rules API
  phrasing_intents:
  - id: createNotificationRule
    intent: Create a notification rule
    question: How do I make a new notification rule for a user?
  - id: listNotificationRules
    intent: List a user's notification rules
    question: Which notification rules are set up for a user?
  - id: getNotificationRule
    intent: Get a notification rule
    question: What criteria and schedules does a specific notification rule have?
  - id: updateNotificationRule
    intent: Update a notification rule
    question: Can I change the schedules or repeat settings of an existing notification rule?
  - id: deleteNotificationRule
    intent: Delete a notification rule
    question: How do I remove a notification rule a user no longer needs?
  - id: enableNotificationRule
    intent: Enable a notification rule
    question: How do I turn on a notification rule that was disabled?
  - id: disableNotificationRule
    intent: Disable a notification rule
    question: Can I pause a notification rule without deleting it?
  - id: createNotificationRuleStep
    intent: Add a step to a notification rule
    question: How do I add a contact to a notification rule?
  phrasing_ops: 12
  slug: opsgenie-notification-rules-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for querying on-call participants.
  name: OpsGenie On-Call API
  phrasing_intents:
  - id: getOnCalls
    intent: Get who is on call for a schedule
    question: Who is on call for a schedule right now?
  phrasing_ops: 1
  slug: opsgenie-on-call-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for managing schedule overrides.
  name: OpsGenie Overrides API
  phrasing_intents:
  - id: createScheduleOverride
    intent: Override a schedule for a user
    question: How do I swap a teammate onto a schedule for a shift?
  - id: listScheduleOverrides
    intent: List overrides on a schedule
    question: Who is on call during an override on my schedule?
  - id: getScheduleOverride
    intent: Get a schedule override
    question: What are the details of a specific override?
  - id: updateScheduleOverride
    intent: Change a schedule override
    question: Can I extend an override that is already in place?
  - id: deleteScheduleOverride
    intent: Delete a schedule override
    question: How do I remove a temporary override from a schedule?
  phrasing_ops: 5
  slug: opsgenie-overrides-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for managing schedule rotations.
  name: OpsGenie Rotations API
  phrasing_intents:
  - id: createScheduleRotation
    intent: Add a rotation to a schedule
    question: How do I add a rotation to an existing schedule?
  - id: listScheduleRotations
    intent: List rotations in a schedule
    question: What rotations are defined in a schedule?
  - id: getScheduleRotation
    intent: Get a schedule rotation
    question: What are the details of one rotation in a schedule?
  - id: updateScheduleRotation
    intent: Update a schedule rotation
    question: Can I change the participants of an existing rotation?
  - id: deleteScheduleRotation
    intent: Delete a rotation from a schedule
    question: How do I remove a rotation from a schedule?
  phrasing_ops: 5
  slug: opsgenie-rotations-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for managing on-call schedules.
  name: OpsGenie Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Create an on-call schedule
    question: How do I create a new on-call rotation for a team?
  - id: listSchedules
    intent: List on-call schedules
    question: Which on-call schedules exist in my account?
  - id: getSchedule
    intent: Get an on-call schedule
    question: What are the details of a particular on-call schedule?
  - id: updateSchedule
    intent: Update an on-call schedule
    question: Can I rename an existing on-call schedule?
  - id: deleteSchedule
    intent: Delete an on-call schedule
    question: How do I remove an old on-call schedule?
  - id: getScheduleTimeline
    intent: Get a schedule's on-call timeline
    question: When are the on-call periods for a schedule over the next week?
  phrasing_ops: 6
  slug: opsgenie-schedules-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting services in the service catalog.
  name: OpsGenie Services API
  phrasing_intents:
  - id: createService
    intent: Add a service to the service catalog
    question: How do I add a new service to the service catalog?
  - id: listServices
    intent: List services in the service catalog
    question: Which services are in my OpsGenie service catalog?
  - id: getService
    intent: Get a service's details
    question: What are the details of a specific service?
  - id: updateService
    intent: Update a service's details
    question: Can I rename a service or change its tags?
  - id: deleteService
    intent: Delete a service from the catalog
    question: How do I remove a service from the service catalog?
  phrasing_ops: 5
  slug: opsgenie-services-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting teams and managing team membership.
  name: OpsGenie Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my alerting groups?
  - id: listTeams
    intent: List teams
    question: Which teams exist in my OpsGenie account?
  - id: getTeam
    intent: Get a team
    question: What are the details of a specific team?
  - id: updateTeam
    intent: Update a team
    question: How do I rename a team or change its description?
  - id: deleteTeam
    intent: Delete a team
    question: How do I remove a team I no longer use?
  - id: listTeamMembers
    intent: List a team's members
    question: Who are the members of a given team?
  - id: listTeamLogs
    intent: List a team's activity logs
    question: What has happened to a team recently, like changes or deletions?
  phrasing_ops: 7
  slug: opsgenie-teams-api
- baseURL: https://api.opsgenie.com
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting user accounts within the OpsGenie platform.
  name: OpsGenie Users API
  phrasing_intents:
  - id: createUser
    intent: Create a user
    question: How do I add a new person to OpsGenie?
  - id: listUsers
    intent: List users in the account
    question: Who are the users in my OpsGenie account?
  - id: getUser
    intent: Get a user's profile
    question: What role and timezone does a particular user have?
  - id: updateUser
    intent: Update a user's profile
    question: Can I change a user's role or timezone?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove someone from OpsGenie?
  - id: listUserEscalations
    intent: List escalation policies a user belongs to
    question: Which escalation policies include a given user?
  - id: listUserTeams
    intent: List teams a user belongs to
    question: Which teams is a particular user a member of?
  - id: listUserSchedules
    intent: List on-call schedules a user belongs to
    question: Which on-call schedules include a given user?
  phrasing_ops: 8
  slug: opsgenie-users-api
artifact_total: 188
asyncapis:
- description: OpsGenie sends webhook notifications for alert actions to configured webhook URLs. When alert events occur such as create, acknowledge, close, or delete, OpsGenie posts a JSON payload to the registere
  name: OpsGenie Webhook Events
  slug: opsgenie-webhook-asyncapi
collections:
- collection_type: postman
  name: OpsGenie Account API
  slug: postman-opsgenie-account-api
- collection_type: postman
  name: OpsGenie Account Alerts API
  slug: postman-opsgenie-alerts-api
- collection_type: postman
  name: OpsGenie Account Escalations API
  slug: postman-opsgenie-escalations-api
- collection_type: postman
  name: OpsGenie Account Heartbeats API
  slug: postman-opsgenie-heartbeats-api
- collection_type: postman
  name: OpsGenie Account Incidents API
  slug: postman-opsgenie-incidents-api
- collection_type: postman
  name: OpsGenie Account Integrations API
  slug: postman-opsgenie-integrations-api
- collection_type: postman
  name: OpsGenie Account Maintenance API
  slug: postman-opsgenie-maintenance-api
- collection_type: postman
  name: OpsGenie Account Notification Rules API
  slug: postman-opsgenie-notification-rules-api
- collection_type: postman
  name: OpsGenie Account On-Call API
  slug: postman-opsgenie-on-call-api
- collection_type: postman
  name: OpsGenie Account Overrides API
  slug: postman-opsgenie-overrides-api
- collection_type: postman
  name: OpsGenie Account Rotations API
  slug: postman-opsgenie-rotations-api
- collection_type: postman
  name: OpsGenie Account Schedules API
  slug: postman-opsgenie-schedules-api
- collection_type: postman
  name: OpsGenie Account Services API
  slug: postman-opsgenie-services-api
- collection_type: postman
  name: OpsGenie Account Teams API
  slug: postman-opsgenie-teams-api
- collection_type: postman
  name: OpsGenie Account Users API
  slug: postman-opsgenie-users-api
- collection_type: open
  name: OpsGenie Account API
  slug: open-opsgenie-account-api
- collection_type: open
  name: OpsGenie Account API
  slug: open-opsgenie-account
- collection_type: open
  name: OpsGenie Alert API
  slug: open-opsgenie-alert
- collection_type: open
  name: OpsGenie Account Alerts API
  slug: open-opsgenie-alerts-api
- collection_type: open
  name: OpsGenie Escalation API
  slug: open-opsgenie-escalation
- collection_type: open
  name: OpsGenie Account Escalations API
  slug: open-opsgenie-escalations-api
- collection_type: open
  name: OpsGenie Heartbeat API
  slug: open-opsgenie-heartbeat
- collection_type: open
  name: OpsGenie Account Heartbeats API
  slug: open-opsgenie-heartbeats-api
- collection_type: open
  name: OpsGenie Incident API
  slug: open-opsgenie-incident
- collection_type: open
  name: OpsGenie Account Incidents API
  slug: open-opsgenie-incidents-api
- collection_type: open
  name: OpsGenie Integration API
  slug: open-opsgenie-integration
- collection_type: open
  name: OpsGenie Account Integrations API
  slug: open-opsgenie-integrations-api
- collection_type: open
  name: OpsGenie Account Maintenance API
  slug: open-opsgenie-maintenance-api
- collection_type: open
  name: OpsGenie Maintenance API
  slug: open-opsgenie-maintenance
- collection_type: open
  name: OpsGenie Notification Rule API
  slug: open-opsgenie-notification-rule
- collection_type: open
  name: OpsGenie Account Notification Rules API
  slug: open-opsgenie-notification-rules-api
- collection_type: open
  name: OpsGenie Account On-Call API
  slug: open-opsgenie-on-call-api
- collection_type: open
  name: OpsGenie Account Overrides API
  slug: open-opsgenie-overrides-api
- collection_type: open
  name: OpsGenie Account Rotations API
  slug: open-opsgenie-rotations-api
- collection_type: open
  name: OpsGenie Schedule API
  slug: open-opsgenie-schedule
- collection_type: open
  name: OpsGenie Account Schedules API
  slug: open-opsgenie-schedules-api
- collection_type: open
  name: OpsGenie Service API
  slug: open-opsgenie-service
- collection_type: open
  name: OpsGenie Account Services API
  slug: open-opsgenie-services-api
- collection_type: open
  name: OpsGenie Team API
  slug: open-opsgenie-team
- collection_type: open
  name: OpsGenie Account Teams API
  slug: open-opsgenie-teams-api
- collection_type: open
  name: OpsGenie User API
  slug: open-opsgenie-user
- collection_type: open
  name: OpsGenie Account Users API
  slug: open-opsgenie-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/opsgenie/plans/opsgenie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opsgenie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opsgenie/rate-limits/opsgenie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opsgenie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opsgenie/finops/opsgenie-finops.yml
  title: ''
  type: FinOps
  url: finops/opsgenie-finops.yml
- group: other
  href: https://artifacts.apis.io/opsgenie/capabilities/opsgenie-capability-edges.yml
  title: OpsGenie Business Capability Map
  type: CapabilityMap
  url: capabilities/opsgenie-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/opsgenie/overview
- group: agent
  href: https://artifacts.apis.io/opsgenie/agentic-access/opsgenie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opsgenie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opsgenie/security/opsgenie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opsgenie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opsgenie/security/opsgenie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsgenie-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opsgenie/authentication/opsgenie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opsgenie-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opsgenie
- group: start
  title: OpsGenie Documentation Portal
  type: Portal
  url: https://docs.opsgenie.com/
- group: docs
  title: OpsGenie Documentation
  type: Documentation
  url: https://docs.opsgenie.com/docs
- group: company
  title: OpsGenie Website
  type: Website
  url: https://www.atlassian.com/software/opsgenie
- group: commercial
  title: Atlassian Privacy Policy
  type: PrivacyPolicy
  url: https://www.atlassian.com/legal/privacy-policy
- group: commercial
  title: Atlassian Terms of Service
  type: TermsOfService
  url: https://www.atlassian.com/legal/software-license-agreement
- group: operate
  title: Atlassian OpsGenie Support
  type: Support
  url: https://support.atlassian.com/opsgenie/
- group: company
  title: Atlassian Blog
  type: Blog
  url: https://www.atlassian.com/blog
- group: start
  title: OpsGenie Login
  type: Login
  url: https://app.opsgenie.com/auth/login
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.opsgenie.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/opsgenie/terms/opsgenie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opsgenie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opsgenie/eligibility/opsgenie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opsgenie-eligibility.yml
created: '2025-03-01'
description: OpsGenie is an incident management and alerting platform, now part of Atlassian, that helps operations teams manage on-call schedules, route alerts, and coordinate incident response. The OpsGenie developer platform provides a comprehensive set of REST APIs for programmatically managing alerts, incidents, teams, schedules, escalations, integrations, heartbeats, services, notification rules, accounts, and maintenance windows.
features:
- 'Free: 5 users, 1 schedule, 1 escalation policy'
- 'Essentials: $9.45/user/mo'
- 'Standard: $19.95/user/mo with stakeholder comms + dashboards'
- 'Enterprise: $31.90/user/mo with PIRs, audit logs, ServiceNow'
- 'End-of-life: new sales ended 2025-06-04; migrate to JSM/Compass by 2027-04-05'
- REST API at api.opsgenie.com (eu/us regions)
- 'Alerts API: 60 req/min standard, up to 10K req/min for HV integrations'
- 'Other endpoints: 600 req/min/key'
- 200+ integrations with monitoring tools
- On-call schedules with rotations
- Escalation policies with multi-channel notification
- Heartbeat monitoring (Standard+)
- Status pages built-in (Essentials+)
- Post-incident reviews (Enterprise)
- Audit logs (Enterprise)
- GenieKey-based authentication (per integration)
finops:
- has_sources: true
  method: generated
  name: OpsGenie Finops
  primary_unit: ''
  service_category: Incident Response
  slug: opsgenie-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opsgenie.png
json_schemas:
- name: Account
  property_count: 3
  slug: opsgenie-account
- name: AddDetailsRequest
  property_count: 4
  slug: opsgenie-adddetailsrequest
- name: AddNoteRequest
  property_count: 3
  slug: opsgenie-addnoterequest
- name: AddResponderRequest
  property_count: 4
  slug: opsgenie-addresponderrequest
- name: AddTagsRequest
  property_count: 4
  slug: opsgenie-addtagsrequest
- name: OpsGenie Alert
  property_count: 25
  slug: opsgenie-alert
- name: AlertActionRequest
  property_count: 3
  slug: opsgenie-alertactionrequest
- name: AssignAlertRequest
  property_count: 4
  slug: opsgenie-assignalertrequest
- name: AsyncRequestResponse
  property_count: 3
  slug: opsgenie-asyncrequestresponse
- name: CloseAlertRequest
  property_count: 3
  slug: opsgenie-closealertrequest
- name: CloseIncidentRequest
  property_count: 1
  slug: opsgenie-closeincidentrequest
- name: CountAlertsResponse
  property_count: 3
  slug: opsgenie-countalertsresponse
- name: CreateAlertRequest
  property_count: 13
  slug: opsgenie-createalertrequest
- name: CreateEscalationRequest
  property_count: 5
  slug: opsgenie-createescalationrequest
- name: CreateHeartbeatRequest
  property_count: 9
  slug: opsgenie-createheartbeatrequest
- name: CreateIncidentRequest
  property_count: 9
  slug: opsgenie-createincidentrequest
- name: CreateIntegrationRequest
  property_count: 8
  slug: opsgenie-createintegrationrequest
- name: CreateIntegrationResponse
  property_count: 3
  slug: opsgenie-createintegrationresponse
- name: CreateMaintenanceRequest
  property_count: 3
  slug: opsgenie-createmaintenancerequest
- name: CreateNotificationRuleRequest
  property_count: 10
  slug: opsgenie-createnotificationrulerequest
- name: CreateNotificationRuleResponse
  property_count: 3
  slug: opsgenie-createnotificationruleresponse
- name: CreateNotificationRuleStepRequest
  property_count: 3
  slug: opsgenie-createnotificationrulesteprequest
- name: CreateOverrideRequest
  property_count: 4
  slug: opsgenie-createoverriderequest
- name: CreateRotationRequest
  property_count: 7
  slug: opsgenie-createrotationrequest
- name: CreateScheduleRequest
  property_count: 6
  slug: opsgenie-createschedulerequest
- name: CreateServiceRequest
  property_count: 5
  slug: opsgenie-createservicerequest
- name: CreateTeamRequest
  property_count: 3
  slug: opsgenie-createteamrequest
- name: CreateUserRequest
  property_count: 10
  slug: opsgenie-createuserrequest
- name: ErrorResponse
  property_count: 3
  slug: opsgenie-errorresponse
- name: EscalateAlertRequest
  property_count: 4
  slug: opsgenie-escalatealertrequest
- name: Escalation
  property_count: 6
  slug: opsgenie-escalation
- name: EscalationRule
  property_count: 4
  slug: opsgenie-escalationrule
- name: GetAccountResponse
  property_count: 3
  slug: opsgenie-getaccountresponse
- name: GetAlertResponse
  property_count: 3
  slug: opsgenie-getalertresponse
- name: GetEscalationResponse
  property_count: 3
  slug: opsgenie-getescalationresponse
- name: GetIncidentResponse
  property_count: 3
  slug: opsgenie-getincidentresponse
- name: GetIntegrationResponse
  property_count: 3
  slug: opsgenie-getintegrationresponse
- name: GetMaintenanceResponse
  property_count: 3
  slug: opsgenie-getmaintenanceresponse
- name: GetNotificationRuleResponse
  property_count: 3
  slug: opsgenie-getnotificationruleresponse
- name: GetNotificationRuleStepResponse
  property_count: 3
  slug: opsgenie-getnotificationrulestepresponse
- name: GetOnCallsResponse
  property_count: 3
  slug: opsgenie-getoncallsresponse
- name: GetOverrideResponse
  property_count: 3
  slug: opsgenie-getoverrideresponse
- name: GetRotationResponse
  property_count: 3
  slug: opsgenie-getrotationresponse
- name: GetScheduleResponse
  property_count: 3
  slug: opsgenie-getscheduleresponse
- name: GetServiceResponse
  property_count: 3
  slug: opsgenie-getserviceresponse
- name: GetTeamResponse
  property_count: 3
  slug: opsgenie-getteamresponse
- name: GetUserResponse
  property_count: 3
  slug: opsgenie-getuserresponse
- name: OpsGenie Heartbeat
  property_count: 11
  slug: opsgenie-heartbeat
- name: HeartbeatResponse
  property_count: 3
  slug: opsgenie-heartbeatresponse
- name: OpsGenie Incident
  property_count: 15
  slug: opsgenie-incident
- name: IncidentActionRequest
  property_count: 1
  slug: opsgenie-incidentactionrequest
- name: Integration
  property_count: 9
  slug: opsgenie-integration
- name: ListAlertLogsResponse
  property_count: 4
  slug: opsgenie-listalertlogsresponse
- name: ListAlertNotesResponse
  property_count: 4
  slug: opsgenie-listalertnotesresponse
- name: ListAlertRecipientsResponse
  property_count: 3
  slug: opsgenie-listalertrecipientsresponse
- name: ListAlertsResponse
  property_count: 4
  slug: opsgenie-listalertsresponse
- name: ListAttachmentsResponse
  property_count: 3
  slug: opsgenie-listattachmentsresponse
- name: ListEscalationsResponse
  property_count: 3
  slug: opsgenie-listescalationsresponse
- name: ListHeartbeatsResponse
  property_count: 3
  slug: opsgenie-listheartbeatsresponse
- name: ListIncidentsResponse
  property_count: 4
  slug: opsgenie-listincidentsresponse
- name: ListIntegrationsResponse
  property_count: 3
  slug: opsgenie-listintegrationsresponse
- name: ListMaintenancesResponse
  property_count: 3
  slug: opsgenie-listmaintenancesresponse
- name: ListNotificationRulesResponse
  property_count: 3
  slug: opsgenie-listnotificationrulesresponse
- name: ListNotificationRuleStepsResponse
  property_count: 3
  slug: opsgenie-listnotificationrulestepsresponse
- name: ListOverridesResponse
  property_count: 3
  slug: opsgenie-listoverridesresponse
- name: ListRotationsResponse
  property_count: 3
  slug: opsgenie-listrotationsresponse
- name: ListSchedulesResponse
  property_count: 4
  slug: opsgenie-listschedulesresponse
- name: ListServicesResponse
  property_count: 5
  slug: opsgenie-listservicesresponse
- name: ListTeamLogsResponse
  property_count: 4
  slug: opsgenie-listteamlogsresponse
- name: ListTeamMembersResponse
  property_count: 3
  slug: opsgenie-listteammembersresponse
- name: ListTeamsResponse
  property_count: 3
  slug: opsgenie-listteamsresponse
- name: ListUserEscalationsResponse
  property_count: 3
  slug: opsgenie-listuserescalationsresponse
- name: ListUserSchedulesResponse
  property_count: 3
  slug: opsgenie-listuserschedulesresponse
- name: ListUsersResponse
  property_count: 5
  slug: opsgenie-listusersresponse
- name: ListUserTeamsResponse
  property_count: 3
  slug: opsgenie-listuserteamsresponse
- name: Maintenance
  property_count: 5
  slug: opsgenie-maintenance
- name: NotificationCriteria
  property_count: 2
  slug: opsgenie-notificationcriteria
- name: NotificationRule
  property_count: 9
  slug: opsgenie-notificationrule
- name: NotificationRuleStep
  property_count: 4
  slug: opsgenie-notificationrulestep
- name: Paging
  property_count: 3
  slug: opsgenie-paging
- name: RequestStatusResponse
  property_count: 3
  slug: opsgenie-requeststatusresponse
- name: Responder
  property_count: 4
  slug: opsgenie-responder
- name: Rotation
  property_count: 8
  slug: opsgenie-rotation
- name: Schedule
  property_count: 7
  slug: opsgenie-schedule
- name: ScheduleTimelineResponse
  property_count: 3
  slug: opsgenie-scheduletimelineresponse
- name: Service
  property_count: 7
  slug: opsgenie-service
- name: SnoozeAlertRequest
  property_count: 4
  slug: opsgenie-snoozealertrequest
- name: SuccessResponse
  property_count: 3
  slug: opsgenie-successresponse
- name: Team
  property_count: 5
  slug: opsgenie-team
- name: TeamMember
  property_count: 2
  slug: opsgenie-teammember
- name: TimeRestriction
  property_count: 2
  slug: opsgenie-timerestriction
- name: UpdateEscalationRequest
  property_count: 5
  slug: opsgenie-updateescalationrequest
- name: UpdateHeartbeatRequest
  property_count: 8
  slug: opsgenie-updateheartbeatrequest
- name: UpdateIntegrationRequest
  property_count: 7
  slug: opsgenie-updateintegrationrequest
- name: UpdateNotificationRuleRequest
  property_count: 9
  slug: opsgenie-updatenotificationrulerequest
- name: UpdateNotificationRuleStepRequest
  property_count: 3
  slug: opsgenie-updatenotificationrulesteprequest
- name: UpdateOverrideRequest
  property_count: 4
  slug: opsgenie-updateoverriderequest
- name: UpdateRotationRequest
  property_count: 6
  slug: opsgenie-updaterotationrequest
- name: UpdateScheduleRequest
  property_count: 5
  slug: opsgenie-updateschedulerequest
- name: UpdateServiceRequest
  property_count: 4
  slug: opsgenie-updateservicerequest
- name: UpdateTeamRequest
  property_count: 3
  slug: opsgenie-updateteamrequest
- name: UpdateUserRequest
  property_count: 8
  slug: opsgenie-updateuserrequest
- name: User
  property_count: 12
  slug: opsgenie-user
json_structures:
- name: OpsGenie Structure
  property_count: 0
  slug: opsgenie-structure
jsonld:
- class_count: 0
  name: Opsgenie Context
  property_count: 10
  slug: opsgenie-context
layout: provider
modified: '2026-05-19'
name: OpsGenie
nav: Providers
network: true
overview: 'OpsGenie publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Alerts API, Escalations API, and 12 more. Tagged areas include Alerts, Incident Management, Monitoring, On-Call, and Incident Response.


  The OpsGenie catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  OpsGenie''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 16 more developer resources.'
plans:
- name: OpsGenie Plans Pricing
  plan_count: 5
  slug: opsgenie-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: OpsGenie Rate Limits
  slug: opsgenie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: OpsGenie — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: opsgenie-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: OpsGenie — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: opsgenie-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.09
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 76.9
    developer_ergonomics: 38.4
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opsgenie/opsgenie-2026-06-20T191103.png
security:
- kind: authentication
  name: OpsGenie Authentication
  slug: opsgenie-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpsGenie Domain Security
  slug: opsgenie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpsGenie Vulnerability Disclosure
  slug: opsgenie-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opsgenie
tags:
- Alerts
- Incident Management
- Monitoring
- On-Call
- Incident Response
website: https://www.atlassian.com/software/opsgenie
---
