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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 132
  human_in_the_loop: 1
  name: tessl.io Agentic Access
  operation_count: 257
  slug: tesslio-agentic-access
  summary_line: 257 operations · 132 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Admin-scoped API keys for support tooling.
  name: tessl.io Admin Keys API
  phrasing_intents:
  - id: getV1OrgsByOrgIdApiKeys
    intent: List admin API keys for an org
    question: Which admin API keys have been issued to my organization?
  - id: postV1OrgsByOrgIdApiKeys
    intent: Issue a new admin API key
    question: How do I issue a new admin API key for my organization?
  - id: deleteV1OrgsByOrgIdApiKeysByApiKeyId
    intent: Revoke an admin API key
    question: How do I revoke an admin API key my organization no longer needs?
  phrasing_ops: 3
  slug: tesslio-admin-keys-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Agent and hosted-execution log uploads.
  name: tessl.io Agent Logs API
  phrasing_intents:
  - id: postExperimentalAgentLogsPresignedUrl
    intent: Get a presigned URL for agent logs
    question: How do I upload an agent session log captured by the CLI?
  phrasing_ops: 1
  slug: tesslio-agent-logs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Workspace and organization API keys.
  name: tessl.io API Keys API
  phrasing_intents:
  - id: getExperimentalWorkspacesByWorkspaceIdApiKeys
    intent: List a workspace's API keys
    question: Which API keys exist for my workspace?
  - id: postExperimentalWorkspacesByWorkspaceIdApiKeys
    intent: Issue a workspace API key
    question: How do I issue a new API key for a workspace?
  - id: deleteExperimentalWorkspacesByWorkspaceIdApiKeysByApiKeyId
    intent: Revoke a workspace API key
    question: How do I revoke a workspace API key?
  phrasing_ops: 3
  slug: tesslio-api-keys-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Workspace badge generation.
  name: tessl.io Badges API
  phrasing_intents:
  - id: getV1BadgesByWorkspaceNameByTileName
    intent: Get a Shields.io badge for a tile
    question: How do I get a Shields.io-style badge for a tile in my workspace?
  phrasing_ops: 1
  slug: tesslio-badges-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Billing API from tessl.io — 4 operation(s) for billing.
  name: tessl.io Billing API
  phrasing_intents:
  - id: postV1OrgsByOrgIdBillingCheckoutSessions
    intent: Start a Team plan checkout
    question: How do I upgrade my organization to the Team plan?
  - id: getV1OrgsByOrgIdBillingSubscription
    intent: Get an organization's billing subscription
    question: What plan is my organization on and is it active?
  - id: patchV1OrgsByOrgIdBillingSubscription
    intent: Cancel a Team subscription at period end
    question: How do I downgrade my organization to the free plan at the end of the billing period?
  - id: getV1OrgsByOrgIdCredits
    intent: Get an organization's credit account
    question: How many credits does my organization have left this billing period?
  - id: postV1OrgsByOrgIdCredits
    intent: Start a credit bundle checkout
    question: How do I buy a credit bundle to top up my organization's credits?
  - id: getV1OrgsByOrgIdCreditsUsage
    intent: List an organization's credit usage
    question: Which billing events used my organization's credits?
  phrasing_ops: 6
  slug: tesslio-billing-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Sandbox and capacity-lease scheduling.
  name: tessl.io Capacity API
  phrasing_intents:
  - id: getExperimentalSandboxLease
    intent: List active sandbox leases (deprecated)
    question: How do I see the sandbox leases I have open?
  - id: deleteExperimentalSandboxLease
    intent: Delete all sandbox leases (deprecated)
    question: How do I tear down every sandbox lease at once?
  - id: postExperimentalSandboxLeaseRunningByWorkflowIdByActivityIdStop
    intent: Stop a sandbox lease by workflow and activity (deprecated)
    question: How do I stop the sandbox attached to a running lease?
  phrasing_ops: 3
  slug: tesslio-capacity-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints used by the Tessl CLI.
  name: tessl.io CLI API
  phrasing_intents:
  - id: getExperimentalCliEnv
    intent: Get the combined experimental CLI environment
    question: What LiteLLM API key, LLM gateway URL and telemetry credentials does the experimental CLI environment use?
  - id: getExperimentalCliEnvLlmKey
    intent: Issue a new unrestricted LiteLLM key
    question: How do I get a new unrestricted LiteLLM API key for the experimental CLI?
  - id: getExperimentalCliEnvConfig
    intent: Get the experimental CLI static config
    question: What LLM gateway base URL and telemetry credentials does the experimental CLI use?
  phrasing_ops: 3
  slug: tesslio-cli-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Context API from tessl.io — 3 operation(s) for context.
  name: tessl.io Context API
  phrasing_intents:
  - id: getExperimentalContextLineagesResolve
    intent: Resolve a context lineage by coordinates
    question: How do I resolve a context lineage from a source and path, not a slug?
  - id: getExperimentalContextLineages
    intent: List a source's context lineages
    question: Which live context lineages exist for a source?
  - id: getExperimentalContextLineagesByLineageId
    intent: Get a context lineage by id
    question: Can I fetch one context lineage by its id?
  phrasing_ops: 3
  slug: tesslio-context-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Curated tile lists and items.
  name: tessl.io Curated Lists API
  phrasing_intents:
  - id: getExperimentalCuratedListsBySlug
    intent: Get an experimental curated list
    question: How do I fetch an experimental curated list by its slug?
  phrasing_ops: 1
  slug: tesslio-curated-lists-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Environments API from tessl.io — 2 operation(s) for environments.
  name: tessl.io Environments API
  phrasing_intents:
  - id: postExperimentalEnvironments
    intent: Create an experimental environment
    question: How do I create an experimental environment for a workspace?
  - id: getExperimentalEnvironments
    intent: List experimental environments
    question: Which experimental environments do I have access to?
  - id: getExperimentalEnvironmentsById
    intent: Get an experimental environment
    question: Can I read the metadata of one experimental environment?
  - id: putExperimentalEnvironmentsById
    intent: Replace an experimental environment's value
    question: How do I rotate the sealed value of an experimental environment?
  - id: deleteExperimentalEnvironmentsById
    intent: Delete an experimental environment
    question: How do I delete an experimental environment?
  phrasing_ops: 5
  slug: tesslio-environments-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Eval runs, scenarios, and solution scoring.
  name: tessl.io Evals API
  phrasing_intents:
  - id: getV1TilesByWorkspaceNameByTileNameVersionsByVersionEvalSuite
    intent: Get a tile version's eval suite
    question: What scenarios and latest run status does a tile version have?
  - id: getExperimentalEvalRuns
    intent: List experimental eval runs
    question: Which eval runs have I run in my workspace?
  - id: getExperimentalEvalRunsById
    intent: Get an experimental eval run
    question: What scenarios, solutions and progress does an eval run have?
  - id: patchExperimentalEvalRunsById
    intent: Change an eval run's visibility
    question: Can I make an eval run private or public?
  - id: getExperimentalEvalRunsByIdDebug
    intent: Get debug metadata for an eval run
    question: Can I see Temporal workflow metadata and recipe-run metrics for an eval run?
  - id: getExperimentalEvalRunsByIdSolutionsBySolutionIdFiles
    intent: Stream an eval run solution's files
    question: Can I download the files a solution was built from?
  - id: postExperimentalEvalRunsV2
    intent: Create an eval run
    question: How do I run an eval on a set of scenarios and variants?
  - id: postExperimentalEvalRunsV2:check
    intent: Check an eval run before creating it
    question: Can I validate an eval run's agent and model selection without fixture data?
  phrasing_ops: 14
  slug: tesslio-evals-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Fix Runs API from tessl.io — 4 operation(s) for fix runs.
  name: tessl.io Fix Runs API
  phrasing_intents:
  - id: postExperimentalFixRuns
    intent: Start an experimental fix run
    question: How do I kick off an iterative improve→review fix run for my code?
  - id: getExperimentalFixRunsById
    intent: Get an experimental fix run
    question: What baseline and final review scores did my fix run achieve?
  - id: postExperimentalFixRunsByIdCancel
    intent: Cancel an experimental fix run
    question: How do I stop a fix run that's still running in a sandbox?
  - id: getExperimentalFixRunsByIdBundle
    intent: Download a fix run's applied bundle
    question: Where do I download the changes a fix run applied?
  phrasing_ops: 4
  slug: tesslio-fix-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Eval scenario generation runs.
  name: tessl.io Generation API
  phrasing_intents:
  - id: postExperimentalEvalScenariosGenerate
    intent: Start an eval scenario generation run
    question: How do I kick off an LLM-driven generation of eval scenarios for a commit?
  - id: getExperimentalGenerationRuns
    intent: List experimental eval scenario runs
    question: Which experimental eval scenario generation runs have I started?
  - id: getExperimentalGenerationRunsById
    intent: Get an experimental generation run (legacy)
    question: What's the status of an experimental generation run using the older v1 endpoint?
  - id: getExperimentalGenerationRunsByIdDownload
    intent: Download an experimental generation run (legacy)
    question: Can I download the scenarios from an experimental generation run with the older v1 endpoint?
  - id: getExperimentalGenerationRunsV2ById
    intent: Get an experimental generation run (v2)
    question: What scenarios were generated in an experimental generation run?
  - id: getExperimentalGenerationRunsV2ByIdDownload
    intent: Download an experimental generation run (v2)
    question: Where do I download the materialized scenarios from a v2 generation run?
  phrasing_ops: 6
  slug: tesslio-generation-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The InstallPolicy API from tessl.io — 2 operation(s) for installpolicy.
  name: tessl.io InstallPolicy API
  phrasing_intents:
  - id: postV1InstallPolicyEvaluate
    intent: Evaluate an install policy for plugin sources
    question: Should my users be allowed to install these plugins?
  - id: getV1OrgsByOrgIdInstallPolicy
    intent: Get an organization's install policy
    question: What install policy does my organization have?
  - id: putV1OrgsByOrgIdInstallPolicy
    intent: Set an organization's install policy
    question: How do I block certain plugins for my organization?
  - id: deleteV1OrgsByOrgIdInstallPolicy
    intent: Reset an organization's install policy
    question: How do I remove my organization's custom install policy?
  phrasing_ops: 4
  slug: tesslio-installpolicy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Third-party integrations (GitHub, GitLab, etc).
  name: tessl.io Integrations API
  phrasing_intents:
  - id: getExperimentalWorkspacesByWorkspaceIdIntegrations
    intent: List a workspace's SCM integrations
    question: Which GitHub, GitLab and Linear integrations are configured on my workspace?
  - id: deleteExperimentalWorkspacesByWorkspaceIdIntegrationsByIntegrationId
    intent: Remove an integration from a workspace
    question: How do I disconnect a GitHub or GitLab integration from my workspace?
  - id: patchExperimentalWorkspacesByWorkspaceIdIntegrationsByIntegrationId
    intent: Update a Linear integration's settings
    question: Can I change which repo a Linear integration points at?
  - id: getExperimentalWorkspacesByWorkspaceIdIntegrationsByIntegrationIdLinearMetadata
    intent: List Linear workflow states for an integration
    question: What workflow states exist in the Linear organization behind my integration?
  - id: postExperimentalWorkspacesByWorkspaceIdIntegrationsGithubApp
    intent: Complete a GitHub App OAuth handshake
    question: How do I finish the GitHub App installation for my workspace?
  - id: postExperimentalWorkspacesByWorkspaceIdIntegrationsGithubAppRequest
    intent: Request a GitHub App installation for a workspace
    question: How do I ask my organization admin to install the GitHub App on my workspace?
  - id: postExperimentalWorkspacesByWorkspaceIdIntegrationsGithubAppToken
    intent: Get a short-lived GitHub installation token
    question: Can I mint a temporary GitHub token for the Tessl Helper bot?
  - id: postExperimentalWorkspacesByWorkspaceIdIntegrationsGithubAppAgent
    intent: Complete the read-write Helper bot OAuth handshake
    question: How do I finish the OAuth handshake for the read-write Helper bot?
  phrasing_ops: 17
  slug: tesslio-integrations-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Launch Runs API from tessl.io — 4 operation(s) for launch runs.
  name: tessl.io Launch Runs API
  phrasing_intents:
  - id: postExperimentalLaunchRuns
    intent: Launch an experimental run of a skill
    question: Can I kick off a CloudLaunch workflow against a skill and repo in a workspace?
  - id: getExperimentalLaunchRuns
    intent: List experimental launch runs
    question: Which experimental launch runs have I run?
  - id: postExperimentalLaunchRunsByIdResume
    intent: Resume an experimental launch run
    question: Can I continue a completed experimental launch run from where it left off?
  - id: getExperimentalLaunchRunsById
    intent: Get an experimental launch run
    question: What progress has an experimental launch run made?
  - id: getExperimentalLaunchRunsByIdLogs
    intent: Get an experimental launch run's logs
    question: Where can I read the agent transcript of an experimental launch run?
  phrasing_ops: 5
  slug: tesslio-launch-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The LLM API from tessl.io — 2 operation(s) for llm.
  name: tessl.io LLM API
  phrasing_intents:
  - id: postV1LlmKeys
    intent: Create a LiteLLM key scoped to models
    question: How do I get a LiteLLM key that only calls specific models?
  - id: getV1LlmAvailable
    intent: List models I can scope a LiteLLM key to
    question: Which model names can I request a LiteLLM key for?
  phrasing_ops: 2
  slug: tesslio-llm-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The ManagedProjectPolicy API from tessl.io — 1 operation(s) for managedprojectpolicy.
  name: tessl.io ManagedProjectPolicy API
  phrasing_intents:
  - id: getV1WorkspacesByWorkspaceIdManagedProjectPolicy
    intent: Get a workspace's managed project policy
    question: What managed project policy is set on my workspace?
  - id: putV1WorkspacesByWorkspaceIdManagedProjectPolicy
    intent: Set a workspace's managed project policy
    question: How do I set a managed project policy on a workspace?
  - id: deleteV1WorkspacesByWorkspaceIdManagedProjectPolicy
    intent: Remove a workspace's managed project policy
    question: How do I clear the managed project policy from a workspace?
  phrasing_ops: 3
  slug: tesslio-managedprojectpolicy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The MCP API from tessl.io — 4 operation(s) for mcp.
  name: tessl.io MCP API
  phrasing_intents:
  - id: getExperimentalWorkspacesByWorkspaceIdMcpServers
    intent: List MCP servers in a workspace
    question: Which MCP servers are configured for my workspace?
  - id: postExperimentalWorkspacesByWorkspaceIdMcpServers
    intent: Register an MCP server for a workspace
    question: How do I register a new MCP server for my workspace?
  - id: deleteExperimentalWorkspacesByWorkspaceIdMcpServersByMcpName
    intent: Delete an MCP server from a workspace
    question: How do I remove an MCP server from my workspace?
  - id: postExperimentalWorkspacesByWorkspaceIdMcpServersByMcpNameReauth
    intent: Start a fresh MCP OAuth flow
    question: How do I re-authorize an existing MCP server?
  - id: postExperimentalWorkspacesByWorkspaceIdMcpServersByMcpNameCallback
    intent: Complete an MCP OAuth callback
    question: How do I exchange the authorization code for tokens after an MCP OAuth flow?
  phrasing_ops: 5
  slug: tesslio-mcp-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Organizations, members, and invitations.
  name: tessl.io Orgs API
  phrasing_intents:
  - id: getV1UsersByUserIdOrgs
    intent: List organizations a user belongs to
    question: Which organizations is a given user a member of?
  - id: getV1OrgsByOrgId
    intent: Get an organization
    question: How do I fetch an organization's details by its ID?
  - id: patchV1OrgsByOrgId
    intent: Rename an organization or toggle public tile publishing
    question: Can I rename an organization or turn off public tile publishing?
  - id: getV1OrgsByOrgIdInvitations
    intent: List pending invitations to an organization
    question: Who has been invited to an organization but hasn't accepted yet?
  - id: postV1OrgsByOrgIdInvitations
    intent: Invite a user to an organization
    question: How do I invite a person by email to an organization?
  - id: deleteV1OrgsByOrgIdInvitationsByInvitationId
    intent: Revoke an invitation to an organization
    question: How do I cancel an invitation I sent to an organization?
  - id: postV1OrgsByOrgIdInvitationsByInvitationIdResend
    intent: Resend an invitation to an organization
    question: Can I resend an invitation email to someone who never got it?
  - id: getV1OrgsByOrgIdMembers
    intent: List members of an organization
    question: Who are the members of a given organization?
  phrasing_ops: 14
  slug: tesslio-orgs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Policy API from tessl.io — 3 operation(s) for policy.
  name: tessl.io Policy API
  phrasing_intents:
  - id: postV1PolicyEvaluate
    intent: Evaluate policy decisions for a batch of requests
    question: How do I get policy decisions for a batch of requests in Tessl?
  - id: getV1PoliciesByTargetTypeByTargetId
    intent: Get a stored policy document for a target
    question: What policy sections are stored for a given target?
  - id: putV1PoliciesByTargetTypeByTargetId
    intent: Replace a target's policy sections
    question: How do I set policy sections on a target without touching the others?
  - id: deleteV1PoliciesByTargetTypeByTargetId
    intent: Delete a target's policy row
    question: How do I remove the policy row for a target?
  - id: getV1PoliciesByTargetTypeByTargetIdEffective
    intent: Get the effective policy for a target
    question: What is the effective policy for a target after merging org, workspace and project levels?
  phrasing_ops: 5
  slug: tesslio-policy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Workspace projects.
  name: tessl.io Projects API
  phrasing_intents:
  - id: getV1Projects
    intent: List projects
    question: Which projects exist in my workspace?
  - id: postV1Projects
    intent: Create a project
    question: How do I create a project bound to a source repository?
  - id: getV1ProjectsByProjectId
    intent: Get a project
    question: What are the details of one project?
  - id: patchV1ProjectsByProjectId
    intent: Rename or replace a project's source
    question: Can I rename a project?
  - id: deleteV1ProjectsByProjectId
    intent: Delete a project
    question: How do I delete a project?
  - id: postV1ProjectsValidate
    intent: Validate a project source binding
    question: Does a given source locator point to an existing project?
  phrasing_ops: 6
  slug: tesslio-projects-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The PublishPolicy API from tessl.io — 1 operation(s) for publishpolicy.
  name: tessl.io PublishPolicy API
  phrasing_intents:
  - id: getExperimentalOrgsByOrgIdPublishPolicy
    intent: Get an organization's publish policy
    question: What publish policy does my organization currently have?
  - id: putExperimentalOrgsByOrgIdPublishPolicy
    intent: Set an organization's publish policy
    question: How do I change the publish policy for an organization?
  - id: deleteExperimentalOrgsByOrgIdPublishPolicy
    intent: Reset an organization's publish policy to default
    question: How do I remove an org's custom publish policy?
  phrasing_ops: 3
  slug: tesslio-publishpolicy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Source-control repository helpers.
  name: tessl.io Repos API
  phrasing_intents:
  - id: getExperimentalReposByOrgNameByRepoNameCommits
    intent: List a repo's commits via the workspace
    question: How do I see the commit history of a repository in my workspace?
  phrasing_ops: 1
  slug: tesslio-repos-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Review Runs API from tessl.io — 3 operation(s) for review runs.
  name: tessl.io Review Runs API
  phrasing_intents:
  - id: postExperimentalReviewRuns
    intent: Start an experimental review run
    question: How do I kick off a new experimental review run?
  - id: getExperimentalReviewRuns
    intent: List experimental review runs
    question: Which experimental review runs have been run in a workspace?
  - id: getExperimentalReviewRunsById
    intent: Get an experimental review run
    question: What progress has an experimental review run made?
  - id: postExperimentalReviewRunsByIdRetry
    intent: Retry a failed experimental review run
    question: How do I retry a failed experimental review run?
  phrasing_ops: 4
  slug: tesslio-review-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Reviews API from tessl.io — 3 operation(s) for reviews.
  name: tessl.io Reviews API
  phrasing_intents:
  - id: getExperimentalReviews
    intent: List experimental review runs
    question: What failed review runs are still in progress across quality and security?
  - id: getExperimentalReviewsById
    intent: Get an experimental review run
    question: How do I look up a failed review run by its ID?
  - id: postExperimentalReviewsByIdRetry
    intent: Retry a failed experimental review run
    question: How do I retry a review run that failed?
  phrasing_ops: 3
  slug: tesslio-reviews-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 0
  description: Search across tiles, skills, and repos.
  name: tessl.io Search API
  phrasing_intents:
  - id: getExperimentalSearch
    intent: Search tiles, skills and repos
    question: How do I search tiles, skills and repos together with a keyword?
  - id: getExperimentalSearchGithub
    intent: Search GitHub repos (deprecated)
    question: Is the GitHub repo search still supported?
  - id: getExperimentalSearchRepos
    intent: Search public repos on a provider
    question: How do I search public repositories on GitHub or GitLab?
  phrasing_ops: 3
  slug: tesslio-search-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Security Review Runs API from tessl.io — 2 operation(s) for security review runs.
  name: tessl.io Security Review Runs API
  phrasing_intents:
  - id: postExperimentalSecurityReviewRuns
    intent: Start an experimental security review run
    question: How do I kick off a security review on my code with the experimental security review runs endpoint?
  - id: getExperimentalSecurityReviewRunsById
    intent: Get an experimental security review run
    question: How do I check the status of an experimental security review run?
  phrasing_ops: 2
  slug: tesslio-security-review-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The SkillInventory API from tessl.io — 24 operation(s) for skillinventory.
  name: tessl.io SkillInventory API
  phrasing_intents:
  - id: getV1WorkspacesByWorkspaceNameOrIDSkillInventories
    intent: List a workspace's skill inventories
    question: Which skill inventories has my workspace claimed?
  - id: postV1WorkspacesByWorkspaceNameOrIDSkillInventories
    intent: Create a skill inventory for a workspace
    question: How do I bootstrap a skill inventory for my connected SCM provider?
  - id: getV1WorkspacesByWorkspaceNameOrIDSkillInventoriesById
    intent: Get a workspace skill inventory
    question: What is the header row of one skill inventory in my workspace?
  - id: deleteV1WorkspacesByWorkspaceNameOrIDSkillInventoriesById
    intent: Delete a workspace skill inventory
    question: Can I delete a skill inventory from my workspace?
  - id: getV1WorkspacesByWorkspaceNameOrIDSkillInventoriesByIdGithubAppStatus
    intent: Check a skill inventory's GitHub App status
    question: Is the GitHub App installed on my skill inventory's organization?
  - id: getV1WorkspacesByWorkspaceNameOrIDSkillInventoriesByIdImportStatus
    intent: Check a workspace inventory's scan progress
    question: How far along is the most recent scan of my skill inventory?
  - id: getV1WorkspacesByWorkspaceNameOrIDSkillInventoriesSourcePreview
    intent: Preview a workspace's SCM source
    question: Before creating a skill inventory, what does my connected SCM source look like?
  - id: getV1WorkspacesByWorkspaceNameOrIDSkillInventoriesSourceRepos
    intent: List repos a workspace's SCM source can see
    question: Which repositories can my workspace's SCM connection see?
  phrasing_ops: 29
  slug: tesslio-skillinventory-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 0
  description: Skill discovery, reviews, and security checks.
  name: tessl.io Skills API
  phrasing_intents:
  - id: getV1TilesByWorkspaceNameByTileNameVersionsByVersionSkillReviews
    intent: Get skill reviews for a tile version
    question: What does each skill in a tile version score on the LLM skill review?
  - id: getV1TilesByWorkspaceNameByTileNameVersionsByVersionSkillSecurityReviews
    intent: Get security reviews for a tile version
    question: Which skills in a tile version have security findings?
  - id: getExperimentalImplementTicketSchemaSchemaJson
    intent: Get the implement-ticket schema
    question: What input schema does an implement-ticket skill need?
  - id: postExperimentalWorkspacesByWorkspaceIdSkillsWorkspace
    intent: Index SKILL.md files from a GitHub repo
    question: How do I index the skills in a GitHub repo into a workspace?
  - id: postExperimentalSkillsAnalyse
    intent: Scan a repo for SKILL.md files
    question: Can I scan a public GitHub repo for SKILL.md files and get a summary?
  - id: getExperimentalSkills
    intent: List standalone skills
    question: Which standalone skills are indexed in Tessl?
  - id: postExperimentalSkills
    intent: Index a standalone skill from a source URL
    question: How do I index a standalone skill from a GitHub URL?
  - id: getExperimentalSkillsById
    intent: Fetch a standalone skill by id
    question: Can I fetch a standalone skill by its id along with the SKILL.md body?
  phrasing_ops: 16
  slug: tesslio-skills-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Tasks API from tessl.io — 8 operation(s) for tasks.
  name: tessl.io Tasks API
  phrasing_intents:
  - id: postExperimentalTasks
    intent: Create or get an experimental task
    question: How do I create an experimental task that starts running right away?
  - id: getExperimentalTasks
    intent: List experimental tasks in a workspace
    question: Which experimental tasks exist in my workspace?
  - id: getExperimentalTasksByLink
    intent: Find an experimental task by link
    question: How do I find an experimental task from a link value?
  - id: getExperimentalTasksById
    intent: Get an experimental task and its run
    question: What is the current run and pending input count of an experimental task?
  - id: getExperimentalTasksByIdEvents
    intent: List events for an experimental task
    question: What events have happened on an experimental task?
  - id: postExperimentalTasksByIdEvents
    intent: Send a client event to an experimental task
    question: How do I send a user input event to an experimental task?
  - id: postExperimentalTasksByIdInputs
    intent: Submit user input to an experimental task
    question: How do I give a user's answer to an experimental task?
  - id: getExperimentalTasksByIdRuns
    intent: List a task's runs
    question: What runs has an experimental task had?
  phrasing_ops: 10
  slug: tesslio-tasks-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 1
  description: Tile catalog, versions, and metadata.
  name: tessl.io Tiles API
  phrasing_intents:
  - id: getV1Tiles
    intent: List tiles in the catalog
    question: What tiles are published in the Tessl catalog?
  - id: postV1Tiles
    intent: Publish a new tile version
    question: How do I publish a new version of a tile to the registry?
  - id: postV1TilesMatch
    intent: Match package URLs to tiles
    question: Which tiles describe a given package URL?
  - id: getV1TilesByWorkspaceNameByTileName
    intent: Get a tile's latest version
    question: What is the latest version of a tile in my workspace?
  - id: patchV1TilesByWorkspaceNameByTileName
    intent: Update a tile's visibility or featured status
    question: How do I make a tile private or unfeature it?
  - id: deleteV1TilesByWorkspaceNameByTileName
    intent: Delete a tile and all its versions
    question: How do I delete a tile I no longer need?
  - id: getV1TilesByWorkspaceNameByTileNameStats
    intent: Get install and skill-activation stats for a tile
    question: How many installs and skill activations has a tile had?
  - id: getV1TilesByWorkspaceNameByTileNameVersions
    intent: List a tile's versions
    question: Which versions of a tile exist?
  phrasing_ops: 18
  slug: tesslio-tiles-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: User accounts and identity.
  name: tessl.io Users API
  phrasing_intents:
  - id: getV1Users
    intent: List users
    question: How do I find a user by username?
  - id: postV1Users
    intent: Create the authenticated user
    question: How does the authenticated user record get created from their auth claims?
  - id: getV1UsersMe
    intent: Get my user profile
    question: What profile and feature flags does the signed-in user have?
  - id: getV1UsersMeInvitations
    intent: List my pending invitations
    question: Which organization invitations are waiting for me to accept?
  - id: postV1UsersMeInvitationsByInvitationIdAccept
    intent: Accept a pending invitation
    question: How do I join an organization through a pending invitation?
  - id: postV1UsersMeDefaultOrg
    intent: Provision a personal org
    question: How do I get a personal organization during signup?
  - id: patchV1UsersByUserId
    intent: Update my user profile
    question: How do I change my username or name?
  - id: getV1UsersByUserIdOrName
    intent: Look up a user by id or username
    question: How do I look up a user by their id or username?
  phrasing_ops: 10
  slug: tesslio-users-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Background workflow executions and repository workflow configs.
  name: tessl.io Workflows API
  phrasing_intents:
  - id: postV1Uploads
    intent: Get a presigned URL to upload a file
    question: How do I upload a file to a workspace so it can be encrypted?
  phrasing_ops: 1
  slug: tesslio-workflows-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 1
  description: Workspaces and workspace membership.
  name: tessl.io Workspaces API
  phrasing_intents:
  - id: getV1Workspaces
    intent: List workspaces
    question: Which workspaces do I belong to?
  - id: postV1Workspaces
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: getV1WorkspacesByWorkspaceIdOrName
    intent: Get a workspace by id or name
    question: How do I look up a workspace by its name?
  - id: patchV1WorkspacesByWorkspaceId
    intent: Update a workspace
    question: How do I rename a workspace?
  - id: deleteV1WorkspacesByWorkspaceId
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: getV1WorkspacesByWorkspaceIdOnboarding
    intent: Get a workspace's onboarding checklist
    question: Is my workspace's onboarding checklist done?
  - id: getV1WorkspacesByWorkspaceIdMembers
    intent: List a workspace's members
    question: Who are the members of a workspace?
  - id: postV1WorkspacesByWorkspaceIdMembers
    intent: Add a member to a workspace
    question: How do I add a user to a workspace?
  phrasing_ops: 43
  slug: tesslio-workspaces-api
artifact_total: 79
collections:
- collection_type: open
  name: Tessl Admin Keys API
  slug: open-tesslio-admin-keys-api
- collection_type: open
  name: Tessl Admin Keys Agent Logs API
  slug: open-tesslio-agent-logs-api
- collection_type: open
  name: Tessl Admin Keys API Keys API
  slug: open-tesslio-api-keys-api
- collection_type: open
  name: Tessl Admin Keys Badges API
  slug: open-tesslio-badges-api
- collection_type: open
  name: Tessl Admin Keys Billing API
  slug: open-tesslio-billing-api
- collection_type: open
  name: Tessl Admin Keys Capacity API
  slug: open-tesslio-capacity-api
- collection_type: open
  name: Tessl Admin Keys CLI API
  slug: open-tesslio-cli-api
- collection_type: open
  name: Tessl Admin Keys Context API
  slug: open-tesslio-context-api
- collection_type: open
  name: Tessl Admin Keys Curated Lists API
  slug: open-tesslio-curated-lists-api
- collection_type: open
  name: Tessl Admin Keys Environments API
  slug: open-tesslio-environments-api
- collection_type: open
  name: Tessl Admin Keys Evals API
  slug: open-tesslio-evals-api
- collection_type: open
  name: Tessl Admin Keys Fix Runs API
  slug: open-tesslio-fix-runs-api
- collection_type: open
  name: Tessl Admin Keys Generation API
  slug: open-tesslio-generation-api
- collection_type: open
  name: Tessl Admin Keys InstallPolicy API
  slug: open-tesslio-installpolicy-api
- collection_type: open
  name: Tessl Admin Keys Integrations API
  slug: open-tesslio-integrations-api
- collection_type: open
  name: Tessl Admin Keys Launch Runs API
  slug: open-tesslio-launch-runs-api
- collection_type: open
  name: Tessl Admin Keys LLM API
  slug: open-tesslio-llm-api
- collection_type: open
  name: Tessl Admin Keys ManagedProjectPolicy API
  slug: open-tesslio-managedprojectpolicy-api
- collection_type: open
  name: Tessl Admin Keys MCP API
  slug: open-tesslio-mcp-api
- collection_type: open
  name: Tessl Admin Keys Orgs API
  slug: open-tesslio-orgs-api
- collection_type: open
  name: Tessl Admin Keys Policy API
  slug: open-tesslio-policy-api
- collection_type: open
  name: Tessl Admin Keys Projects API
  slug: open-tesslio-projects-api
- collection_type: open
  name: Tessl Admin Keys PublishPolicy API
  slug: open-tesslio-publishpolicy-api
- collection_type: open
  name: Tessl Admin Keys Repos API
  slug: open-tesslio-repos-api
- collection_type: open
  name: Tessl Admin Keys Search API
  slug: open-tesslio-search-api
- collection_type: open
  name: Tessl Admin Keys SkillInventory API
  slug: open-tesslio-skillinventory-api
- collection_type: open
  name: Tessl Admin Keys Skills API
  slug: open-tesslio-skills-api
- collection_type: open
  name: Tessl Admin Keys Tasks API
  slug: open-tesslio-tasks-api
- collection_type: open
  name: Tessl Admin Keys Tiles API
  slug: open-tesslio-tiles-api
- collection_type: open
  name: Tessl Admin Keys Users API
  slug: open-tesslio-users-api
- collection_type: open
  name: Tessl Admin Keys Workflows API
  slug: open-tesslio-workflows-api
- collection_type: open
  name: Tessl Admin Keys Workspaces API
  slug: open-tesslio-workspaces-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tessl.io/blog/feed
- group: commercial
  href: https://artifacts.apis.io/tesslio/plans/tesslio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tesslio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tesslio/capabilities/tesslio-capability-edges.yml
  title: tessl.io Business Capability Map
  type: CapabilityMap
  url: capabilities/tesslio-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/tesslio/openapi/_original/tesslio-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/tesslio-openapi-original.json
- group: other
  href: https://artifacts.apis.io/tesslio/overlays/tesslio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tesslio-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tesslio/authentication/tesslio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tesslio-authentication.yml
- group: design
  href: https://artifacts.apis.io/tesslio/conventions/tesslio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tesslio-conventions.yml
- group: design
  href: https://artifacts.apis.io/tesslio/errors/tesslio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tesslio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tesslio/data-model/tesslio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tesslio-data-model.yml
- group: design
  href: https://artifacts.apis.io/tesslio/conformance/tesslio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesslio-conformance.yml
- group: design
  href: https://artifacts.apis.io/tesslio/lifecycle/tesslio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tesslio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tessl.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tessl.io/changelog
- group: operate
  href: https://artifacts.apis.io/tesslio/changelog/tesslio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tesslio-changelog.yml
- group: build
  href: https://artifacts.apis.io/tesslio/cli/tesslio-cli.yml
  title: ''
  type: CLI
  url: cli/tesslio-cli.yml
- group: build
  href: https://artifacts.apis.io/tesslio/packages/tesslio-packages.yml
  title: ''
  type: Packages
  url: packages/tesslio-packages.yml
- group: build
  href: https://artifacts.apis.io/tesslio/packages/tesslio-packages.yml
  title: ''
  type: SDKs
  url: packages/tesslio-packages.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/mcp/tesslio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tesslio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/agentic-access/tesslio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tesslio-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/well-known/tesslio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesslio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tesslio/well-known/tesslio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tesslio-security.txt
- group: auth
  href: https://artifacts.apis.io/tesslio/security/tesslio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tesslio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tessl.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/tesslio/security/tesslio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesslio-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tessl.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tessl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tessl.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.tessl.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tessl.io/introduction-to-tessl/set-up-tessl
- group: agent
  href: https://artifacts.apis.io/tesslio/llms/tesslio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesslio-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://docs.tessl.io/support/faqs
- group: company
  title: ''
  type: Blog
  url: https://tessl.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tesslio
- group: commercial
  title: ''
  type: Pricing
  url: https://tessl.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tessl.io
- group: start
  title: ''
  type: Registry
  url: https://tessl.io/registry
- group: company
  title: ''
  type: Website
  url: https://tessl.io
- group: other
  href: https://artifacts.apis.io/tesslio/compliance/tesslio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tesslio-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesslio/skill-eval-model-benchmark
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesslio/agent-browser-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesslio/tessl-carnival
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesslio/product-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesslio/good-oss-citizen
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesslio/tessl-eval-demo
created: '2026-07-17'
description: Tessl is an agent-enablement platform for spec-driven and agentic software development. It provides a registry of versioned "tiles"/plugins (10,000+ library docs) and 3,000+ searchable Agent Skills, a CLI for authoring, linting, reviewing, and publishing skills and plugins, server-side quality reviews and Snyk-powered security scanning, eval/scenario tooling to prove a skill changes agent behavior, org/workspace governance with install policies, and a first-party Model Context Protocol (MCP) server plus a workspace MCP gateway so AI coding agents can discover and install the right context. Backed by Index Ventures. The public REST API (api.tessl.io) exposes 225 operations across tiles, skills, workspaces, orgs, projects, evals, and integrations.
finops:
- has_sources: true
  method: derived
  name: tessl.io Finops
  primary_unit: subscription
  service_category: ''
  slug: tesslio-finops
  template: false
image: https://cdn.sanity.io/images/ojuglg5y/production/fa12cfb35dd51f280b764adf7122a6c0f7911e12-2400x1260.png?w=1200&fit=max&auto=format
layout: provider
mcp_servers:
- description: ''
  name: tessl.io MCP Server
  slug: tesslio-mcp-yml
modified: '2026-10-06'
name: tessl.io
nav: Providers
network: true
overview: 'tessl.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Admin Keys API, Agent Logs API, API Keys API, and 32 more. Tagged areas include Company, Artificial Intelligence, Agent Enablement, Agentic Development, and Developer Tools.


  The tessl.io catalog on APIs.io includes 1 Spectral governance ruleset.


  tessl.io''s developer surface includes authentication, changelog, CLI, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: tessl.io Plans Pricing
  plan_count: 3
  slug: tesslio-plans-pricing
- name: tessl.io Price Estimates
  plan_count: 0
  slug: tesslio-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: tessl.io API Rules
  rule_count: 44
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 13
  slug: tesslio-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 52.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 45.2
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/tesslio/tesslio-2026-08-17T082329.png
security:
- kind: authentication
  name: tessl.io Authentication
  slug: tesslio-authentication
  summary_line: http-bearer/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: tessl.io Domain Security
  slug: tesslio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: tessl.io Vulnerability Disclosure
  slug: tesslio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: tessl.io Trust Center
  slug: tesslio-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Search and install plugins from the Tessl registry
  slug: tesslio-manage-registry-plugins
  url: https://artifacts.apis.io/tesslio/skills/tesslio-manage-registry-plugins.md
- name: Author and publish a Tessl skill
  slug: tesslio-publish-a-skill
  url: https://artifacts.apis.io/tesslio/skills/tesslio-publish-a-skill.md
slug: tesslio
tags:
- Company
- Artificial Intelligence
- Agent Enablement
- Agentic Development
- Developer Tools
- Skills Registry
- MCP
- Spec-Driven Development
- Code Review
- CLI
website: https://tessl.io
---
