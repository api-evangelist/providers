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
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 139
  human_in_the_loop: 0
  name: Google Cloud Logging Agentic Access
  operation_count: 254
  slug: google-cloud-logging-agentic-access
  summary_line: 254 operations · 139 acting
api_count: 3
apis:
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Exclusions API from Google Cloud Logging — 1 operation(s) for exclusions.
  name: Google Cloud Logging Exclusions API
  slug: google-cloud-logging-exclusions-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Sinks API from Google Cloud Logging — 1 operation(s) for sinks.
  name: Google Cloud Logging Sinks API
  slug: google-cloud-logging-sinks-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Cloud Logging Entries API from Google Cloud Logging — 4 operation(s) for cloud logging entries.
  name: Google Cloud Logging Cloud Logging Entries API
  phrasing_intents:
  - id: logging.entries.write
    intent: Write log entries to Logging
    question: How do I send my own log entries to Google Cloud Logging?
  - id: logging.entries.copy
    intent: Copy log entries to Cloud Storage
    question: How do I export log entries from a log bucket to a Cloud Storage bucket?
  - id: logging.entries.tail
    intent: Stream log entries as they arrive
    question: How do I stream log entries in real time as they are received?
  - id: logging.entries.list
    intent: List log entries
    question: How do I read log entries from a project or folder?
  phrasing_ops: 4
  slug: google-cloud-logging-entries-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Cloud Logging Folders API from Google Cloud Logging — 31 operation(s) for cloud logging folders.
  name: Google Cloud Logging Cloud Logging Folders API
  phrasing_intents:
  - id: logging.folders.getSettings
    intent: Get a folder's Logging settings
    question: What storage location and default sink settings does a folder have?
  - id: logging.folders.updateSettings
    intent: Update a folder's Logging settings
    question: How do I change the default sink on a folder?
  - id: logging.folders.getCmekSettings
    intent: Get a folder's CMEK settings
    question: Is CMEK enabled for a folder?
  - id: logging.folders.logs.delete
    intent: Delete a folder's log
    question: How do I clear all entries from a folder log?
  - id: logging.folders.logs.list
    intent: List logs in a folder
    question: Which logs exist in a folder?
  - id: logging.folders.locations.list
    intent: List supported locations for a folder
    question: Which regions can I send logs to for a folder?
  - id: logging.folders.locations.get
    intent: Get a folder location
    question: What details are available for one location of a folder?
  - id: logging.folders.locations.recentQueries.list
    intent: List recent queries for a folder location
    question: What queries have I run recently in a folder location?
  phrasing_ops: 53
  slug: google-cloud-logging-folders-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Cloud Logging Locations API from Google Cloud Logging — 17 operation(s) for cloud logging locations.
  name: Google Cloud Logging Cloud Logging Locations API
  phrasing_intents:
  - id: logging.locations.list
    intent: List log locations
    question: Which regions can I store logs in?
  - id: logging.locations.get
    intent: Get a log location
    question: What details are available for one log location?
  - id: logging.locations.operations.list
    intent: List long-running operations
    question: What long-running operations are in progress on a log location?
  - id: logging.locations.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation on a log location finished?
  - id: logging.locations.operations.cancel
    intent: Cancel a long-running operation
    question: Can I cancel a long-running operation on a log location?
  - id: logging.locations.buckets.createAsync
    intent: Create a log bucket asynchronously
    question: Can I create a log bucket in a region asynchronously?
  - id: logging.locations.buckets.get
    intent: Get a log bucket
    question: What retention and settings does a log bucket have?
  - id: logging.locations.buckets.delete
    intent: Delete a log bucket
    question: How do I delete a log bucket?
  phrasing_ops: 25
  slug: google-cloud-logging-locations-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Cloud Logging Logs API from Google Cloud Logging — 2 operation(s) for cloud logging logs.
  name: Google Cloud Logging Cloud Logging Logs API
  phrasing_intents:
  - id: logging.logs.delete
    intent: Delete a log
    question: How do I delete a log so it stops showing up in the logs viewer?
  - id: logging.logs.list
    intent: List logs in a resource
    question: Which logs exist in a project, organization or folder?
  phrasing_ops: 2
  slug: google-cloud-logging-logs-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Cloud Logging Organizations API from Google Cloud Logging — 31 operation(s) for cloud logging organizations.
  name: Google Cloud Logging Cloud Logging Organizations API
  phrasing_intents:
  - id: logging.organizations.getSettings
    intent: Get organization-level logging settings
    question: What is the default log retention and storage location for my organization?
  - id: logging.organizations.updateSettings
    intent: Update organization-level logging settings
    question: How do I change the default log retention for my organization?
  - id: logging.organizations.getCmekSettings
    intent: Get CMEK settings for organization logs
    question: Is Cloud KMS encryption enabled for logs in my organization?
  - id: logging.organizations.updateCmekSettings
    intent: Enable CMEK for organization logs
    question: How do I enable Cloud KMS encryption for logs in my organization?
  - id: logging.organizations.logs.delete
    intent: Delete a log in the organization
    question: How do I clear all entries from a log in my organization?
  - id: logging.organizations.logs.list
    intent: List logs in the organization
    question: Which logs exist in my organization?
  - id: logging.organizations.exclusions.delete
    intent: Delete a log exclusion in the organization
    question: How do I remove a log exclusion from my organization?
  - id: logging.organizations.exclusions.get
    intent: Get a log exclusion in the organization
    question: What filter does a particular log exclusion in my organization use?
  phrasing_ops: 54
  slug: google-cloud-logging-organizations-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Cloud Logging Projects API from Google Cloud Logging — 33 operation(s) for cloud logging projects.
  name: Google Cloud Logging Cloud Logging Projects API
  phrasing_intents:
  - id: logging.projects.getSettings
    intent: Get a project's logging settings
    question: What are the default logging settings for my project?
  - id: logging.projects.getCmekSettings
    intent: Get a project's CMEK settings
    question: Is customer-managed encryption enabled for logs in my project?
  - id: logging.projects.exclusions.list
    intent: List log exclusions
    question: Which log entries are excluded from the default sink in my project?
  - id: logging.projects.exclusions.create
    intent: Create a log exclusion
    question: How do I stop certain log entries from being exported to a sink?
  - id: logging.projects.exclusions.get
    intent: Get a log exclusion
    question: What filter does a particular log exclusion use?
  - id: logging.projects.exclusions.patch
    intent: Update a log exclusion
    question: Can I change the filter of an existing log exclusion?
  - id: logging.projects.exclusions.delete
    intent: Delete a log exclusion
    question: How do I remove a log exclusion from the default sink?
  - id: logging.projects.metrics.update
    intent: Update a logs-based metric
    question: How do I change the filter on a log metric?
  phrasing_ops: 57
  slug: google-cloud-logging-projects-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The BillingAccounts API from Google Cloud Logging — 26 operation(s) for billingaccounts.
  name: Google Cloud Logging Billing Accounts API
  phrasing_intents:
  - id: logging.billingAccounts.getCmekSettings
    intent: Get CMEK settings for a billing account
    question: How do I see the customer-managed encryption key settings for a billing account?
  - id: logging.billingAccounts.getSettings
    intent: Get default settings for a billing account
    question: What are the default Logging settings for a billing account?
  - id: logging.billingAccounts.locations.get
    intent: Get a location for a billing account
    question: What information is available about a location scoped to a billing account?
  - id: logging.billingAccounts.locations.list
    intent: List locations for a billing account
    question: Which locations can I send logs to from a billing account?
  - id: logging.billingAccounts.locations.savedQueries.patch
    intent: Update a saved query on a billing account
    question: How do I change the filter of a saved query on a billing account?
  - id: logging.billingAccounts.locations.savedQueries.get
    intent: Get a saved query on a billing account
    question: How do I retrieve the full definition of a saved query on a billing account?
  - id: logging.billingAccounts.locations.savedQueries.delete
    intent: Delete a saved query on a billing account
    question: How do I delete a saved query that was created on a billing account?
  - id: logging.billingAccounts.locations.savedQueries.create
    intent: Create a saved query on a billing account
    question: How do I save a frequently run query as a saved query on a billing account?
  phrasing_ops: 44
  slug: google-cloud-logging-billingaccounts-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The CmekSettings API from Google Cloud Logging — 1 operation(s) for cmeksettings.
  name: Google Cloud Logging Cmek Settings API
  phrasing_intents:
  - id: logging.updateCmekSettings
    intent: Update CMEK settings for a resource
    question: How do I change the Cloud KMS key used for CMEK on a project?
  - id: logging.getCmekSettings
    intent: Get CMEK settings for a resource
    question: Which Cloud KMS key is configured for CMEK on a project or folder?
  phrasing_ops: 2
  slug: google-cloud-logging-cmeksettings-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The MonitoredResourceDescriptors API from Google Cloud Logging — 1 operation(s) for monitoredresourcedescriptors.
  name: Google Cloud Logging Monitored Resource Descriptors API
  phrasing_intents:
  - id: logging.monitoredResourceDescriptors.list
    intent: List monitored resource descriptors
    question: What monitored resource types does Cloud Logging support?
  phrasing_ops: 1
  slug: google-cloud-logging-monitoredresourcedescriptors-api
- baseURL: https://logging.googleapis.com
  baseurl_source: declared
  description: The Settings API from Google Cloud Logging — 1 operation(s) for settings.
  name: Google Cloud Logging Settings API
  phrasing_intents:
  - id: logging.getSettings
    intent: Get default logging settings
    question: What storage location and default sink settings are applied to a folder or organization?
  - id: logging.updateSettings
    intent: Update default logging settings
    question: How do I change the default sink settings for new projects and folders?
  phrasing_ops: 2
  slug: google-cloud-logging-settings-api
artifact_total: 48
collections:
- collection_type: open
  name: Google Cloud Logging Bucket API
  slug: open-google-cloud-logging-bucket-api
- collection_type: open
  name: Google Cloud Logging Bucket Buckets API
  slug: open-google-cloud-logging-buckets-api
- collection_type: open
  name: Google Cloud Logging Bucket Entries:copy API
  slug: open-google-cloud-logging-entries-copy-api
- collection_type: open
  name: Google Cloud Logging Bucket Entries:list API
  slug: open-google-cloud-logging-entries-list-api
- collection_type: open
  name: Google Cloud Logging Bucket Entries:tail API
  slug: open-google-cloud-logging-entries-tail-api
- collection_type: open
  name: Google Cloud Logging Bucket Entries:write API
  slug: open-google-cloud-logging-entries-write-api
- collection_type: open
  name: Google Cloud Logging Bucket Exclusions API
  slug: open-google-cloud-logging-exclusions-api
- collection_type: open
  name: Google Cloud Logging Bucket Google Cloud Logging API API
  slug: open-google-cloud-logging-google-cloud-logging-api-api
- collection_type: open
  name: Google Cloud Logging Bucket Sinks API
  slug: open-google-cloud-logging-sinks-api
- collection_type: open
  name: Google Cloud Logging API
  slug: open-google-cloud-logging
common:
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-bucket-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-bucket-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-buckets-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-buckets-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-entries-copy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-entries-copy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-entries-list-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-entries-list-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-entries-tail-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-entries-tail-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-entries-write-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-entries-write-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/overlays/google-cloud-logging-api-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-logging-api-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/rules/google-cloud-logging-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-logging-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/json-ld/google-cloud-logging-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-logging-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/vocabulary/google-cloud-logging-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-logging-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/hosts/google-cloud-logging-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-logging-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-logging/integrations/google-cloud-logging-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-logging-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/sdk/gcloud/reference/anthos
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-logging/overview
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/capabilities/google-cloud-logging-capability-edges.yml
  title: Google Cloud Logging Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-logging-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-logging/agentic-access/google-cloud-logging-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-logging-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-logging/security/google-cloud-logging-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-logging-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-logging/security/google-cloud-logging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-logging-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-logging/authentication/google-cloud-logging-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-logging-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-logging/scopes/google-cloud-logging-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-logging-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://console.cloud.google.com
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/logging/docs/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/operations
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/logging/docs/release-notes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/logging/docs
- group: operate
  title: ''
  type: RateLimits
  url: https://cloud.google.com/logging/quotas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/logs
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com
- group: start
  title: ''
  type: Login
  url: https://console.cloud.google.com/
- group: start
  title: ''
  type: Signup
  url: https://console.cloud.google.com/freetrial
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/logging/docs/reference/libraries
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/stackdriver/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/google-cloud-logging
- group: operate
  title: ''
  type: Issue Tracker
  url: https://cloud.google.com/support/docs/issue-trackers
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/discovery/google-cloud-logging-discovery-v2.json
  title: ''
  type: Discovery
  url: discovery/google-cloud-logging-discovery-v2.json
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/grpc/google-cloud-logging-logging.proto
  title: LoggingServiceV2
  type: Protobuf
  url: grpc/google-cloud-logging-logging.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/grpc/google-cloud-logging-logging-config.proto
  title: ConfigServiceV2
  type: Protobuf
  url: grpc/google-cloud-logging-logging-config.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/grpc/google-cloud-logging-logging-metrics.proto
  title: MetricsServiceV2
  type: Protobuf
  url: grpc/google-cloud-logging-logging-metrics.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/grpc/google-cloud-logging-log-entry.proto
  title: LogEntry
  type: Protobuf
  url: grpc/google-cloud-logging-log-entry.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-logging/mcp/google-cloud-logging-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-logging-mcp.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-logging/mcp/google-cloud-logging-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-logging-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-logging/packages/google-cloud-logging-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-logging-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-logging/packages/google-cloud-logging-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-logging-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-logging/cli/google-cloud-logging-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-logging-cli.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-logging/well-known/google-cloud-logging-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-logging-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-logging/well-known/google-cloud-logging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-logging-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-logging/llms/google-cloud-logging-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-logging-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-logging/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/conventions/google-cloud-logging-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-logging-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/conventions/google-cloud-logging-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-logging-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/errors/google-cloud-logging-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-logging-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/lifecycle/google-cloud-logging-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-logging-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/conformance/google-cloud-logging-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-logging-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/security/compliance
- group: auth
  href: https://artifacts.apis.io/google-cloud-logging/security/google-cloud-logging-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-cloud-logging-trust-center.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-logging/data-model/google-cloud-logging-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-logging-data-model.yml
- group: start
  href: https://artifacts.apis.io/google-cloud-logging/sandbox/google-cloud-logging-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-cloud-logging-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-logging/changelog/google-cloud-logging-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-logging-changelog.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-logging/rate-limits/google-cloud-logging-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-logging-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-logging/plans/google-cloud-logging-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-logging-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-logging/finops/google-cloud-logging-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-logging-finops.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-logging/terms/google-cloud-logging-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-logging-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/compliance/google-cloud-logging-compliance.yml
  title: ''
  type: Attestations
  url: compliance/google-cloud-logging-compliance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-logging/eligibility/google-cloud-logging-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-logging-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-logging/data-license/google-cloud-logging-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-logging-data-license.yml
created: '2024-01-01'
description: Google Cloud Logging is a fully managed, real-time log management service that ingests, stores, searches, analyzes, routes and alerts on application and system log data at scale across Google Cloud, AWS and on-premises environments. The v2 API writes log entries and manages the configuration surface behind them — log buckets and views, Log Router sinks and exclusions, logs-based metrics, log scopes, linked BigQuery datasets and CMEK settings. Google publishes it as a Discovery document with 254 methods, as first-party gRPC service definitions, through seven official client libraries and the gcloud logging command group, and — since April 2026 — through a fully managed remote MCP server at logging.googleapis.com/mcp that exposes six read-only tools to agents.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Logging Finops
  primary_unit: million samples
  service_category: ''
  slug: google-cloud-logging-finops
  template: false
image: https://cloud.google.com/_static/cloud/images/social-icon-google-cloud-1200-630.png
json_schemas:
- name: CmekSettings
  property_count: 4
  slug: google-cloud-logging-cmek-settings
- name: Empty
  property_count: 0
  slug: google-cloud-logging-empty
- name: ListExclusionsResponse
  property_count: 2
  slug: google-cloud-logging-list-exclusions-response
- name: ListLogsResponse
  property_count: 2
  slug: google-cloud-logging-list-logs-response
- name: ListMonitoredResourceDescriptorsResponse
  property_count: 2
  slug: google-cloud-logging-list-monitored-resource-descriptors-response
- name: LogBucket
  property_count: 7
  slug: google-cloud-logging-log-bucket
- name: LogEntry
  property_count: 11
  slug: google-cloud-logging-log-entry
- name: LogExclusion
  property_count: 6
  slug: google-cloud-logging-log-exclusion
- name: LogSink
  property_count: 8
  slug: google-cloud-logging-log-sink
- name: Settings
  property_count: 7
  slug: google-cloud-logging-settings
jsonld:
- class_count: 3
  name: Google Cloud Logging Context
  property_count: 23
  slug: google-cloud-logging-context
layout: provider
mcp_servers:
- description: Remote MCP server at logging.googleapis.com over HTTP requiring OAuth; 6 tools listed.
  name: Cloud Logging MCP server
  slug: cloud-logging-mcp-server
modified: '2026-09-16'
name: Google Cloud Logging
nav: Providers
network: true
overview: 'Google Cloud Logging publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Exclusions API, Sinks API, Cloud Logging Entries API, and 9 more. Tagged areas include Cloud, Logging, Monitoring, Observability, and Telemetry.


  The Google Cloud Logging catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Cloud Logging''s developer surface includes API reference, authentication, developer portal, getting-started guide, support, engineering blog, changelog, and 67 more developer resources.'
plans:
- name: Google Cloud Logging Plans Pricing
  plan_count: 18
  slug: google-cloud-logging-plans-pricing
- name: Google Cloud Logging Price Estimates
  plan_count: 0
  slug: google-cloud-logging-price-estimates
random_paper: 5
rate_limits:
- limit_count: 8
  name: Google Cloud Logging Rate Limits
  slug: google-cloud-logging-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Google Cloud Logging API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-logging-rules
scopes:
- name: Google Cloud Logging Scopes
  scope_count: 5
  slug: google-cloud-logging-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 78.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.49
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 74.5
    developer_ergonomics: 84.3
    discoverability: 80.0
    operational_transparency: 78.6
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-logging/google-cloud-logging-2026-08-17T083131.png
security:
- kind: authentication
  name: Google Cloud Logging Authentication
  slug: google-cloud-logging-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: Google Cloud Logging Domain Security
  slug: google-cloud-logging-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Logging Vulnerability Disclosure
  slug: google-cloud-logging-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Cloud Logging Trust Center
  slug: google-cloud-logging-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO 22301, PCI DSS, HIPAA, FedRAMP, CSA STAR, BSI C5, IRAP
skill_count: 3
skills:
- name: google-cloud-logging-query-logs-with-mcp
  slug: google-cloud-logging-query-logs-with-mcp
  url: https://artifacts.apis.io/google-cloud-logging/skills/google-cloud-logging-query-logs-with-mcp.md
- name: google-cloud-logging-route-logs-with-a-sink
  slug: google-cloud-logging-route-logs-with-a-sink
  url: https://artifacts.apis.io/google-cloud-logging/skills/google-cloud-logging-route-logs-with-a-sink.md
- name: google-cloud-logging-write-and-query-logs
  slug: google-cloud-logging-write-and-query-logs
  url: https://artifacts.apis.io/google-cloud-logging/skills/google-cloud-logging-write-and-query-logs.md
slug: google-cloud-logging
tags:
- Cloud
- Logging
- Monitoring
- Observability
- Telemetry
- Log Management
- SRE
- DevOps
- OpenTelemetry
- Google Cloud
website: https://cloud.google.com
---
