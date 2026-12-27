---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Open-source Model Context Protocol server, written in Go and published under MIT by Cyware Labs, that exposes Cyware Intel Exchange and Cyware Orchestrate to LLM agents as MCP tools. Self-hosted along
  name: Cyware MCP Server
  slug: cyware-mcp-server
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Administration
  name: Cyware Administration API
  phrasing_intents:
  - id: listConfigurationChangeLogs
    intent: List configuration change audit logs
    question: Who changed what configuration settings and when?
  - id: listConfigurationSections
    intent: List configuration sections
    question: Which configuration sections are defined in the platform?
  - id: listSubscriberLogs
    intent: List a subscriber's activity logs
    question: What has a subscriber been doing on the platform?
  - id: listUserActivityLogs
    intent: List a user's activity logs
    question: What has a particular user done on the platform?
  - id: retrieveCertificate
    intent: List certificates available for conversion
    question: Which certificates are available for STIX conversion?
  - id: createCollection
    intent: Create a STIX collection
    question: How do I create a new collection for sharing indicators?
  - id: listCollections
    intent: List STIX collections
    question: What collections exist in Intel Exchange?
  - id: updateCollection
    intent: Update a collection
    question: How do I rename an existing collection?
  phrasing_ops: 94
  slug: cyware-administration-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Allowed Indicators
  name: Cyware Allowed Indicators API
  phrasing_intents:
  - id: addIndicatorsToAllowedList
    intent: Add indicators to the allowed list
    question: How do I add a batch of IP addresses to the allowed indicators list?
  - id: listAllowedIndicators
    intent: List indicators allowed for parsing
    question: Which indicators are on my allowed indicators list?
  - id: allowedIndicatorDetails
    intent: Get details of an allowed indicator
    question: What are the settings of one allowed indicator?
  - id: deleteAllowedIndicator
    intent: Remove an indicator from the allowed list
    question: How do I remove an indicator from the allowed indicators list?
  - id: updateAllowedIndicator
    intent: Update an allowed indicator
    question: How do I stop an allowed indicator from parsing URLs?
  - id: bulkAction
    intent: Follow, unfollow or delete allowed indicators in bulk
    question: Can I follow several allowed indicators at once?
  - id: createReason
    intent: Create a reason for an allowed indicator
    question: How do I save a reason for adding an indicator to the allowed list?
  - id: reasonsList
    intent: List reasons saved for allowed indicators
    question: What reasons are saved for an allowed indicator?
  phrasing_ops: 16
  slug: cyware-allowed-indicators-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Analytics
  name: Cyware Analytics API
  phrasing_intents:
  - id: mostActiveInstances
    intent: List most active data sources
    question: Which data sources are used most in playbook executions?
  phrasing_ops: 1
  slug: cyware-analytics-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: ATT&CK Navigator
  name: Cyware ATT&CK Navigator API
  phrasing_intents:
  - id: attAndCkLayerDetails
    intent: Get a custom ATT&CK layer
    question: What does a custom ATT&CK layer contain?
  - id: listAttAndCkLayers
    intent: List custom ATT&CK layers
    question: Which custom ATT&CK layers have I created?
  - id: filters
    intent: Get ATT&CK Navigator filter options
    question: What filter values are available for ATT&CK Navigator?
  - id: iocHeatMap
    intent: Get the IOC heat map
    question: How many IOCs are mapped to each tactic and technique?
  - id: tactics
    intent: List ATT&CK tactics
    question: What tactics are in the ATT&CK framework?
  - id: listAttAndCkTechniques
    intent: List ATT&CK techniques
    question: Which ATT&CK techniques exist?
  - id: listSubTechniques
    intent: List ATT&CK sub-techniques
    question: What sub-techniques belong to each technique?
  - id: references
    intent: Get references for an ATT&CK technique
    question: Where can I see the references cited for a technique?
  phrasing_ops: 11
  slug: cyware-att-ck-navigator-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Authentication
  name: Cyware Authentication API
  phrasing_intents:
  - id: productReleaseVersion
    intent: Get the Orchestrate application version
    question: Which version of the Orchestrate application is running?
  - id: testConnectivity
    intent: Test connectivity to Orchestrate
    question: Is the Orchestrate application reachable and responsive?
  phrasing_ops: 2
  slug: cyware-authentication-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Code Snippets
  name: Cyware Code Snippets API
  phrasing_intents:
  - id: codeSnippetsDetail
    intent: Get a code snippet's details
    question: What does a specific code snippet do and what does it look like?
  - id: codeSnippetsList
    intent: List code snippets
    question: Which code snippets are available to use?
  phrasing_ops: 2
  slug: cyware-code-snippets-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Create Intel via Open API
  name: Cyware Create Intel via Open API
  phrasing_intents:
  - id: createIntelViaOpenApi
    intent: Create threat intel from open API
    question: How do I create threat intelligence from an open API call with a title?
  - id: withSourceAndCollectionId
    intent: Ingest a STIX bundle into Intel Exchange
    question: How do I ingest a STIX bundle into Intel Exchange by source and collection ID?
  phrasing_ops: 2
  slug: cyware-create-intel-via-open-api-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Custom Email Templates
  name: Cyware Custom Email Templates API
  phrasing_intents:
  - id: customTemplateDetail
    intent: Get a custom email template
    question: How do I see the subject and body of one custom email template?
  - id: customTemplateList
    intent: List custom email templates
    question: What custom email templates are available for my playbooks?
  phrasing_ops: 2
  slug: cyware-custom-email-templates-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Dashboards
  name: Cyware Dashboards API
  phrasing_intents:
  - id: deleteCustomDashboard
    intent: Delete a custom dashboard
    question: How do I remove a custom dashboard I created?
  - id: retrieveDashboardDetails
    intent: Get a custom dashboard's details
    question: What does a specific custom dashboard show?
  - id: exportDashboard
    intent: Export a dashboard as a report
    question: Can I email a dashboard as a report?
  - id: listDashboards
    intent: List system and personal dashboards
    question: Which dashboards are available to me?
  - id: retrieveTopLevelDomainTld
    intent: List top-level domains
    question: What top-level domains are in Intel Exchange?
  - id: deleteWidget
    intent: Delete a custom widget
    question: How do I remove a custom widget?
  - id: reteriveWidgetConfigurations
    intent: Get a widget's configuration
    question: What settings does a widget use?
  - id: listWidgets
    intent: List the widget library
    question: What widgets are in the library?
  phrasing_ops: 9
  slug: cyware-dashboards-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Detailed Submission
  name: Cyware Detailed Submission API
  slug: cyware-detailed-submission-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Events
  name: Cyware Events API
  phrasing_intents:
  - id: configureEvent
    intent: Add labels to a trigger
    question: How do I attach labels to a trigger so it fires only on certain events?
  - id: createEventV2
    intent: Create an event (v2)
    question: How do I create an event through the v2 endpoint with a concise response?
  - id: createEvent
    intent: Create an event (v1)
    question: How do I create an event using the older v1 endpoint?
  - id: listSourceEvents
    intent: List triggered events
    question: Which events have been triggered in Orchestrate?
  - id: eventDataDownlaod
    intent: Download large files from event data
    question: How do I download large files attached to an event?
  - id: sourceEventDetails
    intent: Get a triggered event's details
    question: What are the details of a specific triggered event?
  phrasing_ops: 6
  slug: cyware-events-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Fang/Defang
  name: Cyware Fang/Defang API
  phrasing_intents:
  - id: fangDefangIndicators
    intent: Fang or defang indicator text
    question: How do I defang a fanged indicator so it can be shared?
  phrasing_ops: 1
  slug: cyware-fang-defang-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Global Notes
  name: Cyware Global Notes API
  phrasing_intents:
  - id: addNote
    intent: Add a note to a threat object
    question: How do I annotate a threat object with a note?
  - id: listNotes
    intent: List global notes
    question: What global notes have been added to a threat object?
  - id: bulkNote
    intent: Add notes to several threat objects
    question: Can I add the same note to many threat objects at once?
  - id: deleteNote
    intent: Delete a global note
    question: How do I remove a global note?
  - id: noteDetails1
    intent: Get a global note
    question: What does a specific global note say?
  - id: updateNote
    intent: Edit a global note
    question: Can I change the text of a global note?
  phrasing_ops: 6
  slug: cyware-global-notes-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Global Tasks
  name: Cyware Global Tasks API
  phrasing_intents:
  - id: createTaskInMultipleObjects
    intent: Create a task across several threat objects
    question: How do I assign the same task to many indicators at once?
  - id: createTask
    intent: Create a task for a threat object
    question: How do I assign a follow-up task to an indicator?
  - id: listTasks
    intent: List global tasks
    question: What tasks have been assigned to me globally?
  - id: deleteTask
    intent: Delete a global task
    question: How do I remove a global task?
  - id: taskDetails1
    intent: Get a global task's details
    question: What is the status and deadline of a global task?
  - id: updateTask
    intent: Update a global task
    question: How do I change the assignee of a global task?
  - id: taskOverviewInThreatDataObject1
    intent: Get task overview for a threat object
    question: How many tasks are open on a vulnerability?
  phrasing_ops: 7
  slug: cyware-global-tasks-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Import Intel
  name: Cyware Import Intel API
  phrasing_intents:
  - id: importIntel
    intent: Import threat intelligence data
    question: How do I import a MISP or STIX file into Intel Exchange?
  phrasing_ops: 1
  slug: cyware-import-intel-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Integrations
  name: Cyware Integrations API
  phrasing_intents:
  - id: createAppInstance
    intent: Create an app instance
    question: How do I create a new instance of an app?
  - id: listAppInstances
    intent: List app instances
    question: Which instances are available for each app?
  - id: downloadAppPackage
    intent: Download an app's ZIP package
    question: How do I download an app's package as a ZIP file?
  - id: executeAction
    intent: Run an app action
    question: How do I run an action on an app instance?
  - id: getActionDetails
    intent: Get an app action's details
    question: What parameters does a specific action accept?
  - id: getAppActions
    intent: List an app's actions
    question: What actions can an app perform?
  - id: getAppDetails
    intent: Get an app's details
    question: What are the details of a specific app?
  - id: getAppInstanceDetails
    intent: Get an app instance's details
    question: What configuration does a specific app instance have?
  phrasing_ops: 11
  slug: cyware-integrations-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Persistent List
  name: Cyware Persistent List API
  phrasing_intents:
  - id: createAPersistentList
    intent: Create a persistent list
    question: How do I save a list of incident IDs as a persistent list?
  - id: persistentLists
    intent: List persistent lists
    question: Which persistent lists have I saved in Orchestrate?
  - id: deletePersistentStorageObject
    intent: Delete a persistent list
    question: How do I delete a persistent list?
  - id: persistentListDetails
    intent: Get a persistent list's details
    question: What are the details of one persistent list?
  - id: getPersistentListSlugs
    intent: List persistent list slugs
    question: What slugs are assigned to my persistent lists?
  - id: getPersistentStorageObjectAssociatedPlaybooksCount
    intent: Count playbooks using a persistent list
    question: How many playbooks reference a given persistent list?
  - id: getPersistentStorageObjectAssociatedPlaybooks
    intent: List playbooks using a persistent list
    question: Which playbooks include a particular persistent list?
  phrasing_ops: 7
  slug: cyware-persistent-list-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Ping
  name: Cyware Ping API
  phrasing_intents:
  - id: pingOpenapi
    intent: Check server connectivity with OpenAPI credentials
    question: Can I test connectivity to the server using my OpenAPI credentials?
  phrasing_ops: 1
  slug: cyware-ping-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: PIR
  name: Cyware PIR API
  phrasing_intents:
  - id: login
    intent: Log in to the PIR API
    question: How do I get a session token to call the PIR endpoints?
  - id: bulkDelinkEntities
    intent: Manually unlink intelligence objects from a PIR
    question: How do I stop intelligence objects from auto-relinking on a PIR?
  - id: bulkLinkEntities1
    intent: Manually link intelligence objects to a PIR
    question: How do I manually link intelligence objects to a PIR?
  - id: listEntityMatchesForPir
    intent: List intelligence objects matched to a PIR
    question: Which intelligence objects are currently matched to my PIR?
  - id: topObjectsByTypeCrossPir
    intent: Rank objects by how many PIRs they are linked to
    question: Which intelligence objects are linked to the most PIRs?
  - id: analyseIntent
    intent: Score a PIR intent for quality
    question: How good is my PIR intent before I create it?
  - id: checkOverlap
    intent: Check a PIR intent against existing PIRs
    question: Does my proposed PIR intent duplicate an existing one?
  - id: createPir
    intent: Create a PIR
    question: How do I create a new Priority Intelligence Requirement?
  phrasing_ops: 27
  slug: cyware-pir-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Playbooks
  name: Cyware Playbooks API
  phrasing_intents:
  - id: bulkTerminateApiView
    intent: Terminate several playbook runs at once
    question: How do I stop a batch of playbook runs that are still in progress?
  - id: exportPlaybook
    intent: Export a playbook as JSON
    question: How do I download a playbook's definition as JSON?
  - id: getNodeResultDetails
    intent: Get the result of a playbook node
    question: How do I see the outcome of one step within a playbook run?
  - id: getPlaybookDetailRunLog
    intent: Get a playbook run's logs
    question: How do I see the full run log of one playbook run?
  - id: getPlaybookResult
    intent: Get the run logs of a playbook
    question: How do I see the run logs of one specific playbook?
  - id: getPlaybook
    intent: List playbooks
    question: Which playbooks are available in Orchestrate?
  - id: listPlaybookRunLogs
    intent: List playbook run logs
    question: Which playbooks ran in Orchestrate last week?
  - id: nodeResultDownload
    intent: Download a node's input or output data
    question: How do I download the large input or output file from one playbook node?
  phrasing_ops: 11
  slug: cyware-playbooks-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Quick Add Intel
  name: Cyware Quick Add Intel API
  phrasing_intents:
  - id: createParseIocsTask
    intent: Parse free text into STIX indicators
    question: How do I extract indicators from a threat report written in plain text?
  - id: listCountryCodes
    intent: List STIX country codes for locations
    question: Which country codes can I use to tag a location in a threat report?
  - id: listQuickAddIntelHistory
    intent: List intel added through Quick Add Intel
    question: Which threat intel did I add through Quick Add Intel?
  - id: listRegions
    intent: List STIX region codes for locations
    question: Which regions can I use to tag a location in a threat report?
  - id: quickAddIntel
    intent: Add threat intelligence from free text
    question: Can I add IOCs like IP addresses pulled from a threat report in one call?
  - id: retrieveParseIocsTaskStatus
    intent: Check the status of an IOC parsing task
    question: Has my free-text IOC parsing task finished yet?
  - id: retrieveParsedIocs
    intent: Get the STIX indicators parsed from text
    question: Which indicators were extracted from my threat text?
  - id: retrieveQuickAddIntelRelationObjects
    intent: Get the threat objects behind a Quick Add report
    question: What indicators, SDOs and relations are attached to a Quick Add Intel report?
  phrasing_ops: 10
  slug: cyware-quick-add-intel-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Reports
  name: Cyware Reports API
  phrasing_intents:
  - id: createReport
    intent: Create a standard report
    question: How do I create a scheduled report from a saved search?
  - id: listReports
    intent: List reports in Intel Exchange
    question: Which reports have been created by a particular user?
  - id: deleteReport
    intent: Delete a report
    question: Can I delete a report I created?
  - id: reportDetails
    intent: Get a report's details
    question: What schedule and recipients does a report have?
  - id: updateReport
    intent: Update a report's schedule or recipients
    question: Can I change the schedule of an existing report?
  - id: downloadFile
    intent: Download a report file
    question: How do I download a report file using its token?
  - id: listReportRunLogs
    intent: List a report's run history
    question: When did a report last run and what was the result?
  - id: runReport
    intent: Run a report now and send it
    question: How do I run a report for a specific time range?
  phrasing_ops: 8
  slug: cyware-reports-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: RSS Feeds
  name: Cyware RSS Feeds API
  phrasing_intents:
  - id: createIntelFromRssFeed
    intent: Create STIX threat intel from an RSS article
    question: How do I turn the indicators in an RSS article into STIX threat intel?
  - id: iocsListing1
    intent: List indicators from an RSS article
    question: What indicators does a particular RSS article contain?
  - id: listRssFeedArticles
    intent: List articles from RSS feed sources
    question: Which articles have come in from my RSS feed sources?
  - id: updateRssFeedArticle
    intent: Mark an RSS article as reviewed
    question: How do I mark an RSS article as reviewed?
  phrasing_ops: 4
  slug: cyware-rss-feeds-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Rules
  name: Cyware Rules API
  phrasing_intents:
  - id: bulkActionOnRules
    intent: Apply an action to many rules at once
    question: Can I activate or deactivate a batch of rules in one call?
  - id: followOrUnfollowRule
    intent: Follow or unfollow a rule
    question: How do I stop following a rule I no longer care about?
  - id: listRules
    intent: List rules
    question: Which rules have I created?
  - id: ruleDetails
    intent: Get a rule's details
    question: What are the details of a specific rule?
  - id: updateRule
    intent: Update a rule
    question: How do I rename or deactivate a rule?
  - id: runRule
    intent: Run a rule on threat data
    question: How do I re-run a rule against threat data from a time window?
  - id: retrieveSavedResultSetData
    intent: Get data from a saved result set
    question: What threat data has been published to a saved result set?
  phrasing_ops: 7
  slug: cyware-rules-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Status Check
  name: Cyware Status Check API
  phrasing_intents:
  - id: heartbeat
    intent: Check the health of subscribers and collections
    question: Are the subscribers and collections on my CTIX instance healthy?
  phrasing_ops: 1
  slug: cyware-status-check-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Tag Groups
  name: Cyware Tag Groups API
  phrasing_intents:
  - id: copy
    intent: Disable several tag groups at once
    question: How do I deactivate a batch of tag groups in one request?
  - id: listTagsInTagGroupCopy
    intent: Update a tag group
    question: How do I rename a tag group or change its associated tags?
  phrasing_ops: 2
  slug: cyware-tag-groups-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Tags
  name: Cyware Tags API
  phrasing_intents:
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag in the Intel Exchange platform?
  - id: tagDetails
    intent: Get details of a tag
    question: What colour and details does a particular tag have?
  - id: getAllowedTagGroupCategories
    intent: List tag categories I can use
    question: Which tag categories am I allowed to create tags in?
  - id: getListOfTags
    intent: List tags
    question: Which tags exist in the Intel Exchange platform?
  - id: getTagDetails
    intent: Get a tag's details
    question: How do I look up the description and type of a tag?
  phrasing_ops: 5
  slug: cyware-tags-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Threat Bulletin
  name: Cyware Threat Bulletin API
  phrasing_intents:
  - id: createThreatBulletin
    intent: Create a threat bulletin
    question: How do I create a new threat bulletin?
  - id: listThreatBulletins
    intent: List threat bulletins
    question: Which threat bulletins have been received?
  - id: downloadAttachment
    intent: Download a threat bulletin attachment
    question: How do I download an attachment from a threat bulletin?
  - id: listThreatBulletinAttachments
    intent: List attachments of a threat bulletin
    question: What attachments are attached to a threat bulletin?
  - id: sendEmail
    intent: Email a threat bulletin to recipients
    question: How do I email a threat bulletin to external recipients?
  - id: threatBulletinDetails
    intent: Get a threat bulletin's details
    question: What are the details of a threat bulletin?
  - id: updateThreatBulletin
    intent: Update a threat bulletin
    question: How do I rename an existing threat bulletin?
  - id: tokenToDownloadAttachment
    intent: Get a download token for a threat bulletin's attachments
    question: How do I get a token to download a bulletin's attachments?
  phrasing_ops: 8
  slug: cyware-threat-bulletin-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Threat Data
  name: Cyware Threat Data API
  phrasing_intents:
  - id: retrieveDownloadLink
    intent: Get a download link for an export file
    question: How do I download a threat data export file I generated?
  - id: aiAssistedSearch
    intent: Convert a natural-language prompt into a threat data search
    question: Can I ask a plain-English question and get a threat data search result?
  - id: bulkAddAnalystScore
    intent: Add analyst confidence scores to threat data objects
    question: Can I set analyst confidence scores on many threat data objects at once?
  - id: bulkAddRelation
    intent: Add a relation to many threat data objects
    question: Can I link several threat data objects together in one call?
  - id: bulkAddRemoveAllowedIndicators
    intent: Add or remove threat data objects from allowed indicators
    question: Can I add several threat data objects to the allowed indicators list?
  - id: bulkAddTlp
    intent: Add analyst TLP labels to threat data objects
    question: Can I set an analyst TLP label on many threat data objects at once?
  - id: bulkIocLookupAdvanced
    intent: Look up threat data objects and return enriched details
    question: Can I look up many IOCs and get their enriched data and relations?
  - id: bulkIocLookupAndCreateIntel
    intent: Look up IOCs and create missing ones as threat data
    question: Can I look up IOCs and have the missing ones created as threat data?
  phrasing_ops: 24
  slug: cyware-threat-data-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Threat Data Objects
  name: Cyware Threat Data Objects API
  phrasing_intents:
  - id: listActions
    intent: List actions performed on a threat object
    question: Which actions has a threat object had performed on it?
  - id: actionStatistics
    intent: Get action statistics for a threat object
    question: How many actions has a threat object had, split by third-party and Intel Exchange?
  - id: addCustomAliases
    intent: Add custom aliases to a threat actor
    question: How do I add alternate names to a threat actor?
  - id: killChainDetails
    intent: Get a kill chain phase
    question: What does a particular kill chain phase contain?
  - id: listKillChainPhases
    intent: List kill chain phases on a threat object
    question: Which kill chain phases are attached to a threat object?
  - id: listPublishedCollectionsOfAThreatObject
    intent: List collections a threat object is published to
    question: Which collections is a threat object published to?
  - id: listSourceDetails
    intent: List source information for a threat object
    question: Where did a threat object come from?
  - id: listSourceExternalReferences
    intent: List external references on a threat object
    question: Which external references are attached to a threat object?
  phrasing_ops: 24
  slug: cyware-threat-data-objects-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Threat Investigation
  name: Cyware Threat Investigation API
  phrasing_intents:
  - id: canvasBasicDetails
    intent: Get a threat investigation canvas
    question: What are the basic details of a threat investigation canvas?
  - id: canvasNodesDetails
    intent: List nodes on a threat investigation canvas
    question: Which indicators and objects are on a threat canvas?
  - id: listCanvases
    intent: List threat investigation canvases
    question: Which threat investigation canvases exist in Intel Exchange?
  - id: analyzeRelations
    intent: Analyze relationships between threat objects
    question: How are these threat indicators related to each other?
  - id: enrichNodes
    intent: Enrich a threat object with third-party tools
    question: Can I enrich a domain or IP with third-party intelligence?
  - id: createDraft
    intent: Create draft intelligence from an investigation
    question: Can I turn a threat investigation into draft intelligence?
  - id: listExistingRelationships
    intent: List relationships between threat objects
    question: Which relationships already exist between these threat objects?
  - id: listPossibleRelationships
    intent: List possible STIX relationship types
    question: What relationship types can connect a source object to a target object?
  phrasing_ops: 9
  slug: cyware-threat-investigation-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Threat Mailbox
  name: Cyware Threat Mailbox API
  phrasing_intents:
  - id: createIntelFromEmail
    intent: Create STIX threat intel from a mailbox email
    question: How do I turn a Threat Mailbox email into STIX threat intelligence?
  - id: listAttachments
    intent: List attachments of a mailbox email
    question: Which attachments came with a Threat Mailbox email?
  - id: downloadSingleAttachment
    intent: Download one attachment from a mailbox email
    question: How do I download a single attachment from a Threat Mailbox email?
  - id: emailDetails
    intent: Get the details of a mailbox email
    question: What are the subject, sender and body of a Threat Mailbox email?
  - id: iocsCount
    intent: Count IOCs in a mailbox email
    question: How many indicators of compromise are in a Threat Mailbox email?
  - id: iocsListing
    intent: List IOCs and attachments in a mailbox email
    question: Which indicators of compromise and attachments are in a Threat Mailbox email?
  - id: listEmails
    intent: List Threat Mailbox emails
    question: What emails have come in to my Threat Mailbox feed sources?
  - id: searchUrl
    intent: Search URLs in Threat Mailbox emails
    question: Which Threat Mailbox emails contain a given URL?
  phrasing_ops: 9
  slug: cyware-threat-mailbox-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Watchlist
  name: Cyware Watchlist API
  phrasing_intents:
  - id: addKeywordToWatchlist
    intent: Add a keyword to the watchlist
    question: How do I add a new keyword to my watchlist?
  - id: listWatchlistKeywords
    intent: List keywords on the watchlist
    question: Which keywords are on my watchlist?
  - id: deleteWatchlist
    intent: Delete a watchlist keyword
    question: How do I remove a keyword from the watchlist?
  - id: updateWatchlist
    intent: Update a watchlist keyword
    question: How do I deactivate a keyword on the watchlist?
  - id: watchlistFeeds
    intent: Get occurrences of a watchlist keyword
    question: Where has a watchlist keyword been mentioned?
  phrasing_ops: 5
  slug: cyware-watchlist-api
- baseURL: https://demo.cyware.com/ctixapi
  baseurl_source: declared
  description: Webhooks
  name: Cyware Webhooks API
  phrasing_intents:
  - id: webhooksCreateEventV2
    intent: Create an event through the app and action path
    question: How do I send an event to Orchestrate by passing the app and action in the URL path?
  - id: createEventsThroughPayloadV2
    intent: Post an event to a webhook URL
    question: How do I send an event to a webhook URL with a token?
  - id: webhooksTestConnectivity
    intent: Test webhook connectivity
    question: How do I check that my webhook URL is reachable before sending events?
  phrasing_ops: 3
  slug: cyware-webhooks-api
artifact_total: 83
asyncapis:
- description: ''
  name: Cyware Orchestrate Webhooks
  slug: cyware-orchestrate-webhooks
collections:
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Administration API
  slug: open-cyware-administration-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Allowed Indicators API
  slug: open-cyware-allowed-indicators-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Analytics API
  slug: open-cyware-analytics-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open ATT&CK Navigator API
  slug: open-cyware-att-ck-navigator-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Authentication API
  slug: open-cyware-authentication-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Code Snippets API
  slug: open-cyware-code-snippets-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Create Intel via Open API API
  slug: open-cyware-create-intel-via-open-api-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Custom Email Templates API
  slug: open-cyware-custom-email-templates-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Dashboards API
  slug: open-cyware-dashboards-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Detailed Submission API
  slug: open-cyware-detailed-submission-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Events API
  slug: open-cyware-events-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Fang/Defang API
  slug: open-cyware-fang-defang-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Global Notes API
  slug: open-cyware-global-notes-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Global Tasks API
  slug: open-cyware-global-tasks-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Import Intel API
  slug: open-cyware-import-intel-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Integrations API
  slug: open-cyware-integrations-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Persistent List API
  slug: open-cyware-persistent-list-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Ping API
  slug: open-cyware-ping-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open PIR API
  slug: open-cyware-pir-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Playbooks API
  slug: open-cyware-playbooks-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Quick Add Intel API
  slug: open-cyware-quick-add-intel-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Reports API
  slug: open-cyware-reports-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open RSS Feeds API
  slug: open-cyware-rss-feeds-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Rules API
  slug: open-cyware-rules-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Status Check API
  slug: open-cyware-status-check-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Tag Groups API
  slug: open-cyware-tag-groups-api
- collection_type: open
  name: Cyware Tags API
  slug: open-cyware-tags-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Threat Bulletin API
  slug: open-cyware-threat-bulletin-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Threat Data API
  slug: open-cyware-threat-data-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Threat Data Objects API
  slug: open-cyware-threat-data-objects-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Threat Investigation API
  slug: open-cyware-threat-investigation-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Threat Mailbox API
  slug: open-cyware-threat-mailbox-api
- collection_type: open
  name: Cyware Intel Exchange (CTIX) v3 Open Watchlist API
  slug: open-cyware-watchlist-api
- collection_type: open
  name: Cyware Orchestrate (CO) Open Webhooks API
  slug: open-cyware-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/cyware/plans/cyware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyware-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cyware-labs/cyware-mcpserver/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cyware-labs/cyware-mcpserver/blob/main/SECURITY.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/cyware-labs/cyware-mcpserver/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.cyware.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.cyware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.cyware.com/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://ctixapiv3.cyware.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://techdocs.cyware.com/ctix/en/api-documentation.html
- group: operate
  title: ''
  type: Support
  url: https://www.cyware.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.cyware.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyware-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cyware.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cyware.com/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cyware.com/legal/acceptable-use-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cyware.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.cyware.com/compliance
- group: auth
  href: https://artifacts.apis.io/cyware/security/cyware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyware-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/cyware/llms/cyware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyware-llms.txt
- group: auth
  href: https://artifacts.apis.io/cyware/authentication/cyware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyware-authentication.yml
- group: design
  href: https://artifacts.apis.io/cyware/conventions/cyware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyware-conventions.yml
- group: design
  href: https://artifacts.apis.io/cyware/errors/cyware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyware/lifecycle/cyware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyware-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cyware/changelog/cyware-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyware-changelog.yml
- group: design
  href: https://artifacts.apis.io/cyware/conformance/cyware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyware-conformance.yml
- group: build
  href: https://artifacts.apis.io/cyware/packages/cyware-packages.yml
  title: ''
  type: Packages
  url: packages/cyware-packages.yml
- group: build
  href: https://artifacts.apis.io/cyware/packages/cyware-packages.yml
  title: ''
  type: SDKs
  url: packages/cyware-packages.yml
- group: operate
  href: https://artifacts.apis.io/cyware/rate-limits/cyware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cyware-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cyware/data-model/cyware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyware-data-model.yml
- group: design
  href: https://artifacts.apis.io/cyware/asyncapi/cyware-orchestrate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cyware-orchestrate-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cyware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/cyware/security/cyware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyware-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cyware/overlays/cyware-intel-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyware-intel-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cyware/overlays/cyware-orchestrate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyware-orchestrate-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cyware/privacy/cyware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cyware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cyware/compliance/cyware-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cyware-compliance.yml
created: '2026-08-04'
description: Cyware is a New York-headquartered cybersecurity company, founded in 2016, that builds an AI-powered threat intelligence and security operations platform for enterprise SOC teams, ISACs and ISAOs, government agencies, CERTs and MSSPs. The Cyware Intelligence Suite spans Intel Exchange (its threat intelligence platform, formerly CTIX), Collaborate (bi-directional threat sharing for member communities), Orchestrate (security orchestration and automation), Respond (incident case management) and Cyware AI (agentic security analyst workflows). The platform ingests, deduplicates, enriches, scores and operationalizes structured and unstructured cyber threat intelligence using STIX 2.x, TAXII 2.x and MITRE ATT&CK, and pushes it into SIEM, EDR, firewall and ITSM tooling through 400+ integrations. Programmatic access is delivered through the Intel Exchange v3 Open API and the Orchestrate Open API — both tenant-hosted, both authenticated with HMAC-SHA1 signed Open API credentials — plus
  an open-source Model Context Protocol server that exposes threat-intelligence and playbook actions to LLM agents.
finops:
- has_sources: true
  method: derived
  name: Cyware Finops
  primary_unit: ''
  service_category: ''
  slug: cyware-finops
  template: true
image: https://www.cyware.com/assets/images/cyware.svg
layout: provider
mcp_servers:
- description: Remote MCP server at demo.cyware.com; 40 tools listed.
  name: Cyware MCP Server
  slug: cywaremcp
modified: '2026-09-16'
name: Cyware
nav: Providers
network: true
overview: 'Cyware publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Administration API, Allowed Indicators API, Analytics API, and 32 more. Tagged areas include Threat Intelligence, Cybersecurity, Security Operations, Threat Intelligence Platform, and STIX.


  The Cyware catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cyware''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Cyware Plans Pricing
  plan_count: 2
  slug: cyware-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Cyware Rate Limits
  slug: cyware-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Cyware API Rules
  rule_count: 66
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 12
  slug: cyware-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: base
      contribution: -1.29
      facet: open_source
      score: 35.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.59
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 23.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 35.0
  previous_composite: 49.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 34
      marker_coverage: 100.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cyware/cyware-2026-08-07T164015.png
security:
- kind: authentication
  name: Cyware Authentication
  slug: cyware-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cyware Domain Security
  slug: cyware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cyware Trust Center
  slug: cyware-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, VPAT / Section 508, Privacy Shield
skill_count: 5
skills:
- name: Manage the allowed-indicator (false-positive) list in Cyware Intel Exchange
  slug: cyware-manage-allowed-indicators
  url: https://artifacts.apis.io/cyware/skills/cyware-manage-allowed-indicators.md
- name: Publish and share intel through Cyware Intel Exchange collections and TAXII
  slug: cyware-publish-and-share-intel
  url: https://artifacts.apis.io/cyware/skills/cyware-publish-and-share-intel.md
- name: Create intel in Cyware Intel Exchange with Quick Add Intel
  slug: cyware-quick-add-intel
  url: https://artifacts.apis.io/cyware/skills/cyware-quick-add-intel.md
- name: Run a Cyware Orchestrate playbook and read the result
  slug: cyware-run-orchestrate-playbook
  url: https://artifacts.apis.io/cyware/skills/cyware-run-orchestrate-playbook.md
- name: Triage an indicator in Cyware Intel Exchange
  slug: cyware-triage-indicator
  url: https://artifacts.apis.io/cyware/skills/cyware-triage-indicator.md
slug: cyware
tags:
- Threat Intelligence
- Cybersecurity
- Security Operations
- Threat Intelligence Platform
- STIX
- TAXII
- Mitre Attack
- SOAR
- Security Orchestration
- Incident Response
- Threat Intelligence Sharing
- isac
- Indicators of Compromise
- MCP
- AI Agents
website: https://www.cyware.com/
---
