---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Salesflare Agentic Access
  operation_count: 72
  slug: salesflare-agentic-access
  summary_line: 72 operations · 37 acting
api_count: 2
apis:
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Accounts API from Salesflare — 6 operation(s) for accounts.
  name: Salesflare Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which companies are in my account list?
  - id: postAccounts
    intent: Create an account
    question: How do I add a new company account?
  - id: getAccountsAccount_id
    intent: Get an account's details
    question: What are the details of one company account?
  - id: putAccountsAccount_id
    intent: Update an account
    question: How do I change an existing company account's name or website?
  - id: deleteAccountsAccount_id
    intent: Delete an account
    question: How do I remove a company account?
  - id: getAccountsAccount_idMessages
    intent: List an account's messages
    question: What messages have been sent to a company account?
  - id: getAccountsAccount_idFeed
    intent: Get an account's activity feed
    question: What emails, meetings and activities are on an account's feed?
  - id: postAccountsAccount_idUsers
    intent: Add users to an account
    question: How do I add a user to an account without replacing the others?
  phrasing_ops: 11
  slug: salesflare-accounts-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The AI Message Feedbacks API from Salesflare — 2 operation(s) for ai message feedbacks.
  name: Salesflare AI Message Feedbacks API
  phrasing_intents:
  - id: postMessageMessage_idFeedback
    intent: Add internal feedback to a message
    question: Can I leave an internal note on a message?
  - id: postMessagesMessage_idFeedback
    intent: Add internal feedback to several messages
    question: Can I add the same feedback to several messages at once?
  phrasing_ops: 2
  slug: salesflare-ai-message-feedbacks-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The AISetings API from Salesflare — 1 operation(s) for aisetings.
  name: Salesflare AISetings API
  phrasing_intents:
  - id: getSettingsAi
    intent: Get AI settings
    question: What AI settings are configured in Salesflare?
  phrasing_ops: 1
  slug: salesflare-aisetings-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Calls API from Salesflare — 2 operation(s) for calls.
  name: Salesflare Calls API
  phrasing_intents:
  - id: postCalls
    intent: Log a phone call
    question: How do I log a phone call in Salesflare?
  - id: putCallsMeeting_id
    intent: Update a calendar meeting call
    question: Can I edit a call that was logged against a calendar meeting?
  phrasing_ops: 2
  slug: salesflare-calls-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Contacts API from Salesflare — 2 operation(s) for contacts.
  name: Salesflare Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: How do I find a contact by email address?
  - id: postContacts
    intent: Create a contact
    question: How do I add a new contact to Salesflare?
  - id: getContactsContact_id
    intent: Get a contact
    question: What are the details of one specific contact?
  - id: putContactsContact_id
    intent: Update a contact
    question: How do I change a contact's email address?
  - id: deleteContactsContact_id
    intent: Delete a contact
    question: How do I remove a contact from my CRM?
  phrasing_ops: 5
  slug: salesflare-contacts-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Custom Fields API from Salesflare — 4 operation(s) for custom fields.
  name: Salesflare Custom Fields API
  phrasing_intents:
  - id: getCustomfieldsTypes
    intent: List custom field types
    question: What types of custom fields can I create?
  - id: getCustomfieldsItemclass
    intent: List custom fields of an item type
    question: What custom fields are defined for contacts or deals?
  - id: postCustomfieldsItemclass
    intent: Create a custom field
    question: How do I add a new custom field to contacts?
  - id: getCustomfieldsItemclassId
    intent: Get a custom field
    question: What type and options does a specific custom field have?
  - id: putCustomfieldsItemclassId
    intent: Update a custom field
    question: How do I rename an existing custom field?
  - id: deleteCustomfieldsItemclassId
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  - id: getCustomfieldsItemclassCustomfieldapifieldOptions
    intent: List a custom field's options
    question: What options are available for a custom field?
  phrasing_ops: 7
  slug: salesflare-custom-fields-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Email Data Sources API from Salesflare — 2 operation(s) for email data sources.
  name: Salesflare Email Data Sources API
  phrasing_intents:
  - id: getDatasourcesEmail
    intent: List email data sources
    question: Which email data sources are connected to my account?
  - id: putDatasourcesEmailId
    intent: Update an email data source
    question: How do I change the signature settings of an email data source?
  phrasing_ops: 2
  slug: salesflare-email-data-sources-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Filter Fields API from Salesflare — 1 operation(s) for filter fields.
  name: Salesflare Filter Fields API
  phrasing_intents:
  - id: getFilterfieldsEntity
    intent: List filter fields for an entity
    question: Which fields can I filter on for deals?
  phrasing_ops: 1
  slug: salesflare-filter-fields-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Groups API from Salesflare — 2 operation(s) for groups.
  name: Salesflare Groups API
  phrasing_intents:
  - id: getGroups
    intent: List contact groups
    question: What contact groups exist in my Salesflare account?
  - id: getGroupsId
    intent: Get a contact group
    question: How do I look up one contact group by ID?
  phrasing_ops: 2
  slug: salesflare-groups-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Internal Notes API from Salesflare — 2 operation(s) for internal notes.
  name: Salesflare Internal Notes API
  phrasing_intents:
  - id: postMessages
    intent: Create an internal note
    question: How do I add an internal note to a contact or deal?
  - id: putMessagesMessage_id
    intent: Edit an internal note
    question: How do I edit an internal note I already wrote?
  - id: deleteMessagesMessage_id
    intent: Delete an internal note
    question: How do I remove an internal note from a company or contact?
  phrasing_ops: 3
  slug: salesflare-internal-notes-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Meetings API from Salesflare — 3 operation(s) for meetings.
  name: Salesflare Meetings API
  phrasing_intents:
  - id: getConferencesConference_id
    intent: Get a meeting's details
    question: What are the details of a meeting I already scheduled?
  - id: getMeetingsMeeting_id
    intent: Get a meeting's details
    question: Who attended a meeting, and what was recorded?
  - id: putMeetingsMeeting_id
    intent: Update a meeting's notes
    question: How do I add notes to a meeting that already exists?
  - id: deleteMeetingsMeeting_id
    intent: Delete a meeting
    question: Can I delete a meeting I scheduled by mistake?
  - id: postMeetings
    intent: Create a meeting
    question: How do I schedule a new meeting?
  phrasing_ops: 5
  slug: salesflare-meetings-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Opportunities API from Salesflare — 2 operation(s) for opportunities.
  name: Salesflare Opportunities API
  phrasing_intents:
  - id: getOpportunities
    intent: List opportunities
    question: Which deals are in a particular pipeline stage?
  - id: postOpportunities
    intent: Create an opportunity
    question: How do I add a new deal to an account?
  - id: getOpportunitiesId
    intent: Get an opportunity
    question: What are the details of one opportunity?
  - id: putOpportunitiesId
    intent: Update an opportunity
    question: How do I change the stage of an existing opportunity?
  - id: deleteOpportunitiesId
    intent: Delete an opportunity
    question: How do I remove a deal I no longer pursue?
  phrasing_ops: 5
  slug: salesflare-opportunities-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Persons API from Salesflare — 1 operation(s) for persons.
  name: Salesflare Persons API
  phrasing_intents:
  - id: getPersons
    intent: List people in the CRM
    question: How do I find a person by name or email in Salesflare?
  phrasing_ops: 1
  slug: salesflare-persons-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Pipelines API from Salesflare — 3 operation(s) for pipelines.
  name: Salesflare Pipelines API
  phrasing_intents:
  - id: getPipelines
    intent: List deal pipelines
    question: Which deal pipelines exist in my Salesflare account?
  - id: getStages
    intent: List stages in a pipeline
    question: What stages are in a particular pipeline?
  - id: getStagesStage_id
    intent: Get a stage
    question: What are the details of one stage?
  phrasing_ops: 3
  slug: salesflare-pipelines-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Regional Settings API from Salesflare — 1 operation(s) for regional settings.
  name: Salesflare Regional Settings API
  phrasing_intents:
  - id: getCurrencies
    intent: List supported currencies
    question: Which currencies can I use for my deals and contacts?
  phrasing_ops: 1
  slug: salesflare-regional-settings-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Tags API from Salesflare — 3 operation(s) for tags.
  name: Salesflare Tags API
  phrasing_intents:
  - id: getTags
    intent: List tags
    question: What tags exist in my Salesflare account?
  - id: postTags
    intent: Create a tag
    question: How do I create a new tag?
  - id: getTagsTag_id
    intent: Get a tag
    question: What is the name of a particular tag?
  - id: putTagsTag_id
    intent: Rename a tag
    question: How do I rename an existing tag?
  - id: deleteTagsTag_id
    intent: Delete a tag
    question: How do I delete a tag?
  - id: getTagsTag_idUsage
    intent: See where a tag is used
    question: Which workflows, saved filters and reports use a given tag?
  phrasing_ops: 6
  slug: salesflare-tags-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Tasks API from Salesflare — 2 operation(s) for tasks.
  name: Salesflare Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: How do I list tasks assigned to a specific user?
  - id: postTasks
    intent: Create a task
    question: How do I create a follow-up task for a contact?
  - id: putTasksId
    intent: Update a task
    question: How do I mark a task as completed?
  - id: deleteTasksId
    intent: Delete a task
    question: How do I delete a task I no longer need?
  phrasing_ops: 4
  slug: salesflare-tasks-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Users API from Salesflare — 4 operation(s) for users.
  name: Salesflare Users API
  phrasing_intents:
  - id: getMe
    intent: Get my own user details
    question: What are my own user details in Salesflare?
  - id: getUsers
    intent: List users
    question: Who are the users in my Salesflare account?
  - id: getMeContacts
    intent: List my own contacts
    question: Which contacts are assigned to me?
  - id: getUsersId
    intent: Get a user's details
    question: What are the details of a specific user?
  phrasing_ops: 4
  slug: salesflare-users-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The Workflows API from Salesflare — 4 operation(s) for workflows.
  name: Salesflare Workflows API
  phrasing_intents:
  - id: getWorkflows
    intent: List workflows
    question: Which workflows are set up in Salesflare?
  - id: postWorkflows
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: getCampaignsMergefields
    intent: Get merge fields for workflows
    question: What merge fields can I use in email workflows?
  - id: getWorkflowsId
    intent: Get a workflow's details
    question: What filter and steps does a workflow have?
  - id: putWorkflowsId
    intent: Update a workflow
    question: How do I change a workflow's filter or steps?
  - id: putWorkflowsIdAudienceRecord_id
    intent: Re-enter or exit an entity from a workflow
    question: How do I pull a contact out of a workflow?
  phrasing_ops: 6
  slug: salesflare-workflows-api
- baseURL: https://api.salesflare.com
  baseurl_source: declared
  description: The AI Settings API from Salesflare — 1 operation(s) for ai settings.
  name: Salesflare AI Settings API
  phrasing_intents:
  - id: putSettingsAi
    intent: Update AI settings
    question: How do I change the AI settings for my company?
  phrasing_ops: 1
  slug: salesflare-ai-settings-api
artifact_total: 61
collections:
- collection_type: open
  name: Salesflare Accounts API
  slug: open-salesflare-accounts-api
- collection_type: open
  name: Salesflare Accounts AI Message Feedbacks API
  slug: open-salesflare-ai-message-feedbacks-api
- collection_type: open
  name: Salesflare Accounts AISetings API
  slug: open-salesflare-aisetings-api
- collection_type: open
  name: Salesflare Accounts AISettings API
  slug: open-salesflare-aisettings-api
- collection_type: open
  name: Salesflare Accounts Calls API
  slug: open-salesflare-calls-api
- collection_type: open
  name: Salesflare Accounts Contacts API
  slug: open-salesflare-contacts-api
- collection_type: open
  name: Salesflare Accounts Custom Fields API
  slug: open-salesflare-custom-fields-api
- collection_type: open
  name: Salesflare Accounts Email Data Sources API
  slug: open-salesflare-email-data-sources-api
- collection_type: open
  name: Salesflare Accounts Filter Fields API
  slug: open-salesflare-filter-fields-api
- collection_type: open
  name: Salesflare Accounts Groups API
  slug: open-salesflare-groups-api
- collection_type: open
  name: Salesflare Accounts Internal Notes API
  slug: open-salesflare-internal-notes-api
- collection_type: open
  name: Salesflare Accounts Meetings API
  slug: open-salesflare-meetings-api
- collection_type: open
  name: Salesflare Accounts Opportunities API
  slug: open-salesflare-opportunities-api
- collection_type: open
  name: Salesflare Accounts Persons API
  slug: open-salesflare-persons-api
- collection_type: open
  name: Salesflare Accounts Pipelines API
  slug: open-salesflare-pipelines-api
- collection_type: open
  name: Salesflare Accounts Regional Settings API
  slug: open-salesflare-regional-settings-api
- collection_type: open
  name: Salesflare Accounts Tags API
  slug: open-salesflare-tags-api
- collection_type: open
  name: Salesflare Accounts Tasks API
  slug: open-salesflare-tasks-api
- collection_type: open
  name: Salesflare Accounts Users API
  slug: open-salesflare-users-api
- collection_type: open
  name: Salesflare Accounts Workflows API
  slug: open-salesflare-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/salesflare/capabilities/salesflare-capability-edges.yml
  title: Salesflare Business Capability Map
  type: CapabilityMap
  url: capabilities/salesflare-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/salesflare/overlays/salesflare-aisettings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salesflare-aisettings-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salesflare/agentic-access/salesflare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesflare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesflare/security/salesflare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesflare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesflare.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.salesflare.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Salesflare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salesflare
- group: company
  title: ''
  type: Blog
  url: https://blog.salesflare.com
- group: commercial
  title: ''
  type: Pricing
  url: https://salesflare.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesflare.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/salesflare
- group: commercial
  href: https://artifacts.apis.io/salesflare/plans/salesflare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesflare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salesflare/rate-limits/salesflare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesflare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesflare/finops/salesflare-finops.yml
  title: ''
  type: FinOps
  url: finops/salesflare-finops.yml
- group: docs
  title: Salesflare API (provider-published Swagger 2.0)
  type: OpenAPI
  url: https://api.salesflare.com/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.salesflare.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.salesflare.com/docs#section/Introduction/Getting-Started
- group: operate
  title: ''
  type: Support
  url: https://howto.salesflare.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salesflare.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salesflare.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://salesflare.com/signup
- group: build
  title: ''
  type: Integrations
  url: https://integrations.salesflare.com
- group: auth
  href: https://artifacts.apis.io/salesflare/authentication/salesflare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesflare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesflare/scopes/salesflare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesflare-scopes.yml
- group: design
  href: https://artifacts.apis.io/salesflare/conventions/salesflare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salesflare-conventions.yml
- group: design
  href: https://artifacts.apis.io/salesflare/errors/salesflare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesflare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesflare/lifecycle/salesflare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesflare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salesflare/conformance/salesflare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesflare-conformance.yml
- group: design
  href: https://artifacts.apis.io/salesflare/data-model/salesflare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesflare-data-model.yml
- group: build
  href: https://artifacts.apis.io/salesflare/packages/salesflare-packages.yml
  title: ''
  type: Packages
  url: packages/salesflare-packages.yml
- group: agent
  href: https://artifacts.apis.io/salesflare/well-known/salesflare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesflare-well-known.yml
- group: agent
  href: https://artifacts.apis.io/salesflare/mcp/salesflare-mcp.yml
  title: Salesflare hosted MCP server
  type: MCPServer
  url: mcp/salesflare-mcp.yml
- group: build
  href: https://artifacts.apis.io/salesflare/mcp/salesflare-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/salesflare-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/salesflare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/salesflare/llms/salesflare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesflare-llms.txt
- group: commercial
  href: https://artifacts.apis.io/salesflare/terms/salesflare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salesflare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salesflare/eligibility/salesflare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salesflare-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/salesflare/TheMachine
created: '2026-06-12'
description: Salesflare is an intelligent CRM built for B2B startups and small businesses that automates data input by pulling contact and company information from emails, calendars, phone logs, and social profiles. The platform provides a REST API for programmatically managing accounts, contacts, opportunities, tasks, and email messages. Developers can use the API to integrate CRM data into their own applications, automate sales workflows, and synchronize data across systems. Salesflare supports bearer token authentication via API keys generated from the settings dashboard, with endpoints covering the full CRM object model including leads, pipelines, and enriched contact records.
examples:
- key_count: 13
  name: Salesflare Account Example
  slug: salesflare-account-example
- key_count: 13
  name: Salesflare Contact Example
  slug: salesflare-contact-example
- key_count: 14
  name: Salesflare Opportunity Example
  slug: salesflare-opportunity-example
- key_count: 10
  name: Salesflare Task Example
  slug: salesflare-task-example
finops:
- has_sources: true
  method: derived
  name: Salesflare Finops
  primary_unit: user
  service_category: ''
  slug: salesflare-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salesflare.png
json_schemas:
- name: Salesflare API Schemas
  property_count: 0
  slug: salesflare-schemas
jsonld:
- class_count: 2
  name: Salesflare Context
  property_count: 49
  slug: salesflare-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.salesflare.com over HTTP requiring OAuth.
  name: Salesflare hosted MCP server
  slug: salesflare
modified: '2026-08-13'
name: Salesflare
nav: Providers
network: true
overview: 'Salesflare publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, AI Message Feedbacks API, AISetings API, and 17 more. Tagged areas include CRM, Sales, B2B, Contacts, and Account.


  The Salesflare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Salesflare''s developer surface includes documentation, engineering blog, pricing, API reference, getting-started guide, support, signup flow, and 32 more developer resources.'
plans:
- name: Salesflare Plans Pricing
  plan_count: 9
  slug: salesflare-plans-pricing
- name: Salesflare Price Estimates
  plan_count: 0
  slug: salesflare-price-estimates
random_paper: 18
rate_limits:
- limit_count: 1
  name: Salesflare Rate Limits
  slug: salesflare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Salesflare — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: salesflare-jsonschema-spectral-rules
scopes:
- name: Salesflare Scopes
  scope_count: 2
  slug: salesflare-scopes
  summary_line: 2 scopes · authorizationCode/implicit/clientCredentials
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.58
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.2
    catalog_earned_first_party: 20.0
    catalog_gap: 33.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 28.0
    contract_quality: 58.8
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/salesflare/salesflare-2026-06-20T193340.png
security:
- kind: authentication
  name: Salesflare Authentication
  slug: salesflare-authentication
  summary_line: http/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Salesflare Domain Security
  slug: salesflare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Connect an agent to the Salesflare hosted MCP server
  slug: salesflare-connect-mcp-agent
  url: https://artifacts.apis.io/salesflare/skills/salesflare-connect-mcp-agent.md
- name: Create a Salesflare account and attach a contact
  slug: salesflare-create-account-and-contact
  url: https://artifacts.apis.io/salesflare/skills/salesflare-create-account-and-contact.md
- name: Build a filtered, sorted Salesflare list with custom fields
  slug: salesflare-filter-crm-data
  url: https://artifacts.apis.io/salesflare/skills/salesflare-filter-crm-data.md
- name: Create and advance a Salesflare opportunity through a pipeline
  slug: salesflare-move-opportunity-through-pipeline
  url: https://artifacts.apis.io/salesflare/skills/salesflare-move-opportunity-through-pipeline.md
- name: Review a Salesflare account timeline and leave an internal note
  slug: salesflare-review-account-timeline
  url: https://artifacts.apis.io/salesflare/skills/salesflare-review-account-timeline.md
slug: salesflare
tags:
- CRM
- Sales
- B2B
- Contacts
- Account
- Opportunities
- Email
- Automation
- Lead Generation
website: https://salesflare.com
---
