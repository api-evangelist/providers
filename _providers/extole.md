---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.extole.com/pricing/
  - https://docs.extole.com/reference/authentication-overview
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 395
  human_in_the_loop: 8
  name: Extole Agentic Access
  operation_count: 743
  slug: extole-agentic-access
  summary_line: 743 operations · 395 acting · 8 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Audiences API from Extole — 17 operation(s) for audiences.
  name: Extole Audiences API
  phrasing_intents:
  - id: listAudiences
    intent: List audience definitions
    question: Which audience definitions exist in my account?
  - id: createAudience
    intent: Create an audience definition
    question: How do I create a new audience definition?
  - id: listBuiltAudiences
    intent: List built audience snapshots
    question: What are the runtime snapshots of my audiences?
  - id: getAudience
    intent: Get an audience definition
    question: What components reference a given audience definition?
  - id: updateAudience
    intent: Update an audience definition
    question: How do I rename an existing audience definition?
  - id: archiveAudience
    intent: Archive an audience
    question: How do I archive an audience definition?
  - id: getBuiltAudience
    intent: Get a built audience snapshot
    question: What does the runtime snapshot of an audience look like?
  - id: listAudienceMemberIds
    intent: List current member IDs of an audience
    question: Which person IDs are currently members of an audience?
  phrasing_ops: 21
  slug: extole-audiences-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Authentication API from Extole — 16 operation(s) for authentication.
  name: Extole Authentication API
  phrasing_intents:
  - id: getConsumerToken
    intent: Look up a consumer access token
    question: What scopes and expiry does a consumer access token have?
  - id: createConsumerToken
    intent: Issue a consumer access token
    question: How do I issue a new access token for a consumer?
  - id: deleteConsumerToken
    intent: Revoke a consumer access token
    question: How do I invalidate a consumer's access token?
  - id: getCurrentClientAccessToken
    intent: Get the client token used to call
    question: Which client access token did my request use?
  - id: createClientAccessToken
    intent: Issue a server-to-Extole client token
    question: How do I mint a bearer token for a server-to-Extole call?
  - id: getClientAccessTokenByValue
    intent: Look up a client token by its value
    question: What scopes and expiry does a given client access token have?
  - id: deleteClientAccessToken
    intent: Invalidate a client access token
    question: How do I invalidate a client access token?
  - id: exchangeClientAccessToken
    intent: Rotate a client token with a fresh one
    question: How do I rotate a long-lived client token without re-authenticating?
  phrasing_ops: 21
  slug: extole-authentication-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Batch Jobs API from Extole — 6 operation(s) for batch jobs.
  name: Extole Batch Jobs API
  phrasing_intents:
  - id: listBatches
    intent: List batch jobs
    question: Which batch jobs have I created?
  - id: createBatch
    intent: Run a batch job over a data source
    question: How do I send a large number of events to Extole row by row?
  - id: getBatch
    intent: Get a batch job's status and counts
    question: How many rows succeeded and failed in my batch job?
  - id: updateBatch
    intent: Rename or retag a batch job
    question: Can I change the name or tags on a batch job?
  - id: deleteBatch
    intent: Permanently delete a batch job
    question: How do I delete a batch job record for good?
  - id: cancelBatch
    intent: Cancel a running batch job
    question: Can I stop a batch job that is still in progress?
  - id: expireBatch
    intent: Release resources of a completed batch job
    question: How do I release the resources tied up by a finished batch job?
  - id: listJobsHistory
    intent: List file validation monitor history
    question: What did the file validation monitor do across all pods?
  phrasing_ops: 9
  slug: extole-batch-jobs-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Blocks API from Extole — 4 operation(s) for blocks.
  name: Extole Blocks API
  phrasing_intents:
  - id: listBlocks
    intent: List content blocks
    question: What reusable content blocks are available for my campaigns?
  - id: createBlock
    intent: Create a content block
    question: How do I create a reusable content block for campaigns?
  - id: listGlobalBlocks
    intent: List global content blocks
    question: Which content blocks are shared across all clients?
  - id: getBlock
    intent: Get a content block
    question: How do I view the configuration of one content block?
  - id: deleteBlock
    intent: Delete a content block
    question: How do I remove a content block I no longer use?
  - id: testBlock
    intent: Test a block against a payload
    question: Can I preview how a block renders before saving it?
  phrasing_ops: 6
  slug: extole-blocks-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Campaign Controllers Actions API from Extole — 54 operation(s) for campaign controllers actions.
  name: Extole Campaign Controllers Actions API
  slug: extole-campaign-controllers-actions-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Campaign Controllers API from Extole — 2 operation(s) for campaign controllers.
  name: Extole Campaign Controllers API
  phrasing_intents:
  - id: listCampaignControllers
    intent: List a campaign's controllers
    question: What controllers are defined on a campaign version?
  - id: createCampaignController
    intent: Add a controller to a campaign
    question: How do I add a new controller to a campaign?
  - id: listBuiltCampaignControllers
    intent: List a campaign's built controllers
    question: What does each campaign controller look like when fully evaluated?
  phrasing_ops: 3
  slug: extole-campaign-controllers-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Campaign Controllers Triggers API from Extole — 63 operation(s) for campaign controllers triggers.
  name: Extole Campaign Controllers Triggers API
  slug: extole-campaign-controllers-triggers-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Campaign Flow Steps API from Extole — 12 operation(s) for campaign flow steps.
  name: Extole Campaign Flow Steps API
  phrasing_intents:
  - id: listCampaignFlowSteps
    intent: List a campaign's flow steps
    question: What steps make up a campaign's participant journey?
  - id: createCampaignFlowStep
    intent: Add a step to a campaign
    question: How do I add a new step to a campaign's journey?
  - id: listBuiltCampaignFlowSteps
    intent: Get the flow steps of a campaign version
    question: What steps make up a deployed version of my campaign?
  - id: getCampaignFlowStep
    intent: Get a campaign flow step
    question: What are the settings of one step in a campaign?
  - id: updateCampaignFlowStep
    intent: Update a campaign flow step
    question: How do I change the name or icon of an existing campaign step?
  - id: deleteCampaignFlowStep
    intent: Delete a campaign flow step
    question: How do I remove a step from a campaign?
  - id: getBuiltCampaignFlowStep
    intent: Get a campaign step's resolved form
    question: What does a campaign step resolve to at runtime?
  - id: listCampaignFlowStepApps
    intent: List apps on a campaign step
    question: Which apps are attached to a campaign step?
  phrasing_ops: 21
  slug: extole-campaign-flow-steps-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Campaigns API from Extole — 31 operation(s) for campaigns.
  name: Extole Campaigns API
  phrasing_intents:
  - id: listCampaignSummaries
    intent: List campaign summaries
    question: Which campaigns exist in my account, with just their name and state?
  - id: getCampaignSummary
    intent: Get a campaign summary
    question: What is the state and dates of one campaign?
  - id: listCampaigns
    intent: List campaigns
    question: Which campaigns are in my account?
  - id: uploadNewCampaignArchive
    intent: Import a campaign from a ZIP archive
    question: How do I import a campaign I exported as a ZIP file?
  - id: listBuiltCampaigns
    intent: List campaigns in their built runtime form
    question: What would a campaign look like at runtime with all values resolved?
  - id: getDeletedCampaigns
    intent: List soft-deleted campaigns
    question: Which campaigns were soft-deleted on our Extole account?
  - id: getDuplicatableCampaigns
    intent: List campaigns I can duplicate
    question: Which campaigns can I make a copy of?
  - id: getVersions
    intent: List a campaign's version history
    question: What versions exist for a campaign?
  phrasing_ops: 34
  slug: extole-campaigns-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Components API from Extole — 21 operation(s) for components.
  name: Extole Components API
  phrasing_intents:
  - id: listComponentFacets
    intent: List component categories
    question: What categories group my components in the campaign editor?
  - id: createComponentFacet
    intent: Create a component category
    question: How do I group a new type of component into a category?
  - id: listDefaultComponentFacets
    intent: List the platform's default component categories
    question: What component categories come pre-defined by Extole?
  - id: getComponentFacet
    intent: Get a component category
    question: What are the allowed values of a component category?
  - id: updateComponentFacet
    intent: Update a component category
    question: Can I rename a component category?
  - id: archiveComponentFacet
    intent: Archive a component category
    question: Can I archive a component category that components still use?
  - id: listComponents
    intent: List components
    question: Which components are available to my client?
  - id: uploadComponentBundle
    intent: Upload a component bundle
    question: How do I import a new component from a bundle archive?
  phrasing_ops: 29
  slug: extole-components-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Components Grants API from Extole — 4 operation(s) for components grants.
  name: Extole Components Grants API
  phrasing_intents:
  - id: listComponentGrants
    intent: List component grants
    question: Which clients have been granted access to shared components?
  - id: grantComponent
    intent: Grant a client access to a shared component
    question: How do I let a client use a shared component?
  - id: listGranters
    intent: List clients that grant component access
    question: Which clients have granted component access to others?
  - id: grantAllComponents
    intent: Grant a client access to all shared components
    question: Can I give a client permission to use every shared component at once?
  - id: revokeComponentGrant
    intent: Revoke a component grant
    question: How do I take away a client's access to a shared component?
  phrasing_ops: 5
  slug: extole-components-grants-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Components Settings API from Extole — 7 operation(s) for components settings.
  name: Extole Components Settings API
  phrasing_intents:
  - id: listComponentSettings
    intent: List a component's settings
    question: What configuration settings does a component have?
  - id: createComponentSetting
    intent: Add a new setting to a component
    question: How do I add a new named setting to a component?
  - id: batchUpdateComponentSettings
    intent: Update several component settings at once
    question: Can I change many component settings in one request?
  - id: listBuiltComponentSettings
    intent: List a component's settings in runtime form
    question: What do a component's settings look like at runtime?
  - id: getComponentSetting
    intent: Get one setting on a component
    question: What is the value of a specific setting on a component?
  - id: updateComponentSetting
    intent: Update a setting on a component
    question: How do I change the value of one setting on a component?
  - id: deleteComponentSetting
    intent: Delete a setting from a component
    question: How do I remove a setting from a component?
  - id: getBuiltComponentSetting
    intent: Get one setting's runtime value
    question: What is the resolved value of one setting at runtime?
  phrasing_ops: 11
  slug: extole-components-settings-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Components Subscriptions API from Extole — 4 operation(s) for components subscriptions.
  name: Extole Components Subscriptions API
  phrasing_intents:
  - id: listComponentSubscriptions
    intent: List component subscriptions
    question: Which shared components is my client subscribed to?
  - id: subscribeComponent
    intent: Subscribe to a shared component
    question: How do I start receiving updates from a shared component?
  - id: listBuiltComponentSubscriptions
    intent: List built component subscriptions
    question: What do built component subscriptions look like after evaluation?
  - id: listSubscribers
    intent: List subscribers to a component
    question: Who is subscribed to a particular shared component?
  - id: unsubscribeComponent
    intent: Unsubscribe from a component
    question: How do I stop receiving updates from a shared component?
  phrasing_ops: 5
  slug: extole-components-subscriptions-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Components Types API from Extole — 3 operation(s) for components types.
  name: Extole Components Types API
  phrasing_intents:
  - id: listComponentTypes
    intent: List custom component types
    question: Which custom component types have I defined?
  - id: createComponentType
    intent: Create a custom component type
    question: How do I define a new custom component type?
  - id: listDefaultComponentTypes
    intent: List platform default component types
    question: What component types does Extole provide by default?
  - id: getComponentType
    intent: Get a component type definition
    question: What settings and facets does a given component type have?
  - id: updateComponentType
    intent: Rename a component type
    question: Can I rename an existing component type?
  - id: archiveComponentType
    intent: Archive a component type
    question: Can I archive a component type so it's hidden from the dashboard?
  phrasing_ops: 6
  slug: extole-components-types-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Content API from Extole — 6 operation(s) for content.
  name: Extole Content API
  phrasing_intents:
  - id: renderZone
    intent: Render a backend zone by event name
    question: How do I render a zone server-side with an event name and JWT?
  - id: renderZoneByEventName
    intent: Render a zone by event name in the path
    question: Can I render a zone by its event name in the path instead of the body?
  - id: renderZoneWeb
    intent: Render a zone from a browser page
    question: How do I render a zone directly from a browser page with form data?
  - id: renderZoneByNameWeb
    intent: Render a named zone for a web page
    question: How do I embed a named zone into a browser page?
  - id: downloadAssetByName_2
    intent: Download a personal asset by name
    question: How do I download a personal asset by its name?
  - id: downloadAssetById_2
    intent: Download an asset by id
    question: How do I download a shareable file asset by its id?
  phrasing_ops: 6
  slug: extole-content-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Debug API from Extole — 4 operation(s) for debug.
  name: Extole Debug API
  phrasing_intents:
  - id: setEnvironmentCookie
    intent: Pin the API to a deployment container
    question: How do I debug a specific deployment container?
  - id: createDebugClientEvent
    intent: Send a client-side debug event
    question: How do I send a client-side event for debugging?
  - id: submit
    intent: Submit a Content-Security-Policy violation report
    question: How do I report a browser Content-Security-Policy violation?
  - id: createDebugLog
    intent: Send a debug log message
    question: How do I send a log message for debugging?
  phrasing_ops: 4
  slug: extole-debug-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Domains API from Extole — 10 operation(s) for domains.
  name: Extole Domains API
  phrasing_intents:
  - id: listClientDomainPatterns
    intent: List domain patterns for campaign tracking
    question: Which URL patterns does Extole recognize as my client's domains?
  - id: createClientDomainPattern
    intent: Create a domain pattern
    question: How do I tell Extole to match URLs against a pattern like *.myclient.com?
  - id: listBuiltClientDomainPatterns
    intent: List compiled domain patterns
    question: What do my domain patterns resolve to at runtime?
  - id: getClientDomainPattern
    intent: Get a domain pattern definition
    question: What pattern and type does a specific domain pattern have?
  - id: updateClientDomainPattern
    intent: Update a domain pattern
    question: Can I change just the pattern of an existing domain pattern?
  - id: archiveClientDomainPattern
    intent: Archive a domain pattern
    question: How do I stop a domain pattern from being used in matching without deleting it?
  - id: getBuiltClientDomainPattern
    intent: Get a domain pattern's built form
    question: What does a domain pattern resolve to at runtime?
  - id: deleteClientDomainPattern
    intent: Permanently delete a domain pattern
    question: Is deleting a domain pattern permanent?
  phrasing_ops: 16
  slug: extole-domains-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Email API from Extole — 7 operation(s) for email.
  name: Extole Email API
  phrasing_intents:
  - id: getSendEmailStatus
    intent: Check the status of an email I sent
    question: Has the email I sent earlier been processed yet?
  - id: sendEmail
    intent: Send an email as the authenticated consumer
    question: How do I send an email on behalf of the authenticated consumer?
  - id: generateEmailDomainDkimRecords
    intent: Generate DKIM DNS records for a sending domain
    question: How do I get the DKIM DNS records to sign emails from my custom domain?
  - id: validateEmail
    intent: Validate an email address for use in programs
    question: Is this email address valid and acceptable for use in Extole programs?
  - id: listEmailDomains
    intent: List custom sending email domains
    question: Which custom sending domains are configured for my client?
  - id: createEmailDomain
    intent: Create a custom sending email domain
    question: How do I add a custom domain so campaigns can send from it?
  - id: getEmailDomain
    intent: Get a custom sending email domain
    question: What are the details of one custom sending domain?
  - id: updateEmailDomain
    intent: Update a custom sending email domain
    question: How do I change the DKIM records on an existing sending domain?
  phrasing_ops: 10
  slug: extole-email-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Erasure API from Extole — 1 operation(s) for erasure.
  name: Extole Erasure API
  phrasing_intents:
  - id: createErasure
    intent: Erase a person's data under GDPR
    question: How do I permanently delete a customer's personal data under GDPR?
  phrasing_ops: 1
  slug: extole-erasure-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Event Prehandlers API from Extole — 6 operation(s) for event prehandlers.
  name: Extole Event Prehandlers API
  phrasing_intents:
  - id: listPrehandlers
    intent: List prehandlers
    question: Which prehandlers run before my events are processed?
  - id: createPrehandler
    intent: Create a prehandler
    question: How do I add a new prehandler to the event pipeline?
  - id: listBuiltPrehandlers
    intent: List prehandlers in evaluated runtime form
    question: What would the event pipeline actually run for each prehandler?
  - id: getPrehandler
    intent: Get a prehandler's source definition
    question: What conditions and actions does a given prehandler define?
  - id: updatePrehandler
    intent: Update a prehandler
    question: Can I change the conditions of an existing prehandler?
  - id: deletePrehandler
    intent: Permanently delete a prehandler
    question: Is deleting a prehandler permanent?
  - id: getBuiltPrehandler
    intent: Get a prehandler's evaluated runtime form
    question: What script and conditions does a prehandler actually run with?
  - id: archivePrehandler
    intent: Archive a prehandler
    question: Can I stop a prehandler running without deleting it?
  phrasing_ops: 9
  slug: extole-event-prehandlers-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Event Streams API from Extole — 9 operation(s) for event streams.
  name: Extole Event Streams API
  phrasing_intents:
  - id: listEventStreams
    intent: List event-stream subscriptions
    question: Which event streams are configured for my client?
  - id: createEventStream
    intent: Create an event stream
    question: How do I push a filtered view of event activity to a webhook or Kafka?
  - id: listBuiltEventStreams
    intent: List evaluated event stream configs
    question: What does each event stream actually deliver at runtime?
  - id: getEventStream
    intent: Get an event stream
    question: What components and filters does a specific event stream use?
  - id: updateEventStream
    intent: Update an event stream
    question: How do I rename an existing event stream?
  - id: archiveEventStream
    intent: Archive an event stream
    question: How do I stop an event stream without deleting it?
  - id: getBuiltEventStream
    intent: Get an event stream's runtime config
    question: What does a given event stream deliver at runtime?
  - id: listEventStreamEvents
    intent: List events captured by an event stream
    question: What events has a particular event stream captured?
  phrasing_ops: 15
  slug: extole-event-streams-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Events API from Extole — 6 operation(s) for events.
  name: Extole Events API
  phrasing_intents:
  - id: fetchConsumerEventByName
    intent: Fire a consumer event by URL
    question: How do I fire a consumer event by passing its name in the URL?
  - id: submitEventAsync
    intent: Submit a consumer event asynchronously
    question: Can I fire a large number of consumer events without hitting a per-request rate limit?
  - id: submitNamedEventAsync
    intent: Submit a named consumer event asynchronously
    question: Can I submit a specific event name asynchronously and have identity resolved later?
  - id: submitEvent
    intent: Submit a consumer event synchronously
    question: How do I submit a consumer event and get both the event ID and person ID back right away?
  - id: submitNamedEvent
    intent: Submit a named consumer event synchronously
    question: Can I submit a specific event name synchronously and get identity resolution confirmed?
  - id: getStatus_2
    intent: Check the status of a step polling request
    question: How do I check whether a step polling request has finished?
  phrasing_ops: 6
  slug: extole-events-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The File Validation Monitors API from Extole — 6 operation(s) for file validation monitors.
  name: Extole File Validation Monitors API
  phrasing_intents:
  - id: listJobs
    intent: List file validation monitor jobs
    question: Which file validation monitor jobs are configured for my client?
  - id: createJob
    intent: Create a file validation monitor job
    question: How do I set up a file validation monitor job that runs on a schedule?
  - id: getJob
    intent: Get a file validation monitor job
    question: What triggers and tasks does a particular file validation job have?
  - id: updateJob
    intent: Update a file validation monitor job
    question: Can I rename a file validation job or turn it on?
  - id: deleteJob
    intent: Delete a file validation monitor job
    question: How do I delete a file validation job?
  - id: listTasks
    intent: List tasks of a file validation job
    question: What tasks are attached to a file validation job?
  - id: addTask
    intent: Add a task to a file validation job
    question: How do I add a new task to a file validation job?
  - id: getTask
    intent: Get a task of a file validation job
    question: What does one task of a file validation job do?
  phrasing_ops: 15
  slug: extole-file-validation-monitors-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Files API from Extole — 4 operation(s) for files.
  name: Extole Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded file assets
    question: Which files have I uploaded to Extole Files?
  - id: createFile
    intent: Upload a file asset
    question: How do I upload a CSV or Excel file to use in batch jobs?
  - id: getFile
    intent: Get a file asset's metadata
    question: What status and size does a particular file asset have?
  - id: updateFile
    intent: Rename or retag a file asset
    question: Can I change the name or tags on a file asset?
  - id: deleteFile
    intent: Permanently delete a file asset
    question: How do I permanently remove a file asset?
  - id: downloadFile
    intent: Download a file asset's content
    question: How do I download the raw content of a file asset?
  - id: expireFile
    intent: Expire a file asset
    question: How do I release a file asset's stored content?
  phrasing_ops: 7
  slug: extole-files-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Javascript Core Extensions API from Extole — 5 operation(s) for javascript core extensions.
  name: Extole Javascript Core Extensions API
  phrasing_intents:
  - id: listExtendedCores
    intent: List JavaScript SDK core extensions
    question: Which JavaScript SDK core extensions are defined for my client?
  - id: createExtendedCore
    intent: Create a JavaScript SDK core extension
    question: How do I inject custom JavaScript into the Web SDK core loader?
  - id: listBuiltExtendedCores
    intent: List built JavaScript core extensions
    question: What are the fully evaluated JavaScript payloads of my core extensions?
  - id: getExtendedCore
    intent: Get a JavaScript SDK core extension
    question: What source code and conditions does a specific extended core have?
  - id: updateExtendedCore
    intent: Update a JavaScript SDK core extension
    question: How do I change the source code of an existing extended core?
  - id: archiveExtendedCore
    intent: Archive a JavaScript SDK core extension
    question: How do I stop an extended core from running without deleting it?
  - id: getBuiltExtendedCore
    intent: Get a built JavaScript SDK core extension
    question: What does a specific extended core evaluate to at runtime?
  - id: unarchiveExtendedCore
    intent: Restore an archived JavaScript SDK core extension
    question: How do I bring back an extended core I archived?
  phrasing_ops: 8
  slug: extole-javascript-core-extensions-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Persons API from Extole — 28 operation(s) for persons.
  name: Extole Persons API
  phrasing_intents:
  - id: getPersonProfilePictureUrlV4
    intent: Get a person's profile picture URL (legacy)
    question: Can I still get a person's profile picture URL with the older endpoint?
  - id: getPublicPersonV4
    intent: Get a public person profile (legacy)
    question: Is there still a legacy endpoint for a person's public profile?
  - id: searchPersons
    intent: Search persons by identity or partner key
    question: How do I find a person by their partner conversion ID?
  - id: createPerson_2
    intent: Create a person profile (v5)
    question: How do I import a person into Extole outside the event flow?
  - id: getPartnerKeys_2
    intent: List partner keys
    question: Which partner keys are configured for my client?
  - id: getPerson_3
    intent: Get a person profile (v5)
    question: How do I look up a person's profile by their v5 person ID?
  - id: updatePerson_2
    intent: Update a person's identity key value (v5)
    question: How do I change a person's identity key value?
  - id: getPersonBlock
    intent: Check a person's block status
    question: Is a person blocked from campaigns and why?
  phrasing_ops: 37
  slug: extole-persons-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Profile Assets API from Extole — 4 operation(s) for profile assets.
  name: Extole Profile Assets API
  phrasing_intents:
  - id: listPersonAssets
    intent: List a person's profile assets
    question: What digital assets are attached to a program participant's profile?
  - id: downloadPersonAssetByName
    intent: Download a person asset by name
    question: How do I download a user's asset when I only know its name?
  - id: getPersonAsset
    intent: Get a person asset's metadata
    question: What type, MIME and URL does a specific asset on a profile have?
  - id: downloadPersonAsset
    intent: Download a person asset by ID
    question: How do I stream the content of a known asset ID on a profile?
  phrasing_ops: 4
  slug: extole-profile-assets-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Profiles API from Extole — 41 operation(s) for profiles.
  name: Extole Profiles API
  phrasing_intents:
  - id: shareEventStatus
    intent: Check a share event's processing status
    question: Has my share event finished processing?
  - id: getMyProfile
    intent: Get my authenticated consumer profile
    question: What identity and consent details are stored on my profile?
  - id: updateMyProfile
    intent: Update my consumer profile
    question: How do I change my email or name on my profile?
  - id: getAdvocateRelationships
    intent: List advocates who referred me
    question: Who referred me to the program?
  - id: listAssets
    intent: List assets on my profile
    question: What files are attached to my profile?
  - id: createAsset
    intent: Upload an asset to my profile
    question: How do I upload a wallet pass or QR code to my profile?
  - id: downloadAssetByName
    intent: Download an asset by name
    question: Can I download a profile asset by its name?
  - id: readAsset
    intent: Get a profile asset by ID
    question: What metadata is stored on a profile asset?
  phrasing_ops: 50
  slug: extole-profiles-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Promotion Links API from Extole — 2 operation(s) for promotion links.
  name: Extole Promotion Links API
  phrasing_intents:
  - id: listPromotionLinks
    intent: List promotion links
    question: Which short referral links have I created for my program?
  - id: createPromotionLink
    intent: Create a promotion link
    question: How do I generate a short referral link for a participant?
  - id: getPromotionLink
    intent: Get a promotion link
    question: What are the details of one promotion link by its code?
  phrasing_ops: 3
  slug: extole-promotion-links-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Report Schedules API from Extole — 14 operation(s) for report schedules.
  name: Extole Report Schedules API
  phrasing_intents:
  - id: listReportRunnerTags
    intent: List tags used on report runners
    question: Which tags have been applied to my report runners?
  - id: getReportRunners
    intent: List report runners (v6)
    question: Can I list report runners by type or report type using the v6 endpoint?
  - id: getAccumulatingReports
    intent: List accumulating reports for a runner
    question: Which accumulating reports are still in progress for a report runner?
  - id: getLatestReportForRunner
    intent: Get the latest completed report for a runner
    question: What was the most recent completed report a runner produced?
  - id: downloadLatestReportForRunner
    intent: Download a runner's latest report
    question: How do I download the latest report a runner produced?
  - id: getReports
    intent: List reports executed by a report runner
    question: Which reports has a report runner completed?
  - id: getReportRunner
    intent: Get a runner's details (v6)
    question: What does the v6 endpoint return for a single report runner?
  - id: generateMissingReports
    intent: Generate missing reports for a scheduled runner
    question: Can I fill in missing report slots for a scheduled report runner?
  phrasing_ops: 17
  slug: extole-report-schedules-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Report Types API from Extole — 9 operation(s) for report types.
  name: Extole Report Types API
  phrasing_intents:
  - id: listReportTypeClients
    intent: List clients with access to a report type
    question: Which clients currently have access to a private report type?
  - id: updateReportTypeClients
    intent: Replace the client access list of a report type
    question: How do I grant a new set of clients access to a private report type?
  - id: deleteReportTypeClients
    intent: Revoke client access to a report type
    question: How do I revoke access for specific clients on a private report type?
  - id: createReportType
    intent: Create a report type
    question: How do I define a new SQL-shaped report type?
  - id: listReportTypes
    intent: List report types
    question: What report types are available to my client?
  - id: addReportTypeParameters
    intent: Add dynamic parameters to a report type
    question: How do I add dynamic parameters to an existing report type?
  - id: deleteReportTypeParameters
    intent: Remove dynamic parameters from a report type
    question: How do I remove dynamic parameters from a report type?
  - id: addReportTypeTags
    intent: Add tags to a report type
    question: How do I tag a report type for easier filtering?
  phrasing_ops: 14
  slug: extole-report-types-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Reporting API from Extole — 7 operation(s) for reporting.
  name: Extole Reporting API
  phrasing_intents:
  - id: readLatestReport
    intent: Read the latest report
    question: What does the most recent report contain?
  - id: downloadLatestReport
    intent: Download the latest report
    question: How do I download the latest report as a file?
  - id: readReport
    intent: Read a report
    question: How do I open a specific report by ID?
  - id: downloadReport
    intent: Download a report
    question: Can I download a report as a file?
  - id: getReportInfo
    intent: Get a report's info for a format
    question: What information is available about a report for a given format?
  - id: getSummaryDimensions
    intent: List dimension combinations for a report
    question: Which dimension combinations can I report on for a campaign?
  - id: getDimensionStats
    intent: Get values for a dimension
    question: What values exist for a given dimension?
  phrasing_ops: 7
  slug: extole-reporting-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Reports API from Extole — 14 operation(s) for reports.
  name: Extole Reports API
  phrasing_intents:
  - id: listReports
    intent: List report runs
    question: Which report runs have been run in Extole?
  - id: createReport
    intent: Run a report
    question: How do I run a report for a report type with specific parameters?
  - id: listReportTags
    intent: List tags available for reports
    question: What tags can I use to filter reports?
  - id: getLatestReport
    intent: Get the most recent completed report
    question: What was the most recent completed report run?
  - id: downloadLatestReport
    intent: Download the most recent completed report
    question: How do I download the latest report run?
  - id: listReportRecommendations
    intent: List reports recommended for scheduling
    question: Which reports are recommended for scheduling right now?
  - id: getReport
    intent: Get a report run's status
    question: Is my report run finished?
  - id: updateReport
    intent: Update a pending report run
    question: Can I change the parameters of a report that is still pending?
  phrasing_ops: 17
  slug: extole-reports-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Reward Suppliers API from Extole — 21 operation(s) for reward suppliers.
  name: Extole Reward Suppliers API
  phrasing_intents:
  - id: failCustomReward
    intent: Record a failed custom reward
    question: How do I mark a custom reward as failed?
  - id: fulfillCustomReward
    intent: Confirm a custom reward was fulfilled
    question: How do I tell Extole the participant's custom reward was fulfilled?
  - id: fulfillAndSendCustomReward
    intent: Confirm a custom reward was fulfilled and sent
    question: How do I mark a custom reward as fulfilled and sent to the participant?
  - id: redeemCustomReward
    intent: Record a custom reward was redeemed
    question: How do I mark a custom reward as redeemed by the participant?
  - id: sendCustomReward
    intent: Mark a custom reward as sent
    question: How do I sign off that a participant already got a custom reward I sent?
  - id: downloadManualCoupons
    intent: Download a manual coupon pool as JSON
    question: Can I download the current manual coupon pool as JSON?
  - id: uploadManualCouponsFile
    intent: Upload a manual coupon file
    question: How do I add new coupon codes to a manual coupon supplier?
  - id: deleteManualCoupons
    intent: Remove coupons from a manual coupon pool
    question: How do I remove coupons from a manual coupon supplier's pool?
  phrasing_ops: 27
  slug: extole-reward-suppliers-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Rewards API from Extole — 13 operation(s) for rewards.
  name: Extole Rewards API
  phrasing_intents:
  - id: listRewards
    intent: List earned and fulfilled rewards
    question: Which rewards have been earned or fulfilled for a given action?
  - id: getRewardStateSummary
    intent: Summarize reward states over a period
    question: How many rewards were earned, fulfilled or cancelled in the last month?
  - id: getReward
    intent: Get a reward's state and history
    question: What state is a particular reward in, and what happened to it?
  - id: updateReward
    intent: Update a reward's attributes
    question: Can I change attributes on an existing reward record?
  - id: getRewardCancels
    intent: List a reward's cancellation history
    question: Who cancelled a reward and when?
  - id: getRewardFails
    intent: List a reward's fulfilment failures
    question: Why did a reward fail to fulfil?
  - id: getRewardFulfillments
    intent: List a reward's fulfilment records
    question: Has a reward been fulfilled yet?
  - id: getRewardStateHistory
    intent: Get a reward's state transition history
    question: What state transitions has a single reward gone through over time?
  phrasing_ops: 14
  slug: extole-rewards-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Security Keys API from Extole — 6 operation(s) for security keys.
  name: Extole Security Keys API
  phrasing_intents:
  - id: verifyJwtClientKey
    intent: Verify a JWT signature against a client key
    question: How do I check that a JWT was signed with one of my client keys?
  - id: listClientKeys
    intent: List active client security keys
    question: Which client keys are still active and not archived?
  - id: createClientKey
    intent: Create a client security key
    question: How do I add a new client key for an OAuth integration or webhook?
  - id: listBuiltClientKeys
    intent: Get resolved client keys for the current context
    question: What would a client key look like when all its fields are resolved for my client?
  - id: deleteClientKey
    intent: Permanently delete an archived client key
    question: How do I permanently remove a client key I archived?
  - id: unarchiveClientKey
    intent: Restore an archived client key
    question: How do I bring back a client key I archived?
  - id: updateClientKey
    intent: Update an existing client key
    question: How do I rotate the credentials stored on a client key?
  - id: archiveClientKey
    intent: Archive a client key
    question: How do I stop a client key from being used without deleting it?
  phrasing_ops: 8
  slug: extole-security-keys-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Settings API from Extole — 5 operation(s) for settings.
  name: Extole Settings API
  phrasing_intents:
  - id: listMeClients
    intent: List clients I can access
    question: Which clients can I manage as a staff user?
  - id: getLogo
    intent: Get the client logo
    question: What logo is currently set for my client?
  - id: createLogo
    intent: Upload a client logo
    question: How do I upload a new logo for my client?
  - id: archiveLogo
    intent: Archive the client logo
    question: How do I remove the client logo from active use?
  - id: downloadLogoImage
    intent: Download the client logo image
    question: Can I download the client logo as a PNG?
  - id: listTimelineEntries
    intent: List campaign timeline entries
    question: What milestones are in my campaign timeline?
  - id: createTimelineEntry
    intent: Add a milestone to the campaign timeline
    question: How do I add a new milestone to the campaign timeline?
  - id: getTimelineEntry
    intent: Get a campaign timeline entry
    question: What date and description does a timeline entry have?
  phrasing_ops: 10
  slug: extole-settings-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The SFTP Servers API from Extole — 4 operation(s) for sftp servers.
  name: Extole SFTP Servers API
  phrasing_intents:
  - id: listSftpDestinations
    intent: List SFTP destinations
    question: Which SFTP destinations are configured for report delivery?
  - id: createSftpDestination
    intent: Create an SFTP destination
    question: How do I set up an SFTP destination for automated report delivery?
  - id: getSftpDestination
    intent: Get an SFTP destination
    question: What are the details of one SFTP destination?
  - id: updateSftpDestination
    intent: Update an SFTP destination
    question: Can I change the username on an existing SFTP destination?
  - id: deleteSftpDestination
    intent: Delete an SFTP destination
    question: How do I remove an SFTP destination I no longer use?
  - id: syncSftpDestination
    intent: Sync an SFTP destination
    question: How do I force an SFTP destination to sync with its external server now?
  - id: validateSftpDestination
    intent: Validate an SFTP destination
    question: Can I check an SFTP destination's connection without saving changes?
  phrasing_ops: 7
  slug: extole-sftp-servers-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The User Notifications API from Extole — 8 operation(s) for user notifications.
  name: Extole User Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List my in-portal notifications
    question: What report completion alerts and campaign status changes have I been notified of?
  - id: getNotificationCursor
    intent: Get my notification read cursor
    question: Up to what time have I read my notifications?
  - id: updateNotificationCursor
    intent: Mark my notifications as read up to a time
    question: How do I mark all notifications created before a certain time as read?
  - id: listSnoozes
    intent: List my notification snooze rules
    question: Which notification snooze rules am I currently under?
  - id: createSnooze
    intent: Snooze notifications for a time
    question: How do I stop notifications for a while without deleting them?
  - id: getSnooze
    intent: Get one of my notification snoozes
    question: When does a particular notification snooze of mine expire?
  - id: deleteSnooze
    intent: Delete one of my notification snoozes
    question: How do I cancel a notification snooze I set up?
  - id: listNotificationsByUser
    intent: List another user's notifications
    question: Can I see the in-portal notifications of a different portal user?
  phrasing_ops: 14
  slug: extole-user-notifications-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The User Subscriptions API from Extole — 3 operation(s) for user subscriptions.
  name: Extole User Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List all notification subscriptions
    question: Which report and alert notifications am I subscribed to across the platform?
  - id: listUserSubscriptions
    intent: List a user's notification subscriptions
    question: What notifications is a particular user subscribed to?
  - id: createUserSubscription
    intent: Subscribe a user to an event
    question: How do I get a user notified by email when a report runs?
  - id: getUserSubscription
    intent: Get a user's notification subscription
    question: What channels and filtering does a specific user subscription use?
  - id: updateUserSubscription
    intent: Update a user's notification subscription
    question: Can I change the channels a user's subscription delivers to?
  - id: deleteUserSubscription
    intent: Delete a user's notification subscription
    question: How do I stop a user from getting notified about an event?
  phrasing_ops: 6
  slug: extole-user-subscriptions-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Users API from Extole — 8 operation(s) for users.
  name: Extole Users API
  phrasing_intents:
  - id: listUsers
    intent: List staff users with console access
    question: Which staff users have access to the Extole console?
  - id: createUser
    intent: Create a staff user account
    question: How do I add a new staff user to the console?
  - id: getUser
    intent: Get a staff user
    question: What scopes does a particular staff user have?
  - id: updateUser
    intent: Update a staff user
    question: How do I change a staff user's email or password?
  - id: deleteUser
    intent: Deactivate and remove a staff user
    question: How do I revoke console access for a staff user?
  - id: listUserProperties
    intent: List per-user property overrides
    question: What per-user property overrides are set for a staff user?
  - id: createUserProperty
    intent: Create a per-user property override
    question: How do I set a custom property value for one staff user?
  - id: getUserProperty
    intent: Get a per-user property override
    question: What value is set for a custom property on one staff user?
  phrasing_ops: 14
  slug: extole-users-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Webhooks API from Extole — 4 operation(s) for webhooks.
  name: Extole Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List client webhooks
    question: Which webhooks are configured for my client?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send a webhook to my own endpoint when an event happens?
  - id: listBuiltWebhooks
    intent: List fully evaluated webhooks
    question: What URL and headers would a webhook actually fire to at runtime?
  - id: getWebhook
    intent: Get a webhook definition
    question: What URL and filters does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: archiveWebhook
    intent: Archive a webhook
    question: How do I stop a webhook from firing but keep its definition?
  - id: getBuiltWebhook
    intent: Get a webhook's runtime form
    question: What headers and URL would a webhook actually send at runtime?
  phrasing_ops: 7
  slug: extole-webhooks-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The Zone Rendering API from Extole — 2 operation(s) for zone rendering.
  name: Extole Zone Rendering API
  phrasing_intents:
  - id: fetchZone
    intent: Render a zone without targeting
    question: How do I get the raw content of a zone without any targeting data?
  - id: renderZoneV5
    intent: Render a zone with targeting data
    question: Can I render a zone with my own email or user ID?
  - id: renderZoneFromRequest
    intent: Render a zone from a body with the name
    question: Can I send the zone name inside the request body instead of the path?
  phrasing_ops: 3
  slug: extole-zone-rendering-api
- baseURL: https://api.extole.io
  baseurl_source: declared
  description: The opt Out API from Extole — 1 operation(s) for opt out.
  name: Extole opt Out API
  phrasing_intents:
  - id: getOptout
    intent: Check whether a person is opted out
    question: Is a given email address opted out of campaigns and rewards?
  phrasing_ops: 1
  slug: extole-opt-out-api
artifact_total: 104
asyncapis:
- description: ''
  name: Extole Webhooks
  slug: extole-webhooks
collections:
- collection_type: open
  name: Integration API - Consumer to Extole Audiences API
  slug: open-extole-audiences-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Authentication API
  slug: open-extole-authentication-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Batch Jobs API
  slug: open-extole-batch-jobs-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Blocks API
  slug: open-extole-blocks-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Campaign Controllers Actions API
  slug: open-extole-campaign-controllers-actions-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Campaign Controllers API
  slug: open-extole-campaign-controllers-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Campaign Controllers Triggers API
  slug: open-extole-campaign-controllers-triggers-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Campaign Flow Steps API
  slug: open-extole-campaign-flow-steps-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Campaigns API
  slug: open-extole-campaigns-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Components API
  slug: open-extole-components-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Components Grants API
  slug: open-extole-components-grants-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Components Settings API
  slug: open-extole-components-settings-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Components Subscriptions API
  slug: open-extole-components-subscriptions-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Components Types API
  slug: open-extole-components-types-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Content API
  slug: open-extole-content-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Debug API
  slug: open-extole-debug-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Domains API
  slug: open-extole-domains-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Email API
  slug: open-extole-email-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Erasure API
  slug: open-extole-erasure-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Event Prehandlers API
  slug: open-extole-event-prehandlers-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Event Streams API
  slug: open-extole-event-streams-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Events API
  slug: open-extole-events-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences File Validation Monitors API
  slug: open-extole-file-validation-monitors-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Files API
  slug: open-extole-files-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Javascript Core Extensions API
  slug: open-extole-javascript-core-extensions-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Optout API
  slug: open-extole-optout-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Persons API
  slug: open-extole-persons-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Profile Assets API
  slug: open-extole-profile-assets-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Profiles API
  slug: open-extole-profiles-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Promotion Links API
  slug: open-extole-promotion-links-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Report Schedules API
  slug: open-extole-report-schedules-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Report Types API
  slug: open-extole-report-types-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Reporting API
  slug: open-extole-reporting-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Reports API
  slug: open-extole-reports-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Reward Suppliers API
  slug: open-extole-reward-suppliers-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Rewards API
  slug: open-extole-rewards-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Security Keys API
  slug: open-extole-security-keys-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Settings API
  slug: open-extole-settings-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences SFTP Servers API
  slug: open-extole-sftp-servers-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences User Notifications API
  slug: open-extole-user-notifications-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences User Subscriptions API
  slug: open-extole-user-subscriptions-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Users API
  slug: open-extole-users-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Webhooks API
  slug: open-extole-webhooks-api
- collection_type: open
  name: Integration API - Consumer to Extole Audiences Zone Rendering API
  slug: open-extole-zone-rendering-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.extole.com/feed/
- group: other
  href: https://artifacts.apis.io/extole/capabilities/extole-capability-edges.yml
  title: Extole Business Capability Map
  type: CapabilityMap
  url: capabilities/extole-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://extole.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.extole.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.extole.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.extole.com/reference
- group: company
  title: ''
  type: Blog
  url: https://www.extole.com/blog/
- group: start
  title: ''
  type: Login
  url: https://my.extole.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/extole
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/extole-4017592/extole-api/overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.extole.com/
- group: auth
  title: ''
  type: Compliance
  url: https://security.extole.com/
- group: auth
  href: https://artifacts.apis.io/extole/security/extole-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/extole-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/extole/security/extole-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extole-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/extole/authentication/extole-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extole-authentication.yml
- group: agent
  href: https://artifacts.apis.io/extole/agentic-access/extole-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extole-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/extole/packages/extole-packages.yml
  title: ''
  type: Packages
  url: packages/extole-packages.yml
- group: build
  href: https://artifacts.apis.io/extole/packages/extole-packages.yml
  title: ''
  type: SDKs
  url: packages/extole-packages.yml
- group: build
  href: https://artifacts.apis.io/extole/cli/extole-cli.yml
  title: ''
  type: CLI
  url: cli/extole-cli.yml
- group: agent
  href: https://artifacts.apis.io/extole/mcp/extole-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/extole-mcp.yml
- group: agent
  href: https://artifacts.apis.io/extole/llms/extole-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extole-llms.txt
- group: agent
  href: https://artifacts.apis.io/extole/well-known/extole-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extole-well-known.yml
- group: design
  href: https://artifacts.apis.io/extole/errors/extole-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extole-problem-types.yml
- group: design
  href: https://artifacts.apis.io/extole/conventions/extole-conventions.yml
  title: ''
  type: Conventions
  url: conventions/extole-conventions.yml
- group: design
  href: https://artifacts.apis.io/extole/lifecycle/extole-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/extole-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/extole/conformance/extole-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extole-conformance.yml
- group: design
  href: https://artifacts.apis.io/extole/data-model/extole-data-model.yml
  title: ''
  type: DataModel
  url: data-model/extole-data-model.yml
- group: operate
  href: https://artifacts.apis.io/extole/changelog/extole-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/extole-changelog.yml
- group: design
  href: https://artifacts.apis.io/extole/asyncapi/extole-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/extole-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/extole/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/extole/rules/extole-spectral.yaml
  title: ''
  type: Spectral
  url: rules/extole-spectral.yaml
- group: other
  href: https://artifacts.apis.io/extole/overlays/extole-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/extole-management-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.extole.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.extole.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.extole.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/extole/plans/extole-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extole-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/extole/rate-limits/extole-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/extole-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/extole/scopes/extole-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/extole-scopes.yml
- group: start
  href: https://artifacts.apis.io/extole/sandbox/extole-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/extole-sandbox.yml
- group: design
  href: https://artifacts.apis.io/extole/components/extole-components.yml
  title: ''
  type: Components
  url: components/extole-components.yml
- group: design
  href: https://artifacts.apis.io/extole/errors/extole-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/extole-error-codes.yml
- group: build
  href: https://artifacts.apis.io/extole/mcp/extole-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/extole-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/extole/overlays/extole-management-expert-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/extole-management-expert-overlay.yaml
- group: other
  href: https://artifacts.apis.io/extole/overlays/extole-integration-server-to-extole-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/extole-integration-server-to-extole-overlay.yaml
- group: other
  href: https://artifacts.apis.io/extole/overlays/extole-integration-consumer-to-extole-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/extole-integration-consumer-to-extole-overlay.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/extole/extole-specification/blob/94c796aa0b987c5a08a68a18de81a3deed01bc68/.spectral.yaml
- group: other
  href: https://artifacts.apis.io/extole/privacy/extole-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/extole-privacy-policy.yml
created: '2026-07-17'
description: 'Extole is an enterprise referral, advocacy, and loyalty marketing platform that lets consumer brands run customer-acquisition programs powered by word-of-mouth. Its API surface spans four OpenAPI 3.0 specifications: a consumer-facing Integration API for advocate share links, referrals, and profiles; a server-side Integration API for rewards, persons, events, and files; and Management and Management Expert APIs for audiences, campaigns, components, zone rendering, reports, settings, and event webhooks. Authentication is token-based (Authorization header, extole_token cookie, or access_token query parameter) against api.extole.io, with first-party SDKs (iOS, Android, React Native), a developer CLI, published Postman collections, and an ISO 27001 / GDPR trust center. Extole also runs a first-party remote MCP server at mcp.extole.com — OAuth 2.1 with PKCE against idp.extole.com, 31 published toolsets — alongside published rate limits, a 90-code error registry, and a developer center
  at docs.extole.com. Surfaced originally as a Norwest Venture Partners portfolio lead and enriched from Extole''s public developer surface.'
finops:
- has_sources: true
  method: derived
  name: Extole Finops
  primary_unit: ''
  service_category: ''
  slug: extole-finops
  template: true
image: https://github.com/extole.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.extole.com over streamable HTTP.
  name: Extole MCP Server
  slug: extole
modified: '2026-10-06'
name: Extole
nav: Providers
network: true
overview: 'Extole publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Audiences API, Authentication API, Batch Jobs API, and 41 more. Tagged areas include Company, Referral Marketing, Advocacy, Loyalty, and Rewards.


  The Extole catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Extole''s developer surface includes documentation, API reference, engineering blog, authentication, CLI, changelog, getting-started guide, and 40 more developer resources.'
plans:
- name: Extole Plans Pricing
  plan_count: 0
  slug: extole-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Extole Rate Limits
  slug: extole-rate-limits
rules:
- authorship: provider
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Extole — extole specification rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: extole-extole-specification-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Extole — spectral rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: extole-spectral
scopes:
- name: Extole Scopes
  scope_count: 8
  slug: extole-scopes
  summary_line: 8 scopes
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.6
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.0
    catalog_earned_first_party: 23.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 63.6
    contract_quality: 66.3
    developer_ergonomics: 78.5
    discoverability: 78.6
    operational_transparency: 59.5
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/extole/extole-2026-07-25T213956.png
security:
- kind: authentication
  name: Extole Authentication
  slug: extole-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Extole Domain Security
  slug: extole-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Extole Trust Center
  slug: extole-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: Server-side reward lookup and fulfillment
  slug: extole-issue-reward
  url: https://artifacts.apis.io/extole/skills/extole-issue-reward.md
- name: Create and manage event webhooks
  slug: extole-manage-webhooks
  url: https://artifacts.apis.io/extole/skills/extole-manage-webhooks.md
- name: Advocate share and referral flow
  slug: extole-refer-a-friend
  url: https://artifacts.apis.io/extole/skills/extole-refer-a-friend.md
- name: Run an Extole report and download the results
  slug: extole-run-a-report
  url: https://artifacts.apis.io/extole/skills/extole-run-a-report.md
slug: extole
tags:
- Company
- Referral Marketing
- Advocacy
- Loyalty
- Rewards
- Marketing
- Customer Acquisition
- Software-as-a-Service
- Loyalty & Incentives
website: https://extole.com
---
