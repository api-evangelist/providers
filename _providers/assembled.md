---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    openapi_examples: partial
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Assembled Agentic Access
  operation_count: 70
  slug: assembled-agentic-access
  summary_line: 70 operations · 41 acting
api_count: 4
apis:
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Manage agents (people) in the Assembled workforce. List, retrieve, create, and update agents along with their roles, channels, skills, and team assignments. The People API is the entry point for synci
  name: Assembled People API
  phrasing_intents:
  - id: listPeople
    intent: List agents in the workforce
    question: Which agents are in my Assembled workforce?
  - id: createPeople
    intent: Add agents to the workforce
    question: How do I add new agents to Assembled?
  - id: getPerson
    intent: Get an agent's profile
    question: What role and channels does a specific agent have?
  - id: updatePerson
    intent: Update an agent's attributes
    question: How do I change an agent's role or channels?
  phrasing_ops: 4
  slug: assembled-people-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Read and write real-time agent state used to drive adherence reporting, live dashboards, and dynamic routing. Supports bulk state ingestion from upstream telephony and CRM platforms, a condensed non-o
  name: Assembled Agent State API
  phrasing_intents:
  - id: getAgentStates
    intent: Get agent states for a time range
    question: What state was each agent in during a given shift?
  - id: postAgentState
    intent: Update an agent's state (deprecated)
    question: Can I still update an agent's state with the older single-state endpoint?
  - id: bulkUpdateAgentStates
    intent: Submit a batch of agent states
    question: How do I ingest agent state records from my telephony system in bulk?
  - id: getCondensedTimeline
    intent: Get a non-overlapping state timeline
    question: Can I get a condensed timeline of agent state changes without overlaps?
  - id: editAgentState
    intent: Insert, update or delete agent states
    question: Can I insert a new agent state or delete an existing one in one call?
  - id: getEditHistory
    intent: Get the agent state edit history
    question: Who changed agent states and when?
  phrasing_ops: 6
  slug: assembled-agent-state-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: 'Create, list, and delete activities — the scheduled shifts, breaks, time off, training, and meetings that make up an agent''s calendar. Includes bulk creation, soft-delete semantics, and management of '
  name: Assembled Activities API
  phrasing_intents:
  - id: listActivities
    intent: List an agent's activities over a period
    question: What did a set of agents do across several queues between two times?
  - id: createActivity
    intent: Create a single activity
    question: How do I add one shift or break to an agent's schedule?
  - id: deleteActivities
    intent: Soft-delete activities by ID
    question: How do I remove activities from a schedule without deleting them?
  - id: bulkCreateActivities
    intent: Create many activities in one request
    question: Can I add a batch of shifts or breaks to the schedule at once?
  phrasing_ops: 4
  slug: assembled-activities-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Retrieve Assembled's ML-generated forecasts, forecast totals, manual adjustments, and detected outliers. The forecasted-vs-actuals endpoint compares predicted to realised volume so support leaders can
  name: Assembled Forecasts API
  phrasing_intents:
  - id: listForecasts
    intent: Get forecasted workload for a time range
    question: How many agents are forecasted to be busy on a given day?
  phrasing_ops: 1
  slug: assembled-forecasts-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Programmatically create, list, and cancel time-off requests, and pull a stream of time-off updates for downstream HRIS or payroll synchronisation. The endpoint underpins the automated time-off and shi
  name: Assembled Time Off API
  phrasing_intents:
  - id: createTimeOff
    intent: Request time off for an agent
    question: How do I book a vacation or leave block on an agent's schedule?
  - id: listTimeOffRequests
    intent: List an agent's time off requests
    question: Which leave requests have I submitted?
  - id: cancelTimeOffRequest
    intent: Cancel a time off request
    question: How do I withdraw a leave request?
  - id: listTimeOffUpdates
    intent: List changes to time off
    question: What has changed on my time off requests recently?
  phrasing_ops: 4
  slug: assembled-time-off-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Create and list staffing requirements that express how many agents are needed by queue, site, team, or skill across time intervals. Requirement types describe the family of need (for example, headcoun
  name: Assembled Requirements API
  phrasing_intents:
  - id: listRequirements
    intent: List staffing requirements for a time window
    question: How many agents do I need on a queue for a given shift?
  - id: createRequirement
    intent: Create a staffing requirement
    question: How do I add a staffing requirement for a queue?
  phrasing_ops: 2
  slug: assembled-requirements-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Bulk-ingest and bulk-update customer conversation records — phone, email, chat, SMS, social, and back-office — so they can be associated with agents, queues, and channels for reporting, QA, and analyt
  name: Assembled Conversations API
  phrasing_intents:
  - id: bulkUpsertConversations
    intent: Create or overwrite conversation records in bulk
    question: How do I create many conversation records at once?
  - id: bulkUpdateConversations
    intent: Update existing conversations by external ID
    question: How do I update conversations that already exist?
  phrasing_ops: 2
  slug: assembled-conversations-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Asynchronously generate and retrieve structured reports including adherence, ticket statistics, and handle times. Reports are kicked off with a POST /v0/reports/:reportType call and polled via GET /v0
  name: Assembled Reports API
  phrasing_intents:
  - id: startReport
    intent: Start generating a structured report
    question: How do I kick off a structured report like a daily summary?
  - id: getReport
    intent: Retrieve a generated report
    question: How do I fetch a report once it's finished generating?
  phrasing_ops: 2
  slug: assembled-reports-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Types/categories of activity
  name: Assembled Activity Types API
  phrasing_intents:
  - id: listActivityTypes
    intent: List activity types
    question: What activity types are defined in my organization?
  - id: createActivityType
    intent: Create an activity type
    question: How do I add a new activity type like Training or Meeting?
  - id: deleteActivityType
    intent: Delete an activity type
    question: How do I remove an activity type I no longer use?
  phrasing_ops: 3
  slug: assembled-activity-types-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Map platform IDs to Assembled people
  name: Assembled Agent Associations API
  phrasing_intents:
  - id: createAgentAssociations
    intent: Link platform IDs to agent IDs
    question: How do I connect a Zendesk user ID to an Assembled agent?
  phrasing_ops: 1
  slug: assembled-agent-associations-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Assist Articles API from Assembled — 2 operation(s) for assist articles.
  name: Assembled Assist Articles API
  phrasing_intents:
  - id: createAssistArticle
    intent: Create an AI knowledge article
    question: How do I add a new article to the AI knowledge base?
  - id: updateAssistArticle
    intent: Update an AI knowledge article
    question: Can I edit an existing article in the AI knowledge base?
  - id: deleteAssistArticle
    intent: Delete an AI knowledge article
    question: How do I remove an article from the AI knowledge base?
  phrasing_ops: 3
  slug: assembled-assist-articles-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Assist Conversations API from Assembled — 2 operation(s) for assist conversations.
  name: Assembled Assist Conversations API
  phrasing_intents:
  - id: listAssistConversations
    intent: List AI-assisted conversations
    question: Which AI-assisted conversations have been handled?
  - id: getAssistConversationHandoff
    intent: Get the handoff payload for an AI-assisted conversation
    question: What handoff payload was generated for an AI-assisted conversation?
  phrasing_ops: 2
  slug: assembled-assist-conversations-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Assist Replies API from Assembled — 1 operation(s) for assist replies.
  name: Assembled Assist Replies API
  phrasing_intents:
  - id: submitAssistReply
    intent: Post an AI-generated reply
    question: Can I post an AI-generated reply to a conversation?
  phrasing_ops: 1
  slug: assembled-assist-replies-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Assist Responses API from Assembled — 2 operation(s) for assist responses.
  name: Assembled Assist Responses API
  phrasing_intents:
  - id: submitAssistResponse
    intent: Submit an AI agent's chat response
    question: How does an AI agent send a reply back to a customer conversation?
  - id: getAssistResponseHandoff
    intent: Get handoff payloads for escalated responses
    question: What handoff payload was sent when an AI agent escalated a conversation?
  phrasing_ops: 2
  slug: assembled-assist-responses-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Audit trail of schedule modifications
  name: Assembled Event Changes API
  phrasing_intents:
  - id: listEventChanges
    intent: List schedule change events
    question: Who changed which schedule events and when?
  phrasing_ops: 1
  slug: assembled-event-changes-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Forecast Adjustments API from Assembled — 3 operation(s) for forecast adjustments.
  name: Assembled Forecast Adjustments API
  phrasing_intents:
  - id: listForecastAdjustments
    intent: List forecast adjustments
    question: What forecast adjustments have been made to my schedule?
  - id: bulkCreateForecastAdjustments
    intent: Create forecast adjustments in bulk
    question: How do I add many forecast adjustments at once?
  - id: deleteForecastAdjustment
    intent: Delete a forecast adjustment
    question: How do I remove a forecast adjustment?
  phrasing_ops: 3
  slug: assembled-forecast-adjustments-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Forecast Outliers API from Assembled — 3 operation(s) for forecast outliers.
  name: Assembled Forecast Outliers API
  phrasing_intents:
  - id: listForecastOutliers
    intent: List forecast outliers
    question: Which forecast outliers have been detected for my schedule?
  - id: bulkCreateForecastOutliers
    intent: Create forecast outliers in bulk
    question: How do I create several forecast outliers at once?
  - id: deleteForecastOutlier
    intent: Delete a forecast outlier
    question: How do I remove an outlier prediction from a forecast?
  phrasing_ops: 3
  slug: assembled-forecast-outliers-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Forecast Totals API from Assembled — 2 operation(s) for forecast totals.
  name: Assembled Forecast Totals API
  phrasing_intents:
  - id: listForecastTotals
    intent: List forecast totals
    question: How much forecasted time is scheduled between two dates?
  - id: createForecastTotals
    intent: Create forecast totals
    question: How do I add forecast totals for a date range?
  - id: getForecastTotal
    intent: Get a forecast total
    question: What does one forecast total record contain?
  - id: deleteForecastTotal
    intent: Delete a forecast total
    question: How do I delete a forecast total?
  phrasing_ops: 4
  slug: assembled-forecast-totals-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Forecasts Vs Actuals API from Assembled — 1 operation(s) for forecasts vs actuals.
  name: Assembled Forecasts Vs Actuals API
  phrasing_intents:
  - id: getForecastedVsActuals
    intent: Compare forecasted vs actuals for a time range
    question: How do I see forecasted vs actual activity hours for a queue over a period?
  phrasing_ops: 1
  slug: assembled-forecasts-vs-actuals-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Quality Assurance API from Assembled — 1 operation(s) for quality assurance.
  name: Assembled Quality Assurance API
  phrasing_intents:
  - id: bulkUploadQaScores
    intent: Upload QA scores from an external tool
    question: How do I send scores from Klaus or Rippit back into Assembled?
  phrasing_ops: 1
  slug: assembled-quality-assurance-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Queues API from Assembled — 2 operation(s) for queues.
  name: Assembled Queues API
  phrasing_intents:
  - id: listQueues
    intent: List queues (channels and case types)
    question: Which queues exist in my organization?
  - id: createQueue
    intent: Create a queue
    question: How do I add a new queue for a channel or case type?
  - id: deleteQueues
    intent: Delete queues
    question: How do I delete several queues at once?
  - id: updateQueue
    intent: Update a queue
    question: How do I rename an existing queue?
  phrasing_ops: 4
  slug: assembled-queues-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Requirement Types API from Assembled — 1 operation(s) for requirement types.
  name: Assembled Requirement Types API
  phrasing_intents:
  - id: listRequirementTypes
    intent: List requirement types
    question: What requirement types are defined for scheduling?
  phrasing_ops: 1
  slug: assembled-requirement-types-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: Available roles that can be assigned to people
  name: Assembled Roles API
  phrasing_intents:
  - id: listRoles
    intent: List activity roles
    question: What roles are available for scheduling activities?
  phrasing_ops: 1
  slug: assembled-roles-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Sites API from Assembled — 2 operation(s) for sites.
  name: Assembled Sites API
  phrasing_intents:
  - id: listSites
    intent: List sites
    question: Which sites are configured in Assembled?
  - id: createSite
    intent: Create a site
    question: How do I add a new site for a location?
  - id: deleteSites
    intent: Delete sites
    question: How do I delete several sites at once?
  - id: updateSite
    intent: Update a site
    question: How do I change the timezone of an existing site?
  phrasing_ops: 4
  slug: assembled-sites-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Skills API from Assembled — 2 operation(s) for skills.
  name: Assembled Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills
    question: Which skills are configured for routing?
  - id: createSkill
    intent: Create a skill
    question: How do I add a new skill for routing?
  - id: deleteSkills
    intent: Delete skills
    question: How do I remove several skills at once?
  - id: updateSkill
    intent: Update a skill
    question: How do I rename an existing skill?
  phrasing_ops: 4
  slug: assembled-skills-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Teams API from Assembled — 2 operation(s) for teams.
  name: Assembled Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams are set up in Assembled?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for routing?
  - id: deleteTeams
    intent: Delete teams
    question: How do I delete several teams at once?
  - id: updateTeam
    intent: Update a team
    question: How do I rename an existing team?
  phrasing_ops: 4
  slug: assembled-teams-api
- baseURL: https://api.assembledhq.com
  baseurl_source: spec
  description: The Working Hours API from Assembled — 2 operation(s) for working hours.
  name: Assembled Working Hours API
  phrasing_intents:
  - id: listWorkingHours
    intent: List working hours rules
    question: What working hours rules apply to my agents?
  - id: getWorkingHoursRule
    intent: Get a working hours rule
    question: What days and hours does a specific working hours rule cover?
  phrasing_ops: 2
  slug: assembled-working-hours-api
arazzos:
- description: Find an agent in the workforce, read their full profile, then patch their attributes.
  name: Assembled Update an Agent Profile
  slug: assembled-agent-profile-update-workflow
- description: Confirm an agent exists, map upstream platform identifiers to them, then read back the linked record.
  name: Assembled Associate Platform IDs to an Agent
  slug: assembled-associate-agent-platforms-workflow
- description: List the activities scheduled in a window, then pull the audit trail of changes to them.
  name: Assembled Audit Schedule Changes
  slug: assembled-audit-schedule-changes-workflow
- description: List pending time-off requests and cancel the first one, branching on whether any exist.
  name: Assembled Review and Cancel a Time Off Request
  slug: assembled-cancel-time-off-workflow
- description: Read the volume forecast for a window, resolve a requirement type, then create a staffing requirement.
  name: Assembled Turn a Forecast into a Staffing Requirement
  slug: assembled-forecast-to-requirement-workflow
- description: Start an async report job, then fetch the result, branching on completion status.
  name: Assembled Generate and Retrieve a Report
  slug: assembled-generate-report-workflow
- description: Bulk-upsert customer conversation records, then bulk-update them with enriched fields.
  name: Assembled Ingest and Enrich Conversations
  slug: assembled-ingest-conversations-workflow
- description: Create a forecast total for a queue window, list totals to find it, then fetch it in full.
  name: Assembled Create and Read a Forecast Total
  slug: assembled-manage-forecast-total-workflow
- description: Resolve an available role, create a new agent, then read back the created record.
  name: Assembled Provision a New Agent
  slug: assembled-provision-agent-workflow
- description: Create a routing queue, pick an active agent, then schedule an activity routed to that queue.
  name: Assembled Provision a Queue and Staff It
  slug: assembled-provision-queue-and-staff-workflow
- description: Confirm the agent exists, create a time-off request, then verify it in the request list.
  name: Assembled Request Time Off for an Agent
  slug: assembled-request-time-off-workflow
- description: List the working-hours rules for an agent, then fetch the first rule in full.
  name: Assembled Review an Agent's Working Hours
  slug: assembled-review-working-hours-workflow
- description: Resolve an activity type, create a scheduled activity, then list it back on the calendar.
  name: Assembled Schedule an Agent Shift
  slug: assembled-schedule-agent-shift-workflow
- description: Pick an active agent from the workforce, then schedule a shift activity for them.
  name: Assembled Staff a Shift for a Workforce Agent
  slug: assembled-staff-agent-shift-workflow
- description: Confirm an agent exists, push a batch of state records, then read back the condensed timeline.
  name: Assembled Stream and Verify Agent State
  slug: assembled-stream-agent-state-workflow
artifact_total: 134
collections:
- collection_type: postman
  name: Assembled Activities API
  slug: postman-assembled-activities-api
- collection_type: postman
  name: Assembled Agent State API
  slug: postman-assembled-agent-state-api
- collection_type: postman
  name: Assembled Assist API
  slug: postman-assembled-assist-api
- collection_type: postman
  name: Assembled Conversations API
  slug: postman-assembled-conversations-api
- collection_type: postman
  name: Assembled Filters API
  slug: postman-assembled-filters-api
- collection_type: postman
  name: Assembled Forecasts API
  slug: postman-assembled-forecasts-api
- collection_type: postman
  name: Assembled People API
  slug: postman-assembled-people-api
- collection_type: postman
  name: Assembled QA API
  slug: postman-assembled-qa-api
- collection_type: postman
  name: Assembled Reports API
  slug: postman-assembled-reports-api
- collection_type: postman
  name: Assembled Requirements API
  slug: postman-assembled-requirements-api
- collection_type: postman
  name: Assembled Scheduling Rules API
  slug: postman-assembled-scheduling-rules-api
- collection_type: postman
  name: Assembled Time Off API
  slug: postman-assembled-time-off-api
- collection_type: open
  name: Assembled Activities API
  slug: open-assembled-activities-api
- collection_type: open
  name: Assembled Activities Activity Types API
  slug: open-assembled-activity-types-api
- collection_type: open
  name: Assembled Activities Agent Associations API
  slug: open-assembled-agent-associations-api
- collection_type: open
  name: Assembled Activities Agent State API
  slug: open-assembled-agent-state-api
- collection_type: open
  name: Assembled Assist API
  slug: open-assembled-assist-api
- collection_type: open
  name: Assembled Activities Assist Articles API
  slug: open-assembled-assist-articles-api
- collection_type: open
  name: Assembled Activities Assist Conversations API
  slug: open-assembled-assist-conversations-api
- collection_type: open
  name: Assembled Activities Assist Replies API
  slug: open-assembled-assist-replies-api
- collection_type: open
  name: Assembled Activities Assist Responses API
  slug: open-assembled-assist-responses-api
- collection_type: open
  name: Assembled Activities Conversations API
  slug: open-assembled-conversations-api
- collection_type: open
  name: Assembled Activities Event Changes API
  slug: open-assembled-event-changes-api
- collection_type: open
  name: Assembled Filters API
  slug: open-assembled-filters-api
- collection_type: open
  name: Assembled Activities Forecast Adjustments API
  slug: open-assembled-forecast-adjustments-api
- collection_type: open
  name: Assembled Activities Forecast Outliers API
  slug: open-assembled-forecast-outliers-api
- collection_type: open
  name: Assembled Activities Forecast Totals API
  slug: open-assembled-forecast-totals-api
- collection_type: open
  name: Assembled Activities Forecasts API
  slug: open-assembled-forecasts-api
- collection_type: open
  name: Assembled Activities Forecasts Vs Actuals API
  slug: open-assembled-forecasts-vs-actuals-api
- collection_type: open
  name: Assembled Activities People API
  slug: open-assembled-people-api
- collection_type: open
  name: Assembled QA API
  slug: open-assembled-qa-api
- collection_type: open
  name: Assembled Activities Quality Assurance API
  slug: open-assembled-quality-assurance-api
- collection_type: open
  name: Assembled Activities Queues API
  slug: open-assembled-queues-api
- collection_type: open
  name: Assembled Activities Reports API
  slug: open-assembled-reports-api
- collection_type: open
  name: Assembled Activities Requirement Types API
  slug: open-assembled-requirement-types-api
- collection_type: open
  name: Assembled Activities Requirements API
  slug: open-assembled-requirements-api
- collection_type: open
  name: Assembled Activities Roles API
  slug: open-assembled-roles-api
- collection_type: open
  name: Assembled Scheduling Rules API
  slug: open-assembled-scheduling-rules-api
- collection_type: open
  name: Assembled Activities Sites API
  slug: open-assembled-sites-api
- collection_type: open
  name: Assembled Activities Skills API
  slug: open-assembled-skills-api
- collection_type: open
  name: Assembled Activities Teams API
  slug: open-assembled-teams-api
- collection_type: open
  name: Assembled Activities Time Off API
  slug: open-assembled-time-off-api
- collection_type: open
  name: Assembled Activities Working Hours API
  slug: open-assembled-working-hours-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assembled.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assembled.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/assembled/rules/assembled-rules.yml
  title: ''
  type: Spectral
  url: rules/assembled-rules.yml
- group: design
  href: https://artifacts.apis.io/assembled/rules/assembled-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/assembled-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/assembled/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/assembled/data-model/assembled-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assembled-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.assembled.com/security
- group: design
  href: https://artifacts.apis.io/assembled/errors/assembled-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assembled-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assembled/conformance/assembled-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assembled-conformance.yml
- group: other
  href: https://artifacts.apis.io/assembled/overlays/assembled-activities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/assembled-activities-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/assembled/llms/assembled-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assembled-llms.txt
- group: auth
  href: https://artifacts.apis.io/assembled/well-known/assembled-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assembled-app-security.txt
- group: auth
  href: https://artifacts.apis.io/assembled/well-known/assembled-app-assembledhq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assembled-app-assembledhq-com-security.txt
- group: agent
  href: https://artifacts.apis.io/assembled/well-known/assembled-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assembled-well-known.yml
- group: other
  href: https://artifacts.apis.io/assembled/hosts/assembled-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assembled-hosts.yml
- group: build
  href: https://artifacts.apis.io/assembled/integrations/assembled-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/assembled-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/assembled/vendors/assembled-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assembled-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.assembled.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.assembled.com/whats-new
- group: other
  href: https://artifacts.apis.io/assembled/capabilities/assembled-capability-edges.yml
  title: Assembled Business Capability Map
  type: CapabilityMap
  url: capabilities/assembled-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/assembled/agentic-access/assembled-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assembled-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/assembled/security/assembled-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assembled-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assembled/security/assembled-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assembled-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assembled/security/assembled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assembled-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/assembled/authentication/assembled-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assembled-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/assembled/overview
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-agent-profile-update-workflow.yml
  title: Assembled Update an Agent Profile
  type: Arazzo
  url: arazzo/assembled-agent-profile-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-associate-agent-platforms-workflow.yml
  title: Assembled Associate Platform IDs to an Agent
  type: Arazzo
  url: arazzo/assembled-associate-agent-platforms-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-audit-schedule-changes-workflow.yml
  title: Assembled Audit Schedule Changes
  type: Arazzo
  url: arazzo/assembled-audit-schedule-changes-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-cancel-time-off-workflow.yml
  title: Assembled Review and Cancel a Time Off Request
  type: Arazzo
  url: arazzo/assembled-cancel-time-off-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-forecast-to-requirement-workflow.yml
  title: Assembled Turn a Forecast into a Staffing Requirement
  type: Arazzo
  url: arazzo/assembled-forecast-to-requirement-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-generate-report-workflow.yml
  title: Assembled Generate and Retrieve a Report
  type: Arazzo
  url: arazzo/assembled-generate-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-ingest-conversations-workflow.yml
  title: Assembled Ingest and Enrich Conversations
  type: Arazzo
  url: arazzo/assembled-ingest-conversations-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-manage-forecast-total-workflow.yml
  title: Assembled Create and Read a Forecast Total
  type: Arazzo
  url: arazzo/assembled-manage-forecast-total-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-provision-agent-workflow.yml
  title: Assembled Provision a New Agent
  type: Arazzo
  url: arazzo/assembled-provision-agent-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-provision-queue-and-staff-workflow.yml
  title: Assembled Provision a Queue and Staff It
  type: Arazzo
  url: arazzo/assembled-provision-queue-and-staff-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-request-time-off-workflow.yml
  title: Assembled Request Time Off for an Agent
  type: Arazzo
  url: arazzo/assembled-request-time-off-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-review-working-hours-workflow.yml
  title: Assembled Review an Agent's Working Hours
  type: Arazzo
  url: arazzo/assembled-review-working-hours-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-schedule-agent-shift-workflow.yml
  title: Assembled Schedule an Agent Shift
  type: Arazzo
  url: arazzo/assembled-schedule-agent-shift-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-staff-agent-shift-workflow.yml
  title: Assembled Staff a Shift for a Workforce Agent
  type: Arazzo
  url: arazzo/assembled-staff-agent-shift-workflow.yml
- group: design
  href: https://artifacts.apis.io/assembled/arazzo/assembled-stream-agent-state-workflow.yml
  title: Assembled Stream and Verify Agent State
  type: Arazzo
  url: arazzo/assembled-stream-agent-state-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.assembled.com
- group: start
  title: ''
  type: Portal
  url: https://docs.assembled.com/
- group: docs
  title: Assembled API Reference
  type: Documentation
  url: https://docs.assembled.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.assembled.com/
- group: start
  title: ''
  type: Login
  url: https://app.assembledhq.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.assembled.com/pricing
- group: commercial
  href: https://artifacts.apis.io/assembled/plans/assembled-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assembled-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/assembled/rate-limits/assembled-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assembled-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/assembled/finops/assembled-finops.yml
  title: ''
  type: FinOps
  url: finops/assembled-finops.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.assembled.com
- group: company
  title: ''
  type: Blog
  url: https://www.assembled.com/blog
- group: other
  title: ''
  type: Customers
  url: https://www.assembled.com/customers
- group: company
  title: ''
  type: About
  url: https://www.assembled.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.assembled.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.assembled.com/contact
- group: operate
  title: ''
  type: Support
  url: https://support.assembled.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.assembled.com
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.assembled.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/assembledhq
- group: build
  title: Assembled Chat iOS SDK
  type: SDKs
  url: https://github.com/assembledhq/assembled-chat-ios-sdk
- group: build
  title: Assembled Chat Android SDK
  type: SDKs
  url: https://github.com/assembledhq/assembled-chat-android-sdk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assembledhq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/assembledhq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@assembledhq
- group: other
  title: Salesforce AppExchange Listing
  type: AppExchange
  url: https://appexchange.salesforce.com/appxListingDetail?listingId=22604eaa-c6cf-4357-bec0-297e4236345f
- group: build
  title: ''
  type: Integrations
  url: https://www.assembled.com/integrations
- group: other
  title: Workforce Management
  type: Product
  url: https://www.assembled.com/products/workforce-management
- group: other
  title: Vendor Management
  type: Product
  url: https://www.assembled.com/products/vendor-management
- group: design
  href: https://artifacts.apis.io/assembled/json-ld/assembled-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assembled-context.jsonld
- group: design
  href: https://artifacts.apis.io/assembled/vocabulary/assembled-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assembled-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/assembled/rules/assembled-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/assembled-rules.yml
- group: other
  href: https://artifacts.apis.io/assembled/compliance/assembled-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assembled-compliance.yml
created: '2026-05-24'
description: Assembled is a San Francisco-headquartered support operations platform that unifies workforce management (WFM), AI agents, and AI Copilot for modern customer support teams. Founded in 2020 by former Stripe operations engineers, Assembled lets support leaders plan, schedule, and orchestrate a hybrid workforce of in-house agents, BPO vendors, and AI agents from a single system. The platform delivers ML-based volume forecasting, automated schedule generation, real-time adherence, time-off and shift-swap automation, vendor capacity planning, multichannel routing, and structured reporting across phone, email, chat, SMS, social, and back-office channels. Its AI surface includes autonomous AI Agents that resolve customer conversations end-to-end across chat, email, SMS, and voice, plus AI Copilot, which drafts replies, translates in real time, and surfaces knowledge for human agents. The Assembled REST API (api.assembledhq.com/v0) exposes people, queues, sites, teams, skills, activities,
  agent states, forecasts, time-off requests, requirements, working hours, QA scores, structured reports, and the Assist endpoints for AI chat responses and knowledge articles. Assembled is used by Stripe, Etsy, Robinhood, Webflow, Canva, Duolingo, Autodesk, HubSpot, Intercom, and Ramp, and integrates with Zendesk, Salesforce Service Cloud, Intercom, Kustomer, Gladly, Gorgias, Dixa, ServiceNow, Five9, Genesys Cloud, Talkdesk, Amazon Connect, NiCE, UJET, Zoom Contact Center, Slack, Okta, Workday, HiBob, Google Calendar, Shopify, Notion, Confluence, Guru, SharePoint, Fivetran, and quality tools like Klaus, Rippit (MaestroQA), evaluagent, and Observe.AI.
examples:
- key_count: 9
  name: Assembled Assist Response Example
  slug: assembled-assist-response-example
- key_count: 1
  name: Assembled Bulk Agent State Example
  slug: assembled-bulk-agent-state-example
- key_count: 8
  name: Assembled Create Activity Example
  slug: assembled-create-activity-example
- key_count: 1
  name: Assembled Forecasted Vs Actuals Example
  slug: assembled-forecasted-vs-actuals-example
- key_count: 2
  name: Assembled List People Example
  slug: assembled-list-people-example
features:
- ML-based forecasting with >90% accuracy across phone, email, chat, SMS, social, and back-office channels
- AI-powered schedule generation that accounts for both human and AI agent coverage
- Real-time adherence and live performance dashboards with intelligent case routing
- Unified workforce management for in-house agents, BPO vendors, and AI agents
- Automated time-off and shift-swap workflows (Pro and Enterprise)
- Custom API integrations and white-glove onboarding (Enterprise)
- AI Agents — autonomous multichannel resolution across chat, email, SMS, and voice with smart handoffs
- AI Copilot — reply drafting, real-time translation, summarisation, agent guidance, and tone modifiers
- Agentic workflows, escalation rules, custom style guides, and built-in QA tools for AI Agents
- Vendor Management add-on with capacity planning, scheduling integration, coverage heatmaps, and billing reports
- Structured reports for adherence, ticket statistics, and handle times via async report jobs
- Quality assurance score ingestion from Klaus, Rippit (MaestroQA), evaluagent, Observe.AI
- REST API at https://api.assembledhq.com/v0/ with HTTP Basic Auth (sk_live_ API keys)
- Date-based API versioning via the API-Version request header
- Default rate limit of 300 requests per minute (5 req/s) with bursts up to 20
- Bulk operations supported across most write endpoints, plus soft-delete semantics
- Native integrations across CCaaS (Five9, Genesys Cloud, Talkdesk, Amazon Connect, NiCE, UJET, Zoom), CRM/helpdesk (Zendesk, Salesforce, Intercom, Kustomer, Gladly, Gorgias, Dixa, ServiceNow), HRIS (Workday, HiBob), knowledge bases (Notion, Confluence, Guru, SharePoint, Google Drive), Fivetran data pipeline, Slack, Okta, Google Calendar, and Shopify
- Official iOS and Android SDKs for embedding the Assembled chat widget into mobile applications
- SOC 2, GDPR, and HIPAA compliance with enterprise-grade security and policy guardrails
- Scheduling 4.5+ billion events per year for ~100,000 agents across 50+ countries (2025)
finops:
- has_sources: true
  method: derived
  name: Assembled Finops
  primary_unit: ''
  service_category: ''
  slug: assembled-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assembled.png
json_schemas:
- name: AssembledActivity
  property_count: 11
  slug: assembled-activity
- name: AgentStateInput
  property_count: 6
  slug: assembled-agent-state-input
- name: AgentState
  property_count: 7
  slug: assembled-agent-state
- name: AssembledAssistResponse
  property_count: 9
  slug: assembled-assist-response
- name: AssembledConversation
  property_count: 16
  slug: assembled-conversation
- name: Forecast
  property_count: 9
  slug: assembled-forecast
- name: AssembledPerson
  property_count: 15
  slug: assembled-person
- name: RequirementInput
  property_count: 8
  slug: assembled-requirement-input
- name: Requirement
  property_count: 9
  slug: assembled-requirement
- name: TimeOffInput
  property_count: 6
  slug: assembled-time-off-input
- name: TimeOffRequest
  property_count: 11
  slug: assembled-time-off-request
jsonld:
- class_count: 0
  name: Assembled Context
  property_count: 6
  slug: assembled-context
layout: provider
modified: '2026-05-24'
name: Assembled
nav: Providers
network: true
overview: 'Assembled publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including People API, Agent State API, Activities API, and 24 more. Tagged areas include Customer Service, Workforce Management, WFM, AI Agents, and AI Copilot.


  The Assembled catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Assembled''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, and 66 more developer resources.'
plans:
- name: Assembled Plans Pricing
  plan_count: 3
  slug: assembled-plans-pricing
- name: Assembled Price Estimates
  plan_count: 0
  slug: assembled-price-estimates
random_paper: 24
rate_limits:
- limit_count: 2
  name: Assembled Rate Limits
  slug: assembled-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Assembled — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: assembled-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Assembled API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 4
  slug: assembled-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 57.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.14
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 45.5
    contract_quality: 66.5
    developer_ergonomics: 58.7
    discoverability: 82.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/assembled/assembled-2026-06-20T172502.png
security:
- kind: authentication
  name: Assembled Authentication
  slug: assembled-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Assembled Domain Security
  slug: assembled-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Assembled Vulnerability Disclosure
  slug: assembled-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Assembled Trust Center
  slug: assembled-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: assembled-create-and-list-activities
  slug: assembled-create-and-list-activities
  url: https://artifacts.apis.io/assembled/skills/assembled-create-and-list-activities.md
slug: assembled
tags:
- Customer Service
- Workforce Management
- WFM
- AI Agents
- AI Copilot
- Contact Center
- Customer Experience
- Support Operations
- Scheduling
- Forecasting
- Quality Assurance
- Vendor Management
- BPO
website: https://www.assembled.com
---
