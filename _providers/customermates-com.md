---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 2
  name: Customermates Agentic Access
  operation_count: 122
  slug: customermates-com-agentic-access
  summary_line: 122 operations · 80 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The addresses API from Customermates — 3 operation(s) for addresses.
  name: Customermates Addresses API
  phrasing_intents:
  - id: checkAddress
    intent: Check address parts without saving
    question: How do I clean up an address's street, city and postal code without saving it?
  - id: lookupAddress
    intent: Look up postal addresses by free text
    question: How do I find postal addresses from a street name and city?
  - id: verifyAddress
    intent: Verify an address typed by hand
    question: How do I confirm a manually typed address against the provider's database?
  phrasing_ops: 3
  slug: customermates-com-addresses-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The data-views API from Customermates — 9 operation(s) for data-views.
  name: Customermates Data Views API
  phrasing_intents:
  - id: listDataViewSurfaces
    intent: List surfaces that support saved views
    question: Which record lists and pages can I save views on?
  - id: readDataViewConfiguration
    intent: Read a surface's view capabilities
    question: Which fields can a saved view filter on for a given surface?
  - id: listDataViews
    intent: List saved views of a surface
    question: What saved views do I have for a surface?
  - id: readDataView
    intent: Read one saved view's state
    question: What filters, sort and grouping does a saved view have?
  - id: createDataView
    intent: Create a saved view
    question: How do I save a new view with a name and state?
  - id: updateDataView
    intent: Update a saved view
    question: How do I rename an existing saved view?
  - id: selectDataView
    intent: Select a saved view
    question: How do I make a saved view my active view on a surface?
  - id: resetDataView
    intent: Reset a saved view's settings
    question: How do I clear my saved view's filters and sort?
  phrasing_ops: 9
  slug: customermates-com-data-views-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The files API from Customermates — 6 operation(s) for files.
  name: Customermates Files API
  phrasing_intents:
  - id: createFileUpload
    intent: Start a file upload
    question: How do I upload a file to a record field?
  - id: searchFiles
    intent: Search the text of files
    question: Can I search the text inside files I uploaded?
  - id: getFile
    intent: Get a file's details and download link
    question: Where do I get a download link for a file?
  - id: renameFile
    intent: Rename a file
    question: How do I rename a file?
  - id: previewFile
    intent: Preview a document or spreadsheet
    question: Can I preview a Word or Excel file before downloading it?
  - id: attachFile
    intent: Attach a pending file to a record
    question: How do I attach an uploaded file to a record?
  - id: downloadFileContent
    intent: Download a file
    question: How do I download a file?
  - id: uploadFileContent
    intent: Send the bytes of a pending file
    question: How do I send the bytes of a file I started uploading?
  phrasing_ops: 8
  slug: customermates-com-files-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The knowledge-base API from Customermates — 7 operation(s) for knowledge-base.
  name: Customermates Knowledge Base API
  phrasing_intents:
  - id: listWikiPages
    intent: List Knowledge Base pages
    question: What pages are in the knowledge base, and in what order?
  - id: searchWikiPages
    intent: Search knowledge base pages
    question: How do I find the page that explains how to set up the billing system?
  - id: readWikiPage
    intent: Read a knowledge base page
    question: How do I read the full Markdown of one knowledge base page?
  - id: createWikiPages
    intent: Create knowledge base pages
    question: How do I add a new procedure to the knowledge base?
  - id: updateWikiPage
    intent: Update a knowledge base page
    question: How do I change the Markdown of an existing knowledge base page?
  - id: moveWikiPage
    intent: Reorder a knowledge base page
    question: How do I put a procedure right before the next one in the knowledge base?
  - id: deleteWikiPage
    intent: Delete a knowledge base page
    question: How do I delete a knowledge base page?
  phrasing_ops: 7
  slug: customermates-com-knowledge-base-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The members API from Customermates — 4 operation(s) for members.
  name: Customermates Members API
  phrasing_intents:
  - id: inviteMembers
    intent: Invite people to the workspace
    question: How do I invite new people to my workspace by email?
  - id: getInvitationLink
    intent: Get the workspace invitation link
    question: Where do I get the link to share with new members?
  - id: updateMember
    intent: Change a member's role or status
    question: How do I give a new member a role or change their status?
  - id: removeMember
    intent: Remove a member from the workspace
    question: How do I remove someone from the workspace?
  phrasing_ops: 4
  slug: customermates-com-members-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The messaging API from Customermates — 35 operation(s) for messaging.
  name: Customermates Messaging API
  phrasing_intents:
  - id: disconnectConnectedAccount
    intent: Disconnect a connected messaging account
    question: How do I remove a connected email or messaging account from my workspace?
  - id: setConnectedAccountFolders
    intent: Choose which email folders sync
    question: How do I pick which Gmail folders sync into the inbox?
  - id: setConnectedAccountSignature
    intent: Set an account's email signature
    question: How do I set the signature that appears on emails from a connected account?
  - id: setConnectedAccountSharing
    intent: Share a connected account with the team
    question: How do I make a connected account's conversations visible to everyone?
  - id: resyncConnectedAccount
    intent: Resync a connected account
    question: How do I fetch a connected account's history again?
  - id: getConnectedAccounts
    intent: List connected messaging accounts
    question: Which messaging accounts are connected to my workspace?
  - id: createConnectLink
    intent: Create a link to connect a messaging channel
    question: How do I get a link to connect a new messaging channel?
  - id: getMessagingThreads
    intent: Search messaging threads
    question: How do I search my messaging threads by keyword?
  phrasing_ops: 35
  slug: customermates-com-messaging-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The operations API from Customermates — 3 operation(s) for operations.
  name: Customermates Operations API
  phrasing_intents:
  - id: readRecordOperation
    intent: Check the status of a staged operation
    question: Has my staged operation finished yet?
  - id: cancelRecordOperation
    intent: Cancel a staged operation
    question: Can I stop an operation that hasn't been published yet?
  - id: resumeRecordOperation
    intent: Resume an interrupted operation
    question: Can I restart an operation that was interrupted?
  phrasing_ops: 3
  slug: customermates-com-operations-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The record-links API from Customermates — 2 operation(s) for record-links.
  name: Customermates Record Links API
  phrasing_intents:
  - id: readConversationRecords
    intent: Read the records linked to a conversation
    question: Which CRM records are linked to a given conversation thread?
  - id: mutateConversationRecords
    intent: Link or unlink a record from a conversation
    question: How do I link a contact to a conversation thread?
  phrasing_ops: 2
  slug: customermates-com-record-links-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The records API from Customermates — 16 operation(s) for records.
  name: Customermates Records API
  phrasing_intents:
  - id: resolveRecordIdentifiers
    intent: Resolve channel identifiers to linked records
    question: How do I turn a channel identifier into the record it points to?
  - id: readRecordDetailLayout
    intent: Read a record type's detail layout
    question: What fields are shown on a record type's detail view?
  - id: saveRecordDetailLayout
    intent: Save or reset a record type's detail layout
    question: How do I rearrange the fields on a record type's detail view?
  - id: queryRecordActivities
    intent: Read a record's activity timeline
    question: What happened on a record over time?
  - id: searchRecords
    intent: Search accessible records
    question: How do I find a record by its title or a searchable field?
  - id: exportRecords
    intent: Export records as JSON or Excel
    question: How do I export a list of records to Excel?
  - id: importRecords
    intent: Import a record document
    question: How do I import records from an exported document?
  - id: previewRecordDeletion
    intent: Preview deleting a record and its effects
    question: What will be deleted if I remove a record?
  phrasing_ops: 16
  slug: customermates-com-records-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The roles API from Customermates — 4 operation(s) for roles.
  name: Customermates Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles and their grants
    question: Which roles exist in the workspace and what record type grants do they have?
  - id: readRoleConfiguration
    intent: Read a role's permissions and record grants
    question: What permissions does a particular role have?
  - id: saveRoleConfiguration
    intent: Save a role's permissions and grants
    question: How do I create a custom role with specific permissions?
  - id: deleteRoleConfiguration
    intent: Delete an unused custom role
    question: How do I remove a custom role that no one holds?
  phrasing_ops: 4
  slug: customermates-com-roles-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The routines API from Customermates — 9 operation(s) for routines.
  name: Customermates Routines API
  phrasing_intents:
  - id: listRoutines
    intent: List AI routines
    question: Which AI routines have I created in Customermates?
  - id: readRoutine
    intent: Get a routine's configuration
    question: What trigger and prompt does a specific routine use?
  - id: listRoutineRuns
    intent: List a routine's run history
    question: Did my routine run successfully last time?
  - id: createRoutine
    intent: Create an AI routine
    question: How do I set up a routine that runs on new records matching a filter?
  - id: updateRoutine
    intent: Update a routine
    question: Can I change the prompt or cron schedule of an existing routine?
  - id: pauseRoutine
    intent: Pause a routine
    question: Can I stop a routine from running without deleting it?
  - id: resumeRoutine
    intent: Resume a paused routine
    question: Can I turn a paused routine back on?
  - id: runRoutine
    intent: Run a routine now
    question: Can I trigger a routine immediately instead of waiting for its schedule?
  phrasing_ops: 9
  slug: customermates-com-routines-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The trash API from Customermates — 6 operation(s) for trash.
  name: Customermates Trash API
  phrasing_intents:
  - id: queryTrash
    intent: List items in the trash
    question: What records are sitting in the trash?
  - id: restoreTrash
    intent: Restore items from the trash
    question: How do I bring back a record I deleted?
  - id: previewTrashDeletion
    intent: Preview what permanent deletion removes
    question: What will be removed if I permanently delete these trash items?
  - id: deleteTrashPermanently
    intent: Permanently delete trash items
    question: How do I permanently erase deleted records from history?
  - id: emptyTrash
    intent: Empty the trash (administrators)
    question: How do I empty the trash for everyone in the workspace?
  - id: readTrashedRecord
    intent: Read a record as it was when deleted
    question: What were the field values of a record when it was deleted?
  phrasing_ops: 6
  slug: customermates-com-trash-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The users API from Customermates — 2 operation(s) for users.
  name: Customermates Users API
  phrasing_intents:
  - id: getUsers
    intent: Search users
    question: How do I find users matching a name or email?
  - id: getUserProfile
    intent: Get my user profile
    question: What profile details are stored for the signed-in user?
  - id: updateUserProfile
    intent: Update my user profile
    question: How do I change my own name or avatar?
  phrasing_ops: 3
  slug: customermates-com-users-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The webhooks API from Customermates — 5 operation(s) for webhooks.
  name: Customermates Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which endpoints am I currently subscribed to for webhooks?
  - id: createWebhook
    intent: Subscribe an endpoint to events
    question: How do I send a webhook to my own server when a record changes?
  - id: listWorkspaceWebhookDeliveries
    intent: List deliveries across all webhooks
    question: Which webhook deliveries failed across my whole workspace?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What URL and events does a particular webhook subscription have?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL or events of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving deliveries?
  - id: listWebhookDeliveries
    intent: List a webhook's deliveries
    question: Did my webhook receive a particular event?
  - id: resendWebhookDelivery
    intent: Resend a webhook delivery
    question: How do I retry a webhook delivery that failed?
  phrasing_ops: 8
  slug: customermates-com-webhooks-api
- baseURL: https://customermates.com/api
  baseurl_source: declared
  description: The widgets API from Customermates — 5 operation(s) for widgets.
  name: Customermates Widgets API
  phrasing_intents:
  - id: saveRecordWidget
    intent: Save a schema-aware dashboard widget
    question: How do I save a new chart or calendar widget to my dashboard?
  - id: readRecordWidget
    intent: Read a dashboard widget's current results
    question: What does a saved widget show right now?
  - id: listRecordWidgets
    intent: List all dashboard widgets
    question: Which widgets do I have on my dashboard?
  - id: deleteRecordWidget
    intent: Delete a widget to Trash
    question: How do I remove a widget from my dashboard?
  - id: updateRecordWidgetLayouts
    intent: Move and resize several widgets at once
    question: How do I rearrange several dashboard widgets in one batch?
  phrasing_ops: 5
  slug: customermates-com-widgets-api
artifact_total: 29
asyncapis:
- description: ''
  name: Customermates Com Webhooks
  slug: customermates-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/customermates-com/mcp/customermates-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/customermates-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/customermates-com/capabilities/customermates-com-capability-edges.yml
  title: Customermates Business Capability Map
  type: CapabilityMap
  url: capabilities/customermates-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/customermates-com/agentic-access/customermates-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/customermates-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/rules/customermates-com-rules.yml
  title: ''
  type: Spectral
  url: rules/customermates-com-rules.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/json-ld/customermates-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/customermates-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/customermates-com/vocabulary/customermates-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/customermates-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/asyncapi/customermates-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/customermates-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/data-model/customermates-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/customermates-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/conventions/customermates-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/customermates-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/conventions/customermates-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customermates-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/errors/customermates-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/customermates-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/customermates-com/conformance/customermates-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customermates-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/customermates-com/llms/customermates-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customermates-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/customermates-com/well-known/customermates-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customermates-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/customermates-com/hosts/customermates-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/customermates-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/customermates-com/vendors/customermates-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/customermates-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/customermates-com/packages/customermates-com-packages.yml
  title: ''
  type: SDKs
  url: packages/customermates-com-packages.yml
- group: build
  href: https://artifacts.apis.io/customermates-com/packages/customermates-com-packages.yml
  title: ''
  type: Packages
  url: packages/customermates-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://customermates.com/en/auth/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://customermates.com/en/raw/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://customermates.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/customermates-com/authentication/customermates-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customermates-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/customermates-com/security/customermates-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customermates-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://customermates.com
- group: docs
  title: ''
  type: Documentation
  url: https://customermates.com/en/docs
- group: company
  title: ''
  type: Blog
  url: https://customermates.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://customermates.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://customermates.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://customermates.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://customermates.com/en/contact
- group: commercial
  href: https://artifacts.apis.io/customermates-com/terms/customermates-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/customermates-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/customermates-com/privacy/customermates-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customermates-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/customermates-com/eligibility/customermates-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/customermates-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/customermates-com/ai-preferences/customermates-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/customermates-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/customermates-com/data-license/customermates-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/customermates-com-data-license.yml
created: '2026-10-28'
description: Customermates is an open‑source, AI‑native CRM designed for small client‑facing teams. It offers configurable records, integrated email, LinkedIn and WhatsApp communication, AI‑driven next‑step suggestions, a native MCP endpoint for AI clients, and a self‑hosted deployment model. The platform provides a developer‑friendly API for automation and integration, enabling teams to manage contacts and interactions efficiently.
image: https://customermates.com/og/image.png
json_schemas:
- name: CalculationExpressionOutput
  property_count: 0
  slug: customermates-com-calculation-expression-output
- name: GetMessagingThreadResultSchema
  property_count: 5
  slug: customermates-com-get-messaging-thread-result-schema
- name: MemberDtoSchema
  property_count: 10
  slug: customermates-com-member-dto-schema
- name: RecordAddress
  property_count: 9
  slug: customermates-com-record-address
- name: RecordSourceOutput
  property_count: 7
  slug: customermates-com-record-source-output
- name: RecordSource
  property_count: 7
  slug: customermates-com-record-source
- name: RoutineDtoSchema
  property_count: 20
  slug: customermates-com-routine-dto-schema
- name: WebhookPublicDtoSchema
  property_count: 14
  slug: customermates-com-webhook-public-dto-schema
jsonld:
- class_count: 28
  name: Customermates Com Context
  property_count: 110
  slug: customermates-com-context
layout: provider
modified: '2026-10-28'
name: Customermates
nav: Providers
network: true
overview: 'Customermates publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Addresses API, Data Views API, Files API, and 12 more. Tagged areas include Company, CRM, Open Source, Artificial Intelligence, and Software-as-a-Service.


  The Customermates catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Customermates'' developer surface includes getting-started guide, API reference, authentication, documentation, engineering blog, pricing, support, and 28 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Customermates API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: customermates-com-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.81
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/customermates-com/customermates-com-2026-11-03T125926.png
security:
- kind: authentication
  name: Customermates Authentication
  slug: customermates-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Customermates Domain Security
  slug: customermates-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: customermates-com
tags:
- Company
- CRM
- Open Source
- Artificial Intelligence
- Software-as-a-Service
website: https://customermates.com
---
