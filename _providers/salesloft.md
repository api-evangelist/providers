---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 4
  name: Salesloft Agentic Access
  operation_count: 176
  slug: salesloft-agentic-access
  summary_line: 176 operations · 73 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: REST API for cadences, people, accounts, emails, calls, tasks, opportunities and analytics.
  name: Salesloft Platform API
  slug: salesloft-platform-api
- description: 'First-party remote Model Context Protocol server exposing fifteen read-only tools over Salesloft accounts, people, users, opportunities, conversations and team data. OAuth 2.1 protected resource with '
  name: Salesloft MCP Server
  slug: salesloft-mcp-server
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: Subscribe to platform events for real-time updates.
  name: Salesloft Webhooks API
  slug: salesloft-webhooks-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/account-and-people-redaction/](https://developer.salesloft.com/docs/api/account-and-people-redaction/)'
  name: Salesloft Account and People Redaction API
  phrasing_intents:
  - id: postDataControlAccountAndPeopleRedaction
    intent: Request redaction of accounts and people
    question: How do I redact accounts and people from the data control endpoint?
  phrasing_ops: 1
  slug: salesloft-account-and-people-redaction-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/account-redaction/](https://developer.salesloft.com/docs/api/account-redaction/)'
  name: Salesloft Account Redaction API
  phrasing_intents:
  - id: postDataControlAccountRedaction
    intent: Redact an account from data exports
    question: How do I remove an account from data exports?
  phrasing_ops: 1
  slug: salesloft-account-redaction-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/account-stages/](https://developer.salesloft.com/docs/api/account-stages/)'
  name: Salesloft Account Stages API
  phrasing_intents:
  - id: getAccountStages
    intent: List account stages
    question: What account stages have been updated recently?
  - id: getAccountStagesById
    intent: Get an account stage
    question: How do I look up one account stage by id?
  phrasing_ops: 2
  slug: salesloft-account-stages-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/account-team-member-roles-index/](https://developer.salesloft.com/docs/api/account-team-member-roles-index/)'
  name: Salesloft Account Team Member Roles API
  phrasing_intents:
  - id: getAccountTeamMemberRoles
    intent: List CRM account team member roles
    question: What roles can be assigned to members of an account team?
  phrasing_ops: 1
  slug: salesloft-account-team-member-roles-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/account-tiers/](https://developer.salesloft.com/docs/api/account-tiers/)'
  name: Salesloft Account Tiers API
  phrasing_intents:
  - id: getAccountTiers
    intent: List account tiers
    question: What account tiers exist in my account?
  - id: getAccountTiersById
    intent: Get an account tier
    question: How do I look up one account tier by ID?
  phrasing_ops: 2
  slug: salesloft-account-tiers-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/account-upserts/](https://developer.salesloft.com/docs/api/account-upserts/)'
  name: Salesloft Account Upserts API
  phrasing_intents:
  - id: postAccountUpserts
    intent: Upsert an account
    question: How do I create or update an account record in Salesloft?
  phrasing_ops: 1
  slug: salesloft-account-upserts-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/accounts/](https://developer.salesloft.com/docs/api/accounts/)'
  name: Salesloft Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which accounts match a company name or domain?
  - id: postAccounts
    intent: Create an account
    question: How do I create a new account?
  - id: getAccountsById
    intent: Get an account
    question: How do I look up one account by ID?
  - id: deleteAccountsById
    intent: Delete an account
    question: How do I delete an account?
  - id: putAccounts53457352
    intent: Update an existing account
    question: How do I update an account that already exists?
  phrasing_ops: 5
  slug: salesloft-accounts-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/actions/](https://developer.salesloft.com/docs/api/actions/)'
  name: Salesloft Actions API
  phrasing_intents:
  - id: getActions
    intent: List actions
    question: What tasks are assigned to a user?
  - id: getActionsById
    intent: Get an action
    question: Can I look up one action by id?
  phrasing_ops: 2
  slug: salesloft-actions-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/activities/](https://developer.salesloft.com/docs/api/activities/)'
  name: Salesloft Activities API
  phrasing_intents:
  - id: getActivities
    intent: List activities
    question: What activities have been logged against a contact?
  phrasing_ops: 1
  slug: salesloft-activities-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/activity-histories/](https://developer.salesloft.com/docs/api/activity-histories/)'
  name: Salesloft Activity Histories API
  phrasing_intents:
  - id: getActivityHistories
    intent: List past activities
    question: What did a contact do in Salesloft last week?
  phrasing_ops: 1
  slug: salesloft-activity-histories-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/bulk-jobs/](https://developer.salesloft.com/docs/api/bulk-jobs/)'
  name: Salesloft Bulk Jobs API
  phrasing_intents:
  - id: putBulkJobsById
    intent: Update a bulk job
    question: Can I update a bulk job?
  - id: getBulkJobsById
    intent: Get a bulk job
    question: What state is a bulk job in?
  - id: postBulkJobs
    intent: Create a bulk job
    question: How do I create a bulk job?
  - id: getBulkJobs
    intent: List bulk jobs
    question: Which bulk jobs are still running?
  phrasing_ops: 4
  slug: salesloft-bulk-jobs-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/bulk-jobs-job-data/](https://developer.salesloft.com/docs/api/bulk-jobs-job-data/)'
  name: Salesloft Bulk Jobs - Job Data API
  phrasing_intents:
  - id: postBulkJobsByBulkJobsIdJobDataByBulkJobsId
    intent: Create job data for a bulk job
    question: How do I add job data to a bulk job?
  - id: getBulkJobsByBulkJobsIdJobDataByBulkJobsId
    intent: List job data for a bulk job
    question: What job data has been processed for a bulk job?
  phrasing_ops: 2
  slug: salesloft-bulk-jobs-job-data-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/bulk-jobs-results/](https://developer.salesloft.com/docs/api/bulk-jobs-results/)'
  name: Salesloft Bulk Jobs - Results API
  phrasing_intents:
  - id: getBulkJobsByBulkJobsIdResults
    intent: List results of a completed bulk job
    question: What did a bulk job return when it finished?
  phrasing_ops: 1
  slug: salesloft-bulk-jobs-results-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/bulk-reschedule-tasks/](https://developer.salesloft.com/docs/api/bulk-reschedule-tasks/)'
  name: Salesloft Bulk Reschedule Tasks API
  phrasing_intents:
  - id: postBulkRescheduleTasks
    intent: Reschedule many tasks at once
    question: How do I move a batch of tasks to a different time?
  phrasing_ops: 1
  slug: salesloft-bulk-reschedule-tasks-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/cadence-exports/](https://developer.salesloft.com/docs/api/cadence-exports/)'
  name: Salesloft Cadence Exports API
  phrasing_intents:
  - id: getCadenceExportsById
    intent: Export a cadence
    question: Can I export a cadence to use in another system?
  phrasing_ops: 1
  slug: salesloft-cadence-exports-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/cadence-imports/](https://developer.salesloft.com/docs/api/cadence-imports/)'
  name: Salesloft Cadence Imports API
  phrasing_intents:
  - id: postCadenceImports
    intent: Import cadences from JSON
    question: How do I import a cadence into Salesloft from a JSON file?
  phrasing_ops: 1
  slug: salesloft-cadence-imports-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/cadence-memberships/](https://developer.salesloft.com/docs/api/cadence-memberships/)'
  name: Salesloft Cadence Memberships API
  phrasing_intents:
  - id: getCadenceMemberships
    intent: List cadence memberships
    question: Which people are currently on a cadence?
  - id: postCadenceMemberships
    intent: Add a person to a cadence
    question: How do I put a contact on a cadence?
  - id: getCadenceMembershipsById
    intent: Get a cadence membership
    question: What cadence is a membership on?
  - id: deleteCadenceMembershipsById
    intent: Remove a person from a cadence
    question: How do I take a contact off a cadence?
  phrasing_ops: 4
  slug: salesloft-cadence-memberships-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/cadence-stats/](https://developer.salesloft.com/docs/api/cadence-stats/)'
  name: Salesloft Cadence Stats API
  phrasing_intents:
  - id: getCadenceStatsById
    intent: Get stats for a cadence
    question: How do I see the stats for a single cadence?
  phrasing_ops: 1
  slug: salesloft-cadence-stats-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/cadences/](https://developer.salesloft.com/docs/api/cadences/)'
  name: Salesloft Cadences API
  phrasing_intents:
  - id: getCadences
    intent: List cadences
    question: Which cadences are shared across my team?
  - id: getCadencesById
    intent: Get a cadence
    question: How do I look up one cadence by ID?
  phrasing_ops: 2
  slug: salesloft-cadences-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/calendar-events/](https://developer.salesloft.com/docs/api/calendar-events/)'
  name: Salesloft Calendar Events API
  phrasing_intents:
  - id: postCalendarEventsUpsert
    intent: Upsert a calendar event
    question: How do I create or update a calendar event in Salesloft?
  - id: getCalendarEvents
    intent: List calendar events
    question: Which calendar events are scheduled for a user?
  phrasing_ops: 2
  slug: salesloft-calendar-events-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/call-data-records/](https://developer.salesloft.com/docs/api/call-data-records/)'
  name: Salesloft Call Data Records API
  phrasing_intents:
  - id: getCallDataRecords
    intent: List call data records
    question: Can I list call data records for a specific person?
  - id: getCallDataRecordsById
    intent: Fetch a call data record
    question: Can I fetch one call data record by its ID?
  phrasing_ops: 2
  slug: salesloft-call-data-records-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/call-dispositions/](https://developer.salesloft.com/docs/api/call-dispositions/)'
  name: Salesloft Call Dispositions API
  phrasing_intents:
  - id: getCallDispositions
    intent: List call dispositions
    question: What call dispositions are available for calls?
  phrasing_ops: 1
  slug: salesloft-call-dispositions-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/call-instructions/](https://developer.salesloft.com/docs/api/call-instructions/)'
  name: Salesloft Call Instructions API
  phrasing_intents:
  - id: getActionDetailsCallInstructions
    intent: List call instructions
    question: What call instructions are available for my reps?
  - id: getActionDetailsCallInstructionsById
    intent: Fetch a call instruction
    question: How do I read one call instruction?
  phrasing_ops: 2
  slug: salesloft-call-instructions-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/call-sentiments/](https://developer.salesloft.com/docs/api/call-sentiments/)'
  name: Salesloft Call Sentiments API
  phrasing_intents:
  - id: getCallSentiments
    intent: List call sentiment labels
    question: What sentiment labels can I use to tag call recordings?
  phrasing_ops: 1
  slug: salesloft-call-sentiments-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/caller-ids/](https://developer.salesloft.com/docs/api/caller-ids/)'
  name: Salesloft Caller Ids API
  phrasing_intents:
  - id: getPhoneNumbersCallerIds
    intent: List caller ID numbers
    question: Which caller ID numbers are set up for my account?
  phrasing_ops: 1
  slug: salesloft-caller-ids-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/calls/](https://developer.salesloft.com/docs/api/calls/)'
  name: Salesloft Calls API
  phrasing_intents:
  - id: getActivitiesCalls
    intent: List call activities
    question: Which calls did my reps make last week?
  - id: postActivitiesCalls
    intent: Log a call activity
    question: How do I record a phone call my rep had with a contact?
  - id: getActivitiesCallsById
    intent: Fetch a call activity
    question: How do I look up one call activity by its ID?
  phrasing_ops: 3
  slug: salesloft-calls-api
- baseURL: https://accounts.salesloft.com
  baseurl_source: declared
  description: OAuth 2.0 token endpoint for private Salesloft applications using the client credentials grant. POST /oauth/token on the Salesloft accounts host, not on the v2 API host.
  name: Salesloft Client Credentials Access Token API
  phrasing_intents:
  - id: postOauthToken
    intent: Get a client credentials access token
    question: How do I get an access token using my client credentials?
  phrasing_ops: 1
  slug: salesloft-client-credentials-access-token-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/conversations/](https://developer.salesloft.com/docs/api/conversations/)'
  name: Salesloft Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List conversation transcripts
    question: How do I get the transcripts of calls and emails my reps had?
  - id: getConversationsById
    intent: Get one conversation
    question: Can I fetch a single conversation by its ID?
  - id: getConversations71d91aec80bc463bB072475aea744805Extensive
    intent: Get an extensive conversation record
    question: Can I fetch the full, detailed record of a specific conversation?
  - id: getConversationsByIdRecording
    intent: Get a conversation's media recording
    question: How do I download the audio recording of a conversation?
  phrasing_ops: 4
  slug: salesloft-conversations-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/conversations-calls/](https://developer.salesloft.com/docs/api/conversations-calls/)'
  name: Salesloft Conversations Calls API
  phrasing_intents:
  - id: postConversationsCalls
    intent: Log a new call in the conversations API
    question: How do I record a new phone call from my app?
  phrasing_ops: 1
  slug: salesloft-conversations-calls-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/counts/](https://developer.salesloft.com/docs/api/counts/)'
  name: Salesloft Counts API
  phrasing_intents:
  - id: getTasksCounts
    intent: Count a user's tasks
    question: How many tasks does a user have?
  phrasing_ops: 1
  slug: salesloft-counts-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developers.salesloft.com/docs/api/crm-account-team-members/](https://developers.salesloft.com/docs/api/crm-account-team-members/)'
  name: Salesloft Crm Account Team Members API
  phrasing_intents:
  - id: getCrmAccountTeamMembers
    intent: List CRM account team members
    question: Who is on the account team for a given CRM account?
  phrasing_ops: 1
  slug: salesloft-crm-account-team-members-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/crm-activities/](https://developer.salesloft.com/docs/api/crm-activities/)'
  name: Salesloft Crm Activities API
  phrasing_intents:
  - id: getCrmActivities
    intent: List CRM activities
    question: What CRM activities have been logged for my contacts?
  - id: getCrmActivitiesById
    intent: Get a CRM activity
    question: How do I look up one CRM activity by its ID?
  phrasing_ops: 2
  slug: salesloft-crm-activities-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/crm-activity-fields/](https://developer.salesloft.com/docs/api/crm-activity-fields/)'
  name: Salesloft Crm Activity Fields API
  phrasing_intents:
  - id: getCrmActivityFields
    intent: List CRM activity fields
    question: Which fields can I map to CRM activities?
  phrasing_ops: 1
  slug: salesloft-crm-activity-fields-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/crm-users/](https://developer.salesloft.com/docs/api/crm-users/)'
  name: Salesloft Crm Users API
  phrasing_intents:
  - id: getCrmUsers
    intent: List CRM users
    question: Which CRM users are set up in Salesloft?
  phrasing_ops: 1
  slug: salesloft-crm-users-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/custom-fields/](https://developer.salesloft.com/docs/api/custom-fields/)'
  name: Salesloft Custom Fields API
  phrasing_intents:
  - id: getCustomFieldsById
    intent: Get a custom field
    question: How do I look up one custom field by ID?
  - id: deleteCustomFieldsById
    intent: Delete a custom field
    question: How do I delete a custom field?
  - id: getCustomFields
    intent: List custom fields
    question: Which custom fields exist in my account?
  - id: postCustomFields
    intent: Create a custom field
    question: How do I add a new custom field?
  phrasing_ops: 4
  slug: salesloft-custom-fields-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/custom-roles/](https://developer.salesloft.com/docs/api/custom-roles/)'
  name: Salesloft Custom Roles API
  phrasing_intents:
  - id: getCustomRoles
    intent: List custom roles
    question: Which custom roles exist in my account?
  - id: getCustomRolesById
    intent: Get a custom role
    question: What are the details of one custom role?
  phrasing_ops: 2
  slug: salesloft-custom-roles-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/email-missing-tags/](https://developer.salesloft.com/docs/api/email-missing-tags/)'
  name: Salesloft Email Missing Tags API
  phrasing_intents:
  - id: postEmailMissingTags
    intent: Check an email template for missing tags
    question: How do I check whether an email template is missing tags?
  phrasing_ops: 1
  slug: salesloft-email-missing-tags-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/email-template-attachments/](https://developer.salesloft.com/docs/api/email-template-attachments/)'
  name: Salesloft Email Template Attachments API
  phrasing_intents:
  - id: getEmailTemplateAttachments
    intent: List email template attachments
    question: Which attachments are attached to my email templates?
  phrasing_ops: 1
  slug: salesloft-email-template-attachments-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/email-templates/](https://developer.salesloft.com/docs/api/email-templates/)'
  name: Salesloft Email Templates API
  phrasing_intents:
  - id: getEmailTemplates
    intent: List email templates
    question: Which email templates do I have in Salesloft?
  - id: postEmailTemplates
    intent: Create a personal email template
    question: How do I create a personal email template in Salesloft?
  - id: putEmailTemplatesById
    intent: Update a personal email template
    question: How do I edit an email template I already created?
  - id: getEmailTemplatesById
    intent: Get an email template
    question: How do I fetch the content of one email template?
  phrasing_ops: 4
  slug: salesloft-email-templates-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/emails/](https://developer.salesloft.com/docs/api/emails/)'
  name: Salesloft Emails API
  phrasing_intents:
  - id: getActivitiesEmails
    intent: List sent emails
    question: Which emails did my reps send to a given person?
  - id: getActivitiesEmailsById
    intent: Get one sent email
    question: How do I look up a single sent email by ID?
  phrasing_ops: 2
  slug: salesloft-emails-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/external-emails/](https://developer.salesloft.com/docs/api/external-emails/)'
  name: Salesloft External Emails API
  phrasing_intents:
  - id: postExternalEmails
    intent: Create an external email
    question: How do I add an email address to the external email list?
  phrasing_ops: 1
  slug: salesloft-external-emails-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/external-id-configuration/](https://developer.salesloft.com/docs/api/external-id-configuration/)'
  name: Salesloft External Id Configuration API
  phrasing_intents:
  - id: deleteExternalConfigurationsById
    intent: Delete an external ID configuration
    question: How do I remove an external ID configuration I no longer use?
  - id: postConfigurations
    intent: Create an external ID configuration
    question: How do I set up an external ID configuration for a connected app?
  phrasing_ops: 2
  slug: salesloft-external-id-configuration-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/external-id-mapping/](https://developer.salesloft.com/docs/api/external-id-mapping/)'
  name: Salesloft External Id Mapping API
  phrasing_intents:
  - id: getExternalConfigurations
    intent: List external ID mappings
    question: Which external IDs are mapped to my objects?
  - id: deleteExternalMappingsById
    intent: Delete an external ID mapping
    question: How do I remove an external ID mapping?
  - id: postMappings
    intent: Create an external ID mapping
    question: How do I map an external ID to a Salesloft object?
  phrasing_ops: 3
  slug: salesloft-external-id-mapping-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/groups/](https://developer.salesloft.com/docs/api/groups/)'
  name: Salesloft Groups API
  phrasing_intents:
  - id: postGroups
    intent: Create a group
    question: How do I create a new group?
  - id: getGroups
    intent: List groups
    question: Which groups exist in my account?
  - id: getGroupsById
    intent: Fetch a group
    question: What are the details of one group?
  - id: putGroupsById
    intent: Update a group
    question: How do I rename or edit an existing group?
  - id: deleteGroupsById
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 5
  slug: salesloft-groups-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/imports/](https://developer.salesloft.com/docs/api/imports/)'
  name: Salesloft Imports API
  phrasing_intents:
  - id: getImports
    intent: List data imports
    question: Which data imports have been run in Salesloft?
  - id: postImports
    intent: Start a bulk contact import
    question: How do I import a batch of contacts from our CRM into Salesloft?
  - id: getImportsById
    intent: Get a data import
    question: What is the status of a specific import?
  - id: putImportsById
    intent: Update a data import
    question: Can I update an existing import?
  - id: deleteImportsById
    intent: Delete a data import
    question: How do I delete an import?
  phrasing_ops: 5
  slug: salesloft-imports-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/live-feed-items/](https://developer.salesloft.com/docs/api/live-feed-items/)'
  name: Salesloft Live Feed Items API
  phrasing_intents:
  - id: postThirdPartyLiveFeedItems
    intent: Create a live feed item for a contact
    question: How do I add a live feed item to a contact's timeline?
  phrasing_ops: 1
  slug: salesloft-live-feed-items-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/live-website-tracking-parameters/](https://developer.salesloft.com/docs/api/live-website-tracking-parameters/)'
  name: Salesloft Live Website Tracking Parameters API
  phrasing_intents:
  - id: postLiveWebsiteTrackingParameters
    intent: Create a live website tracking parameter
    question: How do I add a live website tracking parameter for a contact?
  phrasing_ops: 1
  slug: salesloft-live-website-tracking-parameters-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/me/](https://developer.salesloft.com/docs/api/me/)'
  name: Salesloft Me API
  phrasing_intents:
  - id: getMe
    intent: Get the current user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: salesloft-me-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/meetings/](https://developer.salesloft.com/docs/api/meetings/)'
  name: Salesloft Meetings API
  phrasing_intents:
  - id: getMeetings
    intent: List meetings
    question: Which meetings have been scheduled for a given person?
  - id: putMeetingsById
    intent: Update a meeting
    question: How do I reschedule or update an existing meeting?
  phrasing_ops: 2
  slug: salesloft-meetings-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/mime-email-payloads/](https://developer.salesloft.com/docs/api/mime-email-payloads/)'
  name: Salesloft Mime Email Payloads API
  phrasing_intents:
  - id: getMimeEmailPayloadsById
    intent: Fetch the MIME content of an email
    question: How do I get the raw MIME content of an email from Salesloft?
  phrasing_ops: 1
  slug: salesloft-mime-email-payloads-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/notes/](https://developer.salesloft.com/docs/api/notes/)'
  name: Salesloft Notes API
  phrasing_intents:
  - id: postNotes
    intent: Add a note to an object
    question: How do I add a note to a contact or deal?
  - id: getNotes
    intent: List notes on an object
    question: What notes have been added to a contact or deal recently?
  - id: getNotesById
    intent: Get a note
    question: What does a specific note say?
  - id: putNotesById
    intent: Update a note
    question: Can I edit the text of an existing note?
  - id: deleteNotesById
    intent: Delete a note
    question: How do I delete a note I added by mistake?
  phrasing_ops: 5
  slug: salesloft-notes-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/ongoing-actions/](https://developer.salesloft.com/docs/api/ongoing-actions/)'
  name: Salesloft Ongoing Actions API
  phrasing_intents:
  - id: postOngoingActions
    intent: Create an ongoing action
    question: How do I create an ongoing action for a contact?
  phrasing_ops: 1
  slug: salesloft-ongoing-actions-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developers.salesloft.com/docs/api/opportunities/](https://developers.salesloft.com/docs/api/opportunities/)'
  name: Salesloft Opportunities API
  phrasing_intents:
  - id: getOpportunities
    intent: List opportunities
    question: Which opportunities are in a given stage?
  - id: getOpportunitiesById
    intent: Get an opportunity
    question: How do I look up one opportunity by ID?
  phrasing_ops: 2
  slug: salesloft-opportunities-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developers.salesloft.com/docs/api/opportunity-people/](https://developers.salesloft.com/docs/api/opportunity-people/)'
  name: Salesloft Opportunity People API
  phrasing_intents:
  - id: getOpportunityPeople
    intent: List people on opportunities
    question: Which people are associated with each sales opportunity?
  - id: postOpportunityPeople
    intent: Associate a person with an opportunity
    question: How do I attach a contact to a sales opportunity?
  - id: deleteOpportunityPeopleById
    intent: Remove a person from an opportunity
    question: How do I unlink a person from a sales opportunity?
  phrasing_ops: 3
  slug: salesloft-opportunity-people-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developers.salesloft.com/docs/api/opportunity-stages/](https://developers.salesloft.com/docs/api/opportunity-stages/)'
  name: Salesloft Opportunity Stages API
  phrasing_intents:
  - id: getOpportunityStages
    intent: List opportunity stages
    question: What opportunity stages exist in my Salesloft account?
  - id: postOpportunityStages
    intent: Create an opportunity stage
    question: How do I add a new stage to my opportunity pipeline?
  - id: getOpportunityStagesById
    intent: Fetch an opportunity stage
    question: What name and order does one opportunity stage have?
  - id: putOpportunityStagesById
    intent: Update an opportunity stage
    question: How do I rename an existing opportunity stage?
  - id: deleteOpportunityStagesById
    intent: Delete an opportunity stage
    question: How do I remove a stage from my opportunity pipeline?
  phrasing_ops: 5
  slug: salesloft-opportunity-stages-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/pending-emails/](https://developer.salesloft.com/docs/api/pending-emails/)'
  name: Salesloft Pending Emails API
  phrasing_intents:
  - id: getPendingEmails
    intent: List pending emails
    question: Which emails are still pending delivery?
  - id: getPendingEmailsById
    intent: Update a pending email
    question: Can I update a pending email?
  phrasing_ops: 2
  slug: salesloft-pending-emails-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/people/](https://developer.salesloft.com/docs/api/people/)'
  name: Salesloft People API
  phrasing_intents:
  - id: postPeople
    intent: Create a person record
    question: How do I add a new person to the CRM?
  - id: getPeople
    intent: List people in the CRM
    question: How do I list all the people in the CRM?
  - id: getPeopleById
    intent: Fetch a person by ID
    question: How do I look up one person by their ID?
  - id: putPeopleById
    intent: Update a person record
    question: How do I update an existing person's details?
  - id: getPeople199954973
    intent: Delete a person
    question: How do I delete a person from the CRM?
  phrasing_ops: 5
  slug: salesloft-people-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/people-soft-deletion/](https://developer.salesloft.com/docs/api/people-soft-deletion/)'
  name: Salesloft People Soft Deletion API
  phrasing_intents:
  - id: postDataControlPeopleSoftDeletion
    intent: Request a soft deletion of a person record
    question: How do I request that a person record be soft deleted?
  phrasing_ops: 1
  slug: salesloft-people-soft-deletion-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/person-stages/](https://developer.salesloft.com/docs/api/person-stages/)'
  name: Salesloft Person Stages API
  phrasing_intents:
  - id: getPersonStages
    intent: List person stages
    question: Which stages have been set up for people in my account?
  - id: postPersonStages
    intent: Create a person stage
    question: How do I add a new stage to the person stages list?
  - id: getPersonStagesById
    intent: Fetch a person stage
    question: What are the details of one person stage?
  - id: putPersonStagesById
    intent: Update a person stage
    question: How do I rename or edit an existing person stage?
  - id: deletePersonStagesById
    intent: Delete a person stage
    question: How do I remove a person stage I no longer use?
  phrasing_ops: 5
  slug: salesloft-person-stages-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/person-upserts/](https://developer.salesloft.com/docs/api/person-upserts/)'
  name: Salesloft Person Upserts API
  phrasing_intents:
  - id: postPersonUpserts
    intent: Upsert a person record
    question: How do I create or update a person record in Salesloft?
  phrasing_ops: 1
  slug: salesloft-person-upserts-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/phone-number-assignments/](https://developer.salesloft.com/docs/api/phone-number-assignments/)'
  name: Salesloft Phone Number Assignments API
  phrasing_intents:
  - id: getPhoneNumberAssignments
    intent: List phone number assignments
    question: Which phone numbers are assigned to which users?
  - id: getPhoneNumberAssignmentsById
    intent: Get a phone number assignment
    question: Who is a particular phone number assigned to?
  phrasing_ops: 2
  slug: salesloft-phone-number-assignments-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/play-registrations/](https://developer.salesloft.com/docs/api/play-registrations/)'
  name: Salesloft Play Registrations API
  phrasing_intents:
  - id: postIntegrationsSignalsRegistrationsPlays
    intent: Register a Signal play
    question: How do I register a new Signal play for my integration?
  - id: getIntegrationsSignalsRegistrationsPlays
    intent: List Signal play registrations
    question: Which Signal plays have been registered for my integrations?
  - id: deleteIntegrationsSignalsRegistrationsPlaysById
    intent: Delete a Signal play registration
    question: How do I remove a Signal play registration?
  - id: getIntegrationsSignalsRegistrationsPlaysById
    intent: Fetch a Signal play registration
    question: What are the details of one Signal play registration?
  - id: putIntegrationsSignalsRegistrationsPlaysById
    intent: Update a Signal play registration
    question: Can I edit an existing Signal play registration?
  phrasing_ops: 5
  slug: salesloft-play-registrations-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developers.salesloft.com/docs/api/profiles/](https://developers.salesloft.com/docs/api/profiles/)'
  name: Salesloft Profiles API
  phrasing_intents:
  - id: getProfiles
    intent: Get the current user's profile
    question: What profile information is available for the user I'm authenticated as?
  phrasing_ops: 1
  slug: salesloft-profiles-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/recording-settings/](https://developer.salesloft.com/docs/api/recording-settings/)'
  name: Salesloft Recording Settings API
  phrasing_intents:
  - id: getPhoneNumbersRecordingSettingsById
    intent: Get a phone number's recording setting
    question: Is a particular phone number set to record calls?
  phrasing_ops: 1
  slug: salesloft-recording-settings-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/requests/](https://developer.salesloft.com/docs/api/requests/)'
  name: Salesloft Requests API
  phrasing_intents:
  - id: getDataControlRequestsById
    intent: Get a data control request
    question: What is the status of a specific data control request?
  - id: getDataControlRequests
    intent: List data control requests
    question: Which data control requests have been made by a user?
  phrasing_ops: 2
  slug: salesloft-requests-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/reschedule-links/](https://developer.salesloft.com/docs/api/reschedule-links/)'
  name: Salesloft Reschedule Links API
  phrasing_intents:
  - id: getMeetingsRescheduleLinksById
    intent: Get a reschedule meeting link
    question: How do I fetch the details of a reschedule meeting link?
  phrasing_ops: 1
  slug: salesloft-reschedule-links-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/right-to-be-forgotten/](https://developer.salesloft.com/docs/api/right-to-be-forgotten/)'
  name: Salesloft Right to Be Forgotten API
  phrasing_intents:
  - id: postDataControlRightToBeForgotten
    intent: Submit a right-to-be-forgotten request
    question: How do I honor a right-to-be-forgotten request for a contact?
  phrasing_ops: 1
  slug: salesloft-right-to-be-forgotten-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/saved-list-views/](https://developer.salesloft.com/docs/api/saved-list-views/)'
  name: Salesloft Saved List Views API
  phrasing_intents:
  - id: getSavedListViews
    intent: List saved list views
    question: Which saved list views do I have?
  - id: postSavedListViews
    intent: Create a saved list view
    question: How do I save a new list view?
  - id: putSavedListViewsById
    intent: Update a saved list view
    question: How do I change an existing saved list view?
  - id: getSavedListViewsById
    intent: Get a saved list view
    question: What does a particular saved list view contain?
  - id: deleteSavedListViewsById
    intent: Delete a saved list view
    question: How do I delete a saved list view?
  phrasing_ops: 5
  slug: salesloft-saved-list-views-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/searches/](https://developer.salesloft.com/docs/api/searches/)'
  name: Salesloft Searches API
  phrasing_intents:
  - id: postMeetingsSettingsSearches
    intent: List meeting settings
    question: Which calendar types are configured for meetings?
  phrasing_ops: 1
  slug: salesloft-searches-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/settings/](https://developer.salesloft.com/docs/api/settings/)'
  name: Salesloft Settings API
  phrasing_intents:
  - id: putMeetingsSettingsById
    intent: Update a meeting settings record
    question: How do I change the settings of a meeting settings record?
  phrasing_ops: 1
  slug: salesloft-settings-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/signal-registrations/](https://developer.salesloft.com/docs/api/signal-registrations/)'
  name: Salesloft Signal Registrations API
  phrasing_intents:
  - id: getIntegrationsSignalsRegistrationsById
    intent: Get a Signal registration
    question: How do I look up one Signal registration by id?
  - id: deleteIntegrationsSignalsRegistrationsById
    intent: Delete a Signal registration
    question: How do I remove a Signal registration I no longer use?
  - id: putIntegrationsSignalsRegistrationsById
    intent: Update a Signal registration
    question: Can I change the settings of an existing Signal registration?
  - id: getIntegrationsSignalsRegistrations
    intent: List Signal registrations
    question: Which Signal registrations exist for my integration?
  - id: postIntegrationsSignalsRegistrations
    intent: Create a Signal registration
    question: How do I register a new Signal for my integration?
  phrasing_ops: 5
  slug: salesloft-signal-registrations-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/signals/](https://developer.salesloft.com/docs/api/signals/)'
  name: Salesloft Signals API
  phrasing_intents:
  - id: postSignals
    intent: Create a signal
    question: How do I create a signal through the API?
  phrasing_ops: 1
  slug: salesloft-signals-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/steps/](https://developer.salesloft.com/docs/api/steps/)'
  name: Salesloft Steps API
  phrasing_intents:
  - id: getSteps
    intent: List steps in a cadence
    question: What steps are in a particular cadence?
  - id: getStepsById
    intent: Get a step
    question: How do I look up a single step by id?
  phrasing_ops: 2
  slug: salesloft-steps-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/successes/](https://developer.salesloft.com/docs/api/successes/)'
  name: Salesloft Successes API
  phrasing_intents:
  - id: getSuccesses
    intent: List success records
    question: What success records have been logged for a person?
  phrasing_ops: 1
  slug: salesloft-successes-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: The Tags API from Salesloft — 1 operation(s) for tags.
  name: Salesloft Tags API
  phrasing_intents:
  - id: getTags
    intent: List team tags
    question: What tags are available to my team?
  phrasing_ops: 1
  slug: salesloft-tags-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/tasks/](https://developer.salesloft.com/docs/api/tasks/)'
  name: Salesloft Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: What tasks are assigned to a given user?
  - id: postTasks
    intent: Create a task
    question: How do I create a follow-up task for a contact?
  - id: putTasks265615502
    intent: Update a task
    question: Can I edit an existing task's details?
  - id: getTasksById
    intent: Fetch a task
    question: What are the details of one specific task?
  phrasing_ops: 4
  slug: salesloft-tasks-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/team/](https://developer.salesloft.com/docs/api/team/)'
  name: Salesloft Team API
  phrasing_intents:
  - id: getTeam
    intent: Get the current user's team
    question: Which team am I signed in to?
  phrasing_ops: 1
  slug: salesloft-team-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/team-template-attachments/](https://developer.salesloft.com/docs/api/team-template-attachments/)'
  name: Salesloft Team Template Attachments API
  phrasing_intents:
  - id: getTeamTemplateAttachments
    intent: List team template attachments
    question: Which attachments are attached to a team template?
  phrasing_ops: 1
  slug: salesloft-team-template-attachments-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/team-templates/](https://developer.salesloft.com/docs/api/team-templates/)'
  name: Salesloft Team Templates API
  phrasing_intents:
  - id: getTeamTemplates
    intent: List team email templates
    question: Which team templates exist across our account?
  - id: postTeamTemplates
    intent: Create a team email template
    question: How do I create a new team email template?
  - id: getTeamTemplatesById
    intent: Fetch a team email template
    question: How do I view one team template's content?
  - id: putTeamTemplatesById
    intent: Update a team email template
    question: How do I edit an existing team email template?
  phrasing_ops: 4
  slug: salesloft-team-templates-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/transcriptions/](https://developer.salesloft.com/docs/api/transcriptions/)'
  name: Salesloft Transcriptions API
  phrasing_intents:
  - id: getTranscriptions
    intent: List call transcription artifacts
    question: Which call recordings have transcriptions in a given language?
  - id: getTranscriptionsById
    intent: Get a transcription artifact
    question: How do I fetch the full text of one transcription artifact?
  - id: getTranscriptionsByIdArtifact
    intent: Download a transcription artifact
    question: Can I download the raw text of a transcription artifact?
  - id: getTranscriptionsByIdSentences
    intent: List a transcription's sentences
    question: How do I get each sentence of a transcription with its speaker?
  phrasing_ops: 4
  slug: salesloft-transcriptions-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/users/](https://developer.salesloft.com/docs/api/users/)'
  name: Salesloft Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: Which users are active in my Salesloft account?
  - id: getUsersById
    intent: Get a user
    question: What are the details of one user?
  - id: putUsersById
    intent: Update a user
    question: Can I change a user's role or seat package?
  phrasing_ops: 3
  slug: salesloft-users-api
- baseURL: https://api.salesloft.com/v2
  baseurl_source: declared
  description: '[https://developer.salesloft.com/docs/api/webhook-subscriptions/](https://developer.salesloft.com/docs/api/webhook-subscriptions/)'
  name: Salesloft Webhook Subscriptions API
  phrasing_intents:
  - id: getWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are currently enabled?
  - id: postWebhookSubscriptions
    intent: Create a webhook subscription
    question: How do I subscribe to Salesloft events with a webhook?
  - id: getWebhookSubscriptionsById
    intent: Fetch a webhook subscription
    question: What URL and events does a specific webhook subscription send to?
  - id: putWebhookSubscriptionsById
    intent: Update a webhook subscription
    question: How do I change the URL of an existing webhook subscription?
  - id: deleteWebhookSubscriptionsById
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription from sending events?
  phrasing_ops: 5
  slug: salesloft-webhook-subscriptions-api
artifact_total: 196
collections:
- collection_type: open
  name: Salesloft Account and People Redaction API
  slug: open-salesloft-account-and-people-redaction-api
- collection_type: open
  name: Salesloft Account and People Redaction Account Redaction API
  slug: open-salesloft-account-redaction-api
- collection_type: open
  name: Salesloft Account and People Redaction Account Stages API
  slug: open-salesloft-account-stages-api
- collection_type: open
  name: Salesloft Account and People Redaction Account Team Member Roles API
  slug: open-salesloft-account-team-member-roles-api
- collection_type: open
  name: Salesloft Account and People Redaction Account Tiers API
  slug: open-salesloft-account-tiers-api
- collection_type: open
  name: Salesloft Account and People Redaction Account Upserts API
  slug: open-salesloft-account-upserts-api
- collection_type: open
  name: Salesloft Account and People Redaction Accounts API
  slug: open-salesloft-accounts-api
- collection_type: open
  name: Salesloft Account and People Redaction Actions API
  slug: open-salesloft-actions-api
- collection_type: open
  name: Salesloft Account and People Redaction Activities API
  slug: open-salesloft-activities-api
- collection_type: open
  name: Salesloft Account and People Redaction Activity Histories API
  slug: open-salesloft-activity-histories-api
- collection_type: open
  name: Salesloft Account and People Redaction Bulk Jobs API
  slug: open-salesloft-bulk-jobs-api
- collection_type: open
  name: Salesloft Account and People Redaction Bulk Jobs - Job Data API
  slug: open-salesloft-bulk-jobs-job-data-api
- collection_type: open
  name: Salesloft Account and People Redaction Bulk Jobs - Results API
  slug: open-salesloft-bulk-jobs-results-api
- collection_type: open
  name: Salesloft Account and People Redaction Bulk Reschedule Tasks API
  slug: open-salesloft-bulk-reschedule-tasks-api
- collection_type: open
  name: Salesloft Account and People Redaction Cadence Exports API
  slug: open-salesloft-cadence-exports-api
- collection_type: open
  name: Salesloft Account and People Redaction Cadence Imports API
  slug: open-salesloft-cadence-imports-api
- collection_type: open
  name: Salesloft Account and People Redaction Cadence Memberships API
  slug: open-salesloft-cadence-memberships-api
- collection_type: open
  name: Salesloft Account and People Redaction Cadence Stats API
  slug: open-salesloft-cadence-stats-api
- collection_type: open
  name: Salesloft Account and People Redaction Cadences API
  slug: open-salesloft-cadences-api
- collection_type: open
  name: Salesloft Account and People Redaction Calendar Events API
  slug: open-salesloft-calendar-events-api
- collection_type: open
  name: Salesloft Account and People Redaction Call Data Records API
  slug: open-salesloft-call-data-records-api
- collection_type: open
  name: Salesloft Account and People Redaction Call Dispositions API
  slug: open-salesloft-call-dispositions-api
- collection_type: open
  name: Salesloft Account and People Redaction Call Instructions API
  slug: open-salesloft-call-instructions-api
- collection_type: open
  name: Salesloft Account and People Redaction Call Sentiments API
  slug: open-salesloft-call-sentiments-api
- collection_type: open
  name: Salesloft Account and People Redaction Caller Ids API
  slug: open-salesloft-caller-ids-api
- collection_type: open
  name: Salesloft Account and People Redaction Calls API
  slug: open-salesloft-calls-api
- collection_type: open
  name: Salesloft Account and People Redaction Client Credentials Access Token API
  slug: open-salesloft-client-credentials-access-token-api
- collection_type: open
  name: Salesloft Account and People Redaction Conversations API
  slug: open-salesloft-conversations-api
- collection_type: open
  name: Salesloft Account and People Redaction Conversations Calls API
  slug: open-salesloft-conversations-calls-api
- collection_type: open
  name: Salesloft Account and People Redaction Counts API
  slug: open-salesloft-counts-api
- collection_type: open
  name: Salesloft Account and People Redaction Crm Account Team Members API
  slug: open-salesloft-crm-account-team-members-api
- collection_type: open
  name: Salesloft Account and People Redaction Crm Activities API
  slug: open-salesloft-crm-activities-api
- collection_type: open
  name: Salesloft Account and People Redaction Crm Activity Fields API
  slug: open-salesloft-crm-activity-fields-api
- collection_type: open
  name: Salesloft Account and People Redaction Crm Users API
  slug: open-salesloft-crm-users-api
- collection_type: open
  name: Salesloft Account and People Redaction Custom Fields API
  slug: open-salesloft-custom-fields-api
- collection_type: open
  name: Salesloft Account and People Redaction Custom Roles API
  slug: open-salesloft-custom-roles-api
- collection_type: open
  name: Salesloft Account and People Redaction Email Missing Tags API
  slug: open-salesloft-email-missing-tags-api
- collection_type: open
  name: Salesloft Account and People Redaction Email Template Attachments API
  slug: open-salesloft-email-template-attachments-api
- collection_type: open
  name: Salesloft Account and People Redaction Email Templates API
  slug: open-salesloft-email-templates-api
- collection_type: open
  name: Salesloft Account and People Redaction Emails API
  slug: open-salesloft-emails-api
- collection_type: open
  name: Salesloft Account and People Redaction External Emails API
  slug: open-salesloft-external-emails-api
- collection_type: open
  name: Salesloft Account and People Redaction External Id Configuration API
  slug: open-salesloft-external-id-configuration-api
- collection_type: open
  name: Salesloft Account and People Redaction External Id Mapping API
  slug: open-salesloft-external-id-mapping-api
- collection_type: open
  name: Salesloft Account and People Redaction Groups API
  slug: open-salesloft-groups-api
- collection_type: open
  name: Salesloft Account and People Redaction Imports API
  slug: open-salesloft-imports-api
- collection_type: open
  name: Salesloft Account and People Redaction Live Feed Items API
  slug: open-salesloft-live-feed-items-api
- collection_type: open
  name: Salesloft Account and People Redaction Live Website Tracking Parameters API
  slug: open-salesloft-live-website-tracking-parameters-api
- collection_type: open
  name: Salesloft Account and People Redaction Me API
  slug: open-salesloft-me-api
- collection_type: open
  name: Salesloft Account and People Redaction Meetings API
  slug: open-salesloft-meetings-api
- collection_type: open
  name: Salesloft Account and People Redaction Mime Email Payloads API
  slug: open-salesloft-mime-email-payloads-api
- collection_type: open
  name: Salesloft Account and People Redaction Notes API
  slug: open-salesloft-notes-api
- collection_type: open
  name: Salesloft Account and People Redaction Ongoing Actions API
  slug: open-salesloft-ongoing-actions-api
- collection_type: open
  name: Salesloft Account and People Redaction Opportunities API
  slug: open-salesloft-opportunities-api
- collection_type: open
  name: Salesloft Account and People Redaction Opportunity People API
  slug: open-salesloft-opportunity-people-api
- collection_type: open
  name: Salesloft Account and People Redaction Opportunity Stages API
  slug: open-salesloft-opportunity-stages-api
- collection_type: open
  name: Salesloft Account and People Redaction Pending Emails API
  slug: open-salesloft-pending-emails-api
- collection_type: open
  name: Salesloft Account and Redaction People API
  slug: open-salesloft-people-api
- collection_type: open
  name: Salesloft Account and People Redaction People Soft Deletion API
  slug: open-salesloft-people-soft-deletion-api
- collection_type: open
  name: Salesloft Account and People Redaction Person Stages API
  slug: open-salesloft-person-stages-api
- collection_type: open
  name: Salesloft Account and People Redaction Person Upserts API
  slug: open-salesloft-person-upserts-api
- collection_type: open
  name: Salesloft Account and People Redaction Phone Number Assignments API
  slug: open-salesloft-phone-number-assignments-api
- collection_type: open
  name: Salesloft Account and People Redaction Play Registrations API
  slug: open-salesloft-play-registrations-api
- collection_type: open
  name: Salesloft Account and People Redaction Profiles API
  slug: open-salesloft-profiles-api
- collection_type: open
  name: Salesloft Account and People Redaction Recording Settings API
  slug: open-salesloft-recording-settings-api
- collection_type: open
  name: Salesloft Account and People Redaction Requests API
  slug: open-salesloft-requests-api
- collection_type: open
  name: Salesloft Account and People Redaction Reschedule Links API
  slug: open-salesloft-reschedule-links-api
- collection_type: open
  name: Salesloft Account and People Redaction Right to Be Forgotten API
  slug: open-salesloft-right-to-be-forgotten-api
- collection_type: open
  name: Salesloft Account and People Redaction Saved List Views API
  slug: open-salesloft-saved-list-views-api
- collection_type: open
  name: Salesloft Account and People Redaction Searches API
  slug: open-salesloft-searches-api
- collection_type: open
  name: Salesloft Account and People Redaction Settings API
  slug: open-salesloft-settings-api
- collection_type: open
  name: Salesloft Account and People Redaction Signal Registrations API
  slug: open-salesloft-signal-registrations-api
- collection_type: open
  name: Salesloft Account and People Redaction Signals API
  slug: open-salesloft-signals-api
- collection_type: open
  name: Salesloft Account and People Redaction Steps API
  slug: open-salesloft-steps-api
- collection_type: open
  name: Salesloft Account and People Redaction Successes API
  slug: open-salesloft-successes-api
- collection_type: open
  name: Salesloft Account and People Redaction Tags API
  slug: open-salesloft-tags-api
- collection_type: open
  name: Salesloft Account and People Redaction Tasks API
  slug: open-salesloft-tasks-api
- collection_type: open
  name: Salesloft Account and People Redaction Team API
  slug: open-salesloft-team-api
- collection_type: open
  name: Salesloft Account and People Redaction Team Template Attachments API
  slug: open-salesloft-team-template-attachments-api
- collection_type: open
  name: Salesloft Account and People Redaction Team Templates API
  slug: open-salesloft-team-templates-api
- collection_type: open
  name: Salesloft Account and People Redaction Transcriptions API
  slug: open-salesloft-transcriptions-api
- collection_type: open
  name: Salesloft Account and People Redaction Users API
  slug: open-salesloft-users-api
- collection_type: open
  name: Salesloft Account and People Redaction Webhook Subscriptions API
  slug: open-salesloft-webhook-subscriptions-api
- collection_type: open
  name: Salesloft
  slug: open-salesloft
common:
- group: other
  href: https://artifacts.apis.io/salesloft/capabilities/salesloft-capability-edges.yml
  title: Salesloft Business Capability Map
  type: CapabilityMap
  url: capabilities/salesloft-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/salesloft/agentic-access/salesloft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesloft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesloft/security/salesloft-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salesloft-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/salesloft/security/salesloft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesloft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesloft/authentication/salesloft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesloft-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SalesLoft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salesloft
- group: company
  title: ''
  type: Website
  url: https://salesloft.com/
- group: commercial
  href: https://artifacts.apis.io/salesloft/plans/salesloft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesloft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salesloft/rate-limits/salesloft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesloft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesloft/finops/salesloft-finops.yml
  title: ''
  type: FinOps
  url: finops/salesloft-finops.yml
- group: agent
  href: https://artifacts.apis.io/salesloft/mcp/salesloft-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesloft-mcp.yml
- group: build
  href: https://artifacts.apis.io/salesloft/mcp/salesloft-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/salesloft-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/salesloft/well-known/salesloft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesloft-well-known.yml
- group: build
  href: https://artifacts.apis.io/salesloft/packages/salesloft-packages.yml
  title: ''
  type: Packages
  url: packages/salesloft-packages.yml
- group: agent
  href: https://artifacts.apis.io/salesloft/llms/salesloft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesloft-llms.txt
- group: design
  href: https://artifacts.apis.io/salesloft/conformance/salesloft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesloft-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.salesloft.com/
- group: design
  href: https://artifacts.apis.io/salesloft/errors/salesloft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesloft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesloft/lifecycle/salesloft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesloft-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesloft.com/
- group: auth
  href: https://artifacts.apis.io/salesloft/scopes/salesloft-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesloft-scopes.yml
- group: design
  href: https://artifacts.apis.io/salesloft/conventions/salesloft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salesloft-conventions.yml
- group: design
  href: https://artifacts.apis.io/salesloft/conventions/salesloft-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/salesloft-conventions.yml
- group: operate
  href: https://artifacts.apis.io/salesloft/changelog/salesloft-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salesloft-changelog.yml
- group: design
  href: https://artifacts.apis.io/salesloft/data-model/salesloft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesloft-data-model.yml
- group: auth
  href: https://artifacts.apis.io/salesloft/security/salesloft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salesloft-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.salesloft.com/security
- group: agent
  href: https://artifacts.apis.io/salesloft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: Webhooks
  url: https://developers.salesloft.com/docs/platform/webhooks/
- group: docs
  href: https://artifacts.apis.io/salesloft/asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.salesloft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.salesloft.com/docs/platform/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.salesloft.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.salesloft.com/docs/platform/intro/
- group: operate
  title: ''
  type: Support
  url: https://help.salesloft.com/
- group: operate
  title: ''
  type: Community
  url: https://champions.salesloft.com/
- group: company
  title: ''
  type: Blog
  url: https://www.salesloft.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesloft.com/pricing
- group: start
  title: ''
  type: Login
  url: https://accounts.salesloft.com/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesloft.com/legal/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesloft.com/legal/platform-privacy-notice
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/salesloft-dev/salesloft
- group: other
  href: https://artifacts.apis.io/salesloft/privacy/salesloft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesloft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salesloft/compliance/salesloft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/salesloft-compliance.yml
created: '2026-05-08'
description: Salesloft is a sales engagement and revenue orchestration platform, now combined with Clari, Drift and Groove, used by more than 4,000 sales teams to run cadences, dial and email prospects, capture and analyse conversations, and forecast pipeline. The Salesloft Platform API v2 at https://api.salesloft.com/v2 covers accounts, people, cadences, steps and actions, tasks, calls, emails, meetings, notes, opportunities, conversation intelligence, bulk jobs, imports, CRM mirroring, data-redaction governance and Rhythm signals, authenticated with OAuth 2.0 (authorization code and client credentials) or scoped API keys and priced against a 600-cost-per-minute per-team budget. Salesloft also publishes a documented webhook surface with HMAC-signed deliveries and a first-party remote MCP server at https://mcp.salesloft.com/mcp exposing fifteen read-only tools to AI agents.
examples:
- key_count: 2
  name: Salesloft Create Person Example
  slug: salesloft-create-person-example
- key_count: 2
  name: Salesloft List Accounts Example
  slug: salesloft-list-accounts-example
finops:
- has_sources: true
  method: derived
  name: Salesloft Finops
  primary_unit: ''
  service_category: ''
  slug: salesloft-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salesloft.png
json_schemas:
- name: Salesloft Account
  property_count: 30
  slug: salesloft-account
- name: Salesloft Cadence
  property_count: 15
  slug: salesloft-cadence
- name: Salesloft Person
  property_count: 38
  slug: salesloft-person
json_structures:
- name: Salesloft Account Structure
  property_count: 0
  slug: salesloft-account-structure
- name: Salesloft Person Structure
  property_count: 0
  slug: salesloft-person-structure
jsonld:
- class_count: 0
  name: Salesloft Context
  property_count: 5
  slug: salesloft-context
layout: provider
mcp_servers:
- description: Salesloft operates a first-party remote MCP server at https://mcp.salesloft.com. The server root (GET /) publishes the complete tool manifest ANONYMOUSLY — 15 tools with full JSON Schema inputSchema A
  name: Salesloft MCP Server
  slug: salesloft
modified: '2026-08-13'
name: Salesloft
nav: Providers
network: true
overview: 'Salesloft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Webhooks API, Account and People Redaction API, Account Redaction API, and 82 more. Tagged areas include Sales, Sales Engagement, Cadences, CRM, and Email.


  The Salesloft catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesloft''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 38 more developer resources.'
plans:
- name: Salesloft Plans Pricing
  plan_count: 0
  slug: salesloft-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Salesloft Rate Limits
  slug: salesloft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Salesloft — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: salesloft-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Salesloft API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 4
    info: 0
    warn: 5
  slug: salesloft-rules
scopes:
- name: Salesloft Scopes
  scope_count: 57
  slug: salesloft-scopes
  summary_line: 57 scopes
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.63
  coverage:
    artifact_dirs: 40
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 56.5
    developer_ergonomics: 59.9
    discoverability: 68.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 82
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/salesloft/salesloft-2026-06-20T193352.png
security:
- kind: authentication
  name: Salesloft Authentication
  slug: salesloft-authentication
  summary_line: oauth2/openIdConnect/apiKey · 5 schemes
- kind: domain-security
  name: Salesloft Domain Security
  slug: salesloft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Salesloft Vulnerability Disclosure
  slug: salesloft-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Salesloft Trust Center
  slug: salesloft-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 8
skills:
- name: Add a person to a cadence
  slug: salesloft-add-person-to-cadence
  url: https://artifacts.apis.io/salesloft/skills/salesloft-add-person-to-cadence.md
- name: Authenticate against the Salesloft Platform API
  slug: salesloft-authenticate-and-call
  url: https://artifacts.apis.io/salesloft/skills/salesloft-authenticate-and-call.md
- name: Find an account and the people on it
  slug: salesloft-find-account-and-people
  url: https://artifacts.apis.io/salesloft/skills/salesloft-find-account-and-people.md
- name: Log a call and attach a note
  slug: salesloft-log-call-and-note
  url: https://artifacts.apis.io/salesloft/skills/salesloft-log-call-and-note.md
- name: Poll Salesloft for changes without burning the rate limit
  slug: salesloft-poll-changes-with-a-cursor
  url: https://artifacts.apis.io/salesloft/skills/salesloft-poll-changes-with-a-cursor.md
- name: Read Salesloft revenue data through the official MCP server
  slug: salesloft-read-revenue-data-via-mcp
  url: https://artifacts.apis.io/salesloft/skills/salesloft-read-revenue-data-via-mcp.md
- name: Send a Rhythm signal (the one idempotent write in the API)
  slug: salesloft-send-a-rhythm-signal
  url: https://artifacts.apis.io/salesloft/skills/salesloft-send-a-rhythm-signal.md
- name: Subscribe to Salesloft webhooks and verify the signature
  slug: salesloft-subscribe-to-webhooks
  url: https://artifacts.apis.io/salesloft/skills/salesloft-subscribe-to-webhooks.md
slug: salesloft
tags:
- Sales
- Sales Engagement
- Cadences
- CRM
- Email
- Revenue Intelligence
- Conversation Intelligence
- Sales Automation
- Webhook
- MCP
- Agents
- Sales Dialer
- Pipelines
- Forecasting
website: https://salesloft.com/
---
