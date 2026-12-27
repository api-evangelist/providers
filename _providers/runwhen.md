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
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 178
  human_in_the_loop: 10
  name: RunWhen Agentic Access
  operation_count: 419
  slug: runwhen-agentic-access
  summary_line: 419 operations · 178 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The alert-query-proxy API from RunWhen — 1 operation(s) for alert-query-proxy.
  name: RunWhen Alert Query Proxy API
  phrasing_intents:
  - id: proxy_to_alert_query_api_v1_alert_query__path__delete
    intent: Delete an alert query
    question: How do I delete an alert query?
  - id: patchApiV1AlertQueryByPath
    intent: Update an alert query
    question: How do I change part of an alert query?
  - id: postApiV1AlertQueryByPath
    intent: Create an alert query
    question: How do I create a new alert query?
  - id: putApiV1AlertQueryByPath
    intent: Replace an alert query
    question: How do I overwrite an alert query definition?
  - id: getApiV1AlertQueryByPath
    intent: Read an alert query
    question: How do I fetch the definition of an alert query?
  phrasing_ops: 5
  slug: runwhen-alert-query-proxy-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The auth API from RunWhen — 5 operation(s) for auth.
  name: RunWhen Auth API
  phrasing_intents:
  - id: obtain_token_api_v3_token__post
    intent: Get a JWT access token
    question: How do I get an access and refresh token for the PAPI?
  - id: refresh_token_api_v3_token_refresh__post
    intent: Refresh an access token
    question: How do I get a new access token when the old one expires?
  - id: verify_token_api_v3_token_verify__post
    intent: Verify a JWT token
    question: Is this JWT still valid and not expired?
  - id: username_password_login_api_v3_username_password_login_post
    intent: Log in with username and password
    question: How do I log in with a username and password and get an access token?
  - id: token_exchange_api_v3_token_exchange__post
    intent: Exchange an external token for a PAPI JWT
    question: How does the MCP server get a PAPI JWT after an Auth0 login?
  phrasing_ops: 5
  slug: runwhen-auth-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The auth-providers API from RunWhen — 1 operation(s) for auth-providers.
  name: RunWhen Auth Providers API
  phrasing_intents:
  - id: get_auth_providers_api_v3_auth_providers_get
    intent: List enabled login methods
    question: Which login methods are enabled for my RunWhen account?
  phrasing_ops: 1
  slug: runwhen-auth-providers-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The auth0 API from RunWhen — 5 operation(s) for auth0.
  name: RunWhen Auth0 API
  phrasing_intents:
  - id: auth0_login_accounts_auth0_login__get
    intent: Start Auth0 login with PKCE
    question: How do I kick off the Auth0 login flow with PKCE?
  - id: auth0_callback_accounts_auth0_login_callback__get
    intent: Complete the Auth0 login callback
    question: What happens after Auth0 sends back the authorization code?
  - id: generic_logout_accounts_logout__get
    intent: Log out of the UI
    question: How do I log out of the RunWhen UI?
  - id: auth0_logout_accounts_auth0_logout__get
    intent: Log out via Auth0 federated logout
    question: How do I log out through Auth0 so my SSO session ends too?
  - id: login_redirect_rd__nxt_raw__get
    intent: Redirect to a URL after login
    question: How do I redirect to a URL after login while escaping query parameters?
  phrasing_ops: 5
  slug: runwhen-auth0-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The author API from RunWhen — 8 operation(s) for author.
  name: RunWhen Author API
  phrasing_intents:
  - id: create_run_api_v1_workspaces__workspace_name__author_run_post
    intent: Submit an author run (v1)
    question: How do I submit a script to run on a runner using the v1 author API?
  - id: get_run_api_v1_workspaces__workspace_name__author_run__run_id__get
    intent: Get the stored command of an author run (v1)
    question: How does the runner fetch the command I submitted for an author run?
  - id: get_run_status_api_v1_workspaces__workspace_name__author_run__run_id__status_get
    intent: Check an author run's status (v1)
    question: Has my author run finished yet?
  - id: update_run_status_api_v1_workspaces__workspace_name__author_run__run_id__status_patch
    intent: Report author run results (v1)
    question: How does the runner tell the author whether each task passed?
  - id: get_run_output_api_v1_workspaces__workspace_name__author_run__run_id__output_get
    intent: Get signed URLs for author run output (v1)
    question: Where are the report, issues and log files for an author run?
  - id: create_run_api_v3_workspaces__workspace_name__author_run_post
    intent: Submit an author run (v3)
    question: How do I submit a script to run on a runner using the v3 author API?
  - id: get_run_api_v3_workspaces__workspace_name__author_run__run_id__get
    intent: Get the stored command of an author run (v3)
    question: How does the runner fetch the command I submitted for an author run with v3?
  - id: get_run_status_api_v3_workspaces__workspace_name__author_run__run_id__status_get
    intent: Check an author run's status (v3)
    question: Has my author run finished yet?
  phrasing_ops: 10
  slug: runwhen-author-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The chat-config API from RunWhen — 11 operation(s) for chat-config.
  name: RunWhen Chat Config API
  phrasing_intents:
  - id: ws_list_rules_api_v3_workspaces__workspace_name__chat_config_rules_get
    intent: List chat rules for a workspace
    question: Which chat rules apply to my workspace?
  - id: ws_create_rule_api_v3_workspaces__workspace_name__chat_config_rules_post
    intent: Create a chat rule
    question: How do I create a chat rule scoped to a persona?
  - id: ws_get_rule_api_v3_workspaces__workspace_name__chat_config_rules__rule_id__get
    intent: Get a chat rule
    question: What content does a specific chat rule hold?
  - id: ws_update_rule_api_v3_workspaces__workspace_name__chat_config_rules__rule_id__put
    intent: Update a chat rule
    question: How do I change the content of an existing chat rule?
  - id: ws_delete_rule_api_v3_workspaces__workspace_name__chat_config_rules__rule_id__delete
    intent: Delete a chat rule
    question: How do I delete a chat rule?
  - id: ws_list_commands_api_v3_workspaces__workspace_name__chat_config_commands_get
    intent: List chat commands for a workspace
    question: Which chat commands are available in my workspace?
  - id: ws_create_command_api_v3_workspaces__workspace_name__chat_config_commands_post
    intent: Create a chat command
    question: How do I create a scheduled chat command?
  - id: ws_get_command_api_v3_workspaces__workspace_name__chat_config_commands__command_id__get
    intent: Get a chat command
    question: What content does a specific chat command hold?
  phrasing_ops: 17
  slug: runwhen-chat-config-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The codebundles API from RunWhen — 1 operation(s) for codebundles.
  name: RunWhen Codebundles API
  phrasing_intents:
  - id: parse_codebundle_api_v3_parsecodebundle_get
    intent: Parse a code bundle and return its tasks
    question: How do I get the tasks, config schema and metadata of a code bundle from a repo?
  phrasing_ops: 1
  slug: runwhen-codebundles-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The codecollections API from RunWhen — 3 operation(s) for codecollections.
  name: RunWhen Codecollections API
  phrasing_intents:
  - id: list_code_collections_api_v3_codecollections_get
    intent: List code collections
    question: Which code collections are available to me?
  - id: get_codecollection_detail_api_v3_codecollections__name__tmp_get
    intent: Get a code collection with its bundles
    question: How do I see the parsed code bundles inside a collection?
  - id: get_code_collection_api_v3_codecollections__name__get
    intent: Get a code collection by name
    question: What is the name and status of a code collection?
  phrasing_ops: 3
  slug: runwhen-codecollections-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The comments API from RunWhen — 5 operation(s) for comments.
  name: RunWhen Comments API
  phrasing_intents:
  - id: list_runsession_comments_api_v3_workspaces__workspace_short_name__runsessions__runsession_id__comments_get
    intent: List comments on a run session
    question: What comments have been left on a run session?
  - id: list_issue_comments_api_v3_workspaces__workspace_short_name__issues__issue_id__comments_get
    intent: List comments on an issue
    question: What comments have been left on an issue?
  - id: create_issue_comment_api_v3_workspaces__workspace_short_name__issues__issue_id__comments_post
    intent: Comment on an issue
    question: How do I comment on an issue?
  - id: list_issue_occurrence_comments_api_v3_workspaces__workspace_short_name__runsessions__runsession_id__issueoccurrences__issue_id__comments_get
    intent: List comments on an issue occurrence
    question: What comments exist on an issue occurrence within a run session?
  - id: create_issue_comment_reply_api_v3_workspaces__workspace_short_name__issues__issue_id__comments__comment_id__replies_post
    intent: Reply to an issue comment
    question: How do I reply to a comment on an issue?
  - id: update_issue_comment_api_v3_workspaces__workspace_short_name__issues__issue_id__comments__comment_id__patch
    intent: Edit an issue comment
    question: How do I edit a comment I already posted on an issue?
  phrasing_ops: 6
  slug: runwhen-comments-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The configuration API from RunWhen — 1 operation(s) for configuration.
  name: RunWhen Configuration API
  phrasing_intents:
  - id: list_what_knowledge_api_v3_configuration_what_knowledge_get
    intent: Get the what-knowledge graph
    question: What knowledge graph does task search use?
  phrasing_ops: 1
  slug: runwhen-configuration-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The explorer API from RunWhen — 8 operation(s) for explorer.
  name: RunWhen Explorer API
  phrasing_intents:
  - id: explorer_health_internal_api_v1_health_get
    intent: Check the explorer API health
    question: Is the explorer API up and responding?
  - id: get_sli_env_internal_api_v1_getSLIEnv_post
    intent: Get the execution environment for an SLI (POST)
    question: Is there a POST form of the SLI environment lookup?
  - id: get_sli_env_internal_api_v1_getSLIEnv_get
    intent: Get the execution environment for an SLI
    question: What environment does a runner need before executing an SLI?
  - id: register_runner_internal_api_v1_runners_register_post
    intent: Register a runner location
    question: How do I register a runner so it can execute SLIs?
  - id: runner_status_update_internal_api_v1_runners_status_post
    intent: Update a runner's heartbeat and status
    question: How do I report a runner's heartbeat and status?
  - id: runner_run_status_internal_api_v1_runners_run_status_post
    intent: Record a runner's SLI or runbook run result
    question: What gets updated when a runner reports back after running an SLI or runbook?
  - id: list_slis_internal_api_v1_sli_get
    intent: List SLIs for a workspace
    question: Which SLIs are assigned to a runner in my workspace?
  - id: list_code_collections_internal_api_v1_codeCollection_get
    intent: List code collections for a runner
    question: What code collections does a runner need to run its SLIs and runbooks?
  phrasing_ops: 9
  slug: runwhen-explorer-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The health API from RunWhen — 4 operation(s) for health.
  name: RunWhen Health API
  phrasing_intents:
  - id: root__get
    intent: Ping the RunWhen backend health check
    question: Is the RunWhen backend up?
  - id: health_healthz_get
    intent: Check overall service health
    question: Is the RunWhen service healthy?
  - id: health_health_get
    intent: Check readiness of the platform API
    question: Is the RunWhen API ready to take traffic, or is it shutting down?
  - id: liveness_livez_get
    intent: Check liveness
    question: Is the RunWhen service alive?
  phrasing_ops: 4
  slug: runwhen-health-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The internal API from RunWhen — 2 operation(s) for internal.
  name: RunWhen Internal API
  phrasing_intents:
  - id: get_internal_upload_config_api_v1_workspaces__workspace_name__internal_upload_config_get
    intent: Get an internal upload config (v1)
    question: How does runner-control get upload credentials for a workspace?
  - id: get_internal_upload_config_api_v3_workspaces__workspace_name__internal_upload_config_get
    intent: Get an internal upload config (v3)
    question: What does the v3 internal upload config return for runner-control?
  phrasing_ops: 2
  slug: runwhen-internal-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The issue-occurrences API from RunWhen — 6 operation(s) for issue-occurrences.
  name: RunWhen Issue Occurrences API
  phrasing_intents:
  - id: list_runsession_issue_occurrences_api_v1_workspaces__workspace_name__runsessions__runsession_id__issueoccurrences_get
    intent: List issue occurrences in a run session (v1)
    question: Which issues were reported during a specific run session?
  - id: list_workspace_issue_occurrences_api_v1_workspaces__workspace_name__issueoccurrences_get
    intent: List workspace issue occurrences (v1)
    question: What issues has my workspace seen over a date range?
  - id: get_runsession_issue_occurrence_api_v1_workspaces__workspace_name__runsessions__runsession_id__issueoccurrences__occurrence_id__get
    intent: Get a run session issue occurrence (v1)
    question: How do I look up one issue occurrence from a run session?
  - id: list_runsession_issue_occurrences_api_v3_workspaces__workspace_name__runsessions__runsession_id__issueoccurrences_get
    intent: List issue occurrences in a run session (v3)
    question: Which issues were reported during a run session in the v3 API?
  - id: list_workspace_issue_occurrences_api_v3_workspaces__workspace_name__issueoccurrences_get
    intent: List workspace issue occurrences (v3)
    question: What issues has my workspace seen in the v3 API?
  - id: get_runsession_issue_occurrence_api_v3_workspaces__workspace_name__runsessions__runsession_id__issueoccurrences__occurrence_id__get
    intent: Get a run session issue occurrence (v3)
    question: How do I look up one issue occurrence from a run session in the v3 API?
  phrasing_ops: 6
  slug: runwhen-issue-occurrences-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The issues API from RunWhen — 14 operation(s) for issues.
  name: RunWhen Issues API
  phrasing_intents:
  - id: list_workspace_issues_api_v1_workspaces__workspace_name__issues_get
    intent: List issues in a workspace (v1)
    question: How do I list all issues in a workspace with the v1 API?
  - id: get_workspace_issue_api_v1_workspaces__workspace_name__issues__issue_id__get
    intent: Get an issue by ID (v1)
    question: How do I fetch one issue by its ID with the v1 API?
  - id: update_workspace_issue_api_v1_workspaces__workspace_name__issues__issue_id__patch
    intent: Update an issue (v1)
    question: How do I change an issue's title or severity with the v1 API?
  - id: delete_workspace_issue_api_v1_workspaces__workspace_name__issues__issue_id__delete
    intent: Delete an issue (v1)
    question: How do I delete an issue from a workspace with the v1 API?
  - id: ignore_workspace_issue_api_v1_workspaces__workspace_name__issues__issue_id__ignore_patch
    intent: Ignore an issue (v1)
    question: How do I mark an issue as ignored until a certain date with the v1 API?
  - id: close_workspace_issue_api_v1_workspaces__workspace_name__issues__issue_id__close_patch
    intent: Close an issue (v1)
    question: How do I close an issue with the v1 API?
  - id: generate_issue_next_steps_api_v1_workspaces__workspace_name__issues__issue_id__generate_next_steps_post
    intent: Generate next steps for an issue (v1)
    question: Can AI suggest next steps for an issue using the v1 API?
  - id: generate_issue_summary_api_v1_workspaces__workspace_name__issues__issue_id__generate_summary_post
    intent: Generate a summary for an issue (v1)
    question: Can AI write a summary for an issue with the v1 API?
  phrasing_ops: 18
  slug: runwhen-issues-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The jwks API from RunWhen — 1 operation(s) for jwks.
  name: RunWhen Jwks API
  phrasing_intents:
  - id: jwks_endpoint__well_known_jwks_json_get
    intent: Get the public key for verifying tokens
    question: Where do I get the public key to verify RunWhen tokens?
  phrasing_ops: 1
  slug: runwhen-jwks-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The llm-config API from RunWhen — 1 operation(s) for llm-config.
  name: RunWhen Llm Config API
  phrasing_intents:
  - id: get_llm_config_api_v3_llmconfigs_get
    intent: Get the LLM configuration
    question: Which LLM settings does RunWhen use for a given category?
  phrasing_ops: 1
  slug: runwhen-llm-config-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The notes (deprecated v3) API from RunWhen — 2 operation(s) for notes (deprecated v3).
  name: RunWhen notes (deprecated v3) API
  phrasing_intents:
  - id: list_notes_api_v3_workspaces__workspace_name__notes_get
    intent: List notes in a workspace (v3)
    question: What notes exist in my RunWhen workspace?
  - id: create_note_api_v3_workspaces__workspace_name__notes_post
    intent: Create a manual note (v3)
    question: How do I add a manual note to a workspace?
  - id: get_note_api_v3_workspaces__workspace_name__notes__note_id__get
    intent: Get a note by ID (v3)
    question: How do I read one note's content by its UUID?
  - id: update_note_api_v3_workspaces__workspace_name__notes__note_id__patch
    intent: Update a note (v3)
    question: How do I change a note's content or status?
  - id: delete_note_api_v3_workspaces__workspace_name__notes__note_id__delete
    intent: Delete a note (v3)
    question: How do I delete a note from a workspace?
  phrasing_ops: 5
  slug: runwhen-notes-deprecated-v3-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The notes-import-v4 API from RunWhen — 4 operation(s) for notes-import-v4.
  name: RunWhen Notes Import V4 API
  phrasing_intents:
  - id: delete_notes_api_v4_workspaces__workspace_name__notes_delete
    intent: Remove knowledge base notes from a source
    question: How do I delete notes from a source without touching the rest of the knowledge base?
  - id: sync_note_api_v4_workspaces__workspace_name__notes_sync_post
    intent: Publish a knowledge base note from a source
    question: How do I upsert a note from a source into the knowledge base?
  - id: list_resource_paths_api_v4_workspaces__workspace_name__resource_paths_get
    intent: List valid resource paths for a workspace
    question: Which resource paths are valid for a workspace's resource_paths?
  - id: list_workspace_tags_api_v4_workspaces__workspace_name__tags_get
    intent: List a workspace's tag keys and values
    question: What tag keys and values exist in a workspace?
  phrasing_ops: 4
  slug: runwhen-notes-import-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The notes-v4 API from RunWhen — 2 operation(s) for notes-v4.
  name: RunWhen Notes V4 API
  phrasing_intents:
  - id: list_notes_api_v4_workspaces__workspace_name__notes_get
    intent: List notes in a workspace
    question: What notes exist in my workspace?
  - id: create_note_api_v4_workspaces__workspace_name__notes_post
    intent: Create a note
    question: How do I create a note in a workspace?
  - id: get_note_api_v4_workspaces__workspace_name__notes__note_id__get
    intent: Get a note
    question: How do I read one note by its ID?
  - id: update_note_api_v4_workspaces__workspace_name__notes__note_id__patch
    intent: Update a note
    question: How do I edit an existing note?
  - id: delete_note_api_v4_workspaces__workspace_name__notes__note_id__delete
    intent: Delete a note
    question: How do I delete a note from a workspace?
  phrasing_ops: 5
  slug: runwhen-notes-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The oauth-server API from RunWhen — 8 operation(s) for oauth-server.
  name: RunWhen OAUTH Server API
  phrasing_intents:
  - id: oauth_as_metadata__well_known_oauth_authorization_server_get
    intent: Get OAuth authorization server metadata
    question: Where can I find the OAuth 2.0 authorization server metadata for my client?
  - id: openid_configuration__well_known_openid_configuration_get
    intent: Get OpenID Connect discovery document
    question: Where do I discover the OpenID Connect provider's endpoints?
  - id: oauth_authorize_oauth_authorize_get
    intent: Start the OAuth authorization flow
    question: How do I send a user to the login page to get an authorization code?
  - id: oauth_authorize_email_login_oauth_authorize_login_email_post
    intent: Log in to OAuth with email and password
    question: How does a user sign in to OAuth with their email and password?
  - id: oauth_authorize_enterprise_oauth_authorize_enterprise_get
    intent: Start enterprise SSO login
    question: How do I send a user to their enterprise SSO login?
  - id: oauth_authorize_oidc_login_oauth_authorize_login__idp_name__get
    intent: Start a standalone upstream OIDC login
    question: How do I start a login against an upstream identity provider without the authorize page?
  - id: oauth_authorize_oidc_callback_oauth_authorize_callback__idp_name__get
    intent: Complete the upstream OIDC login
    question: What happens when the upstream OIDC provider returns an authorization code?
  - id: oauth_token_oauth_token_post
    intent: Exchange an authorization code for tokens
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 8
  slug: runwhen-oauth-server-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The persona-v4 API from RunWhen — 3 operation(s) for persona-v4.
  name: RunWhen Persona V4 API
  phrasing_intents:
  - id: list_personas_api_v4_workspaces__workspace_name__personas_get
    intent: List personas in a workspace
    question: Which personas exist in my workspace?
  - id: get_persona_api_v4_workspaces__workspace_name__personas__persona_short_name__get
    intent: Get a persona by short name
    question: How do I look up a persona by its short name?
  - id: delete_persona_api_v4_workspaces__workspace_name__personas__persona_short_name__delete
    intent: Soft-delete a persona by short name
    question: How do I remove a persona from a workspace?
  - id: sync_persona_typed_api_v4_workspaces__workspace_name__personas_sync_typed_post
    intent: Upsert a persona with a typed payload
    question: How do I create or update a persona with a typed payload?
  phrasing_ops: 4
  slug: runwhen-persona-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The personas API from RunWhen — 2 operation(s) for personas.
  name: RunWhen Personas API
  phrasing_intents:
  - id: list_personas_api_v3_workspaces__workspace_short_name__personas_get
    intent: List personas in a workspace
    question: What personas exist in my workspace?
  - id: get_persona_api_v3_workspaces__workspace_short_name__personas__persona_short_name__get
    intent: Get a persona by short name
    question: How do I look up one persona by its short name?
  phrasing_ops: 2
  slug: runwhen-personas-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The profile API from RunWhen — 2 operation(s) for profile.
  name: RunWhen Profile API
  phrasing_intents:
  - id: get_profile_accounts_profile__user_id__get
    intent: Get a user's public profile
    question: What public profile information is stored for a user?
  - id: update_profile_accounts_profile__user_id__put
    intent: Update a user's public profile
    question: How do I change my public bio or LinkedIn link?
  - id: delete_profile_accounts_profile__user_id__delete
    intent: Delete a user's public profile
    question: Can I delete my own public profile?
  - id: sync_user_account_accounts_sync_user_account_post
    intent: Link a placeholder invite to a user account
    question: How do I reconcile a workspace invite that came in before the user had an account?
  phrasing_ops: 4
  slug: runwhen-profile-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The run-requests API from RunWhen — 18 operation(s) for run-requests.
  name: RunWhen Run Requests API
  phrasing_intents:
  - id: create_run_request_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs_post
    intent: Create a runbook run (v1)
    question: How do I kick off an SLX runbook run through the v1 API?
  - id: list_run_requests_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs_get
    intent: List runbook runs in a workspace (v1)
    question: How do I list the runs of an SLX in a workspace with the v1 API?
  - id: get_run_request_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__get
    intent: Get a runbook run (v1)
    question: How do I look up one runbook run by ID with the v1 API?
  - id: record_run_response_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__patch
    intent: Record results of a runbook run (v1)
    question: How does the runner report passed, failed and skipped tasks for a runbook run?
  - id: delete_run_request_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__delete
    intent: Delete a runbook run (v1)
    question: How do I delete a runbook run with the v1 API?
  - id: start_run_request_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__start_post
    intent: Start a staged runbook run (v1)
    question: How do I start a runbook run that's waiting for /start with the v1 API?
  - id: get_run_request_report_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__report_get
    intent: Get the report for a runbook run (v1)
    question: How do I read the report for a completed runbook run with the v1 API?
  - id: get_run_request_issues_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__issues_get
    intent: Get issues from a runbook run (v1)
    question: How do I see the issues found by a runbook run with the v1 API?
  phrasing_ops: 24
  slug: runwhen-run-requests-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The run-sessions API from RunWhen — 20 operation(s) for run-sessions.
  name: RunWhen Run Sessions API
  phrasing_intents:
  - id: create_run_session_api_v1_run_sessions_post
    intent: Create a run session
    question: How do I start a troubleshooting session?
  - id: list_run_sessions_api_v1_run_sessions_get
    intent: List run sessions in a workspace
    question: Which troubleshooting sessions exist in my workspace?
  - id: get_run_session_api_v1_run_sessions__session_id__get
    intent: Get a run session
    question: What are the details of a run session?
  - id: update_run_session_api_v1_run_sessions__session_id__patch
    intent: Update a run session
    question: Can I change the notes on a session?
  - id: delete_run_session_api_v1_run_sessions__session_id__delete
    intent: Delete a run session
    question: How do I delete a troubleshooting session?
  - id: deactivate_run_session_api_v1_run_sessions__session_id__deactivate_post
    intent: Deactivate a run session
    question: How do I pause a session without deleting it?
  - id: escalate_run_session_api_v1_run_sessions__session_id__escalate_post
    intent: Escalate a run session
    question: How do I flag a session for human attention?
  - id: list_workspace_run_sessions_api_v1_workspaces__workspace_name__runsessions_get
    intent: List run sessions in a workspace
    question: Which run sessions have been run in a workspace?
  phrasing_ops: 27
  slug: runwhen-run-sessions-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The runbook-v4 API from RunWhen — 2 operation(s) for runbook-v4.
  name: RunWhen Runbook V4 API
  phrasing_intents:
  - id: get_runbook_api_v4_workspaces__workspace_name__slxs__slx_short_name__runbook_get
    intent: Get an SLX's runbook
    question: What runbook is attached to an SLX?
  - id: delete_runbook_api_v4_workspaces__workspace_name__slxs__slx_short_name__runbook_delete
    intent: Soft-delete an SLX's runbook
    question: Can I detach the runbook from an SLX without deleting the SLX?
  - id: sync_runbook_typed_api_v4_workspaces__workspace_name__runbooks_sync_typed_post
    intent: Upsert an SLX runbook
    question: How do I create or update the runbook for an SLX?
  phrasing_ops: 3
  slug: runwhen-runbook-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The runbooks API from RunWhen — 2 operation(s) for runbooks.
  name: RunWhen Runbooks API
  phrasing_intents:
  - id: get_slx_runbook_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_get
    intent: Get an SLX's runbook (v1)
    question: How do I read an SLX's runbook through the v1 API?
  - id: get_slx_runbook_api_v3_workspaces__workspace_name__slxs__slx_short_name__runbook_get
    intent: Get an SLX's runbook (v3)
    question: How do I read an SLX's runbook through the v3 API?
  phrasing_ops: 2
  slug: runwhen-runbooks-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The runners API from RunWhen — 2 operation(s) for runners.
  name: RunWhen Runners API
  phrasing_intents:
  - id: list_runners_api_v3_runners_get
    intent: List all runners
    question: Which runners are registered on my RunWhen account?
  - id: get_runner_api_v3_runners__runner_uuid__get
    intent: Get a runner by UUID
    question: How do I look up one runner by its UUID?
  phrasing_ops: 2
  slug: runwhen-runners-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The rwfs API from RunWhen — 1 operation(s) for rwfs.
  name: RunWhen Rwfs API
  phrasing_intents:
  - id: get_task_vitals_api_v1_workspaces__workspace_name__rwfs_task_vitals_get
    intent: Get per-task run-history vitals
    question: How do I see how often each task in my workspace has run?
  phrasing_ops: 1
  slug: runwhen-rwfs-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The rwsupport API from RunWhen — 14 operation(s) for rwsupport.
  name: RunWhen Rwsupport API
  phrasing_intents:
  - id: list_orgs_api_v3_rwsupport_orgs_get
    intent: List organizations
    question: Which organizations exist in my RunWhen tenant?
  - id: create_org_api_v3_rwsupport_orgs_post
    intent: Create an organization
    question: How do I create a new organization?
  - id: get_org_api_v3_rwsupport_orgs__org_id__get
    intent: Get an organization
    question: What are the details of one organization?
  - id: update_org_api_v3_rwsupport_orgs__org_id__patch
    intent: Rename an organization
    question: Can I change just an organization's name?
  - id: update_org_api_v3_rwsupport_orgs__org_id__put
    intent: Replace an organization's details
    question: How do I overwrite an organization's name and tenant type?
  - id: delete_org_api_v3_rwsupport_orgs__org_id__delete
    intent: Delete an organization
    question: How do I delete an organization?
  - id: assign_workspaces_api_v3_rwsupport_orgs__org_id__assign_workspaces_post
    intent: Assign workspaces to an organization
    question: How do I give an organization access to specific workspaces?
  - id: list_llm_providers_api_v3_rwsupport_llm_providers_get
    intent: List LLM providers
    question: Which LLM providers are available?
  phrasing_ops: 30
  slug: runwhen-rwsupport-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The rwsupport-prompt-hub API from RunWhen — 5 operation(s) for rwsupport-prompt-hub.
  name: RunWhen Rwsupport Prompt Hub API
  phrasing_intents:
  - id: list_categories_api_v3_rwsupport_prompt_hub_agents__agent_name__categories_get
    intent: List prompt hub categories
    question: What categories are available in the prompt hub for an agent?
  - id: list_sections_api_v3_rwsupport_prompt_hub_agents__agent_name__sections_get
    intent: List prompt hub sections
    question: Which sections make up the prompt hub for an agent?
  - id: list_section_overrides_api_v3_rwsupport_prompt_hub_agents__agent_name__sections__section_id__overrides_get
    intent: List prompt hub overrides for a section
    question: What prompt overrides exist for a section in the prompt hub?
  - id: create_section_override_api_v3_rwsupport_prompt_hub_agents__agent_name__sections__section_id__overrides_post
    intent: Override a prompt hub section
    question: How do I override a prompt in the prompt hub for an agent?
  - id: reset_section_api_v3_rwsupport_prompt_hub_agents__agent_name__sections__section_id__overrides_delete
    intent: Reset a prompt hub section to defaults
    question: How do I reset a prompt hub section back to the platform default?
  - id: restore_override_api_v3_rwsupport_prompt_hub_agents__agent_name__sections__section_id__overrides__override_id__restore_post
    intent: Restore a prompt hub override
    question: How do I restore a deleted prompt override in the prompt hub?
  - id: preview_api_v3_rwsupport_prompt_hub_agents__agent_name__preview_get
    intent: Preview the prompt hub
    question: How do I preview how an agent's prompt hub will behave?
  phrasing_ops: 7
  slug: runwhen-rwsupport-prompt-hub-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The rwsupport-scrubhub API from RunWhen — 11 operation(s) for rwsupport-scrubhub.
  name: RunWhen Rwsupport Scrubhub API
  slug: runwhen-rwsupport-scrubhub-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The slack API from RunWhen — 2 operation(s) for slack.
  name: RunWhen Slack API
  phrasing_intents:
  - id: get_slack_workspaces_api_v3__workspace_name__slack_get
    intent: List a workspace's Slack integrations
    question: Which Slack workspaces are connected to my RunWhen workspace?
  - id: create_slack_workspace_api_v3__workspace_name__slack_post
    intent: Connect a Slack workspace
    question: How do I connect a Slack workspace to my RunWhen workspace?
  - id: delete_slack_workspace_api_v3__workspace_name__slack__integration_id__delete
    intent: Disconnect a Slack workspace
    question: How do I disconnect a Slack workspace from my RunWhen workspace?
  phrasing_ops: 3
  slug: runwhen-slack-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The sli-v4 API from RunWhen — 2 operation(s) for sli-v4.
  name: RunWhen Sli V4 API
  phrasing_intents:
  - id: get_sli_api_v4_workspaces__workspace_name__slxs__slx_short_name__sli_get
    intent: Get an SLI attached to an SLX
    question: What SLI is attached to a given SLX in my workspace?
  - id: delete_sli_api_v4_workspaces__workspace_name__slxs__slx_short_name__sli_delete
    intent: Soft-delete an SLI from an SLX
    question: Can I remove the SLI from an SLX without deleting the SLX itself?
  - id: sync_sli_typed_api_v4_workspaces__workspace_name__slis_sync_typed_post
    intent: Upsert an SLI with a typed payload
    question: How do I create or update an SLI using the typed sync payload?
  phrasing_ops: 3
  slug: runwhen-sli-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The slis API from RunWhen — 6 operation(s) for slis.
  name: RunWhen Slis API
  phrasing_intents:
  - id: get_slx_sli_api_v1_workspaces__workspace_name__slxs__slx_short_name__sli_get
    intent: Get the v1 SLI for an SLX
    question: What is the SLI for a given SLX in the v1 API?
  - id: push_workspace_alert_rules_api_v1_workspaces__workspace_name__push_alert_rules_post
    intent: Push v1 alert rules for all SLIs with alertConfig
    question: How do I bootstrap Prometheus alert rules for every SLI in a workspace?
  - id: list_sli_runners_api_v1_workspaces__workspace_name__slxs__slx_short_name__sli_runners_get
    intent: List runners and health for an SLI (v1)
    question: Which runners are running an SLI and are they healthy?
  - id: get_slx_sli_api_v3_workspaces__workspace_name__slxs__slx_short_name__sli_get
    intent: Get the SLI for an SLX
    question: What does the SLI look like for a given SLX?
  - id: push_workspace_alert_rules_api_v3_workspaces__workspace_name__push_alert_rules_post
    intent: Push alert rules for all SLIs with alertConfig
    question: How do I push Prometheus alert rules for every SLI in a workspace?
  - id: list_sli_runners_api_v3_workspaces__workspace_name__slxs__slx_short_name__sli_runners_get
    intent: List runners and health for an SLI
    question: Which runners are running an SLI and are they healthy?
  phrasing_ops: 6
  slug: runwhen-slis-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The slo-v4 API from RunWhen — 2 operation(s) for slo-v4.
  name: RunWhen Slo V4 API
  phrasing_intents:
  - id: get_slo_api_v4_workspaces__workspace_name__slxs__slx_short_name__slo_get
    intent: Get an SLX's SLO
    question: What is the SLO attached to an SLX in my workspace?
  - id: delete_slo_api_v4_workspaces__workspace_name__slxs__slx_short_name__slo_delete
    intent: Soft-delete an SLX's SLO
    question: Can I remove the SLO from an SLX without deleting the SLX itself?
  - id: sync_slo_typed_api_v4_workspaces__workspace_name__slos_sync_typed_post
    intent: Upsert an SLO with a typed payload
    question: How do I create or update an SLO using the typed payload format?
  phrasing_ops: 3
  slug: runwhen-slo-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The slx-v4 API from RunWhen — 3 operation(s) for slx-v4.
  name: RunWhen Slx V4 API
  phrasing_intents:
  - id: list_slxs_api_v4_workspaces__workspace_name__slxs_get
    intent: List SLXs in a workspace
    question: Which SLXs exist in my workspace?
  - id: get_slx_api_v4_workspaces__workspace_name__slxs__slx_short_name__get
    intent: Get an SLX
    question: How do I look up an SLX by its short name?
  - id: delete_slx_api_v4_workspaces__workspace_name__slxs__slx_short_name__delete
    intent: Soft-delete an SLX
    question: Can I delete an SLX by its short name?
  - id: sync_slx_typed_api_v4_workspaces__workspace_name__slxs_sync_typed_post
    intent: Upsert an SLX with a typed payload
    question: How do I create or update an SLX with a typed payload?
  phrasing_ops: 4
  slug: runwhen-slx-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The slxs API from RunWhen — 16 operation(s) for slxs.
  name: RunWhen Slxs API
  phrasing_intents:
  - id: list_workspace_slxs_api_v1_workspaces__workspace_name__slxs_get
    intent: List SLXs in a workspace (v1)
    question: What service-level objectives are defined in my workspace?
  - id: get_workspace_slx_api_v1_workspaces__workspace_name__slxs__slx_short_name__get
    intent: Get an SLX by short name (v1)
    question: How do I look up an SLX in my workspace by its short name with the v1 API?
  - id: get_workspace_slx_metrics_api_v1_workspaces__workspace_name__slxs__slx_short_name__metrics_get
    intent: Get lightweight SLX metrics for chart widgets (v1)
    question: How does the v1 chart widget metric endpoint decide which Cortex queries to fire?
  - id: get_file_upload_url_api_v1_workspaces__workspace_name__slxs__slx_short_name__file_upload_url__session_id___path__get
    intent: Get a signed URL to upload a task session file (v1)
    question: How does the robot-runtime library upload a file from a task run to workspace storage?
  - id: list_slx_files_api_v1_workspaces__workspace_name__slxs__slx_short_name__files__session_id__get
    intent: List files in an SLX session (v1)
    question: What files were uploaded in a session of an SLX?
  - id: get_slx_file_api_v1_workspaces__workspace_name__slxs__slx_short_name__files__session_id___path__get
    intent: Get a file from an SLX session (v1)
    question: How do I download one file logged in a session of an SLX?
  - id: get_task_outputs_by_task_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs_task_outputs_get
    intent: Get task outputs by task name across recent runs (v1)
    question: How do I collect the output of one task from every recent run of an SLX?
  - id: get_task_outputs_api_v1_workspaces__workspace_name__slxs__slx_short_name__runbook_runs__run_request_id__task_outputs_get
    intent: Get outputs for one SLX run (v1)
    question: How do I read the output of a single completed run of an SLX?
  phrasing_ops: 16
  slug: runwhen-slxs-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The social-auth API from RunWhen — 6 operation(s) for social-auth.
  name: RunWhen Social Auth API
  phrasing_intents:
  - id: google_login_accounts_google_login__get
    intent: Start a Google sign-in
    question: How do I send a user to Google for OAuth login?
  - id: google_callback_accounts_google_login_callback__get
    intent: Complete a Google OAuth login
    question: How does the Google login callback exchange the authorization code for a token?
  - id: github_login_accounts_github_login__get
    intent: Start a GitHub sign-in
    question: How do I send a user to GitHub for OAuth login?
  - id: github_callback_accounts_github_login_callback__get
    intent: Complete a GitHub OAuth login
    question: How does the GitHub login finish after I authorize my account?
  - id: gitlab_login_accounts_gitlab_login__get
    intent: Start a GitLab sign-in
    question: How do I send a user to GitLab for OAuth login?
  - id: gitlab_callback_accounts_gitlab_login_callback__get
    intent: Complete a GitLab OAuth login
    question: How do I finish signing in with my GitLab account?
  phrasing_ops: 6
  slug: runwhen-social-auth-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The sync API from RunWhen — 14 operation(s) for sync.
  name: RunWhen Sync API
  phrasing_intents:
  - id: sync_slx_api_v1_workspaces__workspace_name__slxs_sync_post
    intent: Upsert an SLX record
    question: How do I sync an SLX record into a workspace?
  - id: delete_slx_api_v1_workspaces__workspace_name__slxs__name__delete
    intent: Soft-delete an SLX
    question: How do I soft-delete an SLX by name?
  - id: reconcile_workspace_tasks_api_v1_workspaces__workspace_name__slxs_reconcile_tasks_post
    intent: Re-reconcile runbook tasks for a workspace
    question: How do I re-run task reconciliation for every runbook in a workspace?
  - id: sync_sli_api_v1_workspaces__workspace_name__slis_sync_post
    intent: Upsert an SLI record
    question: How do I sync an SLI into a workspace?
  - id: delete_sli_api_v1_workspaces__workspace_name__slis__slx_name__delete
    intent: Soft-delete an SLI by its parent SLX name
    question: How do I soft-delete an SLI using its parent SLX name?
  - id: sync_slo_api_v1_workspaces__workspace_name__slos_sync_post
    intent: Upsert an SLO record
    question: How do I sync an SLO into a workspace?
  - id: delete_slo_api_v1_workspaces__workspace_name__slos__slx_name__delete
    intent: Soft-delete an SLO by its parent SLX name
    question: How do I soft-delete an SLO using its parent SLX name?
  - id: sync_runbook_api_v1_workspaces__workspace_name__runbooks_sync_post
    intent: Upsert a Runbook
    question: How do I sync a Runbook into a workspace?
  phrasing_ops: 14
  slug: runwhen-sync-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The tokens API from RunWhen — 8 operation(s) for tokens.
  name: RunWhen Tokens API
  phrasing_intents:
  - id: list_tokens_api_v1_users_tokens_get
    intent: List personal access tokens (v1)
    question: Which personal access tokens do I have on the v1 API?
  - id: create_token_api_v1_users_tokens_create_post
    intent: Create a personal access token (v1)
    question: How do I generate a new personal access token with the v1 API?
  - id: revoke_token_api_v1_users_tokens__token_id__revoke_post
    intent: Revoke a personal access token (v1)
    question: How do I revoke a personal access token with the v1 API?
  - id: delete_token_api_v1_users_tokens__token_id__delete
    intent: Permanently delete a personal access token (v1)
    question: How do I permanently delete a personal access token with the v1 API?
  - id: list_tokens_api_v3_users_tokens_get
    intent: List personal access tokens (v3)
    question: Which personal access tokens exist on the v3 API?
  - id: create_token_api_v3_users_tokens_create_post
    intent: Create a personal access token (v3)
    question: How do I generate a new personal access token with the v3 API?
  - id: revoke_token_api_v3_users_tokens__token_id__revoke_post
    intent: Revoke a personal access token (v3)
    question: How do I revoke a personal access token with the v3 API?
  - id: delete_token_api_v3_users_tokens__token_id__delete
    intent: Permanently delete a personal access token (v3)
    question: How do I permanently delete a personal access token with the v3 API?
  phrasing_ops: 8
  slug: runwhen-tokens-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The tutorials API from RunWhen — 2 operation(s) for tutorials.
  name: RunWhen Tutorials API
  phrasing_intents:
  - id: list_workspace_tutorials_api_v3_workspaces__workspace_name__tutorials_get
    intent: List tutorials (deprecated)
    question: Are the old tutorials still available?
  - id: get_workspace_tutorial_api_v3_workspaces__workspace_name__tutorials__tutorial_name__get
    intent: Get a tutorial (deprecated)
    question: Can I still read a single tutorial?
  phrasing_ops: 2
  slug: runwhen-tutorials-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The users API from RunWhen — 17 operation(s) for users.
  name: RunWhen Users API
  phrasing_intents:
  - id: register_api_v3_users_register_post
    intent: Register a new user account
    question: How do I sign up a new user with an email and password?
  - id: verify_email_api_v3_users_verify_email_post
    intent: Verify a user's email address
    question: How does a user confirm their email address after signing up?
  - id: resend_verification_api_v3_users_resend_verification_post
    intent: Resend a user's verification email
    question: Can I resend the email verification link to a new user?
  - id: forgot_password_api_v3_users_forgot_password_post
    intent: Send a password reset email
    question: How do I trigger a password reset for a user?
  - id: reset_password_api_v3_users_reset_password_post
    intent: Reset a user's password with a token
    question: How do I set a new password after a user clicks a reset link?
  - id: get_csrf_token_api_v3_users_csrf_token_get
    intent: Get a CSRF token for cross-site requests
    question: Where do I get a CSRF token for the frontend?
  - id: login_api_v3_users_login_post
    intent: Log in a user with username and password
    question: How do I authenticate a user with their username and password?
  - id: logout_api_v3_users_logout_post
    intent: Log out the current user
    question: How do I end the current user's session?
  phrasing_ops: 18
  slug: runwhen-users-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The workflow-v4 API from RunWhen — 3 operation(s) for workflow-v4.
  name: RunWhen Workflow V4 API
  phrasing_intents:
  - id: list_workflows_api_v4_workspaces__workspace_name__workflows_get
    intent: List workflows in a workspace
    question: Which workflows are defined in my workspace?
  - id: get_workflow_api_v4_workspaces__workspace_name__workflows__workflow_name__get
    intent: Get a workflow
    question: What does a particular workflow contain?
  - id: delete_workflow_api_v4_workspaces__workspace_name__workflows__workflow_name__delete
    intent: Soft-delete a workflow
    question: Can I remove a workflow without deleting its runs?
  - id: sync_workflow_typed_api_v4_workspaces__workspace_name__workflows_sync_typed_post
    intent: Upsert a workflow with a typed payload
    question: How do I create or update a workflow with a typed payload?
  phrasing_ops: 4
  slug: runwhen-workflow-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The workflows API from RunWhen — 6 operation(s) for workflows.
  name: RunWhen Workflows API
  phrasing_intents:
  - id: list_workflows_api_v3_workspaces__workspace_short_name__workflows_get
    intent: List workflows in a workspace
    question: Which workflows are set up in my RunWhen workspace?
  - id: get_workflow_api_v3_workspaces__workspace_short_name__workflows__workflow_short_name__get
    intent: Get a workflow by short name
    question: How do I look up one workflow by its short name?
  - id: get_workflow_webhook_url_api_v3_workspaces__workspace_short_name__workflows__workflow_short_name__webhook_url_get
    intent: Get a workflow's webhook URL
    question: Where do I send webhook events to trigger a workflow?
  - id: get_workflow_token_api_v3_workspaces__workspace_short_name__workflows__workflow_short_name__token_get
    intent: Get a workflow's webhook token
    question: How do I get the secret token for a workflow's webhook?
  - id: rotate_workflow_token_api_v3_workspaces__workspace_short_name__workflows__workflow_short_name__rotate_token_patch
    intent: Rotate a workflow's webhook token
    question: How do I rotate a workflow's webhook token after it was retrieved?
  - id: run_workflow_api_v3_workspaces__workspace_short_name__workflows__workflow_short_name__run_post
    intent: Run a workflow by webhook
    question: How do I trigger a workflow by sending a webhook event?
  phrasing_ops: 6
  slug: runwhen-workflows-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The workspace-alerts API from RunWhen — 1 operation(s) for workspace-alerts.
  name: RunWhen Workspace Alerts API
  phrasing_intents:
  - id: list_workspace_alerts_api_v3_workspaces__workspace_short_name__alerts_get
    intent: List a workspace's SLI and SLO alerts
    question: Which SLI and SLO alerts are firing in my workspace?
  phrasing_ops: 1
  slug: runwhen-workspace-alerts-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The workspace-v4 API from RunWhen — 1 operation(s) for workspace-v4.
  name: RunWhen Workspace V4 API
  phrasing_intents:
  - id: get_workspace_configuration_api_v4_workspaces__workspace_name__configuration_get
    intent: Get a workspace's configuration
    question: What does the Workspace Configuration page show for my workspace?
  phrasing_ops: 1
  slug: runwhen-workspace-v4-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The workspaces API from RunWhen — 72 operation(s) for workspaces.
  name: RunWhen Workspaces API
  phrasing_intents:
  - id: list_workspaces_api_v1_workspaces_get
    intent: List workspaces I can access
    question: Which workspaces do I have access to?
  - id: create_workspace_api_v1_workspaces_post
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: get_workspace_api_v1_workspaces__workspace_short_name__get
    intent: Get a workspace's details
    question: What are the details of a workspace?
  - id: provisioning_status_api_v1_workspaces_provisioning_status__workspace_name__get
    intent: Check provisioning progress without a DB record
    question: Is my workspace still provisioning, without needing a DB workspace record?
  - id: update_workspace_api_v1_workspaces__workspace_name__patch
    intent: Update a workspace
    question: How do I rename or re-describe a workspace?
  - id: delete_workspace_api_v1_workspaces__workspace_name__delete
    intent: Delete a workspace
    question: How do I delete a workspace with full cleanup?
  - id: get_workspace_configuration_index_api_v1_workspaces__workspace_name__workspace_configuration_index_get
    intent: Get the workspace configuration index
    question: Where is the cached configuration index for a workspace?
  - id: get_workspace_metadata_api_v1_workspaces__workspace_name__metadata_get
    intent: Get workspace metadata from Sobow
    question: What is the index status and task count for my workspace?
  phrasing_ops: 80
  slug: runwhen-workspaces-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The slos API from RunWhen — 4 operation(s) for slos.
  name: RunWhen Slos API
  phrasing_intents:
  - id: get_slx_slo_api_v1_workspaces__workspace_name__slxs__slx_short_name__slo_get
    intent: Get an SLX's SLO (v1)
    question: What is the SLO for an SLX in the v1 API?
  - id: objective_recommendation_api_v1_workspaces__workspace_name__slxs__slx_short_name__slo_objective_recommendation_get
    intent: Recommend an SLO objective for an SLX (v1)
    question: Can the v1 API recommend an SLO objective based on error budget burn rate?
  - id: get_slx_slo_api_v3_workspaces__workspace_name__slxs__slx_short_name__slo_get
    intent: Get an SLX's SLO (v3)
    question: What does the v3 API return for an SLX with no SLO?
  - id: objective_recommendation_api_v3_workspaces__workspace_name__slxs__slx_short_name__slo_objective_recommendation_get
    intent: Recommend an SLO objective for an SLX (v3)
    question: Can the v3 API recommend an SLO objective from historical SLI healthiness?
  phrasing_ops: 4
  slug: runwhen-slos-api
- baseURL: https://papi.beta.runwhen.com
  baseurl_source: declared
  description: The Graph QL API from RunWhen — 1 operation(s) for graph ql.
  name: RunWhen Graph QL API
  phrasing_intents:
  - id: handle_http_get_graphql_get
    intent: Run a GraphQL query over GET
    question: How do I send a GraphQL query in a GET request?
  - id: handle_http_post_graphql_post
    intent: Run a GraphQL query over POST
    question: How do I send a GraphQL query in a POST request?
  phrasing_ops: 2
  slug: runwhen-graph-ql-api
artifact_total: 114
collections:
- collection_type: open
  name: papi alert-query-proxy API
  slug: open-runwhen-alert-query-proxy-api
- collection_type: open
  name: papi alert-query-proxy auth API
  slug: open-runwhen-auth-api
- collection_type: open
  name: papi alert-query-proxy auth-providers API
  slug: open-runwhen-auth-providers-api
- collection_type: open
  name: papi alert-query-proxy auth0 API
  slug: open-runwhen-auth0-api
- collection_type: open
  name: papi alert-query-proxy author API
  slug: open-runwhen-author-api
- collection_type: open
  name: papi alert-query-proxy chat-config API
  slug: open-runwhen-chat-config-api
- collection_type: open
  name: papi alert-query-proxy codebundles API
  slug: open-runwhen-codebundles-api
- collection_type: open
  name: papi alert-query-proxy codecollections API
  slug: open-runwhen-codecollections-api
- collection_type: open
  name: papi alert-query-proxy comments API
  slug: open-runwhen-comments-api
- collection_type: open
  name: papi alert-query-proxy configuration API
  slug: open-runwhen-configuration-api
- collection_type: open
  name: papi alert-query-proxy explorer API
  slug: open-runwhen-explorer-api
- collection_type: open
  name: papi alert-query-proxy Graphql API
  slug: open-runwhen-graphql-api
- collection_type: open
  name: papi alert-query-proxy health API
  slug: open-runwhen-health-api
- collection_type: open
  name: papi alert-query-proxy internal API
  slug: open-runwhen-internal-api
- collection_type: open
  name: papi alert-query-proxy issue-occurrences API
  slug: open-runwhen-issue-occurrences-api
- collection_type: open
  name: papi alert-query-proxy issues API
  slug: open-runwhen-issues-api
- collection_type: open
  name: papi alert-query-proxy jwks API
  slug: open-runwhen-jwks-api
- collection_type: open
  name: papi alert-query-proxy llm-config API
  slug: open-runwhen-llm-config-api
- collection_type: open
  name: papi alert-query-proxy notes (deprecated v3) API
  slug: open-runwhen-notes-deprecated-v3-api
- collection_type: open
  name: papi alert-query-proxy notes-import-v4 API
  slug: open-runwhen-notes-import-v4-api
- collection_type: open
  name: papi alert-query-proxy notes-v4 API
  slug: open-runwhen-notes-v4-api
- collection_type: open
  name: papi alert-query-proxy oauth-server API
  slug: open-runwhen-oauth-server-api
- collection_type: open
  name: papi alert-query-proxy persona-v4 API
  slug: open-runwhen-persona-v4-api
- collection_type: open
  name: papi alert-query-proxy personas API
  slug: open-runwhen-personas-api
- collection_type: open
  name: papi alert-query-proxy profile API
  slug: open-runwhen-profile-api
- collection_type: open
  name: papi alert-query-proxy run-requests API
  slug: open-runwhen-run-requests-api
- collection_type: open
  name: papi alert-query-proxy run-sessions API
  slug: open-runwhen-run-sessions-api
- collection_type: open
  name: papi alert-query-proxy runbook-v4 API
  slug: open-runwhen-runbook-v4-api
- collection_type: open
  name: papi alert-query-proxy runbooks API
  slug: open-runwhen-runbooks-api
- collection_type: open
  name: papi alert-query-proxy runners API
  slug: open-runwhen-runners-api
- collection_type: open
  name: papi alert-query-proxy rwfs API
  slug: open-runwhen-rwfs-api
- collection_type: open
  name: papi alert-query-proxy rwsupport API
  slug: open-runwhen-rwsupport-api
- collection_type: open
  name: papi alert-query-proxy rwsupport-prompt-hub API
  slug: open-runwhen-rwsupport-prompt-hub-api
- collection_type: open
  name: papi alert-query-proxy rwsupport-scrubhub API
  slug: open-runwhen-rwsupport-scrubhub-api
- collection_type: open
  name: papi alert-query-proxy slack API
  slug: open-runwhen-slack-api
- collection_type: open
  name: papi alert-query-proxy sli-v4 API
  slug: open-runwhen-sli-v4-api
- collection_type: open
  name: papi alert-query-proxy slis API
  slug: open-runwhen-slis-api
- collection_type: open
  name: papi alert-query-proxy slo-v4 API
  slug: open-runwhen-slo-v4-api
- collection_type: open
  name: papi alert-query-proxy slos API
  slug: open-runwhen-slos-api
- collection_type: open
  name: papi alert-query-proxy slx-v4 API
  slug: open-runwhen-slx-v4-api
- collection_type: open
  name: papi alert-query-proxy slxs API
  slug: open-runwhen-slxs-api
- collection_type: open
  name: papi alert-query-proxy social-auth API
  slug: open-runwhen-social-auth-api
- collection_type: open
  name: papi alert-query-proxy sync API
  slug: open-runwhen-sync-api
- collection_type: open
  name: papi alert-query-proxy tokens API
  slug: open-runwhen-tokens-api
- collection_type: open
  name: papi alert-query-proxy tutorials API
  slug: open-runwhen-tutorials-api
- collection_type: open
  name: papi alert-query-proxy users API
  slug: open-runwhen-users-api
- collection_type: open
  name: papi alert-query-proxy workflow-v4 API
  slug: open-runwhen-workflow-v4-api
- collection_type: open
  name: papi alert-query-proxy workflows API
  slug: open-runwhen-workflows-api
- collection_type: open
  name: papi alert-query-proxy workspace-alerts API
  slug: open-runwhen-workspace-alerts-api
- collection_type: open
  name: papi alert-query-proxy workspace-v4 API
  slug: open-runwhen-workspace-v4-api
- collection_type: open
  name: papi alert-query-proxy workspaces API
  slug: open-runwhen-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/runwhen/plans/runwhen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runwhen-plans-pricing.yml
- group: docs
  href: https://artifacts.apis.io/runwhen/openapi/_original/runwhen-papi-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/runwhen-papi-openapi-original.json
- group: other
  href: https://artifacts.apis.io/runwhen/overlays/runwhen-papi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/runwhen-papi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/runwhen/authentication/runwhen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runwhen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runwhen/scopes/runwhen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/runwhen-scopes.yml
- group: agent
  href: https://artifacts.apis.io/runwhen/agentic-access/runwhen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runwhen-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/runwhen/mcp/runwhen-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/runwhen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/runwhen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/runwhen/packages/runwhen-packages.yml
  title: ''
  type: Packages
  url: packages/runwhen-packages.yml
- group: agent
  href: https://artifacts.apis.io/runwhen/well-known/runwhen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runwhen-well-known.yml
- group: design
  href: https://artifacts.apis.io/runwhen/conventions/runwhen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runwhen-conventions.yml
- group: design
  href: https://artifacts.apis.io/runwhen/errors/runwhen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runwhen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runwhen/data-model/runwhen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runwhen-data-model.yml
- group: design
  href: https://artifacts.apis.io/runwhen/conformance/runwhen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runwhen-conformance.yml
- group: design
  href: https://artifacts.apis.io/runwhen/lifecycle/runwhen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runwhen-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://runwhen.statuspage.io
- group: agent
  href: https://artifacts.apis.io/runwhen/llms/runwhen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runwhen-llms.txt
- group: auth
  href: https://artifacts.apis.io/runwhen/security/runwhen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runwhen-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.runwhen.com/public/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runwhen.com/public/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runwhen.com/docs/use/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runwhen.com/docs/install/quick-start
- group: company
  title: ''
  type: Blog
  url: https://runwhen.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://runwhen.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.runwhen.com/beta
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runwhen.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runwhen-contrib
- group: company
  title: ''
  type: Website
  url: https://runwhen.com
- group: other
  href: https://artifacts.apis.io/runwhen/privacy/runwhen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runwhen-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runwhen-contrib/runwhen-platform-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runwhen-contrib/runwhen-plugins
created: '2026-07-17'
description: RunWhen is an AI platform for building safe-for-production agents that triage alerts, remediate infrastructure, analyze cost, and answer questions about production systems. Engineering teams compose reusable "Skills" (CodeBundles) into agents that run standalone or from Claude, Cursor, and VS Code via the RunWhen Platform MCP server. The RunWhen Platform API (PAPI) is a versioned REST API (OpenAPI 3.1, 417 operations) over workspaces, SLXs/SLIs/SLOs, runbooks, run sessions, issues, personas, and workflows, authenticated with JWT bearer tokens and an OAuth/OIDC authorization server. RunWhen was surfaced as a Seedcamp portfolio company and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: RunWhen Finops
  primary_unit: license
  service_category: ''
  slug: runwhen-finops
  template: false
image: https://runwhen.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.beta.runwhen.com over HTTP.
  name: RunWhen MCP Server
  slug: runwhen-platform-mcp
modified: '2026-07-21'
name: RunWhen
nav: Providers
network: true
overview: 'RunWhen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Alert Query Proxy API, Auth API, Auth Providers API, and 48 more. Tagged areas include Company, AIOps, SRE, DevOps, and Observability.


  The RunWhen catalog on APIs.io includes 1 Spectral governance ruleset.


  RunWhen''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: RunWhen Plans Pricing
  plan_count: 5
  slug: runwhen-plans-pricing
- name: RunWhen Price Estimates
  plan_count: 0
  slug: runwhen-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: RunWhen API Rules
  rule_count: 55
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 21
  slug: runwhen-rules
scopes:
- name: RunWhen Scopes
  scope_count: 3
  slug: runwhen-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.11
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 51.9
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 2.0
      total: 51
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/runwhen/runwhen-2026-08-17T081659.png
security:
- kind: authentication
  name: RunWhen Authentication
  slug: runwhen-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RunWhen Domain Security
  slug: runwhen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Manage RunWhen API tokens
  slug: runwhen-manage-api-tokens
  url: https://artifacts.apis.io/runwhen/skills/runwhen-manage-api-tokens.md
- name: Run a RunWhen diagnostic runbook
  slug: runwhen-run-diagnostic-runbook
  url: https://artifacts.apis.io/runwhen/skills/runwhen-run-diagnostic-runbook.md
- name: Triage a RunWhen workspace issue
  slug: runwhen-triage-workspace-issue
  url: https://artifacts.apis.io/runwhen/skills/runwhen-triage-workspace-issue.md
slug: runwhen
tags:
- Company
- AIOps
- SRE
- DevOps
- Observability
- Incident Response
- AI Agents
- Kubernetes
- Automation
- MCP
- Incident Management
website: https://runwhen.com
---
