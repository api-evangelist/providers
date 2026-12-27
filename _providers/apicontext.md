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
  - rate-limits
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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 157
  human_in_the_loop: 3
  name: APIContext Agentic Access
  operation_count: 334
  slug: apicontext-agentic-access
  summary_line: 334 operations · 157 acting · 3 human-in-the-loop
api_count: 5
apis:
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage monitoring schedules, the locations they run from, and scheduled downtimes at both schedule and organization level. 23 operations — the largest single capability in the contract.
  name: APIContext Schedules API
  phrasing_intents:
  - id: list-schedules
    intent: List schedules (v3)
    question: Which schedules are running my monitors in the v3 API?
  - id: create-schedule
    intent: Create a schedule (v3)
    question: How do I run a set of monitors on a recurring schedule?
  - id: get-schedule
    intent: Get a schedule (v3)
    question: What frequency and targets does a particular schedule have?
  - id: update-schedule
    intent: Update a schedule (v3)
    question: How do I change the frequency of an existing schedule?
  - id: delete-schedule
    intent: Delete a schedule (v3)
    question: How do I stop a schedule from running?
  - id: add-call-to-schedule
    intent: Add a monitor to a schedule
    question: How do I add a single monitor to an existing schedule?
  - id: remove-call-from-schedule
    intent: Remove a monitor from a schedule
    question: How do I take a monitor off a schedule without deleting the schedule?
  - id: list-schedules-by-call
    intent: List schedules that run a monitor
    question: Which schedules include a particular monitor?
  phrasing_ops: 23
  slug: apicontext-schedules-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Create and run multi-step workflows that chain API calls together to simulate a customer journey, passing variables between steps. 11 operations.
  name: APIContext Workflows API
  phrasing_intents:
  - id: get-workflow-locations
    intent: List the locations a workflow runs against
    question: Which locations does a workflow execute against?
  - id: run-workflow
    intent: Run a workflow against specific locations
    question: How do I trigger a workflow against certain locations?
  - id: list-workflows-by-call
    intent: List workflows that reference an API call
    question: Which workflows use a particular API call?
  - id: list-workflows
    intent: List all workflows in a project
    question: What workflows exist in my project?
  - id: create-workflow
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: get-workflow-result
    intent: Get a single workflow result
    question: How do I fetch one workflow result by its key?
  - id: list-workflow-results-by-workflow
    intent: List results for a workflow
    question: What results has a workflow produced?
  - id: get-workflow
    intent: Get a workflow
    question: How do I view one workflow's definition?
  phrasing_ops: 11
  slug: apicontext-workflows-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Retrieve individual monitoring results, their response content, screenshots and packet captures, by call or by webhook. 10 operations.
  name: APIContext Results API
  phrasing_intents:
  - id: get-result-content
    intent: Download a result's raw content
    question: Can I fetch the raw body of a test result?
  - id: get-result-screenshot
    intent: Get a screenshot of a result
    question: Can I get the screenshot taken during a test run?
  - id: list-results
    intent: List results for a project
    question: What results have been recorded in my project?
  - id: list-results-by-call
    intent: List results for one API call
    question: Can I see every result for a single API call?
  - id: list-results-by-hook
    intent: List results for one webhook
    question: Can I list the results of a single webhook?
  - id: get-result
    intent: Get one result
    question: Can I fetch a single test result with its request and response?
  - id: getApi2ResultsByResultKeyStrContent
    intent: Download a result's raw response body
    question: Can I download just the raw response body of a result?
  - id: get-result-pcap
    intent: Download a result's packet capture
    question: Can I download the packet capture for a test run?
  phrasing_ops: 10
  slug: apicontext-results-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: List and configure the monitoring agents — the global cloud locations, and private nodes deployed inside a customer's own infrastructure, that execute synthetic calls. 7 operations.
  name: APIContext Agents API
  phrasing_intents:
  - id: list-agents
    intent: List remote agents available to me
    question: Which remote agents can I use to run my tests?
  - id: agents-info
    intent: Get agent metadata for location pickers
    question: What regions and locations are available for my tests?
  - id: get-agent
    intent: Get a remote agent by key
    question: How do I read one agent's details by its key?
  - id: update-agent
    intent: Update a remote agent's display metadata
    question: Can I rename or re-geocode an existing agent?
  - id: getApi2AgentsByAgentKey
    intent: Get a remote agent by URL-safe key
    question: How do I fetch a remote agent using its URL-safe key?
  - id: postApi2AgentsByAgentKey
    intent: Update a remote agent by URL-safe key
    question: Can I update an agent's metadata with its URL-safe key?
  - id: delete-agent
    intent: Delete a remote agent
    question: How do I remove a remote agent?
  phrasing_ops: 7
  slug: apicontext-agents-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage projects, the ownership root for calls, authentication settings, insights and results. 7 operations.
  name: APIContext Projects API
  phrasing_intents:
  - id: list-security-profiles-for-project
    intent: List security profiles for a project
    question: Which security profiles are attached to my project?
  - id: list-agents-for-project
    intent: List agents accessible to a project
    question: Which agents can my project access?
  - id: list-projects-in-org
    intent: List projects in an organization
    question: What projects exist in my organization?
  - id: create-project-in-org
    intent: Create a project in an organization
    question: How do I create a new project under my organization?
  - id: delete-project-from-org
    intent: Remove a project from an organization
    question: How do I remove a project from my organization?
  - id: get-project
    intent: Get a project by key
    question: What are the details of a project with a given key?
  - id: update-project
    intent: Update a project's name, tags, email or security profile
    question: How do I rename a project or change its tags?
  phrasing_ops: 7
  slug: apicontext-projects-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Insights reports and scores — the weekly and monthly quality index APIContext computes for each monitored API call. 6 operations.
  name: APIContext Insights API
  phrasing_intents:
  - id: list-insights
    intent: List pre-computed insights reports
    question: Which pre-computed insights reports exist for my project?
  - id: list-insights-rank
    intent: Rank monitors by score history
    question: Which monitors have the worst score history over the last month?
  - id: list-insights-rank-history
    intent: Show score-band counts over time
    question: How many checks scored good, ok or bad each month?
  - id: get-call-insights
    intent: Get the latest insights for a monitor
    question: What insights were generated for a single monitor?
  - id: get-insights-outliers
    intent: Download an insights outliers blob
    question: Can I download the outliers blob for an insights report?
  - id: get-insights
    intent: Download an insights report blob
    question: Can I download a pre-computed insights report from cloud storage?
  phrasing_ops: 6
  slug: apicontext-insights-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Create and retrieve reports, including monthly project data reports and daily/monthly slow-data reports by endpoint. 5 operations.
  name: APIContext Reports API
  phrasing_intents:
  - id: list-reports
    intent: List reports in a project
    question: Which reports exist in my APImetrics project?
  - id: create-report
    intent: Create a report
    question: How do I create a new report in a project?
  - id: get-report
    intent: Get a report
    question: What are the details of one report?
  - id: update-report
    intent: Update a report's metadata
    question: How do I change a report's metadata?
  - id: delete-report
    intent: Delete a report
    question: How do I delete a report?
  phrasing_ops: 5
  slug: apicontext-reports-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: View and update the caller's own Auth0 account profile.
  name: APIContext Account API
  phrasing_intents:
  - id: get-account
    intent: Get my Auth0 profile
    question: What name and email are on my APImetrics account?
  - id: update-account-put
    intent: Update my account profile
    question: How do I change my name or nickname on my account?
  - id: get-account-billing
    intent: Get billing summaries for my orgs and projects
    question: How much have I spent on each organization and project?
  - id: get-account-quota
    intent: Get quota and usage for my active project
    question: How much quota do I have left in my active project?
  - id: verify-account-email
    intent: Resend the email verification
    question: My email isn't verified yet; can I get the verification email sent again?
  - id: reset-account-password
    intent: Send a password reset email
    question: How do I reset my password if I forgot it?
  - id: list-account-projects
    intent: List projects and organizations I can access
    question: Which projects and organizations can I see?
  - id: create-account-project
    intent: Create a personal project
    question: How do I create a new personal project?
  phrasing_ops: 14
  slug: apicontext-account-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Per-project configurable settings catalogs (e.g. latency SLA thresholds).
  name: APIContext Account Settings API
  phrasing_intents:
  - id: list-account-setting-catalogs
    intent: List the account settings catalogs
    question: Which settings catalogs are available in my APImetrics account?
  - id: get-account-setting-catalog
    intent: List the variables in an account settings catalog
    question: What values are set in a particular account settings catalog?
  - id: reset-account-setting-catalog
    intent: Reset an account settings catalog to defaults
    question: How do I wipe all overrides in an account settings catalog?
  - id: get-account-setting-variable
    intent: Read one account setting variable
    question: What is the current value of a single account setting variable?
  - id: set-account-setting-variable
    intent: Override an account setting variable
    question: How do I change a single account setting variable for my project?
  - id: delete-account-setting-variable
    intent: Revert an account setting variable to default
    question: How do I stop overriding a variable and go back to the platform default?
  phrasing_ops: 6
  slug: apicontext-account-settings-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Analytics API from APIContext — 3 operation(s) for analytics.
  name: APIContext Analytics API
  phrasing_intents:
  - id: project-calls-monthly
    intent: Get a project's monthly call volume
    question: How many calls did my project make each month?
  - id: org-slow-calls-daily-csv
    intent: Export an organization's slow calls per day
    question: Can I export my organization's slow calls as a CSV for a date range?
  - id: org-slow-calls-monthly
    intent: Get an organization's monthly slow call volume
    question: How many slow calls did my organization have each month?
  phrasing_ops: 3
  slug: apicontext-analytics-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Create, list and delete the API keys bound to a project.
  name: APIContext API Keys API
  phrasing_intents:
  - id: list-api-keys
    intent: List API keys in a project
    question: Which API keys are minted in my project?
  - id: create-api-key
    intent: Mint a new API key
    question: How do I generate a new API key for my project?
  - id: delete-api-key
    intent: Delete an API key
    question: How do I revoke an old API key?
  phrasing_ops: 3
  slug: apicontext-api-keys-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Aggregate statistics for API Monitors
  name: APIContext API Monitor Statistics API
  phrasing_intents:
  - id: query-api-monitor-performance
    intent: Get performance stats for one API monitor
    question: How fast did a single API monitor perform over a time window?
  - id: query-api-monitor-dns-diagnostics
    intent: Get DNS diagnostics for one API monitor
    question: Which DNS providers and IPs did a single API monitor resolve to?
  - id: query-api-performance
    intent: Get performance stats across all API monitors
    question: What is the overall API performance across my whole project?
  - id: query-api-dns-diagnostics
    intent: Get DNS diagnostics across all API monitors
    question: Which DNS providers and IPs did all my API monitors resolve to?
  phrasing_ops: 4
  slug: apicontext-api-monitor-statistics-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Audit log
  name: APIContext Audits API
  phrasing_intents:
  - id: list-audits
    intent: List audit records for a project
    question: Who changed what in my project recently?
  - id: list-audits-by-org
    intent: List audit records for an organization
    question: What has changed across every project in an organization?
  - id: list-audits-by-resource
    intent: List audit records for a resource
    question: Who edited a particular API resource over time?
  phrasing_ops: 3
  slug: apicontext-audits-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Authentication / service configuration
  name: APIContext Auth Settings API
  phrasing_intents:
  - id: list-auth-settings
    intent: List authentication settings
    question: Which authentication settings are configured for my project?
  - id: create-auth-setting
    intent: Create an authentication setting
    question: How do I add a new auth config to a project?
  - id: list-auth-settings-by-domain
    intent: List auth settings for a domain
    question: What auth settings are configured for a particular domain?
  - id: get-auth-setting
    intent: Get an authentication setting
    question: How do I view one auth config by its key?
  - id: update-auth-setting
    intent: Update an authentication setting
    question: Can I change the settings of an existing auth config?
  - id: delete-auth-setting
    intent: Delete an authentication setting
    question: How do I remove an auth config I no longer use?
  phrasing_ops: 6
  slug: apicontext-auth-settings-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Auth Tokens API from APIContext — 3 operation(s) for auth tokens.
  name: APIContext Auth Tokens API
  phrasing_intents:
  - id: list-auth-tokens
    intent: List auth tokens in a project
    question: Which auth tokens exist in my project?
  - id: create-auth-token
    intent: Create an auth token for an auth setting
    question: How do I generate a new auth token for an auth setting?
  - id: list-auth-tokens-by-auth-setting
    intent: List auth tokens for one auth setting
    question: What auth tokens belong to a particular auth setting?
  - id: get-auth-token
    intent: Get one auth token
    question: How do I look up a single auth token by its key?
  - id: update-auth-token
    intent: Partially update an auth token
    question: Can I rename an existing auth token or change its metadata?
  - id: delete-auth-token
    intent: Delete an auth token
    question: How do I revoke an auth token?
  phrasing_ops: 6
  slug: apicontext-auth-tokens-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Baseline API from APIContext — 2 operation(s) for baseline.
  name: APIContext Baseline API
  phrasing_intents:
  - id: baseline-dailies
    intent: Get daily baseline metrics for a date
    question: What are my daily baseline metrics for a given day?
  - id: baseline-hourlies
    intent: Get hourly baseline metrics over a period
    question: What are my baseline metrics broken down by hour over a time range?
  phrasing_ops: 2
  slug: apicontext-baseline-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Billing API from APIContext — 4 operation(s) for billing.
  name: APIContext Billing API
  phrasing_intents:
  - id: org-billing-usage-counts
    intent: Get an organization's usage counts
    question: How many API calls has my organization used this month?
  - id: org-billing-quota
    intent: Get an organization's quota
    question: What is my organization's API call quota?
  - id: project-billing-usage-counts
    intent: Count usage across projects
    question: How many billable actions has each of my projects used?
  - id: project-billing-quota
    intent: Get a project's quota
    question: What is my project's API call quota?
  phrasing_ops: 4
  slug: apicontext-billing-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Aggregate statistics for Browser Monitors
  name: APIContext Browser Monitor Statistics API
  phrasing_intents:
  - id: query-browser-monitor-performance
    intent: Get performance stats for one browser monitor
    question: How did a single browser monitor perform over a time window?
  - id: query-browser-monitor-resources
    intent: Get resource stats for one browser monitor
    question: How much of a browser monitor's resources came from third parties?
  - id: query-browser-monitor-sessions
    intent: List the worst browser sessions for a monitor
    question: Which page loads were the slowest for a browser monitor?
  - id: query-browser-performance
    intent: Get performance stats across all browser monitors
    question: What is the overall browser performance across my whole project?
  - id: query-browser-resources
    intent: Get resource stats across all browser monitors
    question: What is the overall resource breakdown across all browser monitors?
  - id: query-browser-sessions
    intent: List the worst browser sessions across monitors
    question: Which page loads were the slowest across all my browser monitors?
  phrasing_ops: 6
  slug: apicontext-browser-monitor-statistics-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage Browser Monitors. Browser Monitors load a target URL in a real browser (Chromium, Firefox, or WebKit) and measure its availability and performance. Use them to monitor pages that require JavaSc
  name: APIContext Browser Monitors API
  phrasing_intents:
  - id: list-browser-monitors
    intent: List browser monitors
    question: Which browser monitors are set up in my project?
  - id: create-browser-monitor
    intent: Create a browser monitor
    question: How do I set up a browser monitor for a URL?
  - id: read-browser-monitor
    intent: Get a browser monitor
    question: What URL and setup does a specific browser monitor use?
  - id: update-browser-monitor
    intent: Update a browser monitor
    question: How do I change the setup of an existing browser monitor?
  - id: delete-browser-monitor
    intent: Delete a browser monitor
    question: How do I remove a browser monitor I no longer need?
  phrasing_ops: 5
  slug: apicontext-browser-monitors-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: API call (test) definitions
  name: APIContext Calls API
  phrasing_intents:
  - id: update-kms-helper
    intent: Create a KMS helper from an old helper
    question: How do I turn an existing helper API call into a new KMS helper?
  - id: list-calls
    intent: List API calls in a project
    question: Which API calls are in my project?
  - id: create-call
    intent: Create a new API call
    question: How do I add a new API call to my project?
  - id: build-call-from-curl
    intent: Parse a curl command into an API call
    question: Can I turn a curl command into an unsaved API call?
  - id: list-calls-by-auth
    intent: List API calls using an auth
    question: Which API calls use a given service config?
  - id: get-call
    intent: Get an API call
    question: What are the details of one API call?
  - id: update-call
    intent: Partially update an API call
    question: Can I change just the request or metadata of an API call?
  - id: delete-call
    intent: Delete an API call
    question: How do I delete an API call?
  phrasing_ops: 13
  slug: apicontext-calls-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Certificates API from APIContext — 2 operation(s) for certificates.
  name: APIContext Certificates API
  phrasing_intents:
  - id: list-certificates
    intent: List an organization's certificates
    question: Which certificates does my organization hold?
  - id: create-certificate
    intent: Create a certificate
    question: How do I upload a new certificate for an organization?
  - id: read-certificate
    intent: Read a certificate
    question: How do I view the details of one certificate?
  - id: update-certificate
    intent: Update a certificate
    question: Can I rotate the private key on an existing certificate?
  - id: delete-certificate
    intent: Delete a certificate
    question: How do I remove a certificate from an organization?
  phrasing_ops: 5
  slug: apicontext-certificates-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Project-default post-test conditions.
  name: APIContext Conditions API
  phrasing_intents:
  - id: get-project-conditions
    intent: Get a project's default post-test conditions
    question: What default conditions does my project use for post-test checks?
  - id: set-project-conditions
    intent: Replace a project's default post-test conditions
    question: How do I change the default post-test conditions for a project?
  phrasing_ops: 2
  slug: apicontext-conditions-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Utility endpoints for decoding/signing JWTs, HMAC digests and RSA signatures.
  name: APIContext Crypto Utilities API
  phrasing_intents:
  - id: decode-jwt
    intent: Decode a JWT without verifying its signature
    question: How do I read the header and payload of a JWT without verifying its signature?
  - id: encode-jwt
    intent: Sign a JWT from claims and headers
    question: How do I sign a JWT with a private key or a KMS certificate?
  - id: hmac-hash
    intent: Compute an HMAC digest of a message
    question: How do I compute an HMAC signature of a message with a key?
  - id: rsa-sign
    intent: Sign a message with an RSA private key
    question: How do I produce an RSA signature of a message?
  phrasing_ops: 4
  slug: apicontext-crypto-utilities-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Downtimes API from APIContext — 2 operation(s) for downtimes.
  name: APIContext Downtimes API
  phrasing_intents:
  - id: list-org-downtimes
    intent: List an organization's downtimes
    question: Which scheduled downtimes are defined on my organization?
  - id: create-org-downtime
    intent: Schedule a downtime for projects
    question: How do I schedule a downtime for my API projects?
  - id: update-org-downtime
    intent: Update an existing downtime
    question: Can I change the projects or days of an existing downtime?
  - id: delete-org-downtime
    intent: Delete an organization downtime
    question: How do I remove a scheduled downtime?
  phrasing_ops: 4
  slug: apicontext-downtimes-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage per-project environment workspaces and variables.
  name: APIContext Environment API
  phrasing_intents:
  - id: list-environment-workspaces
    intent: List environment workspaces
    question: What environment workspaces exist in my project?
  - id: create-environment-workspace
    intent: Create an environment workspace
    question: How do I create a new environment workspace?
  - id: list-environment-variables
    intent: List variables in an environment workspace
    question: What variables are stored in a given environment workspace?
  - id: create-environment-variable
    intent: Create or overwrite a variable in a workspace
    question: How do I add a variable to an environment workspace?
  - id: update-environment-workspace-title
    intent: Rename an environment workspace
    question: Can I change the title of an existing environment workspace?
  - id: delete-environment-workspace
    intent: Delete an empty environment workspace
    question: How do I delete an environment workspace that no test uses?
  - id: get-environment-variable
    intent: Get one variable from a workspace
    question: What value does a specific variable hold in an environment workspace?
  - id: update-environment-variable
    intent: Change a variable's value in a workspace
    question: How do I change the value of an existing variable?
  phrasing_ops: 9
  slug: apicontext-environment-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Export and re-tag a project's configuration.
  name: APIContext Export API
  phrasing_intents:
  - id: export-project
    intent: Export a project as an import bundle
    question: Can I export my project configuration as a bundle I can import elsewhere?
  - id: tag-project-entities
    intent: Assign importer tags to project entities
    question: How do I make sure every entity in my project has an importer tag?
  phrasing_ops: 2
  slug: apicontext-export-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The External Sources API from APIContext — 1 operation(s) for external sources.
  name: APIContext External Sources API
  phrasing_intents:
  - id: ingest-external-source
    intent: Ingest an external data source
    question: How do I bring an external data source into APImetrics?
  phrasing_ops: 1
  slug: apicontext-external-sources-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage OpenAPI specifications and files which can be used as API request bodies.
  name: APIContext Files API
  phrasing_intents:
  - id: upload-new-oas
    intent: Upload an OpenAPI spec
    question: How do I upload an OpenAPI spec to APImetrics?
  - id: upload-new-oas-from-url
    intent: Upload an OpenAPI spec from a URL
    question: Can I import an OpenAPI spec by pointing at a URL?
  - id: list-files
    intent: List uploaded files
    question: Which files have I uploaded to this project?
  - id: create-file
    intent: Upload a raw file to GCS
    question: How do I upload a raw file so it gets stored in GCS?
  - id: upload-file-from-url
    intent: Download a file from a URL and store it
    question: Can I download a file from a remote URL and store it as a file?
  - id: get-file-content
    intent: Get the raw content of a file
    question: What does the raw content of a stored file look like?
  - id: get-file
    intent: Get a file's metadata
    question: What metadata is stored for a file?
  - id: update-file
    intent: Partially update a file's metadata
    question: Can I change the metadata of an existing file without replacing its content?
  phrasing_ops: 10
  slug: apicontext-files-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Governance API from APIContext — 9 operation(s) for governance.
  name: APIContext Governance API
  phrasing_intents:
  - id: list-changes
    intent: List governance changes in a time range
    question: What governance changes were made between two timestamps?
  - id: manage-endpoint-classification
    intent: Classify an endpoint for a spec
    question: How do I classify a specific endpoint against a specification?
  - id: get-endpoint-classifications
    intent: Classify endpoints for a spec
    question: Which endpoints are classified for a given specification?
  - id: conformance-results
    intent: Query conformance results
    question: Which conformance results have been resolved?
  - id: list-data-checks
    intent: List data checks
    question: What data checks are configured for my project?
  - id: put-data-check
    intent: Create or update a data check
    question: How do I add a data check that includes certain tags and rules?
  - id: delete-data-check
    intent: Delete a data check
    question: Can I delete a data check by name?
  - id: conformance-results-summary
    intent: Get the latest conformance summary
    question: What is the latest conformance summary for my project?
  phrasing_ops: 12
  slug: apicontext-governance-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: 'Manage inbound hooks: workflow triggers that run when their public URL receives a request.'
  name: APIContext Hooks API
  phrasing_intents:
  - id: list-hooks
    intent: List project hooks
    question: Which hooks are set up in my APImetrics project?
  - id: create-hook
    intent: Create a hook bound to a target
    question: How do I create a hook that posts to a workflow target?
  - id: get-hook
    intent: Get a hook
    question: What target and variables does a specific hook have?
  - id: update-hook
    intent: Partially update a hook
    question: How do I rename an existing hook or change its tags?
  - id: delete-hook
    intent: Delete a hook
    question: How do I remove a hook I no longer need?
  phrasing_ops: 5
  slug: apicontext-hooks-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Import a project's configuration from an export bundle.
  name: APIContext Import API
  phrasing_intents:
  - id: import-project
    intent: Import a configuration bundle into a project
    question: How do I import a JSON or YAML configuration bundle into my project?
  - id: import-sample-projects
    intent: Clone sample organization projects into a project
    question: Can I copy the sample organization's projects into my own project?
  phrasing_ops: 2
  slug: apicontext-import-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Integrations API from APIContext — 3 operation(s) for integrations.
  name: APIContext Integrations API
  phrasing_intents:
  - id: list-integrations-for-org
    intent: List an organization's integrations
    question: Which integrations are connected to my organization?
  - id: create-integration
    intent: Connect a third-party integration
    question: How do I connect a new tool like Datadog to my organization?
  - id: get-integration-by-id
    intent: Get one integration
    question: What are the details of a specific integration?
  - id: update-integration
    intent: Update an integration's name and details
    question: Can I rename an existing integration or change its settings?
  - id: delete-integration
    intent: Remove an integration
    question: How do I disconnect a third-party tool from my organization?
  - id: authenticate-datadog-integration
    intent: Complete the Datadog OAuth setup
    question: How do I finish linking Datadog to my organization?
  phrasing_ops: 6
  slug: apicontext-integrations-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Inventory API from APIContext — 3 operation(s) for inventory.
  name: APIContext Inventory API
  phrasing_intents:
  - id: list-inventory
    intent: List discovered endpoints
    question: Which endpoints has APImetrics discovered in my project?
  - id: oas-coverage
    intent: Get OpenAPI coverage data
    question: What percentage of my OpenAPI endpoints are covered by API calls?
  - id: oas-endpoints
    intent: List endpoints of an OpenAPI spec
    question: What endpoints does a particular OpenAPI spec contain?
  phrasing_ops: 3
  slug: apicontext-inventory-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage and accept invites to join the platform.
  name: APIContext Invites API
  phrasing_intents:
  - id: accept-invite
    intent: Accept an organization or project invite
    question: How do I accept an org or project invite when I click the link?
  - id: reject-invite
    intent: Decline an organization or project invite
    question: How do I decline an org invite I don't want?
  - id: verify-invite-secret
    intent: Check an invite link before accepting
    question: Can I verify an invite link without accepting it?
  - id: accept-invite-secret
    intent: Accept an organization or project invite by secret
    question: Can I accept an org invite using just the invite ID and secret?
  - id: list-org-invites
    intent: List pending invites to an organization
    question: Who has been invited to my organization?
  - id: create-org-invite
    intent: Invite someone to an organization
    question: How do I invite a teammate to my organization?
  - id: delete-org-invite
    intent: Revoke a pending organization invite
    question: How do I withdraw an invitation to an organization?
  - id: list-project-invites
    intent: List pending invites to a project
    question: Who has been invited to this project?
  phrasing_ops: 10
  slug: apicontext-invites-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Legacy (proxied) API from APIContext — 5 operation(s) for legacy (proxied).
  name: APIContext Legacy (proxied) API
  phrasing_intents:
  - id: get-agent
    intent: Get a remote agent
    question: How do I look up a remote agent by its key?
  - id: update-agent
    intent: Update a remote agent
    question: Can I change the metadata or agent settings of a remote agent?
  - id: delete-agent
    intent: Delete a remote agent
    question: How do I remove a remote agent?
  - id: get-project-subscription
    intent: Get a project's subscription
    question: What subscription is a project on?
  - id: update-project-subscription
    intent: Update a project's subscription
    question: Can I change the subscription a project is on?
  - id: get-project-usage
    intent: Get a project's usage statistics
    question: How much has a project used of its subscription?
  - id: get-org-subscription
    intent: Get an organisation's subscription
    question: What subscription is an organisation on?
  - id: update-org-subscription
    intent: Update an organisation's subscription
    question: Can I change the subscription an organisation is on?
  phrasing_ops: 9
  slug: apicontext-legacy-proxied-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Copy or move resources (calls, workflows, auths, reports) between projects.
  name: APIContext Manage API
  phrasing_intents:
  - id: copy-resources
    intent: Copy resources into another project
    question: How do I clone a call or workflow into a different project?
  - id: move-resources
    intent: Move resources to another project
    question: Can I move a call that is referenced by a schedule?
  phrasing_ops: 2
  slug: apicontext-manage-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Aggregate statistics for MCP Monitors
  name: APIContext MCP Monitor Statistics API
  phrasing_intents:
  - id: query-mcp-monitor-performance
    intent: Get performance stats for one MCP monitor
    question: How did one MCP monitor perform over a time window?
  - id: query-mcp-performance
    intent: Get project-wide MCP performance stats
    question: What's the overall MCP performance across my whole project?
  phrasing_ops: 2
  slug: apicontext-mcp-monitor-statistics-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage MCP Monitors. MCP Monitors test MCP servers by running a configurable sequence of steps (e.g. listing tools, calling a tool) against a target HTTP(S) URL.
  name: APIContext MCP Monitors API
  phrasing_intents:
  - id: list-mcp-monitors
    intent: List MCP monitors
    question: Which MCP monitors exist in my project?
  - id: create-mcp-monitor
    intent: Create an MCP monitor
    question: How do I add a new MCP monitor that runs a script against a URL?
  - id: read-mcp-monitor
    intent: Get an MCP monitor
    question: What URL and steps does a specific MCP monitor run?
  - id: update-mcp-monitor
    intent: Replace an MCP monitor
    question: How do I overwrite an MCP monitor's steps and URL in one call?
  - id: patch-mcp-monitor
    intent: Patch an MCP monitor
    question: Can I change just the URL of an MCP monitor without resending the rest?
  - id: delete-mcp-monitor
    intent: Delete an MCP monitor
    question: How do I remove an MCP monitor I no longer need?
  phrasing_ops: 6
  slug: apicontext-mcp-monitors-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: List, read, and trigger monitors. This resource provides a unified view across all monitor types (API, Browser, MCP, etc.) for a project. Use the type-specific endpoints to create or update monitors.
  name: APIContext Monitors API
  phrasing_intents:
  - id: list-monitors
    intent: List monitors in a project
    question: Which monitors are set up in my project?
  - id: get-monitor
    intent: Get a monitor
    question: How do I look up one monitor by ID?
  - id: run-monitor
    intent: Run a monitor now
    question: Can I trigger a monitor to run immediately instead of waiting for its schedule?
  phrasing_ops: 3
  slug: apicontext-monitors-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Issue notifications raised about monitors, results, and workflows.
  name: APIContext Notifications API
  phrasing_intents:
  - id: list-notifications
    intent: List notifications in a project
    question: What notifications have been sent to my project?
  - id: list-notifications-by-call
    intent: List notifications for one test
    question: Which notifications were raised by a particular test?
  - id: get-notification
    intent: Get a notification
    question: What does a specific notification say?
  - id: update-notification
    intent: Mark a notification read or unread
    question: How do I mark a notification as read?
  phrasing_ops: 4
  slug: apicontext-notifications-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage role-based access grants across an organization's projects.
  name: APIContext Organization Roles API
  phrasing_intents:
  - id: list-org-roles
    intent: List roles defined in an organization
    question: What roles are defined in my organization?
  - id: create-org-role
    intent: Create a role in an organization
    question: How do I add a new role to an organization?
  - id: delete-org-role
    intent: Delete a role from an organization
    question: How do I remove a role from an organization?
  - id: list-project-roles-by-org
    intent: List roles across a whole organization
    question: Which roles exist across every project in my organization?
  phrasing_ops: 4
  slug: apicontext-organization-roles-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage organizations and their members.
  name: APIContext Organizations API
  phrasing_intents:
  - id: list-orgs
    intent: List organizations
    question: Which organizations exist in my APImetrics account?
  - id: get-org
    intent: Get an organization
    question: What are the details of one organization?
  - id: update-org
    intent: Update an organization
    question: How do I rename an organization or change its tags?
  - id: list-accounts-in-org
    intent: List Auth0 accounts in an organization
    question: Which Auth0 accounts belong to an organization?
  - id: get-account-in-org
    intent: Get an Auth0 account in an organization
    question: What are the details of one Auth0 account in my organization?
  - id: delete-account-from-org
    intent: Remove an Auth0 account from an organization
    question: How do I remove a user from an organization?
  phrasing_ops: 6
  slug: apicontext-organizations-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage direct account access grants on projects.
  name: APIContext Project Access API
  phrasing_intents:
  - id: list-project-access-by-org
    intent: List direct access grants across an org's projects
    question: Which accounts have direct access to every project in my organization?
  - id: list-project-access
    intent: List direct access grants for one project
    question: Who has direct access to a specific project?
  - id: create-project-access
    intent: Grant an account direct access to a project
    question: How do I give a colleague direct access to a project?
  - id: get-project-access
    intent: Get a project access grant
    question: What access level does a specific project access grant give?
  - id: update-project-access
    intent: Change an existing project access grant
    question: How do I change the access level of an account already granted project access?
  - id: delete-project-access
    intent: Revoke a project access grant
    question: How do I remove someone's direct access to a project?
  phrasing_ops: 6
  slug: apicontext-project-access-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage role-based access grants on projects.
  name: APIContext Project Roles API
  phrasing_intents:
  - id: list-project-roles
    intent: List roles on a project
    question: Who has which roles on a project?
  - id: create-project-role
    intent: Add a role to a project
    question: How do I give a user a role on a project?
  - id: get-project-role
    intent: Get a project role
    question: What access level does a specific project role have?
  - id: update-project-role
    intent: Update a project role
    question: Can I change the access level of an existing project role?
  - id: delete-project-role
    intent: Delete a project role
    question: How do I remove a role from a project?
  phrasing_ops: 5
  slug: apicontext-project-roles-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The setup of the current project — the project selected by the Apimetrics-Project-Id header (or bound to the API key).
  name: APIContext Project Setup API
  phrasing_intents:
  - id: get-current-project
    intent: Get the current project
    question: Which project am I currently working on?
  - id: update-current-project
    intent: Update the current project's name and tags
    question: Can I change just the project name without touching the tags?
  - id: replace-current-project
    intent: Replace the current project's name and tags
    question: How do I rename the project I'm working on?
  phrasing_ops: 3
  slug: apicontext-project-setup-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Service level objectives for the current project.
  name: APIContext Project SLOs API
  phrasing_intents:
  - id: get-project-slo
    intent: Get the project's SLO settings
    question: What SLO objectives and thresholds are set for my project?
  - id: update-project-slo
    intent: Set or update the project's SLO
    question: How do I set the SLO objectives and thresholds for my project?
  - id: delete-project-slo
    intent: Delete the project's SLO
    question: How do I remove the SLO from my project?
  phrasing_ops: 3
  slug: apicontext-project-slos-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Per-account per-project email digest subscriptions (daily / weekly / monthly).
  name: APIContext Project Subscriptions API
  phrasing_intents:
  - id: subscribe-to-project-emails
    intent: Subscribe to a project's email digests
    question: How do I get daily, weekly or monthly digests for the active project?
  - id: unsubscribe-from-project-emails
    intent: Unsubscribe from a project's email digests
    question: How do I stop receiving digests for the active project?
  - id: list-projects-subscribed
    intent: List projects I'm subscribed to
    question: Which projects am I subscribed to across all projects?
  - id: list-projects-subscribed-at-level
    intent: List projects I'm subscribed to at a level
    question: Which projects send me daily digests?
  - id: list-accounts-subscribed
    intent: List accounts subscribed to a project
    question: Who is subscribed to a project's email digests?
  - id: list-accounts-subscribed-at-level
    intent: List accounts subscribed to a project at a level
    question: Which accounts receive daily digests for a project?
  phrasing_ops: 6
  slug: apicontext-project-subscriptions-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Pre-aggregated pass/fail, timing and insight synopsis for the current project.
  name: APIContext Project Synopsis API
  phrasing_intents:
  - id: get-project-synopsis
    intent: Get the current project's synopsis
    question: What does my project's aggregated synopsis look like right now?
  - id: get-organization-synopsis
    intent: Get an organization's rolled-up synopsis
    question: Can I see a summary of every project in an organization?
  phrasing_ops: 2
  slug: apicontext-project-synopsis-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Remote Agents API from APIContext — 3 operation(s) for remote agents.
  name: APIContext Remote Agents API
  phrasing_intents:
  - id: _list_agents
    intent: List remote agents
    question: Which remote agents are registered on my account?
  - id: _create_agent
    intent: Create a remote agent
    question: How do I register a new remote agent to run my tests?
  - id: _agent_by_id
    intent: Get a remote agent
    question: What type and queue does a specific agent use?
  - id: _update_agent
    intent: Update a remote agent
    question: Can I change an existing agent's queue or type?
  - id: _delete_agent
    intent: Delete a remote agent
    question: How do I remove a remote agent I no longer need?
  - id: _agent_config_by_id
    intent: Get an agent's configuration
    question: What config key suffix does a remote agent use?
  phrasing_ops: 6
  slug: apicontext-remote-agents-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Service Accounts API from APIContext — 5 operation(s) for service accounts.
  name: APIContext Service Accounts API
  phrasing_intents:
  - id: list-service-accounts
    intent: List service accounts in an organization
    question: Which service accounts exist in my organization?
  - id: create-service-account
    intent: Create a service account
    question: How do I create a service account for my organization?
  - id: get-service-account
    intent: Get a service account
    question: What roles does a particular service account have?
  - id: delete-service-account
    intent: Delete a service account
    question: How do I remove a service account and its Auth0 client?
  - id: update-service-account-roles
    intent: Replace a service account's roles
    question: Can I change the organization roles granted to a service account?
  - id: rotate-service-account-secret
    intent: Rotate a service account's client secret
    question: How do I rotate a service account's client secret?
  - id: grant-service-account-project-access
    intent: Grant a service account project access
    question: How do I give a service account access to a project?
  - id: revoke-service-account-project-access
    intent: Revoke a service account's project access
    question: How do I take away a service account's access to a project?
  phrasing_ops: 8
  slug: apicontext-service-accounts-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Session endpoints preserved from the legacy API.
  name: APIContext Session API
  phrasing_intents:
  - id: logout
    intent: Log out of the legacy session
    question: How do I clear the legacy session cookie?
  phrasing_ops: 1
  slug: apicontext-session-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Per-call performance and pass/fail statistics
  name: APIContext Stats API
  phrasing_intents:
  - id: get-call-stats
    intent: Get aggregated performance stats for a call
    question: How did a monitored call perform over a single period?
  - id: get-call-stats-since
    intent: Get performance buckets from a start time
    question: How has a call's performance changed since a given time?
  - id: get-call-stats-before
    intent: Get performance buckets up to an end time
    question: What happened in a call before a certain time?
  - id: get-call-http-codes
    intent: Break down a call's HTTP status codes
    question: What percentage of a call's requests returned each HTTP status code?
  - id: get-call-failures
    intent: Get a call's failures (deprecated)
    question: How many failures did a call have, using the deprecated failures endpoint?
  - id: get-call-passfail
    intent: Count pass, warning and failure results
    question: How many results passed, warned or failed for a call?
  - id: get-call-passfail-total
    intent: Get overall pass and fail totals for a call
    question: What are the overall pass and fail totals for a call over its most recent hour?
  - id: get-call-passfail-range
    intent: Group pass and fail counts by period
    question: How did a call pass and fail over a range of time?
  phrasing_ops: 11
  slug: apicontext-stats-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: The Suppliers API from APIContext — 3 operation(s) for suppliers.
  name: APIContext Suppliers API
  phrasing_intents:
  - id: list-suppliers
    intent: List all suppliers
    question: Which suppliers are available to test against?
  - id: get-project-suppliers
    intent: List enabled suppliers for a project
    question: Which suppliers are enabled for my current project?
  - id: put-project-suppliers
    intent: Set enabled suppliers for a project
    question: How do I change which suppliers my project uses?
  - id: get-suppliers-results
    intent: Get current supplier results for a project
    question: What are the current results from each supplier for my project?
  phrasing_ops: 4
  slug: apicontext-suppliers-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: User management
  name: APIContext Users (admin) API
  phrasing_intents:
  - id: get-user-by-username
    intent: Look up a user by username
    question: How do I find a user's full details when I only know their username?
  - id: get-user
    intent: Look up a user by NDB key
    question: Can I fetch a user's details using their NDB key?
  - id: update-user
    intent: Make a user an admin
    question: How do I make a user an admin?
  - id: delete-user
    intent: Remove a user from their org
    question: How do I remove a user from their org?
  phrasing_ops: 4
  slug: apicontext-users-admin-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: Manage project-level webhooks that fire on monitor results.
  name: APIContext Webhooks API
  phrasing_intents:
  - id: list-webhooks
    intent: List project-level webhooks (v3)
    question: Which webhooks are set up at the project level?
  - id: create-webhook
    intent: Create a project-level webhook (v3)
    question: How do I send an alert to a webhook when a monitor fails?
  - id: get-webhook
    intent: Get a webhook by ID (v3)
    question: What are the settings of a webhook I already created?
  - id: update-webhook
    intent: Update a webhook (v3)
    question: Can I change the alert conditions on an existing webhook?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I remove an old webhook from the monitor?
  - id: list-webhook-types-v2
    intent: List supported webhook types (v2)
    question: What webhook services can I deliver to?
  - id: get-webhook-type-properties-v2
    intent: Get a webhook type's parameters (v2)
    question: What parameters does a given webhook type accept?
  - id: list-webhooks-v2
    intent: List project-level webhooks
    question: What webhooks are set up on my project?
  phrasing_ops: 18
  slug: apicontext-webhooks-api
- baseURL: https://client.apimetrics.io
  baseurl_source: declared
  description: OpenAPI validation
  name: APIContext Open API
  phrasing_intents:
  - id: tag-project-for-openapi
    intent: Tag an OpenAPI file to a project
    question: How do I attach an OpenAPI file to a project?
  - id: validate-openapi
    intent: Validate an OpenAPI file
    question: How do I check an uploaded OpenAPI file for errors?
  phrasing_ops: 2
  slug: apicontext-open-api-api
artifact_total: 101
asyncapis:
- description: ''
  name: Apicontext Webhooks
  slug: apicontext-webhooks
collections:
- collection_type: open
  name: APIContext Agents API
  slug: open-apicontext-agents-api
- collection_type: open
  name: APIContext Notifications (Alerts) API
  slug: open-apicontext-alerts-api
- collection_type: open
  name: APIContext Calls API
  slug: open-apicontext-api-calls-api
- collection_type: open
  name: APIContext Suppliers (API Directory) API
  slug: open-apicontext-directory-api
- collection_type: open
  name: APIContext Governance API
  slug: open-apicontext-governance
- collection_type: open
  name: APIContext Insights API
  slug: open-apicontext-insights-api
- collection_type: open
  name: APIContext MCP Monitors API
  slug: open-apicontext-mcp-monitors
- collection_type: open
  name: APImetrics
  slug: open-apicontext-platform
- collection_type: open
  name: APIContext Projects API
  slug: open-apicontext-projects-api
- collection_type: open
  name: APIContext Reports API
  slug: open-apicontext-reports-api
- collection_type: open
  name: APIContext Results API
  slug: open-apicontext-results-api
- collection_type: open
  name: APIContext Schedules API
  slug: open-apicontext-schedules-api
- collection_type: open
  name: APIContext Stats API
  slug: open-apicontext-statistics-api
- collection_type: open
  name: APIContext Auth Tokens API
  slug: open-apicontext-tokens-api
- collection_type: open
  name: APIContext Webhooks API
  slug: open-apicontext-webhooks
- collection_type: open
  name: APIContext Workflows API
  slug: open-apicontext-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/apicontext/plans/apicontext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apicontext-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apicontext/rate-limits/apicontext-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apicontext-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apicontext/finops/apicontext-finops.yml
  title: ''
  type: FinOps
  url: finops/apicontext-finops.yml
- group: other
  href: https://artifacts.apis.io/apicontext/capabilities/apicontext-capability-edges.yml
  title: APIContext Business Capability Map
  type: CapabilityMap
  url: capabilities/apicontext-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://apicontext.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apimetrics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apimetrics.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apimetrics.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apimetrics.io/docs/introducing-apimetrics
- group: operate
  title: ''
  type: Support
  url: https://apicontext.com/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.apimetrics.io/changelog/
- group: operate
  href: https://artifacts.apis.io/apicontext/changelog/apicontext-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/apicontext-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://apicontext.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/APImetrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apicontext
- group: commercial
  title: ''
  type: Pricing
  url: https://apicontext.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apicontext.com/tos/
- group: start
  title: ''
  type: Login
  url: https://client.apimetrics.io/
- group: other
  title: ''
  type: Marketplace
  url: https://apicontext.com/api-directory/
- group: company
  title: ''
  type: Partners
  url: https://apicontext.com/solutions/partners-developers/
- group: auth
  href: https://artifacts.apis.io/apicontext/authentication/apicontext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apicontext-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apicontext/scopes/apicontext-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apicontext-scopes.yml
- group: auth
  href: https://artifacts.apis.io/apicontext/security/apicontext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apicontext-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/apicontext/agentic-access/apicontext-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apicontext-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/apicontext/conventions/apicontext-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apicontext-conventions.yml
- group: design
  href: https://artifacts.apis.io/apicontext/errors/apicontext-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apicontext-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apicontext/lifecycle/apicontext-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apicontext-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apicontext/conformance/apicontext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apicontext-conformance.yml
- group: design
  href: https://artifacts.apis.io/apicontext/data-model/apicontext-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apicontext-data-model.yml
- group: build
  href: https://artifacts.apis.io/apicontext/packages/apicontext-packages.yml
  title: ''
  type: Packages
  url: packages/apicontext-packages.yml
- group: build
  href: https://artifacts.apis.io/apicontext/cli/apicontext-cli.yml
  title: ''
  type: CLI
  url: cli/apicontext-cli.yml
- group: agent
  href: https://artifacts.apis.io/apicontext/well-known/apicontext-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apicontext-well-known.yml
- group: other
  href: https://artifacts.apis.io/apicontext/well-known/apicontext-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/apicontext-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/apicontext/llms/apicontext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apicontext-llms.txt
- group: agent
  href: https://artifacts.apis.io/apicontext/mcp/apicontext-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apicontext-mcp.yml
- group: build
  href: https://artifacts.apis.io/apicontext/mcp/apicontext-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apicontext-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/apicontext/asyncapi/apicontext-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apicontext-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/apicontext/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/apicontext/overlays/apicontext-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apicontext-platform-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/apicontext/terms/apicontext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apicontext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apicontext/eligibility/apicontext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apicontext-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apicontext/data-license/apicontext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apicontext-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apicontext.com/.well-known/agent-skills/index.json
created: '2025-01-08'
description: APIContext (formerly APImetrics) is a synthetic API testing, monitoring and conformance platform. It calls the APIs you depend on from cloud locations around the world on a schedule, measures latency and availability from the outside in, validates responses against expected schemas and security profiles, and enforces SLOs with alerting, dashboards and reports. The platform monitors REST APIs, browser journeys and — since 2025 — MCP servers, exports its telemetry over OpenTelemetry to nineteen downstream destinations, and publishes an API directory with performance data on 300+ top API providers. Its own platform API is a 325-operation OpenAPI 3.1 contract served at client.apimetrics.io across two live versions, with an Auth0 OAuth2 tenant, a Go command-line client and provider-authored Agent Skills.
features:
- description: Continuously test APIs from multiple global locations to measure latency, availability, and correctness.
  name: Synthetic API Testing
- description: Define and enforce Service Level Objectives for API performance with threshold-based alerting.
  name: SLO Monitoring
- description: Validate API responses against expected schemas and behavioral contracts to detect regressions.
  name: API Conformance Testing
- description: Synthetic sessions against Model Context Protocol servers, isolating whether latency comes from the agent, the MCP server, authentication, or the downstream API.
  name: MCP Server Monitoring
- description: Browser-based journey monitoring with performance, resource and session statistics alongside API-level signal.
  name: Browser Monitoring
- description: Access performance data and metrics on 300+ top API providers for benchmarking and comparison.
  name: API Directory
- description: Real-time and historical dashboards showing API performance trends, error rates, and SLO compliance.
  name: Performance Dashboards
- description: Test APIs from multiple geographic locations, including private nodes deployed inside customer infrastructure.
  name: Multi-Location Testing
- description: Stream monitoring telemetry over OTLP to Datadog, New Relic, Dynatrace, Splunk, Elastic, Honeycomb and a dozen other destinations.
  name: OpenTelemetry Export
finops:
- has_sources: true
  method: derived
  name: APIContext Finops
  primary_unit: call
  service_category: ''
  slug: apicontext-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apicontext.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.apimetrics.io over HTTP.
  name: APIContext MCP Server
  slug: apimetrics-docs
modified: '2026-09-04'
name: APIContext
nav: Providers
network: true
overview: 'APIContext publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Schedules API, Workflows API, Results API, and 53 more. Tagged areas include API Directory, API Monitoring, Agent Skills, Conformance, and MCP Monitoring.


  The APIContext catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  APIContext''s developer surface includes documentation, API reference, getting-started guide, support, changelog, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: APIContext Plans Pricing
  plan_count: 13
  slug: apicontext-plans-pricing
- name: APIContext Price Estimates
  plan_count: 0
  slug: apicontext-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: APIContext Rate Limits
  slug: apicontext-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: APIContext API Rules
  rule_count: 68
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 21
  slug: apicontext-rules
scopes:
- name: APIContext Scopes
  scope_count: 3
  slug: apicontext-scopes
  summary_line: 3 scopes · authorizationCode/deviceCode/clientCredentials
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.06
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 63.4
    developer_ergonomics: 72.1
    discoverability: 90.0
    operational_transparency: 26.2
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 56
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/apicontext/apicontext-2026-06-20T172235.png
security:
- kind: authentication
  name: APIContext Authentication
  slug: apicontext-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: APIContext Domain Security
  slug: apicontext-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: setup-api-monitor
  slug: apicontext-setup-api-monitor
  url: https://artifacts.apis.io/apicontext/skills/apicontext-setup-api-monitor.md
- name: setup-browser-monitor
  slug: apicontext-setup-browser-monitor
  url: https://artifacts.apis.io/apicontext/skills/apicontext-setup-browser-monitor.md
- name: setup-mcp-monitor
  slug: apicontext-setup-mcp-monitor
  url: https://artifacts.apis.io/apicontext/skills/apicontext-setup-mcp-monitor.md
slug: apicontext
tags:
- API Directory
- API Monitoring
- Agent Skills
- Conformance
- MCP Monitoring
- Observability
- OpenTelemetry
- Performance
- Platform
- SLO
- Synthetic Testing
- Testing
use_cases:
- description: Continuously monitor critical API endpoints for latency, uptime, and performance degradations.
  name: API Performance Monitoring
- description: Track API performance against defined SLOs and generate compliance reports for stakeholders.
  name: SLO Compliance Reporting
- description: Detect API breaking changes and response schema violations using continuous conformance testing.
  name: API Regression Detection
- description: Compare API provider performance using the APIContext directory of 300+ top providers.
  name: Third-Party API Benchmarking
- description: Monitor partner API performance and SLA compliance from a developer perspective.
  name: Partner API Oversight
- description: Watch MCP servers behind AI agents and catch drift or slowdown before it cascades through an agentic workflow.
  name: Agent Workflow Reliability
website: https://apicontext.com/
---
