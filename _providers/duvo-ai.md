---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 182
  human_in_the_loop: 3
  name: Duvo Ai Agentic Access
  operation_count: 306
  slug: duvo-ai-agentic-access
  summary_line: 306 operations · 182 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Organize agents into folders
  name: Duvo Ai Agent Folders API
  phrasing_intents:
  - id: updateAgentFolder
    intent: Rename or move an agent folder
    question: Can I rename an agent folder?
  - id: deleteAgentFolder
    intent: Delete an agent folder
    question: How do I delete an agent folder that still holds assignments?
  - id: listAgentFolders
    intent: List an authenticated team's agent folders
    question: Which agent folders exist for my team?
  - id: createAgentFolder
    intent: Create an agent folder
    question: How do I create a new folder for my agents?
  - id: moveAgentsToFolder
    intent: Move agents into an agent folder
    question: How do I group several agents into one folder?
  - id: moveAutomationsToFolder
    intent: Move automations into an agent folder
    question: Can I organize automations into agent folders?
  phrasing_ops: 6
  slug: duvo-ai-agent-folders-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Read an agent's memory files (the Memory feature in the Duvo UI)
  name: Duvo Ai Agent Memory API
  phrasing_intents:
  - id: listAgentMemoryFiles
    intent: List an agent's memory files
    question: Which memory files are stored for my agent?
  - id: getAgentMemoryFile
    intent: Read a file from an agent's memory
    question: How do I read the contents of a specific memory file an agent saved?
  phrasing_ops: 2
  slug: duvo-ai-agent-memory-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Create and manage agents for automation workloads
  name: Duvo Ai Agents API
  phrasing_intents:
  - id: getEvalScores
    intent: Get evaluation scores for an agent's jobs
    question: How many jobs has an agent's assignment scored since a given time?
  - id: getEvalRubrics
    intent: List an agent's evaluation rubrics
    question: What evaluation rubrics does an agent's build use?
  - id: createEvalRubric
    intent: Add one evaluation rubric to an agent
    question: How do I add a new Pass/Fail rubric to an agent's evaluation?
  - id: replaceEvalRubrics
    intent: Replace an agent's evaluation rubrics
    question: How do I overwrite all of an agent's custom evaluation rubrics at once?
  - id: updateEvalRubric
    intent: Edit an evaluation rubric's title or description
    question: How do I fix the wording of an existing evaluation rubric?
  - id: deleteEvalRubric
    intent: Remove an evaluation rubric from an agent
    question: How do I stop future runs scoring against a custom rubric?
  - id: duplicateAgent
    intent: Duplicate an agent
    question: How do I copy an existing agent into a new agent?
  - id: getAgent
    intent: Get an agent
    question: What are the settings of a specific agent?
  phrasing_ops: 13
  slug: duvo-ai-agents-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Configure case triggers that automatically dispatch agent runs (Runs in the Duvo UI) for cases added to a queue
  name: Duvo Ai Case Triggers API
  phrasing_intents:
  - id: listAgentCaseTriggers
    intent: List an agent's case triggers
    question: Which queues automatically dispatch my agent to run cases?
  - id: createAgentCaseTrigger
    intent: Set up an agent's case trigger
    question: How do I make an agent run automatically when a case is added to a queue?
  - id: previewAgentCaseTriggerConflicts
    intent: Preview case trigger conflicts
    question: Would my agent conflict with others if I pointed its trigger at a queue?
  - id: getAgentCaseTrigger
    intent: Get an agent's case trigger
    question: What queue and concurrency does my agent's case trigger use?
  - id: updateAgentCaseTrigger
    intent: Update an agent's case trigger
    question: Can I change which queue an agent's trigger runs cases from?
  - id: deleteAgentCaseTrigger
    intent: Delete an agent's case trigger
    question: How do I stop an agent from running automatically on new cases?
  phrasing_ops: 6
  slug: duvo-ai-case-triggers-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Create, list, and manage cases and their labels within queues
  name: Duvo Ai Cases API
  phrasing_intents:
  - id: clearQueueCases
    intent: Delete every case in a queue
    question: How do I wipe all cases out of a queue?
  - id: listCases
    intent: List cases in a queue
    question: How do I list all cases in a queue?
  - id: createCases
    intent: Create cases in a queue
    question: How do I open new cases in a queue?
  - id: getCase
    intent: Get a case and its run history
    question: How do I see one case's title, data and approval batches?
  - id: updateCase
    intent: Rename a case or change its data
    question: How do I rename a case?
  - id: deleteCase
    intent: Delete a case
    question: How do I delete a single case?
  - id: setCaseJsonDataFields
    intent: Set fields of a typed case's JSON data
    question: How do I change just a few fields of a typed case's JSON data?
  - id: listCaseRuns
    intent: List a case's agent runs
    question: Which agent runs have claimed a case?
  phrasing_ops: 22
  slug: duvo-ai-cases-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: The Clarity API from Duvo Ai — 17 operation(s) for clarity.
  name: Duvo Ai Clarity API
  phrasing_intents:
  - id: getLegacyClarityProcess
    intent: Get a v1 Clarity process
    question: How do I read the analysis and captures of an older v1 Clarity process?
  - id: updateClarityProcess
    intent: Update a Clarity process
    question: Can I change the name or guidance of a Clarity process?
  - id: deleteClarityProcess
    intent: Delete a Clarity process
    question: How do I delete a Clarity process I no longer need?
  - id: listClarityProcessMembers
    intent: List members of a Clarity process
    question: Who has access to a Clarity process?
  - id: removeClarityProcessMember
    intent: Remove a member from a Clarity process
    question: How do I revoke someone's access to a Clarity process?
  - id: duplicateClarityProcess
    intent: Duplicate a Clarity process
    question: Can I copy a Clarity process with its analysis and captures?
  - id: createClarityVideoUploadUrl
    intent: Create a video upload URL for a Clarity capture
    question: How do I upload a recorded video to a Clarity process?
  - id: completeClarityVideoUpload
    intent: Complete a video capture upload
    question: How do I finalize a video capture after uploading it to GCS?
  phrasing_ops: 70
  slug: duvo-ai-clarity-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage Clarity v2 process snapshots, transformation proposals, and the extra-capture-request follow-up loop
  name: Duvo Ai ClarityV2 API
  phrasing_intents:
  - id: getClarityProcess
    intent: Get a Clarity v2 process and its captures
    question: How do I see the generation progress and custom prompt of a Clarity v2 process?
  - id: getClarityCapture
    intent: Get one Clarity v2 capture with transcripts
    question: How do I read the full transcript of a single capture in a Clarity v2 process?
  - id: postprocessClaritySnapshot
    intent: Re-run postprocessing on a Clarity v2 snapshot
    question: How do I re-run the postprocessing agents on an existing Clarity v2 snapshot?
  - id: listClarityStepFrames
    intent: Get screenshare frames for current-process steps
    question: Which screenshare frame shows each step of a Clarity v2 process?
  - id: buildClarityAutomation
    intent: Build an automation from a Clarity v2 proposal
    question: How do I hand an automation proposal to the workflow builder?
  - id: listClarityExtraCaptureRequests
    intent: List extra capture requests for a Clarity v2 proposal
    question: Which extra capture requests are still open for a Clarity v2 automation proposal?
  - id: assignClarityExtraCaptureRequest
    intent: Assign a team member to a Clarity v2 capture request
    question: How do I assign a team member to an extra capture request?
  - id: createClarityInviteLink
    intent: Create a Clarity interview invite link
    question: How do I generate a new interview invite link for a Clarity v2 process?
  phrasing_ops: 26
  slug: duvo-ai-clarityv2-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage your connected integrations
  name: Duvo Ai Connections API
  phrasing_intents:
  - id: startNativeOAuth
    intent: Start a native OAuth connection
    question: How do I connect a user's Gmail or Outlook account with Duvo?
  - id: authorizeMcpOAuth
    intent: Connect to an MCP server with OAuth
    question: How do I connect to a remote MCP server that uses Dynamic Client Registration?
  - id: checkMcpOAuth
    intent: Check an MCP server for OAuth support
    question: Does my custom MCP server support Dynamic Client Registration OAuth?
  - id: getConnection
    intent: Get a connection
    question: What are the details of one of my connections?
  - id: updateConnection
    intent: Update a connection
    question: How do I rename a connection or change its server URL?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I disconnect a user's connection and remove its triggers?
  - id: getConnectionCredentials
    intent: List a connection's credential fields
    question: Which header keys are configured on a connection?
  - id: listConnections
    intent: List a team's connections
    question: Which connections have I connected for my team?
  phrasing_ops: 10
  slug: duvo-ai-connections-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage logins (domain + username + password + TOTP) used by agents to sign in to websites and desktop applications, and attach them to assignment revisions
  name: Duvo Ai Credentials API
  phrasing_intents:
  - id: listRevisionLogins
    intent: List logins attached to an agent revision
    question: Which logins are attached to a specific build of my agent?
  - id: attachRevisionLogin
    intent: Attach a login to an agent revision
    question: How do I let an agent build use a login during its runs?
  - id: detachRevisionLogin
    intent: Detach a login from an agent revision
    question: How do I stop an agent build from using a login?
  - id: listCredentials
    intent: List browser logins for a user
    question: What logins does a user have in the team browser agent?
  - id: createCredential
    intent: Create a browser login
    question: How do I add a new browser login for a user?
  - id: getCredential
    intent: Get a browser login by id
    question: How do I fetch the encrypted password of a login?
  - id: updateCredential
    intent: Update a browser login
    question: How do I change the password on an existing login?
  - id: deleteCredential
    intent: Delete a browser login
    question: How do I delete a browser login?
  phrasing_ops: 8
  slug: duvo-ai-credentials-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Create, list, iterate on, and delete Duvo Pulse dashboards — live, agent-generated visualizations of your Duvo data
  name: Duvo Ai Duvo Pulse API
  phrasing_intents:
  - id: listPulseDashboards
    intent: List Pulse dashboards
    question: Which Pulse dashboards have I created?
  - id: createPulseDashboard
    intent: Generate a Pulse dashboard from a prompt
    question: How do I turn a natural-language prompt into a Pulse dashboard?
  - id: getPulseDashboard
    intent: Get a Pulse dashboard's status
    question: Has my Pulse dashboard finished generating?
  - id: updatePulseDashboard
    intent: Rename a Pulse dashboard
    question: Can I rename a Pulse dashboard?
  - id: deletePulseDashboard
    intent: Delete a Pulse dashboard
    question: How do I delete a Pulse dashboard I no longer need?
  - id: listPulseDataSources
    intent: List data sources a Pulse dashboard can connect to
    question: Which queues can I connect to a team-created Pulse dashboard?
  - id: connectPulseDataSource
    intent: Connect a queue to a Pulse dashboard
    question: How do I connect a same-team queue to a Pulse dashboard before sampling it?
  - id: disconnectPulseDataSource
    intent: Disconnect a queue from a Pulse dashboard
    question: How do I disconnect a queue from a Pulse dashboard?
  phrasing_ops: 34
  slug: duvo-ai-duvo-pulse-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage team files.
  name: Duvo Ai Files API
  phrasing_intents:
  - id: listFiles
    intent: List team files
    question: What files are stored in my team's storage?
  - id: renameFile
    intent: Rename a team file
    question: How do I rename a file in team storage without re-uploading it?
  - id: createFileUploadUrl
    intent: Get a signed upload URL for a file
    question: How do I upload a file directly to GCS from my app?
  - id: deleteFile
    intent: Delete a file from team storage
    question: How do I delete a file from team storage?
  - id: getFileDownloadUrl
    intent: Get a signed download URL for a file
    question: How do I get a temporary download link for a team file?
  - id: getFileContent
    intent: Get a text file's content
    question: How do I read the text inside a team file?
  - id: updateFileContent
    intent: Replace a text file's content
    question: How do I overwrite the text inside a team file?
  phrasing_ops: 7
  slug: duvo-ai-files-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Browse the team's catalog of available integration types
  name: Duvo Ai Integrations API
  phrasing_intents:
  - id: deleteCustomIntegration
    intent: Delete a custom integration type
    question: How do I remove a custom integration type my team owns?
  - id: listIntegrations
    intent: List a team's integration catalog
    question: Which built-in and custom integrations does my team have access to?
  - id: createCustomIntegration
    intent: Create a custom integration type
    question: How do I let users connect their own MCP server as an integration?
  phrasing_ops: 3
  slug: duvo-ai-integrations-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: MCP JSON-RPC endpoint exposing public API routes as LLM-callable tools
  name: Duvo Ai MCP API
  phrasing_intents:
  - id: postV2Mcp
    intent: Call MCP tools over JSON-RPC
    question: How do I call MCP tools over JSON-RPC?
  - id: getV2Mcp
    intent: Get the MCP endpoint
    question: Is there a streamable HTTP endpoint for MCP?
  phrasing_ops: 2
  slug: duvo-ai-mcp-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Inspect organizations you belong to and the teams within them
  name: Duvo Ai Organizations API
  phrasing_intents:
  - id: proposeClarityLandscapeProcess
    intent: Propose a process for the Process Landscape
    question: How do I suggest a new process for the Process Landscape?
  - id: createWorkspace
    intent: Set up a user's workspace
    question: How do I set up my own workspace?
  - id: inviteOrgMember
    intent: Invite a person to an organization
    question: How do I invite a teammate to my organization?
  - id: listOrgTeams
    intent: List an organization's teams
    question: Which teams exist in my organization?
  - id: createOrgTeam
    intent: Create a team in an organization
    question: How do I create a new team in my organization?
  - id: listOrgAgents
    intent: List every agent across an organization
    question: Which agents across all teams have gone silent?
  - id: listOrgRuns
    intent: List runs across every team in an organization
    question: Which runs across my organization are waiting on a human?
  - id: getOrgInsightsHeadline
    intent: Get org-wide Clarity KPIs
    question: How many runs has my organization run and what is its success rate?
  phrasing_ops: 24
  slug: duvo-ai-organizations-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Discover plugins that can be referenced from a revision.
  name: Duvo Ai Plugins API
  phrasing_intents:
  - id: listPluginCatalog
    intent: List plugins available for builds
    question: Which plugins can I reference by name in a build?
  phrasing_ops: 1
  slug: duvo-ai-plugins-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage queues and their agent bindings
  name: Duvo Ai Queues API
  phrasing_intents:
  - id: getQueue
    intent: Get a queue
    question: What are the details of a queue?
  - id: updateQueue
    intent: Rename or move a queue
    question: Can I rename a queue or move it to another folder?
  - id: deleteQueue
    intent: Delete a queue
    question: How do I delete a queue and stop its active runs?
  - id: listQueueAggregations
    intent: List a queue's aggregation definitions
    question: What aggregations are defined on a queue?
  - id: createQueueAggregation
    intent: Create an immutable aggregation definition
    question: How do I define a new aggregation on a queue?
  - id: evaluateQueueAggregation
    intent: Evaluate an aggregation against current data
    question: Can I test an aggregation definition against live data without saving it?
  - id: getQueueAggregationResult
    intent: Read an aggregation's cached result
    question: What is the cached result of an aggregation?
  - id: refreshQueueAggregation
    intent: Force a fresh aggregation recompute
    question: How do I force an aggregation to recompute from scratch?
  phrasing_ops: 23
  slug: duvo-ai-queues-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Attach integrations to assignment revisions, pin specific connections, and link queues
  name: Duvo Ai Revision Integrations API
  phrasing_intents:
  - id: listRevisionIntegrations
    intent: List integrations on an agent revision
    question: Which integrations are attached to my agent's revision?
  - id: attachRevisionIntegrations
    intent: Attach integrations to an agent revision
    question: How do I attach new integrations to an agent revision?
  - id: removeRevisionIntegration
    intent: Remove an integration from an agent revision
    question: How do I detach an integration from an agent revision?
  - id: listRevisionIntegrationConnections
    intent: List pinned connections on a revision integration
    question: Which connections are pinned to this build's integration slot?
  - id: pinRevisionIntegrationConnection
    intent: Pin a connection to a revision integration
    question: How do I pin one of my connections to a build's integration slot?
  - id: unpinRevisionIntegrationConnection
    intent: Unpin a connection from a revision integration
    question: How do I unpin a connection from a build's integration slot?
  - id: getRevisionCaseQueueSetup
    intent: Check case queue wiring on a revision
    question: Are my case-queue integration slots wired up correctly?
  - id: listRevisionIntegrationQueues
    intent: List queues linked to a case-queue slot
    question: Which queues are linked to this build's case-queue integration slot?
  phrasing_ops: 9
  slug: duvo-ai-revision-integrations-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Create and manage agent revisions — the underlying Setup for an Agent
  name: Duvo Ai Revisions API
  phrasing_intents:
  - id: createRevision
    intent: Create a new agent revision
    question: How do I create a new numbered revision of an agent?
  - id: listAgentRevisions
    intent: List an agent's revisions
    question: What revisions exist for my agent?
  - id: getRevision
    intent: Get an agent revision
    question: What configuration does a specific agent revision have?
  - id: updateRevision
    intent: Update an agent revision
    question: Can I change the handover targets on an existing revision?
  - id: promoteRevision
    intent: Promote a revision to live
    question: How do I make a draft revision the live version?
  phrasing_ops: 5
  slug: duvo-ai-revisions-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Start, monitor, and manage agent runs (Runs in the Duvo UI)
  name: Duvo Ai Runs API
  phrasing_intents:
  - id: getRunEvaluation
    intent: Get an agent run's evaluation
    question: What did the agent score on its evaluation of a run?
  - id: getRun
    intent: Check an agent run's status
    question: Is my agent run still running or has it finished?
  - id: postRunMessage
    intent: Send a message to an agent run
    question: Can I send a follow-up message to an agent that is waiting or interrupted?
  - id: listRunMessages
    intent: List messages from an agent run
    question: What did the agent say in a run, in order?
  - id: respondToHumanRequest
    intent: Answer a human-in-the-loop request
    question: How do I approve or deny a human request the agent paused for?
  - id: stopRun
    intent: Stop an agent run
    question: How do I stop an agent run that is still running?
  - id: listRuns
    intent: List agent runs for a team
    question: Which agent runs has my team run?
  - id: startRun
    intent: Start a new agent run
    question: How do I kick off a new agent run with an initial message?
  phrasing_ops: 8
  slug: duvo-ai-runs-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Create sandboxes and upload files for agent runs
  name: Duvo Ai Sandboxes API
  slug: duvo-ai-sandboxes-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: List schedules configured for an agent
  name: Duvo Ai Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Schedule an agent to run
    question: How do I make an agent run on a schedule?
  - id: listAgentSchedules
    intent: List my schedules on an agent
    question: Which schedules have I created on an agent?
  - id: updateSchedule
    intent: Change an existing agent schedule
    question: Can I change when an existing agent schedule runs?
  - id: deleteSchedule
    intent: Delete an agent schedule
    question: How do I stop an agent from running on a schedule?
  - id: listAllAgentSchedules
    intent: List every team member's agent schedules
    question: Who created each schedule on an agent?
  phrasing_ops: 5
  slug: duvo-ai-schedules-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage env-var secrets injected into runs, and attach them to assignment revisions. Only metadata is exposed; values are never returned
  name: Duvo Ai Secrets API
  phrasing_intents:
  - id: getSecret
    intent: Get an environment secret's metadata
    question: How do I see the keys of an env-var secret without exposing its values?
  - id: updateSecret
    intent: Update an environment secret
    question: How do I rotate the values of an env-var secret?
  - id: deleteSecret
    intent: Soft-delete an environment secret
    question: How do I remove an env-var secret I no longer need?
  - id: listRevisionSecrets
    intent: List secrets attached to a revision
    question: Which env-var secrets are attached to a specific revision of an agent?
  - id: attachRevisionSecret
    intent: Attach a secret to a revision
    question: How do I make a secret's env vars available to runs from a revision?
  - id: detachRevisionSecret
    intent: Detach a secret from a revision
    question: How do I stop a secret's env vars from being injected into a revision's runs?
  - id: listSecrets
    intent: List environment secrets in a team
    question: What env-var secrets are available in my team?
  - id: createSecret
    intent: Create an environment secret
    question: How do I store a new set of env vars for an agent?
  phrasing_ops: 8
  slug: duvo-ai-secrets-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Manage team and system skills (reusable knowledge packs).
  name: Duvo Ai Skills API
  phrasing_intents:
  - id: listSystemSkills
    intent: List system skills available to all teams
    question: Which system skills are available to every team?
  - id: deleteSkill
    intent: Delete a team skill
    question: How do I delete a custom skill from my team?
  - id: downloadSkill
    intent: Download a custom skill as a ZIP
    question: Can I download my custom skill as a ZIP archive?
  - id: listSkillFiles
    intent: List the files in a skill
    question: What files make up a particular skill?
  - id: getSkillFileContent
    intent: Get the content of a skill file
    question: How do I read the content of one file inside a skill?
  - id: updateSkillFile
    intent: Overwrite a skill file in place
    question: How do I edit a skill file by overwriting its content directly?
  - id: updateSkillAskDuvo
    intent: Include a skill in Ask Duvo
    question: How do I make a skill available in Ask Duvo?
  - id: listSkillAssignments
    intent: List agents that use a skill
    question: Which agents are currently using a given skill?
  phrasing_ops: 20
  slug: duvo-ai-skills-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: List, apply, and dismiss an Agent's improvement suggestions (the suggestions inbox in the Duvo UI)
  name: Duvo Ai Suggestions API
  phrasing_intents:
  - id: listAgentSuggestions
    intent: List an agent's suggestions
    question: What suggestions does my agent have waiting?
  - id: getAgentSuggestion
    intent: Get one agent suggestion
    question: What does a specific agent suggestion contain?
  - id: consumeAgentSuggestion
    intent: Apply an agent suggestion
    question: How do I accept an agent suggestion and apply it?
  - id: rejectAgentSuggestion
    intent: Dismiss an agent suggestion
    question: How do I dismiss a pending agent suggestion?
  phrasing_ops: 4
  slug: duvo-ai-suggestions-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Inspect the team and members associated with the API key
  name: Duvo Ai Team API
  phrasing_intents:
  - id: getTeam
    intent: Get a team by ID
    question: How do I look up a team's details from its ID?
  - id: getProfile
    intent: Get the authenticated user's profile
    question: Who is the user behind my API key?
  - id: listMyTeams
    intent: List teams I can act on
    question: Which teams can my API key act on?
  - id: listTeamMembers
    intent: List members of a team
    question: Who are the members of a team?
  - id: updateTeamMemberRole
    intent: Change a team member's role
    question: How do I make someone a manager?
  - id: removeTeamMember
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  phrasing_ops: 6
  slug: duvo-ai-team-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Configure event triggers that start a Run automatically when an external event fires (e.g. an email arrives, a Linear issue is created, or a file changes in Google Drive)
  name: Duvo Ai Triggers API
  phrasing_intents:
  - id: listAgentTriggers
    intent: List an agent's event triggers
    question: Which external events start a Run on my agent?
  - id: upsertAgentTrigger
    intent: Create or update an agent's event trigger
    question: How do I make an agent start a Run when an email arrives?
  - id: deleteAgentTrigger
    intent: Delete an agent's event trigger
    question: How do I permanently remove an event trigger from an agent?
  - id: listAgentTriggerTypes
    intent: List trigger types available for an agent
    question: What kinds of events can I trigger an agent on?
  - id: createAgentSlackTrigger
    intent: Watch a Slack channel for messages
    question: How do I make an agent start a Run when a message lands in a Slack channel?
  - id: listAgentSlackTriggers
    intent: List an agent's Slack channel triggers
    question: Which Slack channels does my agent watch for messages?
  - id: updateSlackTrigger
    intent: Change a Slack channel trigger
    question: How do I point an existing Slack trigger at a different channel?
  - id: deleteSlackTrigger
    intent: Delete a Slack channel trigger
    question: How do I stop an agent from watching a Slack channel?
  phrasing_ops: 9
  slug: duvo-ai-triggers-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: List and manage automations — the workspace container that groups the agents and queues making up one end-to-end process
  name: Duvo Ai Automations API
  phrasing_intents:
  - id: acceptRevisionGeneration
    intent: Accept a generated agent configuration
    question: How do I accept a generated agent configuration and complete the builder run?
  - id: cancelBuilderRun
    intent: Cancel a running builder run
    question: How do I stop an agent generation that is still running?
  - id: getBuilderRun
    intent: Check the status of a builder run
    question: Is my agent generation still running or has it finished?
  - id: declineRevisionGeneration
    intent: Discard generated agent changes
    question: How do I throw away a generated agent configuration without accepting it?
  - id: generateRevision
    intent: Generate instructions into a saved revision
    question: How do I generate a new agent instruction draft from a build?
  - id: resumeBuilderRun
    intent: Resume a builder run waiting for answers
    question: How do I continue a builder run that is waiting for user input?
  - id: getAutomation
    intent: Get an automation's details
    question: What agents and queues does an automation have, and what tabs does its detail view show?
  - id: updateAutomation
    intent: Rename an automation
    question: Can I rename an automation without touching its agents or queues?
  phrasing_ops: 37
  slug: duvo-ai-automations-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Upload, list, download, and remove the files attached to a case
  name: Duvo Ai Case Attachments API
  phrasing_intents:
  - id: listCaseAttachments
    intent: List files attached to a case
    question: What files have been attached to a case, oldest first?
  - id: uploadCaseAttachmentContent
    intent: Upload bytes to a pending case attachment
    question: How do I send the actual file bytes to a case attachment I reserved?
  - id: createCaseAttachmentUploadUrl
    intent: Get a signed URL to upload a case file
    question: How do I upload a file to a case without sending it to the API directly?
  - id: finalizeCaseAttachment
    intent: Confirm a case attachment upload
    question: How do I make an uploaded case attachment visible on the case?
  - id: getCaseAttachmentDownloadUrl
    intent: Get a download link for a case attachment
    question: How do I download a file attached to a case?
  - id: getCaseAttachmentPageImage
    intent: Render a page of a PDF case attachment
    question: How do I preview one page of a PDF attached to a case?
  - id: deleteCaseAttachment
    intent: Remove a file from a case
    question: How do I remove an attachment from a case?
  phrasing_ops: 7
  slug: duvo-ai-case-attachments-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: The Cases UI API from Duvo Ai — 1 operation(s) for cases ui.
  name: Duvo Ai Cases UI API
  phrasing_intents:
  - id: exportCases
    intent: Export a queue's cases
    question: How do I download all the cases in a queue as CSV or JSON?
  phrasing_ops: 1
  slug: duvo-ai-cases-ui-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: The Clarity Export API from Duvo Ai — 3 operation(s) for clarity export.
  name: Duvo Ai Clarity Export API
  phrasing_intents:
  - id: getClarityExport
    intent: Get a Clarity export run
    question: How do I check the status of a Clarity export I started?
  - id: listActiveClarityExports
    intent: List active Clarity exports
    question: Which Clarity export jobs are still queued or running for me?
  - id: startClarityExport
    intent: Export a Clarity process to Signavio
    question: How do I push a Clarity process into SAP Signavio?
  phrasing_ops: 3
  slug: duvo-ai-clarity-export-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: The Clarity Guest Interviews API from Duvo Ai — 1 operation(s) for clarity guest interviews.
  name: Duvo Ai Clarity Guest Interviews API
  phrasing_intents:
  - id: sendClarityInterviewInvites
    intent: Invite people to record a Clarity interview
    question: How do I email people to record an interview about a Clarity process?
  - id: listClarityInterviewInvites
    intent: List pending and accepted Clarity interview invites
    question: Which people have been invited to record an interview for a Clarity process?
  phrasing_ops: 2
  slug: duvo-ai-clarity-guest-interviews-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: The Clarity Process Invite Links API from Duvo Ai — 3 operation(s) for clarity process invite links.
  name: Duvo Ai Clarity Process Invite Links API
  phrasing_intents:
  - id: getClarityProcessInviteLink
    intent: Get the interview invite link for a process
    question: How do I get the active interview invite link for a Clarity process?
  - id: deleteClarityProcessInviteLink
    intent: Delete a Clarity interview invite link
    question: How do I revoke the interview invite link for a Clarity process?
  - id: getClarityProcessJoinInfo
    intent: Get info about a Clarity invite link
    question: What are the details of a Clarity interview invite link?
  - id: acceptClarityProcessJoin
    intent: Accept a Clarity invite link and join
    question: How do I accept a Clarity interview invite link and gain access?
  phrasing_ops: 4
  slug: duvo-ai-clarity-process-invite-links-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: The ClarityInterview API from Duvo Ai — 12 operation(s) for clarityinterview.
  name: Duvo Ai Clarity Interview API
  phrasing_intents:
  - id: listClarityLandscapeNodeInterviews
    intent: List interviews on a process folder
    question: Which Clarity interviews are linked to a process folder?
  - id: deleteClarityLandscapeNodeInterview
    intent: Delete an interview on a process folder
    question: How do I delete an interview attached to a process folder?
  - id: listClarityOrganizationInterviews
    intent: List an organization's Clarity interviews
    question: What Clarity interviews exist across my whole organization?
  - id: getClarityOrganizationInterview
    intent: Get an organization Clarity interview with transcript
    question: Can I load the transcript of one organization Clarity interview?
  - id: updateClarityOrganizationInterview
    intent: Rename an organization Clarity interview
    question: Can I rename an organization Clarity interview?
  - id: deleteClarityOrganizationInterview
    intent: Delete an organization Clarity interview
    question: How do I delete an organization-level Clarity interview?
  - id: inviteClarityOrganizationNotetaker
    intent: Invite the in-meeting notetaker bot to a meeting
    question: Can the in-meeting notetaker bot be invited to a live meeting?
  - id: finalizeClarityOrganizationInterview
    intent: Mark an in-progress organization interview as complete
    question: Can I mark an in-progress organization interview as complete without final media?
  phrasing_ops: 14
  slug: duvo-ai-clarityinterview-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: Invite people to a team — one at a time or in bulk, scoped to a Clarity process or the whole team — and manage the team's shareable invite link
  name: Duvo Ai Invites API
  phrasing_intents:
  - id: createTeamInvite
    intent: Invite someone to a team
    question: How do I invite a new person to my team?
  - id: listTeamInvites
    intent: List pending team invitations
    question: Who has been invited to my team but hasn't accepted yet?
  - id: deleteTeamInvite
    intent: Revoke a pending team invitation
    question: How do I cancel an invitation that hasn't been accepted yet?
  - id: updateTeamInvite
    intent: Change the role on a pending team invite
    question: Can I change a pending invite to a different team role?
  - id: sendTeamInviteEmail
    intent: Email a pending team invitation
    question: How do I send an invitation I created without emailing it?
  - id: bulkCreateTeamInvites
    intent: Invite many people to a team at once
    question: How do I invite a whole batch of people to my team in one request?
  - id: getTeamInviteLink
    intent: Get the team's shareable invite link
    question: What's the one link everyone can use to join my team?
  - id: createTeamInviteLink
    intent: Create or regenerate the team invite link
    question: How do I create a shareable link for anyone to join my team?
  phrasing_ops: 9
  slug: duvo-ai-invites-api
- baseURL: https://api.duvo.ai
  baseurl_source: declared
  description: List, read, dismiss, and clear the authenticated user's team notifications (the Notification Center in the Duvo UI)
  name: Duvo Ai Notifications API
  phrasing_intents:
  - id: getNotification
    intent: Get one notification
    question: How do I read a single notification by its id?
  - id: markNotificationRead
    intent: Mark a notification read
    question: How do I mark a notification as read?
  - id: dismissNotification
    intent: Dismiss an important notification
    question: How do I dismiss a connection broken notification?
  - id: listNotifications
    intent: List notifications for a team
    question: Which notifications does my team have?
  - id: deleteAllNotifications
    intent: Delete all notifications for a team
    question: How do I clear every notification from my team's feed?
  - id: getNotificationFeed
    intent: Get the notification feed
    question: What is on my team's notification feed right now?
  - id: getNotificationBatch
    intent: Get a notification batch
    question: How do I see the live-member counts of a notification batch?
  - id: markNotificationBatchRead
    intent: Mark a notification batch read
    question: How do I mark every unread member of a batch as read?
  phrasing_ops: 12
  slug: duvo-ai-notifications-api
artifact_total: 78
asyncapis:
- description: ''
  name: Duvo Ai Webhooks
  slug: duvo-ai-webhooks
collections:
- collection_type: open
  name: Duvo Public Agent Folders API
  slug: open-duvo-ai-agent-folders-api
- collection_type: open
  name: Duvo Public Agent Folders Agent Memory API
  slug: open-duvo-ai-agent-memory-api
- collection_type: open
  name: Duvo Public Agent Folders Agents API
  slug: open-duvo-ai-agents-api
- collection_type: open
  name: Duvo Public Agent Folders Case Triggers API
  slug: open-duvo-ai-case-triggers-api
- collection_type: open
  name: Duvo Public Agent Folders Cases API
  slug: open-duvo-ai-cases-api
- collection_type: open
  name: Duvo Public Agent Folders Clarity API
  slug: open-duvo-ai-clarity-api
- collection_type: open
  name: Duvo Public Agent Folders ClarityV2 API
  slug: open-duvo-ai-clarityv2-api
- collection_type: open
  name: Duvo Public Agent Folders Connections API
  slug: open-duvo-ai-connections-api
- collection_type: open
  name: Duvo Public Agent Folders Credentials API
  slug: open-duvo-ai-credentials-api
- collection_type: open
  name: Duvo Public Agent Folders Duvo Pulse API
  slug: open-duvo-ai-duvo-pulse-api
- collection_type: open
  name: Duvo Public Agent Folders Files API
  slug: open-duvo-ai-files-api
- collection_type: open
  name: Duvo Public Agent Folders Integrations API
  slug: open-duvo-ai-integrations-api
- collection_type: open
  name: Duvo Public Agent Folders MCP API
  slug: open-duvo-ai-mcp-api
- collection_type: open
  name: Duvo Public Agent Folders Organizations API
  slug: open-duvo-ai-organizations-api
- collection_type: open
  name: Duvo Public Agent Folders Plugins API
  slug: open-duvo-ai-plugins-api
- collection_type: open
  name: Duvo Public Agent Folders Queues API
  slug: open-duvo-ai-queues-api
- collection_type: open
  name: Duvo Public Agent Folders Revision Integrations API
  slug: open-duvo-ai-revision-integrations-api
- collection_type: open
  name: Duvo Public Agent Folders Revisions API
  slug: open-duvo-ai-revisions-api
- collection_type: open
  name: Duvo Public Agent Folders Runs API
  slug: open-duvo-ai-runs-api
- collection_type: open
  name: Duvo Public Agent Folders Sandboxes API
  slug: open-duvo-ai-sandboxes-api
- collection_type: open
  name: Duvo Public Agent Folders Schedules API
  slug: open-duvo-ai-schedules-api
- collection_type: open
  name: Duvo Public Agent Folders Secrets API
  slug: open-duvo-ai-secrets-api
- collection_type: open
  name: Duvo Public Agent Folders Skills API
  slug: open-duvo-ai-skills-api
- collection_type: open
  name: Duvo Public Agent Folders Suggestions API
  slug: open-duvo-ai-suggestions-api
- collection_type: open
  name: Duvo Public Agent Folders Team API
  slug: open-duvo-ai-team-api
- collection_type: open
  name: Duvo Public Agent Folders Triggers API
  slug: open-duvo-ai-triggers-api
common:
- group: build
  href: https://artifacts.apis.io/duvo-ai/cli/duvo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/duvo-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/duvo-ai/changelog/duvo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/duvo-ai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/duvo-ai/finops/duvo-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/duvo-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/rules/duvo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/duvo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/vocabulary/duvo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duvo-ai-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/duvo-ai/a2a/duvo-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/duvo-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/duvo-ai/hosts/duvo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duvo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/duvo-ai/integrations/duvo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/duvo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duvo-ai/vendors/duvo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duvo-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.duvo.ai/trust-center
- group: operate
  title: ''
  type: StatusPage
  url: https://status.duvo.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.duvo.ai/changelog
- group: commercial
  href: https://artifacts.apis.io/duvo-ai/plans/duvo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duvo-ai-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.duvo.ai/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/duvo-ai/capabilities/duvo-ai-capability-edges.yml
  title: Duvo Ai Business Capability Map
  type: CapabilityMap
  url: capabilities/duvo-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/duvo-ai/overlays/duvo-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/duvo-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/duvo-ai/agentic-access/duvo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duvo-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/duvo-ai/security/duvo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duvo-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/duvo-ai/authentication/duvo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duvo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duvo-ai/scopes/duvo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duvo-ai-scopes.yml
- group: build
  href: https://artifacts.apis.io/duvo-ai/packages/duvo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/duvo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/duvo-ai/packages/duvo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/duvo-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/duvo-ai/mcp/duvo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duvo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/duvo-ai/well-known/duvo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duvo-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/duvo-ai/llms/duvo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duvo-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/duvo-ai/conventions/duvo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duvo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/conventions/duvo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/duvo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/errors/duvo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duvo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/lifecycle/duvo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duvo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/conformance/duvo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duvo-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/data-model/duvo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duvo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/duvo-ai/asyncapi/duvo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/duvo-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/duvo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.duvo.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.duvo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://www.duvo.ai/api-reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.duvo.ai/getting-started.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duvoai
- group: company
  title: ''
  type: Blog
  url: https://www.duvo.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.duvo.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.duvo.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.duvo.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.duvo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.duvo.ai/privacy
- group: company
  title: ''
  type: Website
  url: https://www.duvo.ai
- group: commercial
  href: https://artifacts.apis.io/duvo-ai/terms/duvo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/duvo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/duvo-ai/privacy/duvo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duvo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duvo-ai/eligibility/duvo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/duvo-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/duvo-ai/data-license/duvo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/duvo-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duvoai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duvoai/elevenlabs-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duvoai/cua-mcp-server
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.duvo.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://duvo.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-08'
  detail: No OpenAPI spec is available at the provider's API host (api.duvo.ai) – attempts returned 404.
  evidence:
  - status: 404
    url: https://api.duvo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Duvo (taskcrew Inc.) is a process intelligence and automation platform that captures how work really happens, reveals improvement and transformation opportunities, and delivers reliable governed automation across existing enterprise systems. It builds evidence-backed process catalogues, role-specific training, improvement plans, transformation roadmaps, and SAP migration fact bases, then runs cross-system operational workflows — purchase orders, invoice matching, inventory exceptions, supplier onboarding, master data — through agents, queues, human approvals, files, webhooks, and browser automation. Duvo exposes a 213-operation workspace-scoped public API (api.duvo.ai), a hosted MCP server, an official CLI, agent skills, and a full agent-native discovery surface (.well-known agent + MCP cards, llms.txt). Backed by Northzone.
finops:
- has_sources: true
  method: derived
  name: Duvo Ai Finops
  primary_unit: subscription
  service_category: ''
  slug: duvo-ai-finops
  template: false
image: https://www.duvo.ai/logo/duvo-logo-icon.svg
json_schemas:
- name: AutomationConfigJsonValueInput
  property_count: 0
  slug: duvo-ai-automation-config-json-value-input
- name: AutomationConfigJsonValue
  property_count: 0
  slug: duvo-ai-automation-config-json-value
- name: AutomationPolicyJsonValue
  property_count: 0
  slug: duvo-ai-automation-policy-json-value
- name: CaseJsonDataValueInput
  property_count: 0
  slug: duvo-ai-case-json-data-value-input
layout: provider
mcp_servers:
- description: Remote MCP server at api.duvo.ai over streamable HTTP; 4 tools listed.
  name: Duvo MCP
  slug: duvo-mcp
modified: '2026-10-06'
name: Duvo Ai
nav: Providers
network: true
overview: 'Duvo Ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Agent Folders API, Agent Memory API, Agents API, and 32 more. Tagged areas include Company, Enterprise AI, Process Intelligence, Automation, and Agents.


  The Duvo Ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Duvo Ai''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 47 more developer resources.'
plans:
- name: Duvo Ai Plans Pricing
  plan_count: 6
  slug: duvo-ai-plans-pricing
- name: Duvo Ai Price Estimates
  plan_count: 0
  slug: duvo-ai-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Duvo Ai API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 10
  slug: duvo-ai-rules
scopes:
- name: Duvo Ai Scopes
  scope_count: 8
  slug: duvo-ai-scopes
  summary_line: 8 scopes
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 63.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.76
  coverage:
    artifact_dirs: 47
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 81.9
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/duvo-ai/duvo-ai-2026-07-25T212653.png
security:
- kind: authentication
  name: Duvo Ai Authentication
  slug: duvo-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Duvo Ai Domain Security
  slug: duvo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: explore-and-snapshot-a-duvo-clarity-process
  slug: duvo-ai-clarity-process
  url: https://artifacts.apis.io/duvo-ai/skills/duvo-ai-clarity-process.md
- name: create-and-work-a-duvo-queue-of-cases
  slug: duvo-ai-queue-cases
  url: https://artifacts.apis.io/duvo-ai/skills/duvo-ai-queue-cases.md
- name: start-and-monitor-a-duvo-run
  slug: duvo-ai-start-and-monitor-run
  url: https://artifacts.apis.io/duvo-ai/skills/duvo-ai-start-and-monitor-run.md
slug: duvo-ai
tags:
- Company
- Enterprise AI
- Process Intelligence
- Automation
- Agents
- SAP Migration
- ERP
- Transformation
- Approvals
- Audit
- MCP
website: https://www.duvo.ai
---
