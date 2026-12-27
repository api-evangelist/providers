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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 6
  name: Anaconda Agentic Access
  operation_count: 235
  slug: anaconda-agentic-access
  summary_line: 235 operations · 95 acting · 6 human-in-the-loop
api_count: 5
apis:
- description: The public REST API behind anaconda.org — the community package repository that serves conda and PyPI artifacts. Exposes user/organization profiles, packages, releases, files, labels and channels, and
  name: Anaconda.org Repository API
  slug: anaconda-org-api
- description: Anaconda's Model Context Protocol surface for AI coding agents. `anaconda-mcp` is a unified local gateway that composes conda-aware MCP servers, giving Claude Desktop, Claude Code, Cursor, VS Code, Op
  name: Anaconda MCP
  slug: mcp
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: User account actions
  name: Anaconda Account API
  phrasing_intents:
  - id: repo.endpoints.system.history
    intent: Get the full system event history
    question: Can I see every system event that has ever happened?
  - id: repo.endpoints.account.register
    intent: Register a new user account
    question: How do I create a new user account for someone?
  - id: repo.endpoints.account.register_confirm
    intent: Confirm a new user registration
    question: How do I confirm a new user's registration after they click the email link?
  - id: repo.endpoints.account.unregister
    intent: Request to unregister a user account
    question: How do I remove my own Anaconda account?
  - id: repo.endpoints.account.unregister_confirm
    intent: Confirm unregistering a user account
    question: How do I finish removing my account after confirming the email?
  - id: repo.endpoints.account.get_account
    intent: Get the logged-in user's account details
    question: What account details are stored for the user I'm logged in as?
  - id: repo.endpoints.account.edit_account
    intent: Change the logged-in user's default channel
    question: How do I change which channel a logged-in user gets by default?
  - id: repo.endpoints.account.delete
    intent: Delete the logged-in user's account
    question: How do I delete my own Anaconda account?
  phrasing_ops: 19
  slug: anaconda-account-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The AI Navigator API API from Anaconda — 1 operation(s) for ai navigator api.
  name: Anaconda AI Navigator API
  phrasing_intents:
  - id: getApi
    intent: Get application information
    question: What application information does the AI Navigator API return?
  phrasing_ops: 1
  slug: anaconda-ai-navigator-api-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: Artifact endpoints - search, retrieve, mirror
  name: Anaconda Artifacts API
  phrasing_intents:
  - id: repo.endpoints.artifacts.search_artifacts
    intent: Search all artifacts in the repo
    question: How do I search every package in my Anaconda Server repo?
  - id: repo.endpoints.artifacts.get_all_by_type
    intent: List artifacts of one type
    question: What packages of a given type are in my repo?
  - id: repo.endpoints.artifacts.get_all_by_type_and_name
    intent: List artifacts of a name and type
    question: Which artifacts of a given name and type exist in my channels?
  - id: repo.endpoints.artifacts.artifact_channels
    intent: List channels containing a package
    question: Which channels carry a particular package?
  - id: repo.endpoints.artifacts.download_artifact
    intent: Download a package file
    question: How do I download a specific file from a package?
  - id: repo.endpoints.artifacts.versions
    intent: List versions of a package
    question: What versions of a package are available?
  - id: repo.endpoints.artifacts.upload_artifact
    intent: Upload an artifact to a channel
    question: How do I upload a package to a channel?
  - id: repo.endpoints.artifacts.get_artifact
    intent: Read an artifact's contents
    question: How do I download the file behind an artifact key in a channel?
  phrasing_ops: 11
  slug: anaconda-artifacts-api
- baseURL: https://anaconda.com
  baseurl_source: contract
  description: The Audit Logs API from Anaconda — 5 operation(s) for audit logs.
  name: Anaconda Audit Logs API
  phrasing_intents:
  - id: get_audit_logs__get
    intent: Search and sort audit logs
    question: Who changed what in my Anaconda organization last week?
  - id: get_audit_log__audit_log_id__get
    intent: Get one audit log entry
    question: What exactly happened in a single audit log entry?
  - id: create_export_job_export_post
    intent: Export audit logs to JSON Lines
    question: How do I export all audit logs for a date range to a file?
  - id: get_export_job_status_export__job_id__get
    intent: Check an audit log export job
    question: Has my audit log export finished processing?
  - id: download_export_export__job_id__download_get
    intent: Download an audit log export
    question: How do I download the JSON Lines file from a finished audit log export?
  phrasing_ops: 5
  slug: anaconda-audit-logs-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: Authentication endpoints
  name: Anaconda Auth API
  phrasing_intents:
  - id: repo.endpoints.auth.login
    intent: Log in to Anaconda Server
    question: How do I authenticate to Anaconda Server with a username and password?
  - id: repo.endpoints.auth.logout_get
    intent: Log out of Anaconda Server
    question: How do I log out of Anaconda Server?
  - id: repo.endpoints.auth.openidc_authorize
    intent: Start an OpenID Connect login
    question: How do I start an OpenID Connect login flow?
  - id: repo.endpoints.auth.openidc_callback_keycloak
    intent: Complete the OpenID Connect login
    question: How do I finish the login after the OpenID Connect provider redirects me back?
  phrasing_ops: 4
  slug: anaconda-auth-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: Channel management endpoints
  name: Anaconda Channels API
  slug: anaconda-channels-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The diagnosis API from Anaconda — 1 operation(s) for diagnosis.
  name: Anaconda Diagnosis API
  phrasing_intents:
  - id: repo.endpoints.diagnosis.blobs.troubleshoot_routes_blobs
    intent: Diagnose route and blob issues
    question: Why are some channels' index blobs missing?
  phrasing_ops: 1
  slug: anaconda-diagnosis-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The docs API from Anaconda — 1 operation(s) for docs.
  name: Anaconda Docs API
  phrasing_intents:
  - id: repo.endpoints.system.get_external_docs
    intent: Redirect to the Anaconda documentation site
    question: How do I get redirected to the Anaconda documentation?
  phrasing_ops: 1
  slug: anaconda-docs-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The Files API from Anaconda — 2 operation(s) for files.
  name: Anaconda Files API
  phrasing_intents:
  - id: getModelsByModelIdFiles
    intent: List a model's files
    question: What files are available for a model?
  - id: getApiModelsByModelIdFilesByFileId
    intent: Get a model file
    question: How do I see the details of one file in a model?
  - id: patchApiModelsByModelIdFilesByFileId
    intent: Mark a model file as downloaded
    question: How do I record that a user downloaded a model file?
  - id: deleteApiModelsByModelIdFilesByFileId
    intent: Delete a model file
    question: How do I remove a file from a model?
  phrasing_ops: 4
  slug: anaconda-files-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: Group management endpoints
  name: Anaconda Groups API
  phrasing_intents:
  - id: repo.endpoints.channels.channel_groups.list_groups
    intent: List a channel's groups
    question: Which groups have access to a given channel?
  - id: repo.endpoints.channels.channel_groups.post_group
    intent: Add a group to a channel
    question: How do I grant a new group access to a channel?
  - id: repo.endpoints.channels.channel_groups.change_group
    intent: Change a group's channel permission
    question: Can I change the permission a group has on a channel?
  - id: repo.endpoints.channels.channel_groups.delete_group
    intent: Remove a group from a channel
    question: How do I revoke a group's access to a channel?
  - id: repo.endpoints.channels.subchannel_groups.list_groups
    intent: List a subchannel's groups
    question: Which groups have access to a subchannel?
  - id: repo.endpoints.channels.subchannel_groups.post_group
    intent: Add a group to a subchannel
    question: How do I give a group access to a subchannel?
  - id: repo.endpoints.channels.subchannel_groups.change_group
    intent: Change a group's subchannel permission
    question: Can I change the permission a group has on a subchannel?
  - id: repo.endpoints.channels.subchannel_groups.delete_group
    intent: Remove a group from a subchannel
    question: How do I revoke a group's access to a subchannel?
  phrasing_ops: 16
  slug: anaconda-groups-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The installers API from Anaconda — 2 operation(s) for installers.
  name: Anaconda Installers API
  phrasing_intents:
  - id: repo.endpoints.installers.list_installers
    intent: List Miniconda installers available for download
    question: Which Miniconda installers can I download?
  - id: repo.endpoints.installers.download_installer
    intent: Download a Miniconda installer
    question: How do I download a specific Miniconda installer?
  phrasing_ops: 2
  slug: anaconda-installers-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The mirrors API from Anaconda — 1 operation(s) for mirrors.
  name: Anaconda Mirrors API
  phrasing_intents:
  - id: repo.endpoints.mirrors.get_all
    intent: List mirrors
    question: Which mirrors are available for my Anaconda Enterprise install?
  phrasing_ops: 1
  slug: anaconda-mirrors-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The Models API from Anaconda — 5 operation(s) for models.
  name: Anaconda Models API
  phrasing_intents:
  - id: getApiModelsHealth
    intent: Check the models API health
    question: Is the models API up and responding?
  - id: getApiModels
    intent: List models in the model catalog
    question: What models are available in the model catalog?
  - id: getApiModelsById
    intent: Get a model's details by ID
    question: What metadata and files belong to a specific model?
  - id: getModelsByModelIdFiles
    intent: List a model's files
    question: Which files make up a particular model?
  - id: getApiModelsByModelIdFilesByFileId
    intent: Get a model file's details
    question: What are the details of one file within a model?
  - id: patchApiModelsByModelIdFilesByFileId
    intent: Mark a model file as downloaded or not
    question: Can I mark a model file as downloaded myself?
  - id: deleteApiModelsByModelIdFilesByFileId
    intent: Delete a model file
    question: Can I remove a single file from a model?
  phrasing_ops: 7
  slug: anaconda-models-api
- baseURL: https://anaconda.com
  baseurl_source: contract
  description: The organizations API from Anaconda — 9 operation(s) for organizations.
  name: Anaconda Organizations API
  phrasing_intents:
  - id: create_service_account
    intent: Create a service account
    question: How do I create a service account for my organization?
  - id: list_service_accounts
    intent: List service accounts in an organization
    question: Which service accounts exist in my Anaconda organization?
  - id: delete_service_account
    intent: Delete a service account
    question: How do I delete a service account from my organization?
  - id: auto_register_users
    intent: Onboard users by email
    question: How do I bulk onboard users by email into my organization?
  - id: add_user
    intent: Add a user to an organization
    question: How do I add a new user to my organization?
  - id: list_users
    intent: List users in an organization
    question: Who are the users in my organization?
  - id: remove_user
    intent: Remove a user from an organization
    question: How do I remove a user from my organization?
  - id: assign_seat
    intent: Assign a seat to a user
    question: How do I assign a subscription seat to a user?
  phrasing_ops: 13
  slug: anaconda-organizations-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The Repo API from Anaconda — 2 operation(s) for repo.
  name: Anaconda Repo API
  phrasing_intents:
  - id: repo.endpoints.docker.publish_events
    intent: Publish a Docker image to a channel
    question: How do I push a Docker image to a channel through the repo API?
  - id: repo.endpoints.docker.get_repository
    intent: Get a Docker repository
    question: What is the path to a Docker image in a channel?
  phrasing_ops: 2
  slug: anaconda-repo-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The reports API from Anaconda — 1 operation(s) for reports.
  name: Anaconda Reports API
  phrasing_intents:
  - id: repo.endpoints.audit_logs.artifact_download.generate_artifact_downloads_report
    intent: Report artifact downloads
    question: Which Anaconda packages were downloaded by which users?
  phrasing_ops: 1
  slug: anaconda-reports-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The Servers API from Anaconda — 3 operation(s) for servers.
  name: Anaconda Servers API
  phrasing_intents:
  - id: getApiServersHealth
    intent: Check the servers API health
    question: Is the servers API up and responding?
  - id: getApiServers
    intent: List model servers
    question: Which model servers are running?
  - id: postApiServers
    intent: Create a model server
    question: How do I spin up a new model server?
  - id: getApiServersByServerId
    intent: Get a model server
    question: What are the details of one model server?
  - id: patchApiServersByServerId
    intent: Start or stop a model server
    question: How do I stop a running model server?
  - id: deleteApiServersByServerId
    intent: Delete a model server
    question: How do I remove a model server?
  phrasing_ops: 6
  slug: anaconda-servers-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: System endpoints - version, health, etc.
  name: Anaconda System API
  phrasing_intents:
  - id: repo.endpoints.system.health
    intent: Check Anaconda Server health and version
    question: Is my Anaconda Server up and what version is it running?
  - id: repo.endpoints.system.stats
    intent: Get disk and system stats
    question: How much disk space is left on my Anaconda Server?
  - id: repo.endpoints.system.metrics
    intent: Get system metrics in OpenMetrics format
    question: Can I pull system metrics in OpenMetrics format for Prometheus?
  - id: repo.endpoints.system.scopes
    intent: List all scopes in the system
    question: Which scopes exist in my Anaconda Server system?
  - id: repo.endpoints.system.resource_types
    intent: List resource types for roles
    question: What resource types can I assign roles to?
  - id: repo.endpoints.system.get_license
    intent: Get the current license key
    question: What license key is currently installed on my server?
  - id: repo.endpoints.system.post_license
    intent: Add a new license key
    question: How do I add a new license key to my server?
  - id: repo.endpoints.system.put_license
    intent: Reactivate or update the license key
    question: How do I reactivate an expired license key?
  phrasing_ops: 12
  slug: anaconda-system-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: User role management endpoints (CRUD is managed separately)
  name: Anaconda Users API
  phrasing_intents:
  - id: repo.endpoints.tokens.user_tokens.put_token_metadata
    intent: Update a user's API token metadata
    question: Can I annotate a single user token with metadata?
  - id: repo.endpoints.tokens.admin_user_tokens.list_tokens
    intent: List a user's tokens
    question: What tokens has a particular user created?
  - id: repo.endpoints.tokens.admin_user_tokens.post_token
    intent: Create a token for a user
    question: How do I give a user a new token to access resources?
  - id: repo.endpoints.tokens.admin_user_tokens.list_users_tokens
    intent: Bulk fetch tokens for several users
    question: Can I fetch the tokens of several users in one request?
  - id: repo.endpoints.tokens.admin_user_tokens.put_tokens
    intent: Bulk update user API tokens
    question: Can I rotate tokens for a list of users at once?
  - id: repo.endpoints.tokens.admin_user_tokens.put_token
    intent: Update a user token
    question: How do I extend the expiry of a user's token?
  - id: repo.endpoints.tokens.admin_user_tokens.delete_token
    intent: Delete a user token
    question: How do I revoke one token a user has?
  - id: repo.endpoints.tokens.admin_user_tokens.put_token_metadata
    intent: Update a user's token metadata
    question: Can I set metadata on a token belonging to a different user?
  phrasing_ops: 18
  slug: anaconda-users-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The VectorDB API from Anaconda — 4 operation(s) for vectordb.
  name: Anaconda Vector DB API
  phrasing_intents:
  - id: getApiVectorDbHealth
    intent: Check the vector database health
    question: Is the vector database API up and responding?
  - id: postApiVectorDb
    intent: Initialize the vector database
    question: How do I set up a new vector database for my AI agents?
  - id: patchApiVectorDb
    intent: Start or stop the vector database
    question: How do I turn the vector database on or off?
  - id: getApiVectorDbTables
    intent: List tables in the vector database
    question: Which tables exist in my vector database?
  - id: postApiVectorDbTables
    intent: Create a table in the vector database
    question: How do I create a table to store my agent vectors?
  - id: deleteApiVectorDbTablesByTableName
    intent: Delete a table from the vector database
    question: How do I drop a table from the vector database?
  phrasing_ops: 6
  slug: anaconda-vectordb-api
- baseURL: https://api.anaconda.cloud/api
  baseurl_source: declared
  description: The websocket API from Anaconda — 3 operation(s) for websocket.
  name: Anaconda Websocket API
  phrasing_intents:
  - id: repo.endpoints.account.publish_events
    intent: Listen for account history events
    question: How do I stream my account's history events over WebSocket?
  - id: repo.endpoints.channels.channel_artifacts.cve_report_batched
    intent: Stream CVE reports for a channel
    question: How do I get CVE reports for all packages in a channel?
  - id: repo.endpoints.channels.subchannel_artifacts.cve_report_batched
    intent: Stream CVE reports for a subchannel
    question: How do I get CVE reports for packages in a subchannel?
  phrasing_ops: 3
  slug: anaconda-websocket-api
- baseURL: https://api.anaconda.org
  baseurl_source: declared
  description: The cves API from Anaconda — 20 operation(s) for cves.
  name: Anaconda Cves API
  phrasing_intents:
  - id: repo.endpoints.channels.channels_cve_history.get_cve_channel_history
    intent: List a channel's CVE history logs
    question: How has the security history of a conda channel changed over time?
  - id: repo.endpoints.channels.channels_cve_history.generate_cve_notifications
    intent: Generate CVE notifications for a channel at a timestamp
    question: How do I generate a CVE notification for a channel at a specific time?
  - id: repo.endpoints.channels.channel_artifacts.list_channel_cves
    intent: List CVEs in a channel
    question: Which CVEs affect packages in a conda channel?
  - id: repo.endpoints.channels.channel_artifacts.cve_report_batched
    intent: Get a CVE report for a channel
    question: Can I get a CVE report for a channel as a batch?
  - id: repo.endpoints.channels.channel_artifacts.get_channel_cve_details
    intent: Get details of a CVE in a channel
    question: What are the details of a specific CVE in a channel?
  - id: repo.endpoints.channels.channel_artifacts.list_channel_cve_files
    intent: List packages affected by a CVE in a channel
    question: Which packages in a channel are affected by a given CVE?
  - id: repo.endpoints.channels.channel_artifacts.list_artifact_cves
    intent: List CVEs for an artifact in a channel
    question: Which CVEs affect a particular package in a channel?
  - id: repo.endpoints.channels.channel_artifacts.get_artifact_cve_details
    intent: Get details of a CVE on an artifact in a channel
    question: What are the details of a CVE on a specific package in a channel?
  phrasing_ops: 23
  slug: anaconda-cves-api
artifact_total: 63
asyncapis:
- description: ''
  name: Anaconda Events
  slug: anaconda-events
collections:
- collection_type: open
  name: Anaconda Server Account API
  slug: open-anaconda-account-api
- collection_type: open
  name: AI Navigator AI Navigator API API
  slug: open-anaconda-ai-navigator-api-api
- collection_type: open
  name: Anaconda Server Artifacts API
  slug: open-anaconda-artifacts-api
- collection_type: open
  name: Audit Logs API
  slug: open-anaconda-audit-logs-api
- collection_type: open
  name: Anaconda Server Auth API
  slug: open-anaconda-auth-api
- collection_type: open
  name: Anaconda Server Channels API
  slug: open-anaconda-channels-api
- collection_type: open
  name: Anaconda Server Cves API
  slug: open-anaconda-cves-api
- collection_type: open
  name: Anaconda Server Diagnosis API
  slug: open-anaconda-diagnosis-api
- collection_type: open
  name: Anaconda Server Docs API
  slug: open-anaconda-docs-api
- collection_type: open
  name: Anaconda Files API
  slug: open-anaconda-files-api
- collection_type: open
  name: Anaconda Server Groups API
  slug: open-anaconda-groups-api
- collection_type: open
  name: Anaconda Server Installers API
  slug: open-anaconda-installers-api
- collection_type: open
  name: Anaconda Server Mirrors API
  slug: open-anaconda-mirrors-api
- collection_type: open
  name: Anaconda Models API
  slug: open-anaconda-models-api
- collection_type: open
  name: Organization Management Organizations API
  slug: open-anaconda-organizations-api
- collection_type: open
  name: Anaconda Server Repo API
  slug: open-anaconda-repo-api
- collection_type: open
  name: Anaconda Server Reports API
  slug: open-anaconda-reports-api
- collection_type: open
  name: Anaconda Servers API
  slug: open-anaconda-servers-api
- collection_type: open
  name: Anaconda Server System API
  slug: open-anaconda-system-api
- collection_type: open
  name: Anaconda Server Users API
  slug: open-anaconda-users-api
- collection_type: open
  name: AI Navigator Vector DB API
  slug: open-anaconda-vectordb-api
- collection_type: open
  name: Anaconda Server Websocket API
  slug: open-anaconda-websocket-api
common:
- group: commercial
  href: https://artifacts.apis.io/anaconda/plans/anaconda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anaconda-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/anaconda/capabilities/anaconda-capability-edges.yml
  title: Anaconda Business Capability Map
  type: CapabilityMap
  url: capabilities/anaconda-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anaconda/agentic-access/anaconda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anaconda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anaconda/security/anaconda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anaconda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anaconda/security/anaconda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anaconda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anaconda/security/anaconda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anaconda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anaconda/authentication/anaconda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anaconda-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.anaconda.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anaconda.com/docs/main
- group: docs
  title: ''
  type: Documentation
  url: https://anaconda.com/docs/main
- group: docs
  title: ''
  type: APIReference
  url: https://anaconda.com/docs/api-reference/get-api
- group: start
  title: ''
  type: GettingStarted
  url: https://anaconda.com/docs/getting-started/main
- group: operate
  title: ''
  type: Support
  url: https://www.anaconda.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.anaconda.cloud/
- group: company
  title: ''
  type: Blog
  url: https://www.anaconda.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anaconda
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anaconda.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.anaconda.com/app/signup
- group: start
  title: ''
  type: Login
  url: https://auth.anaconda.com/ui/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anaconda.com/legal/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.anaconda.com/policies/en/?name=privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/anaconda_stock/
- group: agent
  href: https://artifacts.apis.io/anaconda/llms/anaconda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anaconda-llms.txt
- group: agent
  href: https://artifacts.apis.io/anaconda/well-known/anaconda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anaconda-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anaconda/well-known/anaconda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anaconda-security.txt
- group: other
  href: https://artifacts.apis.io/anaconda/well-known/anaconda-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/anaconda-openid-configuration.json
- group: build
  href: https://artifacts.apis.io/anaconda/packages/anaconda-packages.yml
  title: ''
  type: Packages
  url: packages/anaconda-packages.yml
- group: build
  href: https://artifacts.apis.io/anaconda/packages/anaconda-packages.yml
  title: ''
  type: SDKs
  url: packages/anaconda-packages.yml
- group: build
  href: https://artifacts.apis.io/anaconda/cli/anaconda-cli.yml
  title: ''
  type: CLI
  url: cli/anaconda-cli.yml
- group: agent
  href: https://artifacts.apis.io/anaconda/mcp/anaconda-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anaconda-mcp.yml
- group: build
  href: https://artifacts.apis.io/anaconda/mcp/anaconda-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anaconda-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anaconda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/anaconda/scopes/anaconda-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anaconda-scopes.yml
- group: design
  href: https://artifacts.apis.io/anaconda/conventions/anaconda-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anaconda-conventions.yml
- group: design
  href: https://artifacts.apis.io/anaconda/errors/anaconda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anaconda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anaconda/lifecycle/anaconda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anaconda-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://anaconda.statuspage.io
- group: operate
  href: https://artifacts.apis.io/anaconda/changelog/anaconda-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anaconda-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://anaconda.com/docs/anaconda-org/release-notes
- group: design
  href: https://artifacts.apis.io/anaconda/conformance/anaconda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anaconda-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.anaconda.com/security-compliance
- group: auth
  title: ''
  type: Security
  url: https://app.intigriti.com/programs/anacondainc/anacondavdp/detail
- group: design
  href: https://artifacts.apis.io/anaconda/data-model/anaconda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anaconda-data-model.yml
- group: other
  href: https://artifacts.apis.io/anaconda/asyncapi/anaconda-events.yml
  title: ''
  type: StreamingEndpoint
  url: asyncapi/anaconda-events.yml
- group: other
  href: https://artifacts.apis.io/anaconda/overlays/anaconda-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anaconda-server-overlay.yaml
- group: other
  href: https://artifacts.apis.io/anaconda/overlays/anaconda-org-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anaconda-org-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/anaconda/overlays/anaconda-audit-logs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anaconda-audit-logs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/anaconda/overlays/anaconda-ai-navigator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anaconda-ai-navigator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/anaconda/overlays/anaconda-desktop-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anaconda-desktop-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/anaconda/terms/anaconda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anaconda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anaconda/compliance/anaconda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anaconda-compliance.yml
- group: other
  href: https://artifacts.apis.io/anaconda/eligibility/anaconda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anaconda-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anaconda/ai-preferences/anaconda-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anaconda-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anaconda/anaconda-ai
created: '2026-08-02'
description: Anaconda, Inc. is the Austin, Texas company behind the Anaconda Distribution of Python and R, the conda package manager ecosystem, and the anaconda.org package repository — the default supply chain for open-source data science and AI packages. Its commercial Anaconda Platform (formerly Anaconda Cloud / Anaconda Server) adds a curated, security-scanned package repository with CVE metadata, private channels, mirroring, organization and seat management, audit logging, an on-premises repository server, Anaconda Desktop and AI Navigator for running local models and vector databases, and Agent Studio. Anaconda publishes machine-readable OpenAPI for the Anaconda Server repository API, the Organization Management API, the Audit Logs API, and the local Desktop and AI Navigator APIs, ships first-party Python client libraries and a plugin-based `anaconda` CLI, and operates conda-aware MCP servers for AI coding agents.
finops:
- has_sources: true
  method: derived
  name: Anaconda Finops
  primary_unit: user
  service_category: ''
  slug: anaconda-finops
  template: false
image: https://www.anaconda.com/wp-content/uploads/2024/07/anaconda-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at anaconda.com.
  name: Anaconda MCP Server
  slug: anaconda-mcp-yml
modified: '2026-09-16'
name: Anaconda
nav: Providers
network: true
overview: 'Anaconda publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, AI Navigator API, Artifacts API, and 21 more. Tagged areas include Company, Data Science, Machine Learning, Artificial Intelligence, and Package Management.


  The Anaconda catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Anaconda''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 47 more developer resources.'
plans:
- name: Anaconda Plans Pricing
  plan_count: 17
  slug: anaconda-plans-pricing
- name: Anaconda Price Estimates
  plan_count: 0
  slug: anaconda-price-estimates
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Anaconda API Rules
  rule_count: 47
  severity_counts:
    error: 29
    hint: 0
    info: 5
    warn: 13
  slug: anaconda-rules
scopes:
- name: Anaconda Scopes
  scope_count: 3
  slug: anaconda-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials/deviceCode/password/refreshToken
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.89
  coverage:
    artifact_dirs: 40
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 62.6
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 77.3
      derived: 0
      marker_coverage: 68.2
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anaconda/anaconda-2026-08-07T161352.png
security:
- kind: authentication
  name: Anaconda Authentication
  slug: anaconda-authentication
  summary_line: http/apiKey/openIdConnect · 6 schemes
- kind: domain-security
  name: Anaconda Domain Security
  slug: anaconda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anaconda Vulnerability Disclosure
  slug: anaconda-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Anaconda Trust Center
  slug: anaconda-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 5
skills:
- name: Audit an Anaconda channel for CVEs
  slug: anaconda-audit-channel-cves
  url: https://artifacts.apis.io/anaconda/skills/anaconda-audit-channel-cves.md
- name: Export Anaconda audit logs
  slug: anaconda-export-audit-logs
  url: https://artifacts.apis.io/anaconda/skills/anaconda-export-audit-logs.md
- name: Create a channel and manage its artifacts
  slug: anaconda-manage-channels-and-artifacts
  url: https://artifacts.apis.io/anaconda/skills/anaconda-manage-channels-and-artifacts.md
- name: Onboard users into an Anaconda organization
  slug: anaconda-onboard-org-users
  url: https://artifacts.apis.io/anaconda/skills/anaconda-onboard-org-users.md
- name: Run a local model and vector database with Anaconda AI
  slug: anaconda-run-local-models
  url: https://artifacts.apis.io/anaconda/skills/anaconda-run-local-models.md
slug: anaconda
tags:
- Company
- Data Science
- Machine Learning
- Artificial Intelligence
- Package Management
- Python
- Developer Tools
- Software Supply Chain
- Repository
- Package Registry
- Conda
- MCP
website: https://www.anaconda.com/
---
