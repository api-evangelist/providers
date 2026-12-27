---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 3
  name: Simplex Agentic Access
  operation_count: 140
  slug: simplex-sh-agentic-access
  summary_line: 140 operations · 77 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: 'Stateless Streamable HTTP MCP server exposed at POST /mcp on a Simplex deployment, offering filesystem and audit tools (list_files, read_file, write_files, grep, file_history, diff, presign_download, '
  name: Simplex Git MCP Server
  slug: simplex-git-mcp
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Add 2fa Config API from Simplex, for add 2fa config.
  name: Simplex Add 2fa Config API
  slug: simplex-sh-add-2fa-config-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Add Custom Dom Elements API from Simplex, for add custom dom elements.
  name: Simplex Add Custom Dom Elements API
  slug: simplex-sh-add-custom-dom-elements-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Admin API from Simplex, for admin.
  name: Simplex Admin API
  slug: simplex-sh-admin-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Agentic API from Simplex, for agentic.
  name: Simplex Agentic API
  slug: simplex-sh-agentic-api
- baseURL: https://git.simplex.sh
  baseurl_source: declared
  description: The Auth API from Simplex, for auth.
  name: Simplex Auth API
  slug: simplex-sh-auth-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Captcha Exists API from Simplex, for captcha exists.
  name: Simplex Captcha Exists API
  slug: simplex-sh-captcha-exists-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Capture Login Session API from Simplex, for capture login session.
  name: Simplex Capture Login Session API
  slug: simplex-sh-capture-login-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Cli Auth API from Simplex, for cli auth.
  name: Simplex Cli Auth API
  slug: simplex-sh-cli-auth-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Click And Download API from Simplex, for click and download.
  name: Simplex Click And Download API
  slug: simplex-sh-click-and-download-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Click And Upload API from Simplex, for click and upload.
  name: Simplex Click And Upload API
  slug: simplex-sh-click-and-upload-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Click API from Simplex, for click.
  name: Simplex Click API
  slug: simplex-sh-click-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Close Session API from Simplex, for close session.
  name: Simplex Close Session API
  slug: simplex-sh-close-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Close Session From Dashboard API from Simplex, for close session from dashboard.
  name: Simplex Close Session From Dashboard API
  slug: simplex-sh-close-session-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Close Workflow Session API from Simplex, for close workflow session.
  name: Simplex Close Workflow Session API
  slug: simplex-sh-close-workflow-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Close Workflow Session From Dashboard API from Simplex, for close workflow session from dashboard.
  name: Simplex Close Workflow Session From Dashboard API
  slug: simplex-sh-close-workflow-session-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Create Custom Tool API from Simplex, for create custom tool.
  name: Simplex Create Custom Tool API
  slug: simplex-sh-create-custom-tool-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Create Custom Tool From Dashboard API from Simplex, for create custom tool from dashboard.
  name: Simplex Create Custom Tool From Dashboard API
  slug: simplex-sh-create-custom-tool-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Create Session API from Simplex, for create session.
  name: Simplex Create Session API
  slug: simplex-sh-create-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Delete Credential API from Simplex, for delete credential.
  name: Simplex Delete Credential API
  slug: simplex-sh-delete-credential-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Delete Custom Tool API from Simplex, for delete custom tool.
  name: Simplex Delete Custom Tool API
  slug: simplex-sh-delete-custom-tool-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Delete Custom Tool From Dashboard API from Simplex, for delete custom tool from dashboard.
  name: Simplex Delete Custom Tool From Dashboard API
  slug: simplex-sh-delete-custom-tool-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Delete Text API from Simplex, for delete text.
  name: Simplex Delete Text API
  slug: simplex-sh-delete-text-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Dev Sessions API from Simplex, for dev sessions.
  name: Simplex Dev Sessions API
  slug: simplex-sh-dev-sessions-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Download From Link API from Simplex, for download from link.
  name: Simplex Download From Link API
  slug: simplex-sh-download-from-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Download Playground Session Replay API from Simplex, for download playground session replay.
  name: Simplex Download Playground Session Replay API
  slug: simplex-sh-download-playground-session-replay-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Download Session Files API from Simplex, for download session files.
  name: Simplex Download Session Files API
  slug: simplex-sh-download-session-files-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Download Session Replay API from Simplex, for download session replay.
  name: Simplex Download Session Replay API
  slug: simplex-sh-download-session-replay-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Downloads API from Simplex, for downloads.
  name: Simplex Downloads API
  slug: simplex-sh-downloads-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Editor Interrupt API from Simplex, for editor interrupt.
  name: Simplex Editor Interrupt API
  slug: simplex-sh-editor-interrupt-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Editor Start Recording API from Simplex, for editor start recording.
  name: Simplex Editor Start Recording API
  slug: simplex-sh-editor-start-recording-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Editor Stop Recording API from Simplex, for editor stop recording.
  name: Simplex Editor Stop Recording API
  slug: simplex-sh-editor-stop-recording-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Element Finder API API from Simplex, for element finder api.
  name: Simplex Element Finder API
  slug: simplex-sh-element-finder-api-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Enqueue Actions API from Simplex, for enqueue actions.
  name: Simplex Enqueue Actions API
  slug: simplex-sh-enqueue-actions-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Enqueue Actions Status API from Simplex, for enqueue actions status.
  name: Simplex Enqueue Actions Status API
  slug: simplex-sh-enqueue-actions-status-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Exists API from Simplex, for exists.
  name: Simplex Exists API
  slug: simplex-sh-exists-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Extract Text API from Simplex, for extract text.
  name: Simplex Extract Text API
  slug: simplex-sh-extract-text-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Fill Pa API from Simplex, for fill pa.
  name: Simplex Fill Pa API
  slug: simplex-sh-fill-pa-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Generate 2fa Regex API from Simplex, for generate 2fa regex.
  name: Simplex Generate 2fa Regex API
  slug: simplex-sh-generate-2fa-regex-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Generate Playground Code Link API from Simplex, for generate playground code link.
  name: Simplex Generate Playground Code Link API
  slug: simplex-sh-generate-playground-code-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Generate Playground Share Link API from Simplex, for generate playground share link.
  name: Simplex Generate Playground Share Link API
  slug: simplex-sh-generate-playground-share-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Generate Share Link API from Simplex, for generate share link.
  name: Simplex Generate Share Link API
  slug: simplex-sh-generate-share-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Agent Clickable Elements API from Simplex, for get agent clickable elements.
  name: Simplex Get Agent Clickable Elements API
  slug: simplex-sh-get-agent-clickable-elements-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Clinical Questions API from Simplex, for get clinical questions.
  name: Simplex Get Clinical Questions API
  slug: simplex-sh-get-clinical-questions-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Code From Share Link API from Simplex, for get code from share link.
  name: Simplex Get Code From Share Link API
  slug: simplex-sh-get-code-from-share-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Custom Tools API from Simplex, for get custom tools.
  name: Simplex Get Custom Tools API
  slug: simplex-sh-get-custom-tools-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Dialog Message API from Simplex, for get dialog message.
  name: Simplex Get Dialog Message API
  slug: simplex-sh-get-dialog-message-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Dropdown Options API from Simplex, for get dropdown options.
  name: Simplex Get Dropdown Options API
  slug: simplex-sh-get-dropdown-options-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Graphql Auth API from Simplex, for get graphql auth.
  name: Simplex Get Graphql Auth API
  slug: simplex-sh-get-graphql-auth-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Logs Url API from Simplex, for get logs url.
  name: Simplex Get Logs Url API
  slug: simplex-sh-get-logs-url-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Network Response Action API from Simplex, for get network response action.
  name: Simplex Get Network Response Action API
  slug: simplex-sh-get-network-response-action-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Network Response API from Simplex, for get network response.
  name: Simplex Get Network Response API
  slug: simplex-sh-get-network-response-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Page Url API from Simplex, for get page url.
  name: Simplex Get Page Url API
  slug: simplex-sh-get-page-url-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Playground Session Logs API from Simplex, for get playground session logs.
  name: Simplex Get Playground Session Logs API
  slug: simplex-sh-get-playground-session-logs-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Playground Session Status API from Simplex, for get playground session status.
  name: Simplex Get Playground Session Status API
  slug: simplex-sh-get-playground-session-status-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Data From Link API from Simplex, for get session data from link.
  name: Simplex Get Session Data From Link API
  slug: simplex-sh-get-session-data-from-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Logs API from Simplex, for get session logs.
  name: Simplex Get Session Logs API
  slug: simplex-sh-get-session-logs-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Logs From Link API from Simplex, for get session logs from link.
  name: Simplex Get Session Logs From Link API
  slug: simplex-sh-get-session-logs-from-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Logs New API from Simplex, for get session logs new.
  name: Simplex Get Session Logs New API
  slug: simplex-sh-get-session-logs-new-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Logs New From Link API from Simplex, for get session logs new from link.
  name: Simplex Get Session Logs New From Link API
  slug: simplex-sh-get-session-logs-new-from-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Store API from Simplex, for get session store.
  name: Simplex Get Session Store API
  slug: simplex-sh-get-session-store-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Store From Dashboard API from Simplex, for get session store from dashboard.
  name: Simplex Get Session Store From Dashboard API
  slug: simplex-sh-get-session-store-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Video API from Simplex, for get session video.
  name: Simplex Get Session Video API
  slug: simplex-sh-get-session-video-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Session Video From Link API from Simplex, for get session video from link.
  name: Simplex Get Session Video From Link API
  slug: simplex-sh-get-session-video-from-link-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Viewing Url API from Simplex, for get viewing url.
  name: Simplex Get Viewing Url API
  slug: simplex-sh-get-viewing-url-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Get Viewing Url Playground API from Simplex, for get viewing url playground.
  name: Simplex Get Viewing Url Playground API
  slug: simplex-sh-get-viewing-url-playground-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Goto API from Simplex, for goto.
  name: Simplex Goto API
  slug: simplex-sh-goto-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Hover API from Simplex, for hover.
  name: Simplex Hover API
  slug: simplex-sh-hover-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Insert Into Workflow API from Simplex, for insert into workflow.
  name: Simplex Insert Into Workflow API
  slug: simplex-sh-insert-into-workflow-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Interrupt API from Simplex, for interrupt.
  name: Simplex Interrupt API
  slug: simplex-sh-interrupt-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The List Credentials API from Simplex, for list credentials.
  name: Simplex List Credentials API
  slug: simplex-sh-list-credentials-api
- baseURL: https://git.simplex.sh
  baseurl_source: declared
  description: The Mcp API from Simplex, for mcp.
  name: Simplex MCP API
  slug: simplex-sh-mcp-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Modal Test API from Simplex, for modal test.
  name: Simplex Modal Test API
  slug: simplex-sh-modal-test-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Multi Agent API from Simplex, for multi agent.
  name: Simplex Multi Agent API
  slug: simplex-sh-multi-agent-api
- baseURL: https://git.simplex.sh
  baseurl_source: declared
  description: The Orgs API from Simplex, for orgs.
  name: Simplex Orgs API
  slug: simplex-sh-orgs-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Pa Submissions API from Simplex, for pa submissions.
  name: Simplex Pa Submissions API
  slug: simplex-sh-pa-submissions-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Pause API from Simplex, for pause.
  name: Simplex Pause API
  slug: simplex-sh-pause-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Press Enter API from Simplex, for press enter.
  name: Simplex Press Enter API
  slug: simplex-sh-press-enter-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Press Tab API from Simplex, for press tab.
  name: Simplex Press Tab API
  slug: simplex-sh-press-tab-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Prompt API from Simplex, for prompt.
  name: Simplex Prompt API
  slug: simplex-sh-prompt-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Received Faxes API from Simplex, for received faxes.
  name: Simplex Received Faxes API
  slug: simplex-sh-received-faxes-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Reload API from Simplex, for reload.
  name: Simplex Reload API
  slug: simplex-sh-reload-api
- baseURL: https://git.simplex.sh
  baseurl_source: declared
  description: The Repos API from Simplex, for repos.
  name: Simplex Repos API
  slug: simplex-sh-repos-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Restart Capture Mode API from Simplex, for restart capture mode.
  name: Simplex Restart Capture Mode API
  slug: simplex-sh-restart-capture-mode-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Resume Session API from Simplex, for resume session.
  name: Simplex Resume Session API
  slug: simplex-sh-resume-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Retrieve Generated Code API from Simplex, for retrieve generated code.
  name: Simplex Retrieve Generated Code API
  slug: simplex-sh-retrieve-generated-code-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Retrieve Session Logs API from Simplex, for retrieve session logs.
  name: Simplex Retrieve Session Logs API
  slug: simplex-sh-retrieve-session-logs-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Retrieve Session Replay API from Simplex, for retrieve session replay.
  name: Simplex Retrieve Session Replay API
  slug: simplex-sh-retrieve-session-replay-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Run Agent API from Simplex, for run agent.
  name: Simplex Run Agent API
  slug: simplex-sh-run-agent-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Run Generated Code API from Simplex, for run generated code.
  name: Simplex Run Generated Code API
  slug: simplex-sh-run-generated-code-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Run Playground Code API from Simplex, for run playground code.
  name: Simplex Run Playground Code API
  slug: simplex-sh-run-playground-code-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Run Workflow API from Simplex, for run workflow.
  name: Simplex Run Workflow API
  slug: simplex-sh-run-workflow-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Run Workflow From Dashboard API from Simplex, for run workflow from dashboard.
  name: Simplex Run Workflow From Dashboard API
  slug: simplex-sh-run-workflow-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Run Workflow Status API from Simplex, for run workflow status.
  name: Simplex Run Workflow Status API
  slug: simplex-sh-run-workflow-status-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Screenshot API from Simplex, for screenshot.
  name: Simplex Screenshot API
  slug: simplex-sh-screenshot-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Scroll API from Simplex, for scroll.
  name: Simplex Scroll API
  slug: simplex-sh-scroll-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Scroll To Element API from Simplex, for scroll to element.
  name: Simplex Scroll To Element API
  slug: simplex-sh-scroll-to-element-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Search Drugs API from Simplex, for search drugs.
  name: Simplex Search Drugs API
  slug: simplex-sh-search-drugs-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Search Workflows API from Simplex, for search workflows.
  name: Simplex Search Workflows API
  slug: simplex-sh-search-workflows-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Select Dropdown Option API from Simplex, for select dropdown option.
  name: Simplex Select Dropdown Option API
  slug: simplex-sh-select-dropdown-option-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Session API from Simplex, for session.
  name: Simplex Session API
  slug: simplex-sh-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Session Files API from Simplex, for session files.
  name: Simplex Session Files API
  slug: simplex-sh-session-files-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Session Replay Url API from Simplex, for session replay url.
  name: Simplex Session Replay Url API
  slug: simplex-sh-session-replay-url-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Set Dialog Settings API from Simplex, for set dialog settings.
  name: Simplex Set Dialog Settings API
  slug: simplex-sh-set-dialog-settings-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Start Capture Mode API from Simplex, for start capture mode.
  name: Simplex Start Capture Mode API
  slug: simplex-sh-start-capture-mode-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Start Dev Editor API from Simplex, for start dev editor.
  name: Simplex Start Dev Editor API
  slug: simplex-sh-start-dev-editor-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Start Editor API from Simplex, for start editor.
  name: Simplex Start Editor API
  slug: simplex-sh-start-editor-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Start Editor Session API from Simplex, for start editor session.
  name: Simplex Start Editor Session API
  slug: simplex-sh-start-editor-session-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Start Recording API from Simplex, for start recording.
  name: Simplex Start Recording API
  slug: simplex-sh-start-recording-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Stop Capture Mode API from Simplex, for stop capture mode.
  name: Simplex Stop Capture Mode API
  slug: simplex-sh-stop-capture-mode-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Stop Recording API from Simplex, for stop recording.
  name: Simplex Stop Recording API
  slug: simplex-sh-stop-recording-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Store Credential API from Simplex, for store credential.
  name: Simplex Store Credential API
  slug: simplex-sh-store-credential-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Store Credential From Dashboard API from Simplex, for store credential from dashboard.
  name: Simplex Store Credential From Dashboard API
  slug: simplex-sh-store-credential-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Submit Pa API from Simplex, for submit pa.
  name: Simplex Submit Pa API
  slug: simplex-sh-submit-pa-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Telnyx Fax Webhook API from Simplex, for telnyx fax webhook.
  name: Simplex Telnyx Fax Webhook API
  slug: simplex-sh-telnyx-fax-webhook-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Test Auth API from Simplex, for test auth.
  name: Simplex Test Auth API
  slug: simplex-sh-test-auth-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Test Webhook API from Simplex, for test webhook.
  name: Simplex Test Webhook API
  slug: simplex-sh-test-webhook-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Type API from Simplex, for type.
  name: Simplex Type API
  slug: simplex-sh-type-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Update Custom Tool API from Simplex, for update custom tool.
  name: Simplex Update Custom Tool API
  slug: simplex-sh-update-custom-tool-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Update Custom Tool From Dashboard API from Simplex, for update custom tool from dashboard.
  name: Simplex Update Custom Tool From Dashboard API
  slug: simplex-sh-update-custom-tool-from-dashboard-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Wait API from Simplex, for wait.
  name: Simplex Wait API
  slug: simplex-sh-wait-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Wait For Captcha API from Simplex, for wait for captcha.
  name: Simplex Wait For Captcha API
  slug: simplex-sh-wait-for-captcha-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Workflow API from Simplex, for workflow.
  name: Simplex Workflow API
  slug: simplex-sh-workflow-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Workflow Files API from Simplex, for workflow files.
  name: Simplex Workflow Files API
  slug: simplex-sh-workflow-files-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Write API from Simplex, for write.
  name: Simplex Write API
  slug: simplex-sh-write-api
- baseURL: https://api.simplex.sh
  baseurl_source: declared
  description: The Health API from Simplex, for health.
  name: Simplex Health API
  slug: simplex-sh-health-api
artifact_total: 150
common:
- group: other
  href: https://artifacts.apis.io/simplex-sh/capabilities/simplex-sh-capability-edges.yml
  title: Simplex Business Capability Map
  type: CapabilityMap
  url: capabilities/simplex-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simplex-sh/llms/simplex-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplex-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/simplex-sh/agentic-access/simplex-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplex-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/simplex-sh/rate-limits/simplex-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplex-sh-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/simplex-sh/rules/simplex-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/simplex-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/simplex-sh/json-ld/simplex-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplex-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplex-sh/vocabulary/simplex-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplex-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplex-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplex-sh/data-model/simplex-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplex-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplex-sh/conventions/simplex-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplex-sh-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.simplex.sh/
- group: auth
  href: https://artifacts.apis.io/simplex-sh/security/simplex-sh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simplex-sh-trust-center.yml
- group: design
  href: https://artifacts.apis.io/simplex-sh/errors/simplex-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplex-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplex-sh/conformance/simplex-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplex-sh-conformance.yml
- group: build
  href: https://artifacts.apis.io/simplex-sh/mcp/simplex-sh-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/simplex-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simplex-sh/mcp/simplex-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplex-sh-mcp.yml
- group: other
  href: https://artifacts.apis.io/simplex-sh/hosts/simplex-sh-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplex-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplex-sh/vendors/simplex-sh-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplex-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/simplex-sh/packages/simplex-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/simplex-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/simplex-sh/packages/simplex-sh-packages.yml
  title: ''
  type: Packages
  url: packages/simplex-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/simplex-sh/authentication/simplex-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplex-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplex-sh/security/simplex-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplex-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplex.sh
- group: docs
  title: ''
  type: Documentation
  url: https://www.simplex.sh/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.simplex.sh/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.simplex.sh/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplexlabs
created: '2026-12-23'
description: Simplex (simplex.sh, a Y Combinator-backed company) builds fast, headless infrastructure for hosting and working with git repositories. It works with stock git over SSH and HTTPS alongside a JSON REST API at git.simplex.sh for repositories, branches and branch protection, trees, blobs and commits, pull requests, reviews and server-side merges, plus ephemeral repo-scoped JWT tokens for agent sandboxes and a built-in remote MCP server. Each customer runs on single-tenant infrastructure. A separate browser-automation service (Element Finder API) is also served at api.simplex.sh.
json_schemas:
- name: Body_agentic_endpoint_agentic_post
  property_count: 6
  slug: simplex-sh-body-agentic-endpoint-agentic-post
- name: Body_fill_pa_fill_pa_post
  property_count: 12
  slug: simplex-sh-body-fill-pa-fill-pa-post
- name: Body_multi_agent_endpoint_multi_agent_post
  property_count: 5
  slug: simplex-sh-body-multi-agent-endpoint-multi-agent-post
- name: Body_run_workflow_from_dashboard_run_workflow_from_dashboard_post
  property_count: 5
  slug: simplex-sh-body-run-workflow-from-dashboard-run-workflow-from-dashboard-post
- name: Body_run_workflow_run_workflow_post
  property_count: 7
  slug: simplex-sh-body-run-workflow-run-workflow-post
- name: CreateWorkflowRequest
  property_count: 6
  slug: simplex-sh-create-workflow-request
- name: PostApiReposRepoPullsNumberCommentsRequest
  property_count: 4
  slug: simplex-sh-post-api-repos-repo-pulls-number-comments-request
- name: PostApiReposRepoPullsRequest
  property_count: 4
  slug: simplex-sh-post-api-repos-repo-pulls-request
- name: PostApiReposRepoTokensRequest
  property_count: 3
  slug: simplex-sh-post-api-repos-repo-tokens-request
- name: PostApiReposRequest
  property_count: 4
  slug: simplex-sh-post-api-repos-request
- name: PostMcpResponse
  property_count: 1
  slug: simplex-sh-post-mcp-response
- name: PutApiReposRepoBranchesBranchRequest
  property_count: 3
  slug: simplex-sh-put-api-repos-repo-branches-branch-request
jsonld:
- class_count: 81
  name: Simplex Sh Context
  property_count: 73
  slug: simplex-sh-context
layout: provider
mcp_servers:
- description: Stateless Streamable HTTP MCP server at POST /mcp on a Simplex deployment (per-tenant deployments are served at <org>.git.simplex.sh), with filesystem and audit tools scoped by the bearer token; a rep
  name: Simplex Git MCP Server
  slug: simplex-git-mcp-server
modified: '2026-12-23'
name: Simplex
nav: Providers
network: true
overview: 'Simplex publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 126 APIs, including Add 2fa Config API, Add Custom Dom Elements API, Admin API, and 123 more. Tagged areas include Company, Version Control, Developer Tools, Infrastructure, and AI Agents.


  The Simplex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Simplex''s developer surface includes authentication, documentation, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Simplex Plans Pricing
  plan_count: 0
  slug: simplex-sh-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Simplex Rate Limits
  slug: simplex-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Simplex API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 7
  slug: simplex-sh-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.2
    catalog_earned_first_party: 8.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 126
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Simplex Authentication
  slug: simplex-sh-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Simplex Domain Security
  slug: simplex-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Simplex Trust Center
  slug: simplex-sh-trust-center
  summary_line: HIPAA, SOC 2
skill_count: 3
skills:
- name: simplex-sh-agent-pull-request
  slug: simplex-sh-agent-pull-request
  url: https://artifacts.apis.io/simplex-sh/skills/simplex-sh-agent-pull-request.md
- name: simplex-sh-read-repo-without-cloning
  slug: simplex-sh-read-repo-without-cloning
  url: https://artifacts.apis.io/simplex-sh/skills/simplex-sh-read-repo-without-cloning.md
- name: simplex-sh-setup-capture-session
  slug: simplex-sh-setup-capture-session
  url: https://artifacts.apis.io/simplex-sh/skills/simplex-sh-setup-capture-session.md
slug: simplex-sh
tags:
- Company
- Version Control
- Developer Tools
- Infrastructure
- AI Agents
- MCP
- Browser Automation
website: https://simplex.sh
---
