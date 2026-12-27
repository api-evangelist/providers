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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 0
  name: Braintrust Agentic Access
  operation_count: 226
  slug: braintrust-agentic-access
  summary_line: 226 operations · 101 acting
api_count: 2
apis:
- description: Primary Braintrust API covering core endpoints.
  name: Braintrust Main API
  slug: braintrust-main-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The AiSecrets API from Braintrust — 2 operation(s) for aisecrets.
  name: Braintrust AiSecrets API
  phrasing_intents:
  - id: postAiSecret
    intent: Create an AI secret
    question: Can I create a new AI secret without overwriting an existing one?
  - id: putAiSecret
    intent: Create or replace an AI secret
    question: How do I overwrite an existing AI secret with a new value?
  - id: deleteAiSecret
    intent: Delete an AI secret by name
    question: How do I delete an AI secret by its name?
  - id: getAiSecret
    intent: List AI secrets
    question: Which AI secrets are stored in my organization?
  - id: getAiSecretId
    intent: Get an AI secret by id
    question: How do I fetch an AI secret when I only have its id?
  - id: patchAiSecretId
    intent: Partially update an AI secret
    question: Can I change just the metadata on an AI secret without touching the secret value?
  - id: deleteAiSecretId
    intent: Delete an AI secret by its id
    question: How do I permanently delete an AI secret when I have its id?
  phrasing_ops: 7
  slug: braintrust-aisecrets-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The CORS API from Braintrust — 65 operation(s) for cors.
  name: Braintrust CORS API
  phrasing_intents:
  - id: optionsProject
    intent: Enable CORS for the project endpoint
    question: How do I enable CORS for the project endpoint?
  - id: optionsProjectId
    intent: Enable CORS for a project
    question: How do I allow cross-origin requests for one project?
  - id: optionsProjectLogsIdInsert
    intent: Enable CORS for inserting into project logs
    question: How do I allow cross-origin requests when inserting into project logs?
  - id: optionsProjectLogsIdFetch
    intent: Enable CORS for fetching project logs
    question: How do I allow cross-origin requests when fetching project logs?
  - id: optionsProjectLogsIdFeedback
    intent: Enable CORS for project logs feedback
    question: How do I allow cross-origin requests for project logs feedback?
  - id: optionsExperiment
    intent: Enable CORS for the experiment endpoint
    question: How do I enable CORS for the experiment endpoint?
  - id: optionsExperimentId
    intent: Enable CORS for an experiment
    question: How do I allow cross-origin requests for one experiment?
  - id: optionsExperimentIdInsert
    intent: Enable CORS for inserting into an experiment
    question: How do I allow cross-origin requests when inserting into an experiment?
  phrasing_ops: 65
  slug: braintrust-cors-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The CrossObject API from Braintrust — 1 operation(s) for crossobject.
  name: Braintrust CrossObject API
  phrasing_intents:
  - id: postCrossObjectInsert
    intent: Insert events and feedback across object types
    question: How do I insert feedback into an experiment?
  phrasing_ops: 1
  slug: braintrust-crossobject-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Datasets API from Braintrust — 6 operation(s) for datasets.
  name: Braintrust Datasets API
  phrasing_intents:
  - id: postDataset
    intent: Create a dataset
    question: How do I create a new dataset to store my evaluation data?
  - id: getDataset
    intent: List datasets
    question: Which datasets exist in my Braintrust project?
  - id: getDatasetId
    intent: Get a dataset
    question: How do I look up a dataset by its ID?
  - id: patchDatasetId
    intent: Rename or retag a dataset
    question: Can I rename an existing dataset?
  - id: deleteDatasetId
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: postDatasetIdInsert
    intent: Insert events into a dataset
    question: How do I add new evaluation events to a dataset?
  - id: postDatasetIdFetch
    intent: Fetch events from a dataset (POST)
    question: How do I fetch a dataset's events with a POST request and a cursor?
  - id: getDatasetIdFetch
    intent: Fetch events from a dataset (GET)
    question: Can I fetch a dataset's events using a GET request with query parameters?
  phrasing_ops: 10
  slug: braintrust-datasets-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The DatasetSnapshots API from Braintrust — 2 operation(s) for datasetsnapshots.
  name: Braintrust DatasetSnapshots API
  phrasing_intents:
  - id: postDatasetSnapshot
    intent: Create a dataset snapshot
    question: How do I take a snapshot of a dataset at a brainstore version?
  - id: putDatasetSnapshot
    intent: Replace a dataset snapshot
    question: How do I overwrite an existing dataset snapshot?
  - id: getDatasetSnapshot
    intent: List dataset snapshots
    question: Which snapshots exist for a dataset?
  - id: getDatasetSnapshotId
    intent: Get a dataset snapshot
    question: How do I look up one dataset snapshot by id?
  - id: patchDatasetSnapshotId
    intent: Rename or redescribe a dataset snapshot
    question: Can I rename an existing dataset snapshot?
  - id: deleteDatasetSnapshotId
    intent: Delete a dataset snapshot
    question: How do I delete a dataset snapshot?
  phrasing_ops: 6
  slug: braintrust-datasetsnapshots-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Environments API from Braintrust — 2 operation(s) for environments.
  name: Braintrust Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments
    question: Which environments exist in my organization?
  - id: createEnvironment
    intent: Create an environment
    question: How do I create a new environment?
  - id: getEnvironment
    intent: Get an environment
    question: What are the details of one environment?
  - id: updateEnvironment
    intent: Rename or relabel an environment
    question: Can I rename an existing environment?
  - id: deleteEnvironment
    intent: Delete an environment
    question: How do I delete an environment?
  phrasing_ops: 5
  slug: braintrust-environments-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Evals API from Braintrust — 1 operation(s) for evals.
  name: Braintrust Evals API
  phrasing_intents:
  - id: evalLaunch
    intent: Launch an evaluation
    question: How do I run an evaluation of my model on a dataset?
  phrasing_ops: 1
  slug: braintrust-evals-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Experiments API from Braintrust — 6 operation(s) for experiments.
  name: Braintrust Experiments API
  phrasing_intents:
  - id: postExperiment
    intent: Create an experiment
    question: How do I create a new experiment in a project?
  - id: getExperiment
    intent: List experiments
    question: Which experiments have I run in a project?
  - id: getExperimentId
    intent: Get an experiment
    question: What are the details of one experiment?
  - id: patchExperimentId
    intent: Update an experiment
    question: Can I rename an experiment or change its description?
  - id: deleteExperimentId
    intent: Delete an experiment
    question: How do I delete an experiment?
  - id: postExperimentIdInsert
    intent: Insert events into an experiment
    question: How do I add new events to an experiment?
  - id: postExperimentIdFetch
    intent: Fetch an experiment's events (POST)
    question: How do I fetch an experiment's events with a POST body?
  - id: getExperimentIdFetch
    intent: Fetch an experiment's events (GET)
    question: Can I fetch an experiment's events using a GET request with query parameters?
  phrasing_ops: 10
  slug: braintrust-experiments-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Functions API from Braintrust — 3 operation(s) for functions.
  name: Braintrust Functions API
  phrasing_intents:
  - id: postFunction
    intent: Create a function without replacing
    question: How do I create a new function in a project?
  - id: putFunction
    intent: Replace a function's definition
    question: How do I overwrite a function's definition in a project?
  - id: getFunction
    intent: List functions in a project
    question: Which functions are defined in my Braintrust project?
  - id: getFunctionId
    intent: Get a function by id
    question: How do I fetch one function's definition by its id?
  - id: patchFunctionId
    intent: Partially update a function
    question: How do I rename a function or change its description?
  - id: deleteFunctionId
    intent: Delete a function
    question: How do I delete a function from a project?
  - id: postFunctionIdInvoke
    intent: Invoke a function
    question: How do I call a function with an input?
  phrasing_ops: 7
  slug: braintrust-functions-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Groups API from Braintrust — 2 operation(s) for groups.
  name: Braintrust Groups API
  phrasing_intents:
  - id: postGroup
    intent: Create a group
    question: How do I create a new group without replacing an existing one?
  - id: putGroup
    intent: Create or replace a group
    question: How do I create a group that replaces an existing one with the same name?
  - id: getGroup
    intent: List user groups
    question: Which user groups exist in my organization?
  - id: getGroupId
    intent: Get a group
    question: Who are the members of a particular group?
  - id: patchGroupId
    intent: Update a group's members
    question: How do I add users to an existing group?
  - id: deleteGroupId
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 6
  slug: braintrust-groups-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Logs API from Braintrust — 3 operation(s) for logs.
  name: Braintrust Logs API
  phrasing_intents:
  - id: postProjectLogsIdInsert
    intent: Insert events into a project's logs
    question: How do I log events into a Braintrust project?
  - id: postProjectLogsIdFetch
    intent: Fetch project logs via POST
    question: How do I fetch a project's logs with a cursor in the request body?
  - id: getProjectLogsIdFetch
    intent: Fetch project logs via GET
    question: Can I fetch a project's logs using query parameters in the URL?
  - id: postProjectLogsIdFeedback
    intent: Log feedback on project logs events
    question: How do I record feedback on events logged in a project?
  phrasing_ops: 4
  slug: braintrust-logs-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Organizations API from Braintrust — 3 operation(s) for organizations.
  name: Braintrust Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: List organizations
    question: Which organizations exist in Braintrust?
  - id: getOrganizationId
    intent: Get an organization
    question: How do I look up one organization by its id?
  - id: patchOrganizationId
    intent: Update an organization's settings
    question: Can I change an organization's name or API URL?
  - id: patchOrganizationMembers
    intent: Invite or remove users from an organization
    question: How do I invite new users to an organization?
  phrasing_ops: 4
  slug: braintrust-organizations-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Other API from Braintrust — 1 operation(s) for other.
  name: Braintrust Other API
  phrasing_intents:
  - id: getIndex
    intent: Say hello to the Braintrust API
    question: What does the Braintrust API return when I call it with no auth?
  phrasing_ops: 1
  slug: braintrust-other-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The ProjectAutomations API from Braintrust — 2 operation(s) for projectautomations.
  name: Braintrust ProjectAutomations API
  phrasing_intents:
  - id: postProjectAutomation
    intent: Create a project automation
    question: How do I set up a new automation rule in a Braintrust project?
  - id: putProjectAutomation
    intent: Create or replace a project automation
    question: How do I create an automation that replaces an existing one with the same name?
  - id: getProjectAutomation
    intent: List project automations
    question: Which automations are set up in my project?
  - id: getProjectAutomationId
    intent: Get a project automation
    question: How do I view one project automation's configuration?
  - id: patchProjectAutomationId
    intent: Update a project automation
    question: How do I change an existing automation's config?
  - id: deleteProjectAutomationId
    intent: Delete a project automation
    question: How do I remove an automation from a project?
  phrasing_ops: 6
  slug: braintrust-projectautomations-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Projects API from Braintrust — 2 operation(s) for projects.
  name: Braintrust Projects API
  phrasing_intents:
  - id: postProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: List projects
    question: Which projects exist in my organization?
  - id: getProjectId
    intent: Get a project
    question: How do I look up a project by its id?
  - id: patchProjectId
    intent: Update a project's settings
    question: How do I rename an existing project?
  - id: deleteProjectId
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: braintrust-projects-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The ProjectScores API from Braintrust — 2 operation(s) for projectscores.
  name: Braintrust ProjectScores API
  phrasing_intents:
  - id: postProjectScore
    intent: Create a project score without overwriting
    question: Can I create a project score only if it doesn't already exist?
  - id: putProjectScore
    intent: Create or replace a project score
    question: How do I create a new project score for a project?
  - id: getProjectScore
    intent: List project scores
    question: What project scores have been configured in a project?
  - id: getProjectScoreId
    intent: Get a project score
    question: How do I look up one project score by its id?
  - id: patchProjectScoreId
    intent: Partially update a project score
    question: Can I change just the description of an existing project score?
  - id: deleteProjectScoreId
    intent: Delete a project score
    question: How do I delete a project score from a project?
  phrasing_ops: 6
  slug: braintrust-projectscores-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Prompts API from Braintrust — 2 operation(s) for prompts.
  name: Braintrust Prompts API
  phrasing_intents:
  - id: postPrompt
    intent: Create a prompt without overwriting
    question: How do I add a new prompt to a project without replacing an existing one?
  - id: putPrompt
    intent: Create or replace a prompt
    question: How do I overwrite a prompt's definition in a project?
  - id: getPrompt
    intent: List prompts
    question: Which prompts exist in my project?
  - id: getPromptId
    intent: Get a prompt by ID
    question: How do I fetch a prompt object by its ID?
  - id: patchPromptId
    intent: Partially update a prompt
    question: How do I rename a prompt without replacing it?
  - id: deletePromptId
    intent: Delete a prompt
    question: How do I delete a prompt object?
  phrasing_ops: 6
  slug: braintrust-prompts-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Proxy API from Braintrust — 6 operation(s) for proxy.
  name: Braintrust Proxy API
  phrasing_intents:
  - id: proxychatCompletions
    intent: Proxy a chat completion to a model
    question: How do I send a chat completion request through Braintrust and have it cached?
  - id: proxycompletions
    intent: Proxy a text completion to a model
    question: Can I proxy a plain text completion request to a model and cache it?
  - id: proxyauto
    intent: Auto-proxy to chat or completions
    question: Can the proxy pick between chat and completions for me automatically?
  - id: proxyembeddings
    intent: Proxy an embeddings request
    question: How do I get embeddings for a prompt through the proxy?
  - id: proxycredentials
    intent: Create a temporary credential for the proxy
    question: Can I get a temporary credential to access the proxy for a limited time?
  - id: proxy{path+}
    intent: Proxy any OpenAI request
    question: What happens to OpenAI requests that don't match the proxy paths?
  phrasing_ops: 6
  slug: braintrust-proxy-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Roles API from Braintrust — 2 operation(s) for roles.
  name: Braintrust Roles API
  phrasing_intents:
  - id: postRole
    intent: Create a role for a team
    question: How do I define a new role like Data Engineer or Reviewer for my Braintrust team?
  - id: putRole
    intent: Create or replace a role
    question: How do I create a role with a given set of permissions?
  - id: getRole
    intent: List roles
    question: Which roles exist in my organization?
  - id: getRoleId
    intent: Get a role
    question: How do I look up a role by its ID?
  - id: patchRoleId
    intent: Update a role's permissions
    question: How do I add permissions to an existing role?
  - id: deleteRoleId
    intent: Delete a role
    question: How do I delete a role?
  phrasing_ops: 6
  slug: braintrust-roles-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The SpanIframes API from Braintrust — 2 operation(s) for spaniframes.
  name: Braintrust SpanIframes API
  phrasing_intents:
  - id: postSpanIframe
    intent: Create a span iframe without replacing
    question: Can I create a span iframe only if one with that name doesn't exist?
  - id: putSpanIframe
    intent: Create or replace a span iframe
    question: How do I create an iframe link to embed my spans?
  - id: getSpanIframe
    intent: List embeddable span iframes
    question: Which iframe links have I created to embed my spans?
  - id: getSpanIframeId
    intent: Get a span iframe
    question: How do I look up one span iframe by its id?
  - id: patchSpanIframeId
    intent: Update a span iframe
    question: Can I change the URL of an existing span iframe?
  - id: deleteSpanIframeId
    intent: Delete a span iframe
    question: How do I remove an iframe link to my spans?
  phrasing_ops: 6
  slug: braintrust-spaniframes-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Users API from Braintrust — 2 operation(s) for users.
  name: Braintrust Users API
  phrasing_intents:
  - id: getUser
    intent: List users
    question: Who are the users in my organization?
  - id: getUserId
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: braintrust-users-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Views API from Braintrust — 2 operation(s) for views.
  name: Braintrust Views API
  phrasing_intents:
  - id: postView
    intent: Create a view without overwriting
    question: Can I create a view only if no view with that name already exists?
  - id: putView
    intent: Create or replace a view
    question: How do I overwrite an existing view with the same name?
  - id: getView
    intent: List views on an object
    question: Which saved views exist for a particular object?
  - id: getViewId
    intent: Get a view by id
    question: How do I fetch one view by its id?
  - id: patchViewId
    intent: Partially update a view
    question: Can I rename an existing view?
  - id: deleteViewId
    intent: Delete a view
    question: How do I delete a saved view?
  phrasing_ops: 6
  slug: braintrust-views-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Acls API from Braintrust — 4 operation(s) for acls.
  name: Braintrust Acls API
  phrasing_intents:
  - id: postAcl
    intent: Create an ACL on an object
    question: How do I grant a user permission on a project?
  - id: deleteAcl
    intent: Delete an ACL on an object
    question: How do I revoke a user's access to a project?
  - id: getAcl
    intent: List ACLs on an object
    question: Who has access to a particular project or dataset?
  - id: getAclId
    intent: Get an ACL by ID
    question: What permissions does a specific ACL grant?
  - id: deleteAclId
    intent: Delete an ACL by ID
    question: How do I remove a single ACL entry by its ID?
  - id: aclBatchUpdate
    intent: Add or remove access controls in bulk
    question: How do I grant a list of users access to a dataset in one call?
  - id: aclListOrg
    intent: List all ACLs in an organization
    question: Which ACLs exist across my whole organization?
  phrasing_ops: 7
  slug: braintrust-acls-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Agents API from Braintrust — 2 operation(s) for agents.
  name: Braintrust Agents API
  phrasing_intents:
  - id: postAgent
    intent: Create an agent without overwriting
    question: Can I create an agent only if no agent with that name already exists?
  - id: putAgent
    intent: Create or replace an agent
    question: How do I overwrite an existing agent with a new definition?
  - id: getAgent
    intent: List agents
    question: Which agents exist in my Braintrust project?
  - id: getAgentId
    intent: Get an agent
    question: How do I fetch one agent by its id?
  - id: patchAgentId
    intent: Partially update an agent
    question: Can I rename an existing agent or change its description?
  - id: deleteAgentId
    intent: Delete an agent
    question: How do I delete an agent I no longer use?
  phrasing_ops: 6
  slug: braintrust-agents-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The OrgAutomations API from Braintrust — 2 operation(s) for orgautomations.
  name: Braintrust Org Automations API
  phrasing_intents:
  - id: postOrgAutomation
    intent: Create an org automation
    question: How do I add a new organization automation without replacing one that already exists?
  - id: putOrgAutomation
    intent: Create or replace an org automation
    question: How do I create an organization automation that replaces an existing one with the same name?
  - id: getOrgAutomation
    intent: List organization automations
    question: Which project automations are set up in my organization?
  - id: getOrgAutomationId
    intent: Get an org automation
    question: How do I look up one organization automation by its ID?
  - id: patchOrgAutomationId
    intent: Update an org automation
    question: How do I change the description of an existing org automation?
  - id: deleteOrgAutomationId
    intent: Delete an org automation
    question: How do I delete an organization automation?
  phrasing_ops: 6
  slug: braintrust-orgautomations-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The ProjectGroups API from Braintrust — 2 operation(s) for projectgroups.
  name: Braintrust Project Groups API
  phrasing_intents:
  - id: postProjectGroup
    intent: Create a project group
    question: How do I create a new project group?
  - id: putProjectGroup
    intent: Create or replace a project group
    question: How do I create a project group with a description?
  - id: getProjectGroup
    intent: List project groups
    question: Which projects belong to a given project group?
  - id: getProjectGroupId
    intent: Get a project group
    question: How do I look up a project group by its ID?
  - id: patchProjectGroupId
    intent: Add or remove projects in a project group
    question: How do I add projects to an existing project group?
  - id: deleteProjectGroupId
    intent: Delete a project group
    question: How do I delete a project group?
  phrasing_ops: 6
  slug: braintrust-projectgroups-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The CustomColumns API from Braintrust, for customcolumns.
  name: Braintrust Custom Columns API
  slug: braintrust-customcolumns-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Ingest keys API from Braintrust, for ingest keys.
  name: Braintrust Ingest keys API
  slug: braintrust-ingest-keys-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The API Keys API from Braintrust — 2 operation(s) for api keys.
  name: Braintrust API Keys API
  phrasing_intents:
  - id: getApiKey
    intent: List API keys
    question: Which API keys have been issued in my organization?
  - id: getApiKeyId
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: deleteApiKeyId
    intent: Delete an API key
    question: How do I revoke an API key?
  phrasing_ops: 3
  slug: braintrust-api-keys-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Env Vars API from Braintrust — 2 operation(s) for env vars.
  name: Braintrust Env Vars API
  phrasing_intents:
  - id: postEnvVar
    intent: Create an environment variable
    question: How do I add a new environment variable to an object?
  - id: putEnvVar
    intent: Create or replace an environment variable
    question: How do I set an environment variable on an object, overwriting any existing one?
  - id: getEnvVar
    intent: List environment variables
    question: Which environment variables are stored for my AI agents?
  - id: getEnvVarId
    intent: Get an environment variable
    question: How do I read one environment variable by id?
  - id: patchEnvVarId
    intent: Partially update an environment variable
    question: How do I change just the value of an existing environment variable?
  - id: deleteEnvVarId
    intent: Delete an environment variable
    question: How do I delete an environment variable?
  phrasing_ops: 6
  slug: braintrust-env-vars-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The MCP Servers API from Braintrust — 2 operation(s) for mcp servers.
  name: Braintrust MCP Servers API
  phrasing_intents:
  - id: postMcpServer
    intent: Create an MCP server
    question: How do I add a new MCP server so my agents can connect to it?
  - id: putMcpServer
    intent: Create or replace an MCP server
    question: How do I register an MCP server endpoint for my project?
  - id: getMcpServer
    intent: List MCP servers
    question: How do I see all the MCP servers I have set up in Braintrust?
  - id: getMcpServerId
    intent: Get an MCP server
    question: How do I look up one MCP server by its ID?
  - id: patchMcpServerId
    intent: Update an MCP server
    question: Can I change the URL of an existing MCP server?
  - id: deleteMcpServerId
    intent: Delete an MCP server
    question: Can I delete an MCP server I no longer use?
  phrasing_ops: 6
  slug: braintrust-mcp-servers-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Project Tags API from Braintrust — 2 operation(s) for project tags.
  name: Braintrust Project Tags API
  phrasing_intents:
  - id: postProjectTag
    intent: Create a project tag
    question: Can I create a new tag on a project?
  - id: putProjectTag
    intent: Replace a project tag
    question: How do I overwrite a project tag with a new name?
  - id: getProjectTag
    intent: List project tags
    question: Which tags are set on my projects?
  - id: getProjectTagId
    intent: Get a project tag
    question: How do I look up one project tag by id?
  - id: patchProjectTagId
    intent: Rename or recolor a project tag
    question: Can I change the name of an existing project tag?
  - id: deleteProjectTagId
    intent: Delete a project tag
    question: How do I remove a tag from a project?
  phrasing_ops: 6
  slug: braintrust-project-tags-api
- baseURL: https://api.braintrust.dev
  baseurl_source: declared
  description: The Service Tokens API from Braintrust — 2 operation(s) for service tokens.
  name: Braintrust Service Tokens API
  phrasing_intents:
  - id: deleteServiceToken
    intent: Revoke a service token
    question: How do I revoke a service token?
  - id: getServiceToken
    intent: List service tokens
    question: Which service tokens exist in my organization?
  - id: getServiceTokenId
    intent: Get a service token
    question: What are the details of one service token?
  - id: deleteServiceTokenId
    intent: Permanently remove a service token
    question: What happens when I permanently remove a service token I no longer need?
  phrasing_ops: 4
  slug: braintrust-service-tokens-api
artifact_total: 165
collections:
- collection_type: open
  name: Braintrust Acls API
  slug: open-braintrust-acls-api
- collection_type: open
  name: Braintrust Acls AiSecrets API
  slug: open-braintrust-aisecrets-api
- collection_type: open
  name: Braintrust Acls ApiKeys API
  slug: open-braintrust-apikeys-api
- collection_type: open
  name: Braintrust Acls CORS API
  slug: open-braintrust-cors-api
- collection_type: open
  name: Braintrust Acls CrossObject API
  slug: open-braintrust-crossobject-api
- collection_type: open
  name: Braintrust Acls Datasets API
  slug: open-braintrust-datasets-api
- collection_type: open
  name: Braintrust Acls DatasetSnapshots API
  slug: open-braintrust-datasetsnapshots-api
- collection_type: open
  name: Braintrust Acls Environments API
  slug: open-braintrust-environments-api
- collection_type: open
  name: Braintrust Acls EnvVars API
  slug: open-braintrust-envvars-api
- collection_type: open
  name: Braintrust Acls Evals API
  slug: open-braintrust-evals-api
- collection_type: open
  name: Braintrust Acls Experiments API
  slug: open-braintrust-experiments-api
- collection_type: open
  name: Braintrust Acls Functions API
  slug: open-braintrust-functions-api
- collection_type: open
  name: Braintrust Acls Groups API
  slug: open-braintrust-groups-api
- collection_type: open
  name: Braintrust Acls Logs API
  slug: open-braintrust-logs-api
- collection_type: open
  name: Braintrust Acls McpServers API
  slug: open-braintrust-mcpservers-api
- collection_type: open
  name: Braintrust Acls Organizations API
  slug: open-braintrust-organizations-api
- collection_type: open
  name: Braintrust Acls Other API
  slug: open-braintrust-other-api
- collection_type: open
  name: Braintrust Acls ProjectAutomations API
  slug: open-braintrust-projectautomations-api
- collection_type: open
  name: Braintrust Acls Projects API
  slug: open-braintrust-projects-api
- collection_type: open
  name: Braintrust Acls ProjectScores API
  slug: open-braintrust-projectscores-api
- collection_type: open
  name: Braintrust Acls ProjectTags API
  slug: open-braintrust-projecttags-api
- collection_type: open
  name: Braintrust Acls Prompts API
  slug: open-braintrust-prompts-api
- collection_type: open
  name: Braintrust Acls Proxy API
  slug: open-braintrust-proxy-api
- collection_type: open
  name: Braintrust Acls Roles API
  slug: open-braintrust-roles-api
- collection_type: open
  name: Braintrust Acls ServiceTokens API
  slug: open-braintrust-servicetokens-api
- collection_type: open
  name: Braintrust Acls SpanIframes API
  slug: open-braintrust-spaniframes-api
- collection_type: open
  name: Braintrust Acls Users API
  slug: open-braintrust-users-api
- collection_type: open
  name: Braintrust Acls Views API
  slug: open-braintrust-views-api
- collection_type: open
  name: Braintrust API
  slug: open-braintrust
common:
- group: operate
  title: ''
  type: Support
  url: https://support.braintrust.dev/
- group: design
  href: https://artifacts.apis.io/braintrust/rules/braintrust-rules.yml
  title: ''
  type: Spectral
  url: rules/braintrust-rules.yml
- group: design
  href: https://artifacts.apis.io/braintrust/json-ld/braintrust-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/braintrust-context.jsonld
- group: design
  href: https://artifacts.apis.io/braintrust/vocabulary/braintrust-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/braintrust-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/braintrust/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/braintrust/data-model/braintrust-data-model.yml
  title: ''
  type: DataModel
  url: data-model/braintrust-data-model.yml
- group: design
  href: https://artifacts.apis.io/braintrust/errors/braintrust-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/braintrust-problem-types.yml
- group: design
  href: https://artifacts.apis.io/braintrust/conformance/braintrust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/braintrust-conformance.yml
- group: other
  href: https://artifacts.apis.io/braintrust/overlays/braintrust-acls-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/braintrust-acls-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/braintrust/llms/braintrust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braintrust-llms.txt
- group: other
  href: https://artifacts.apis.io/braintrust/a2a/braintrust-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/braintrust-a2a.yml
- group: agent
  href: https://artifacts.apis.io/braintrust/mcp/braintrust-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/braintrust-mcp.yml
- group: agent
  href: https://artifacts.apis.io/braintrust/well-known/braintrust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braintrust-well-known.yml
- group: other
  href: https://artifacts.apis.io/braintrust/hosts/braintrust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/braintrust-hosts.yml
- group: build
  href: https://artifacts.apis.io/braintrust/integrations/braintrust-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/braintrust-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/braintrust/vendors/braintrust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/braintrust-vendors.yml
- group: build
  href: https://artifacts.apis.io/braintrust/packages/braintrust-packages.yml
  title: ''
  type: Packages
  url: packages/braintrust-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.braintrust.dev/
- group: start
  title: ''
  type: Sandbox
  url: https://www.braintrust.dev/playground
- group: start
  title: ''
  type: Login
  url: https://www.braintrust.dev/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.braintrust.dev/sdks/typescript/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.braintrust.dev`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.braintrust.dev/reference
- group: operate
  href: https://artifacts.apis.io/braintrust/rate-limits/braintrust-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/braintrust-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/braintrust/finops/braintrust-finops.yml
  title: ''
  type: FinOps
  url: finops/braintrust-finops.yml
- group: commercial
  href: https://artifacts.apis.io/braintrust/plans/braintrust-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/braintrust-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/braintrust/capabilities/braintrust-capability-edges.yml
  title: Braintrust Business Capability Map
  type: CapabilityMap
  url: capabilities/braintrust-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/braintrustdata/autoevals/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/braintrustdata/autoevals/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/braintrustdata/autoevals/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/braintrust/agentic-access/braintrust-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/braintrust-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/braintrust/security/braintrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braintrust-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/braintrust/authentication/braintrust-authentication.yml
  title: ''
  type: Authentication
  url: authentication/braintrust-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.braintrust.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.braintrust.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://www.braintrust.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/braintrustdata
- group: commercial
  title: ''
  type: Pricing
  url: https://www.braintrust.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.braintrust.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.braintrust.dev/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.braintrust.dev/changelog
- group: commercial
  href: https://artifacts.apis.io/braintrust/terms/braintrust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/braintrust-terms-of-service.yml
created: '2026-05-23'
description: Braintrust is an enterprise-grade AI observability and evaluation platform for teams building LLM applications. It provides experiment tracking, dataset management, production tracing, prompt versioning, online and offline scoring, and human review workflows. Customers include AI-native startups and large enterprises that need to compare models, iterate on prompts, catch regressions, and leverage real user data to continuously improve their AI features. Braintrust offers a SaaS platform, plus self-hosted deployments in AWS, GCP, and Azure, and monetizes through usage-based pricing tied to spans and seats.
finops:
- has_sources: true
  method: derived
  name: Braintrust Finops
  primary_unit: platform fee
  service_category: ''
  slug: braintrust-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/braintrust.png
json_schemas:
- name: AclBatchUpdateRequest
  property_count: 2
  slug: braintrust-acl-batch-update-request
- name: AclBatchUpdateResponse
  property_count: 2
  slug: braintrust-acl-batch-update-response
- name: AclItem
  property_count: 7
  slug: braintrust-acl-item
- name: Acl
  property_count: 10
  slug: braintrust-acl
- name: Agent
  property_count: 9
  slug: braintrust-agent
- name: AISecret
  property_count: 10
  slug: braintrust-aisecret
- name: ApiKey
  property_count: 9
  slug: braintrust-api-key
- name: CreateAgent
  property_count: 4
  slug: braintrust-create-agent
- name: CreateAISecret
  property_count: 5
  slug: braintrust-create-aisecret
- name: CreateCustomColumn
  property_count: 6
  slug: braintrust-create-custom-column
- name: CreateDataset
  property_count: 5
  slug: braintrust-create-dataset
- name: CreateDatasetSnapshot
  property_count: 4
  slug: braintrust-create-dataset-snapshot
- name: CreateEnvironment
  property_count: 4
  slug: braintrust-create-environment
- name: CreateExperiment
  property_count: 14
  slug: braintrust-create-experiment
- name: CreateFunction
  property_count: 10
  slug: braintrust-create-function
- name: CreateGroup
  property_count: 5
  slug: braintrust-create-group
- name: CreateMCPServer
  property_count: 4
  slug: braintrust-create-mcpserver
- name: CreateOrgAutomation
  property_count: 4
  slug: braintrust-create-org-automation
- name: CreateProjectAutomation
  property_count: 4
  slug: braintrust-create-project-automation
- name: CreateProjectGroup
  property_count: 3
  slug: braintrust-create-project-group
- name: CreateProject
  property_count: 3
  slug: braintrust-create-project
- name: CreateProjectScore
  property_count: 6
  slug: braintrust-create-project-score
- name: CreateProjectTag
  property_count: 4
  slug: braintrust-create-project-tag
- name: CreatePrompt
  property_count: 7
  slug: braintrust-create-prompt
- name: CreateRole
  property_count: 5
  slug: braintrust-create-role
- name: CreateSpanIFrame
  property_count: 5
  slug: braintrust-create-span-iframe
- name: CrossObjectInsertRequest
  property_count: 3
  slug: braintrust-cross-object-insert-request
- name: CrossObjectInsertResponse
  property_count: 3
  slug: braintrust-cross-object-insert-response
- name: CustomColumn
  property_count: 8
  slug: braintrust-custom-column
- name: Dataset
  property_count: 10
  slug: braintrust-dataset
- name: DatasetSnapshot
  property_count: 6
  slug: braintrust-dataset-snapshot
- name: DeleteAISecret
  property_count: 2
  slug: braintrust-delete-aisecret
- name: DeleteServiceToken
  property_count: 1
  slug: braintrust-delete-service-token
- name: EnvVar
  property_count: 12
  slug: braintrust-env-var
- name: Environment
  property_count: 7
  slug: braintrust-environment
- name: Experiment
  property_count: 18
  slug: braintrust-experiment
- name: FeedbackProjectLogsEventRequest
  property_count: 1
  slug: braintrust-feedback-project-logs-event-request
- name: FeedbackResponseSchema
  property_count: 1
  slug: braintrust-feedback-response-schema
- name: FetchDatasetEventsResponse
  property_count: 2
  slug: braintrust-fetch-dataset-events-response
- name: FetchEventsRequest
  property_count: 5
  slug: braintrust-fetch-events-request
- name: FetchExperimentEventsResponse
  property_count: 2
  slug: braintrust-fetch-experiment-events-response
- name: FetchProjectLogsEventsResponse
  property_count: 2
  slug: braintrust-fetch-project-logs-events-response
- name: Function
  property_count: 16
  slug: braintrust-function
- name: Group
  property_count: 9
  slug: braintrust-group
- name: IngestKey
  property_count: 6
  slug: braintrust-ingest-key
- name: InsertEventsResponse
  property_count: 1
  slug: braintrust-insert-events-response
- name: InsertProjectLogsEventRequest
  property_count: 1
  slug: braintrust-insert-project-logs-event-request
- name: InvokeApi
  property_count: 12
  slug: braintrust-invoke-api
- name: MCPServer
  property_count: 8
  slug: braintrust-mcpserver
- name: OrgAutomation
  property_count: 7
  slug: braintrust-org-automation
- name: Organization
  property_count: 9
  slug: braintrust-organization
- name: PatchAgent
  property_count: 3
  slug: braintrust-patch-agent
- name: PatchAISecret
  property_count: 4
  slug: braintrust-patch-aisecret
- name: PatchCustomColumn
  property_count: 2
  slug: braintrust-patch-custom-column
- name: PatchDataset
  property_count: 4
  slug: braintrust-patch-dataset
- name: PatchDatasetSnapshot
  property_count: 2
  slug: braintrust-patch-dataset-snapshot
- name: PatchEnvironment
  property_count: 3
  slug: braintrust-patch-environment
- name: PatchExperiment
  property_count: 12
  slug: braintrust-patch-experiment
- name: PatchFunction
  property_count: 5
  slug: braintrust-patch-function
- name: PatchGroup
  property_count: 6
  slug: braintrust-patch-group
- name: PatchMCPServer
  property_count: 3
  slug: braintrust-patch-mcpserver
- name: PatchOrgAutomation
  property_count: 3
  slug: braintrust-patch-org-automation
- name: PatchOrganizationMembersOutput
  property_count: 4
  slug: braintrust-patch-organization-members-output
- name: PatchOrganizationMembers
  property_count: 4
  slug: braintrust-patch-organization-members
- name: PatchOrganization
  property_count: 7
  slug: braintrust-patch-organization
- name: PatchProjectAutomation
  property_count: 3
  slug: braintrust-patch-project-automation
- name: PatchProjectGroup
  property_count: 4
  slug: braintrust-patch-project-group
- name: PatchProject
  property_count: 4
  slug: braintrust-patch-project
- name: PatchProjectScore
  property_count: 5
  slug: braintrust-patch-project-score
- name: PatchProjectTag
  property_count: 3
  slug: braintrust-patch-project-tag
- name: PatchPrompt
  property_count: 5
  slug: braintrust-patch-prompt
- name: PatchRole
  property_count: 6
  slug: braintrust-patch-role
- name: PatchSpanIFrame
  property_count: 4
  slug: braintrust-patch-span-iframe
- name: ProjectAutomation
  property_count: 8
  slug: braintrust-project-automation
- name: ProjectGroup
  property_count: 8
  slug: braintrust-project-group
- name: Project
  property_count: 8
  slug: braintrust-project
- name: ProjectScore
  property_count: 10
  slug: braintrust-project-score
- name: ProjectTag
  property_count: 8
  slug: braintrust-project-tag
- name: Prompt
  property_count: 13
  slug: braintrust-prompt
- name: Role
  property_count: 9
  slug: braintrust-role
- name: RunEval
  property_count: 24
  slug: braintrust-run-eval
- name: ServiceToken
  property_count: 8
  slug: braintrust-service-token
- name: SpanIFrame
  property_count: 9
  slug: braintrust-span-iframe
- name: SummarizeDatasetResponse
  property_count: 5
  slug: braintrust-summarize-dataset-response
- name: SummarizeExperimentResponse
  property_count: 7
  slug: braintrust-summarize-experiment-response
- name: User
  property_count: 6
  slug: braintrust-user
- name: View
  property_count: 10
  slug: braintrust-view
jsonld:
- class_count: 120
  name: Braintrust Context
  property_count: 234
  slug: braintrust-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.braintrust.dev over HTTP.
  name: Braintrust MCP Server
  slug: braintrust
modified: '2026-05-23'
name: Braintrust
nav: Providers
network: true
overview: 'Braintrust publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including AiSecrets API, CORS API, CrossObject API, and 31 more. Tagged areas include Artificial Intelligence, LLM, Observability, Evaluation, and Experiments.


  The Braintrust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Braintrust''s developer surface includes support, sandbox, getting-started guide, API reference, authentication, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: Braintrust Plans Pricing
  plan_count: 3
  slug: braintrust-plans-pricing
- name: Braintrust Price Estimates
  plan_count: 0
  slug: braintrust-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: Braintrust Rate Limits
  slug: braintrust-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Braintrust API Rules
  rule_count: 66
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 17
  slug: braintrust-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: base
      contribution: -1.9
      facet: open_source
      score: 47.9
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.9
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 85.3
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 47.9
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.9
      total: 33
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/braintrust/braintrust-2026-06-20T173630.png
security:
- kind: authentication
  name: Braintrust Authentication
  slug: braintrust-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Braintrust Domain Security
  slug: braintrust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: braintrust-create-and-invoke-function
  slug: braintrust-create-and-invoke-function
  url: https://artifacts.apis.io/braintrust/skills/braintrust-create-and-invoke-function.md
- name: braintrust-create-project
  slug: braintrust-create-project
  url: https://artifacts.apis.io/braintrust/skills/braintrust-create-project.md
- name: braintrust-dataset-create-and-populate
  slug: braintrust-dataset-create-and-populate
  url: https://artifacts.apis.io/braintrust/skills/braintrust-dataset-create-and-populate.md
- name: braintrust-insert-and-fetch-logs
  slug: braintrust-insert-and-fetch-logs
  url: https://artifacts.apis.io/braintrust/skills/braintrust-insert-and-fetch-logs.md
- name: braintrust-service-token-management
  slug: braintrust-service-token-management
  url: https://artifacts.apis.io/braintrust/skills/braintrust-service-token-management.md
slug: braintrust
tags:
- Artificial Intelligence
- LLM
- Observability
- Evaluation
- Experiments
- Datasets
- Prompts
- Tracing
- Monitoring
- Scoring
- AI Engineering
- Generative AI
website: https://www.braintrust.dev
---
