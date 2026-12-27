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
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Attio Agentic Access
  operation_count: 52
  slug: attio-agentic-access
  summary_line: 52 operations · 27 acting
api_count: 2
apis:
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Attributes API from Attio — 2 operation(s) for attributes.
  name: Attio Attributes API
  phrasing_intents:
  - id: listAttributes
    intent: List record attributes
    question: What attributes are defined on my records?
  - id: createAttribute
    intent: Create a record attribute
    question: How do I add a new field to my records?
  - id: getAttribute
    intent: Get a record attribute
    question: What type and settings does one attribute have?
  - id: updateAttribute
    intent: Update a record attribute
    question: How do I change the type of an existing record field?
  phrasing_ops: 4
  slug: attio-attributes-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Call Recordings API from Attio — 1 operation(s) for call recordings.
  name: Attio Call Recordings API
  phrasing_intents:
  - id: listCallRecordings
    intent: List recordings of a meeting
    question: Where are the recordings of a meeting?
  phrasing_ops: 1
  slug: attio-call-recordings-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Comments API from Attio — 2 operation(s) for comments.
  name: Attio Comments API
  phrasing_intents:
  - id: postV2Comments
    intent: Add a comment to a record
    question: How do I add a comment to a record in Attio?
  - id: getV2CommentsByCommentId
    intent: Get a comment
    question: How do I read a single comment?
  - id: deleteV2CommentsByCommentId
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 3
  slug: attio-comments-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Entries API from Attio — 1 operation(s) for entries.
  name: Attio Entries API
  phrasing_intents:
  - id: listEntries
    intent: List entries in a list
    question: What records are in a particular list?
  - id: createEntry
    intent: Create an entry in a list
    question: How do I add a new record to a list?
  phrasing_ops: 2
  slug: attio-entries-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Files API from Attio — 1 operation(s) for files.
  name: Attio Files API
  phrasing_intents:
  - id: getV2Files
    intent: List uploaded files
    question: Which files have I uploaded to my workspace?
  - id: postV2Files
    intent: Upload a file
    question: How do I upload a file to my workspace?
  phrasing_ops: 2
  slug: attio-files-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Lists API from Attio — 2 operation(s) for lists.
  name: Attio Lists API
  phrasing_intents:
  - id: getV2Lists
    intent: List all lists
    question: Which lists exist in my workspace?
  - id: postV2Lists
    intent: Create a list
    question: How do I create a new list?
  - id: getList
    intent: Get a list
    question: How do I view one list's details?
  - id: updateList
    intent: Update a list
    question: How do I rename or edit a list?
  phrasing_ops: 4
  slug: attio-lists-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Meetings API from Attio — 2 operation(s) for meetings.
  name: Attio Meetings API
  phrasing_intents:
  - id: getV2Meetings
    intent: List meetings
    question: What meetings are scheduled in my workspace?
  - id: getV2MeetingsByMeetingId
    intent: Get a meeting
    question: How do I look up one meeting by its ID?
  phrasing_ops: 2
  slug: attio-meetings-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Meta API from Attio — 1 operation(s) for meta.
  name: Attio Meta API
  phrasing_intents:
  - id: identify
    intent: Identify the workspace my token can access
    question: Which workspace does my current API token belong to?
  phrasing_ops: 1
  slug: attio-meta-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Notes API from Attio — 1 operation(s) for notes.
  name: Attio Notes API
  phrasing_intents:
  - id: getV2Notes
    intent: List notes
    question: What notes have been added to my records?
  - id: postV2Notes
    intent: Add a note to a record
    question: How do I add a note to a record?
  phrasing_ops: 2
  slug: attio-notes-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Objects API from Attio — 2 operation(s) for objects.
  name: Attio Objects API
  phrasing_intents:
  - id: getV2Objects
    intent: List CRM objects
    question: Which objects exist in my CRM?
  - id: postV2Objects
    intent: Create a custom object
    question: How do I add a new object type to my CRM?
  - id: getObject
    intent: Get an object definition
    question: What attributes does a given object have?
  - id: updateObject
    intent: Update an object definition
    question: How do I rename an existing object?
  phrasing_ops: 4
  slug: attio-objects-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Records API from Attio — 3 operation(s) for records.
  name: Attio Records API
  phrasing_intents:
  - id: listRecords
    intent: List records in an object
    question: How do I list all the people or deals in an object?
  - id: createRecord
    intent: Create a record in an object
    question: How do I add a new person or deal to an object?
  - id: upsertRecord
    intent: Upsert a record in an object
    question: How do I create a record or replace it if it already exists?
  - id: getRecord
    intent: Get a record
    question: How do I fetch one company record from a custom object?
  - id: updateRecordAppend
    intent: Append to multiselect fields on a record
    question: How do I add a choice to a multiselect field without clearing the others?
  - id: updateRecordOverwrite
    intent: Overwrite a record's values, replacing multiselects
    question: Can I overwrite a record's multiselect values entirely instead of appending to them?
  - id: deleteRecord
    intent: Delete a record
    question: How do I delete a person or deal record?
  - id: searchRecords
    intent: Search records in an object
    question: How do I find records in an object that match a query?
  phrasing_ops: 8
  slug: attio-records-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Tasks API from Attio — 1 operation(s) for tasks.
  name: Attio Tasks API
  phrasing_intents:
  - id: getV2Tasks
    intent: List tasks
    question: What tasks are assigned to me?
  - id: postV2Tasks
    intent: Create a task
    question: How do I add a new task to a record?
  phrasing_ops: 2
  slug: attio-tasks-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Threads API from Attio — 1 operation(s) for threads.
  name: Attio Threads API
  phrasing_intents:
  - id: getV2Threads
    intent: List conversation threads
    question: How do I see the conversation threads in my workspace?
  phrasing_ops: 1
  slug: attio-threads-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Webhooks API from Attio — 2 operation(s) for webhooks.
  name: Attio Webhooks API
  phrasing_intents:
  - id: getV2Webhooks
    intent: List webhooks
    question: Which webhooks are registered on my workspace?
  - id: postV2Webhooks
    intent: Create a webhook
    question: How do I get notified when a record is created or updated?
  - id: getV2WebhooksByWebhookId
    intent: Get a webhook
    question: What URL and settings does a specific webhook use?
  - id: patchV2WebhooksByWebhookId
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteV2WebhooksByWebhookId
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 5
  slug: attio-webhooks-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The Workspace Members API from Attio — 2 operation(s) for workspace members.
  name: Attio Workspace Members API
  phrasing_intents:
  - id: listWorkspaceMembers
    intent: List workspace members
    question: Who are the members of my workspace?
  - id: getWorkspaceMember
    intent: Get a workspace member
    question: What are the details of one workspace member?
  phrasing_ops: 2
  slug: attio-workspace-members-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Entries within a list, referencing a parent record.
  name: Attio List Entries API
  phrasing_intents:
  - id: listEntries
    intent: List entries in a list
    question: How do I pull the records from a list?
  - id: createEntry
    intent: Add a record to a list
    question: How do I add a new record to a list?
  - id: assertEntry
    intent: Create or update a list entry by parent
    question: How do I create a list entry keyed by its parent record?
  - id: getEntry
    intent: Get a list entry
    question: How do I fetch one list entry by its entry_id?
  - id: updateEntryAppend
    intent: Update a list entry, appending multiselect values
    question: How do I add values to multiselect attributes of a list entry?
  - id: updateEntryOverwrite
    intent: Update a list entry, overwriting multiselects
    question: How do I overwrite the values on multiselect attributes of a list entry?
  - id: deleteEntry
    intent: Delete a list entry
    question: How do I delete a list entry?
  phrasing_ops: 7
  slug: attio-list-entries-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: The OAuth API from Attio — 2 operation(s) for oauth.
  name: Attio O Auth API
  phrasing_intents:
  - id: oauthToken
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: oauthIntrospect
    intent: Check whether an access token is valid
    question: Is my current access token still valid?
  phrasing_ops: 2
  slug: attio-oauth-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Activities model event-based data that can be logged against a record, for example a phone call. Each activity extends a schema, which supplies the attributes that every activity of that kind shares.
  name: Attio Activities API
  slug: attio-activities-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Activity records are individual instances of activities, for example one specific phone call.
  name: Attio Activity records API
  slug: attio-activity-records-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Emails are messages synced from connected mailboxes.
  name: Attio Emails API
  slug: attio-emails-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Sequences are automated email campaigns sent from Attio.
  name: Attio Sequences API
  slug: attio-sequences-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Query records and list entries across your workspace using SQL. A single query can reference any object or list in the workspace.
  name: Attio SQL API
  slug: attio-sql-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Transcripts contain the speech segments and speaker information for a call recording. They are linked to call recordings.
  name: Attio Transcripts API
  slug: attio-transcripts-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: Views are saved table or board layouts for an object or a list.
  name: Attio Views API
  slug: attio-views-api
- baseURL: https://api.attio.com
  baseurl_source: declared
  description: An address is an email address (jane@acme.com) or a domain (acme.com). The workspace blocklist is the workspace-wide list of addresses whose emails and calendar events are hidden in Attio. An email ad
  name: Attio Workspace blocklist API
  slug: attio-workspace-blocklist-api
artifact_total: 81
collections:
- collection_type: open
  name: Attio REST Attributes API
  slug: open-attio-attributes-api
- collection_type: open
  name: Attio REST Attributes Call Recordings API
  slug: open-attio-call-recordings-api
- collection_type: open
  name: Attio REST API
  slug: open-attio-com
- collection_type: open
  name: Attio REST Attributes Comments API
  slug: open-attio-comments-api
- collection_type: open
  name: Attio REST Attributes Entries API
  slug: open-attio-entries-api
- collection_type: open
  name: Attio REST Attributes Files API
  slug: open-attio-files-api
- collection_type: open
  name: Attio REST Attributes List Entries API
  slug: open-attio-list-entries-api
- collection_type: open
  name: Attio REST Attributes Lists API
  slug: open-attio-lists-api
- collection_type: open
  name: Attio REST Attributes Meetings API
  slug: open-attio-meetings-api
- collection_type: open
  name: Attio REST Attributes Meta API
  slug: open-attio-meta-api
- collection_type: open
  name: Attio REST Attributes Notes API
  slug: open-attio-notes-api
- collection_type: open
  name: Attio REST Attributes OAuth API
  slug: open-attio-oauth-api
- collection_type: open
  name: Attio REST Attributes Objects API
  slug: open-attio-objects-api
- collection_type: open
  name: Attio REST Attributes Records API
  slug: open-attio-records-api
- collection_type: open
  name: Attio REST Attributes Tasks API
  slug: open-attio-tasks-api
- collection_type: open
  name: Attio REST Attributes Threads API
  slug: open-attio-threads-api
- collection_type: open
  name: Attio REST Attributes Webhooks API
  slug: open-attio-webhooks-api
- collection_type: open
  name: Attio REST Attributes Workspace Members API
  slug: open-attio-workspace-members-api
- collection_type: open
  name: Attio REST API
  slug: open-attio
common:
- group: agent
  href: https://artifacts.apis.io/attio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/attio/changelog/attio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/attio-changelog.yml
- group: design
  href: https://artifacts.apis.io/attio/rules/attio-rules.yml
  title: ''
  type: Spectral
  url: rules/attio-rules.yml
- group: design
  href: https://artifacts.apis.io/attio/json-ld/attio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/attio-context.jsonld
- group: design
  href: https://artifacts.apis.io/attio/vocabulary/attio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/attio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/attio/data-model/attio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/attio-data-model.yml
- group: design
  href: https://artifacts.apis.io/attio/errors/attio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/attio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/attio/conformance/attio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attio-conformance.yml
- group: other
  href: https://artifacts.apis.io/attio/overlays/attio-attributes-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/attio-attributes-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/attio/llms/attio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attio-llms.txt
- group: agent
  href: https://artifacts.apis.io/attio/mcp/attio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/attio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/attio/well-known/attio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attio-well-known.yml
- group: other
  href: https://artifacts.apis.io/attio/hosts/attio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attio-hosts.yml
- group: build
  href: https://artifacts.apis.io/attio/integrations/attio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/attio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/attio/vendors/attio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attio-vendors.yml
- group: build
  href: https://artifacts.apis.io/attio/packages/attio-packages.yml
  title: ''
  type: SDKs
  url: packages/attio-packages.yml
- group: build
  href: https://artifacts.apis.io/attio/packages/attio-packages.yml
  title: ''
  type: Packages
  url: packages/attio-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.attio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://attio.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://attio.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.attio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://attio.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://attio.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://attio.com/help/academy/attio-for-product-led-growth/onboarding-your-team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.attio.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.attio.com/rest-api/overview
- group: company
  title: ''
  type: Blog
  url: https://attio.com/blog
- group: other
  href: https://artifacts.apis.io/attio/capabilities/attio-capability-edges.yml
  title: Attio Business Capability Map
  type: CapabilityMap
  url: capabilities/attio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/attio/a2a/attio-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/attio-a2a.yml
- group: agent
  href: https://artifacts.apis.io/attio/agentic-access/attio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/attio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/attio/security/attio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/attio/authentication/attio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/attio/scopes/attio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/attio-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/attio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/attio
- group: company
  title: ''
  type: Website
  url: https://attio.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.attio.com
- group: commercial
  title: ''
  type: Pricing
  url: https://attio.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.attio.com/welcome/sign-in
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.attio.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/attio/plans/attio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/attio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/attio/rate-limits/attio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/attio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/attio/finops/attio-finops.yml
  title: ''
  type: FinOps
  url: finops/attio-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/attio/ai-plugins
created: '2026-05-11'
description: Attio is a modern, flexible, and data‑driven customer relationship management (CRM) platform that enables revenue teams to build a customized CRM around their unique data model. It offers customizable objects, attributes, lists, and workflows, and syncs contacts and companies from email and calendar. Attio enriches data, powers reporting, sequences, and automations, and provides a REST API with full CRUD access to records, lists, objects, attributes, tasks, notes, threads, comments, and webhooks, secured by Bearer token authentication. The platform supports agentic revenue, AI‑driven insights, and integrates with popular tools such as Gmail, Outlook, Slack, and Zapier.nd a public OpenAPI specification.
finops:
- has_sources: true
  method: generated
  name: Attio Finops
  primary_unit: ''
  service_category: Business Applications
  slug: attio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: activity
  property_count: 7
  slug: attio-activity
- name: attribute
  property_count: 16
  slug: attio-attribute
- name: Connected File
  property_count: 10
  slug: attio-connected-file
- name: Connected Folder
  property_count: 10
  slug: attio-connected-folder
- name: email
  property_count: 6
  slug: attio-email
- name: File
  property_count: 12
  slug: attio-file
- name: Folder
  property_count: 10
  slug: attio-folder
- name: input-value
  property_count: 0
  slug: attio-input-value
- name: list
  property_count: 8
  slug: attio-list
- name: list-view-with-definition
  property_count: 9
  slug: attio-list-view-with-definition
- name: meeting
  property_count: 10
  slug: attio-meeting
- name: note
  property_count: 10
  slug: attio-note
- name: object
  property_count: 5
  slug: attio-object
- name: object-view
  property_count: 3
  slug: attio-object-view
- name: object-view-with-definition
  property_count: 9
  slug: attio-object-view-with-definition
- name: select-option
  property_count: 3
  slug: attio-select-option
- name: status
  property_count: 5
  slug: attio-status
- name: task
  property_count: 9
  slug: attio-task
- name: thread
  property_count: 3
  slug: attio-thread
- name: view-attribute
  property_count: 4
  slug: attio-view-attribute
- name: view-filter
  property_count: 0
  slug: attio-view-filter
- name: view-sort
  property_count: 3
  slug: attio-view-sort
- name: workspace-member
  property_count: 7
  slug: attio-workspace-member
jsonld:
- class_count: 25
  name: Attio Context
  property_count: 71
  slug: attio-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.attio.com over HTTP.
  name: Attio MCP Server
  slug: attio
modified: '2026-10-06'
name: Attio
nav: Providers
network: true
overview: 'Attio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Attributes API, Call Recordings API, Comments API, and 22 more. Tagged areas include CRM, Sales, Contacts, Companies, and Pipelines.


  The Attio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Attio''s developer surface includes changelog, support, getting-started guide, API reference, engineering blog, authentication, documentation, and 37 more developer resources.'
plans:
- name: Attio Plans Pricing
  plan_count: 4
  slug: attio-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Attio Rate Limits
  slug: attio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Attio API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 9
  slug: attio-rules
scopes:
- name: Attio Scopes
  scope_count: 7
  slug: attio-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.2
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 60.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/attio/attio-2026-07-25T201641.png
security:
- kind: authentication
  name: Attio Authentication
  slug: attio-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Attio Domain Security
  slug: attio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: attio-create-and-retrieve-entry
  slug: attio-create-and-retrieve-entry
  url: https://artifacts.apis.io/attio/skills/attio-create-and-retrieve-entry.md
- name: attio-create-and-retrieve-record
  slug: attio-create-and-retrieve-record
  url: https://artifacts.apis.io/attio/skills/attio-create-and-retrieve-record.md
- name: attio-manage-webhook
  slug: attio-manage-webhook
  url: https://artifacts.apis.io/attio/skills/attio-manage-webhook.md
- name: attio-object-crud
  slug: attio-object-crud
  url: https://artifacts.apis.io/attio/skills/attio-object-crud.md
slug: attio
tags:
- CRM
- Sales
- Contacts
- Companies
- Pipelines
- Workflows
- A2A
website: https://attio.com
---
