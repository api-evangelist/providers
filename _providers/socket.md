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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Socket Agentic Access
  operation_count: 101
  slug: socket-agentic-access
  summary_line: 101 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The alerts API from Socket — 6 operation(s) for alerts.
  name: Socket Alerts API
  phrasing_intents:
  - id: getOrgAlertResolutions
    intent: List active alert resolutions
    question: Which alert resolutions have been set across repos in my organization?
  - id: getOrgAlertResolution
    intent: Get one active alert resolution
    question: What scope does a particular alert resolution cover?
  - id: deleteOrgAlertResolution
    intent: Delete an alert resolution
    question: How do I stop hiding an alert by deleting its resolution?
  - id: historicalAlertsList
    intent: List historical alerts
    question: Can I see historical alerts for a past date?
  - id: historicalAlertsTrend
    intent: Trend historical alerts over time
    question: How has the number of historical alerts changed over time?
  - id: alertsList
    intent: List latest alerts
    question: What are the latest alerts in my organization?
  - id: alertFullScans
    intent: List full scans for an alert
    question: Which full scans were run for a given alert?
  phrasing_ops: 7
  slug: socket-alerts-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The api-tokens API from Socket — 6 operation(s) for api-tokens.
  name: Socket API Tokens API
  phrasing_intents:
  - id: postAPIToken
    intent: Create an API token
    question: How do I create a new API token for my organization?
  - id: getAPITokens
    intent: List an organization's API tokens
    question: Which API tokens exist in my organization?
  - id: postAPITokenUpdate
    intent: Update an existing API token
    question: Can I change the scopes or quota of an API token I already created?
  - id: postAPITokensRotate
    intent: Rotate an API token
    question: How do I rotate an API token so the old one stops working?
  - id: postAPITokensRevoke
    intent: Revoke an API token
    question: Can I permanently revoke an API token?
  - id: getQuota
    intent: Check my current API quota
    question: How many API calls do I have left on my quota?
  - id: getOrganizations
    intent: List organizations tied to my API token
    question: Which organizations is my API token associated with?
  phrasing_ops: 7
  slug: socket-api-tokens-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The audit-log API from Socket — 1 operation(s) for audit-log.
  name: Socket Audit Log API
  phrasing_intents:
  - id: getAuditLogEvents
    intent: List audit log events
    question: Who changed settings in my organization recently?
  phrasing_ops: 1
  slug: socket-audit-log-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The dependencies API from Socket — 2 operation(s) for dependencies.
  name: Socket Dependencies API
  phrasing_intents:
  - id: searchDependencies
    intent: Search dependencies across the org
    question: Which dependencies are being used across my organization?
  - id: historicalDependenciesTrend
    intent: Trend historical dependency usage
    question: How has dependency usage changed over time in my repos?
  phrasing_ops: 2
  slug: socket-dependencies-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  conformant_ops: 0
  description: The deprecated API from Socket — 17 operation(s) for deprecated.
  name: Socket Deprecated API
  phrasing_intents:
  - id: createDependenciesSnapshot
    intent: Upload lockfiles for dependency analysis
    question: How do I upload a package-lock.json so Socket can analyze my dependencies?
  - id: GetOrgDiffScan
    intent: Compare two full dependency scans
    question: What changed between two full dependency scans in my org?
  - id: GetOrgFullScanDiffGfm
    intent: Get a GitHub-flavored markdown comment for a scan diff
    question: Can Socket generate a GitHub comment summarizing what changed between two full scans?
  - id: getOrgLicensePolicy
    intent: Get an organization's license policy
    question: What license policy is my organization on?
  - id: getThreatFeedItems
    intent: List deprecated package threats
    question: What deprecated packages are on my threat feed?
  - id: saturateLicensePolicy
    intent: Expand a license policy's allowed list
    question: How do I expand my license allowlist to include every allowed license string?
  - id: postSettings
    intent: Get current settings for orgs and defaults
    question: What settings are in effect for my organizations right now?
  - id: getReportSupportedFiles
    intent: List files supported for report generation
    question: Which lockfiles can I upload to generate a project report?
  phrasing_ops: 17
  slug: socket-deprecated-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The diff-scans API from Socket — 7 operation(s) for diff-scans.
  name: Socket Diff Scans API
  phrasing_intents:
  - id: listOrgDiffScans
    intent: List diff scans in an organization
    question: Which diff scans exist in my organization?
  - id: getDiffScanById
    intent: Get a diff scan's dependency changes
    question: What changed between two full scans in a diff scan?
  - id: deleteOrgDiffScan
    intent: Delete a diff scan
    question: How do I remove an old diff scan?
  - id: GetDiffScanGfm
    intent: Get a diff scan's comment in GitHub Flavored Markdown
    question: Can I get a GitHub comment summarizing a diff scan?
  - id: createOrgRepoDiff
    intent: Diff a repo's HEAD against a new full scan
    question: How do I diff a repository's current HEAD against a new full scan from uploaded files?
  - id: createOrgDiffScanFromIds
    intent: Diff two existing full scans
    question: Can I diff two full scans I already have by their IDs?
  - id: getSupportedFiles
    intent: List file types supported for full scans
    question: Which filenames can I upload for a full scan?
  - id: alertTypes
    intent: Get metadata for alert types
    question: What does each alert type mean, and can I get it in a specific language?
  phrasing_ops: 8
  slug: socket-diff-scans-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The fixes API from Socket — 1 operation(s) for fixes.
  name: Socket Fixes API
  phrasing_intents:
  - id: fetch-fixes
    intent: Get fixes for vulnerabilities
    question: What patches are available for the CVEs in my repo?
  phrasing_ops: 1
  slug: socket-fixes-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The full-scans API from Socket — 13 operation(s) for full-scans.
  name: Socket Full Scans API
  phrasing_intents:
  - id: getOrgFullScanList
    intent: List full scans in an org
    question: Which full scans have been run in my organization?
  - id: CreateOrgFullScan
    intent: Create a full scan from manifest files
    question: How do I create a full scan from package manifest files?
  - id: getOrgFullScan
    intent: Stream SBOM artifacts for a full scan
    question: How do I stream the SBOM artifacts from a full scan?
  - id: deleteOrgFullScan
    intent: Delete a full scan
    question: How do I delete a full scan I no longer need?
  - id: getOrgFullScanMetadata
    intent: Get metadata for a full scan
    question: What metadata is stored for a full scan?
  - id: downloadOrgFullScanFilesAsTar
    intent: Download full scan files as a tarball
    question: How do I download all files from a full scan as a tarball?
  - id: CreateOrgFullScanArchive
    intent: Create a full scan from an archive
    question: How do I create a full scan by uploading a tar or zip archive?
  - id: rescanOrgFullScan
    intent: Rescan a full scan
    question: How do I re-run a full scan with the latest policies?
  phrasing_ops: 15
  slug: socket-full-scans-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The license-policy API from Socket — 4 operation(s) for license-policy.
  name: Socket License Policy API
  phrasing_intents:
  - id: updateOrgLicensePolicy
    intent: Update an organization's license policy
    question: How do I change which licenses my organization's license policy approves?
  - id: viewLicensePolicy
    intent: View an organization's license policy
    question: Which licenses does my organization allow, warn or deny?
  - id: licensePolicy
    intent: Check package licenses against a policy
    question: Does a package's license violate our organization's license policy?
  - id: licenseMetadata
    intent: Get SPDX license metadata
    question: What is the full text of the Apache-2.0 license?
  phrasing_ops: 4
  slug: socket-license-policy-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  conformant_ops: 0
  description: The metadata API from Socket — 5 operation(s) for metadata.
  name: Socket Metadata API
  phrasing_intents:
  - id: getSupportedFiles
    intent: List file types supported for scans
    question: Which file names can I upload for a full scan?
  - id: licenseMetadata
    intent: Get metadata for SPDX license identifiers
    question: What does the Apache-2.0 license text say?
  - id: alertTypes
    intent: Get metadata for alert types
    question: What alert types are available for my organization?
  - id: getOpenAPI
    intent: Get the OpenAPI definition
    question: Where is the OpenAPI spec for the Socket API?
  - id: getOpenAPIJSON
    intent: Download the OpenAPI JSON file
    question: Is there a plain JSON file of the API spec?
  phrasing_ops: 5
  slug: socket-metadata-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The org-settings API from Socket — 2 operation(s) for org-settings.
  name: Socket Org Settings API
  phrasing_intents:
  - id: getIntegrationEvents
    intent: List an integration's events
    question: What events have been fired by an integration in my organization?
  - id: getSocketBasicsConfig
    intent: Get Socket Basics settings
    question: Which Socket Basics tools are enabled for my organization?
  phrasing_ops: 2
  slug: socket-org-settings-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The org-snapshots API from Socket — 1 operation(s) for org-snapshots.
  name: Socket Org Snapshots API
  phrasing_intents:
  - id: historicalSnapshotsList
    intent: List organization historical snapshots
    question: Which historical snapshots exist for my organization?
  - id: historicalSnapshotsStart
    intent: Start an on-demand historical snapshot
    question: How do I force a fresh historical snapshot of my organization's data?
  phrasing_ops: 2
  slug: socket-org-snapshots-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The packages API from Socket — 2 operation(s) for packages.
  name: Socket Packages API
  phrasing_intents:
  - id: batchPackageFetch
    intent: Look up package metadata and alerts by PURL (deprecated)
    question: How do I look up metadata and alerts for a list of PURLs with the older deprecated endpoint?
  - id: batchPackageFetchByOrg
    intent: Look up package metadata and alerts by PURL for an org
    question: How do I look up package metadata and alerts for an organization's PURLs?
  phrasing_ops: 2
  slug: socket-packages-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The repo-labels API from Socket — 5 operation(s) for repo-labels.
  name: Socket Repo Labels API
  phrasing_intents:
  - id: associateOrgRepoLabel
    intent: Associate a repo label with a repository
    question: How do I attach a repository label to a specific repository?
  - id: createOrgRepoLabel
    intent: Create a repository label
    question: How do I create a new label for organizing repositories?
  - id: getOrgRepoLabelList
    intent: List repository labels in an organization
    question: Which repository labels exist in my organization?
  - id: deleteOrgRepoLabel
    intent: Delete a repository label and its associations
    question: How do I remove a repository label and everything it's attached to?
  - id: getOrgRepoLabel
    intent: Get a repository label
    question: What name and settings does a particular repository label have?
  - id: updateOrgRepoLabel
    intent: Rename a repository label
    question: Can I rename an existing repository label?
  - id: deleteOrgRepoLabelSetting
    intent: Delete a setting of a repository label
    question: How do I clear a security policy from a repository label?
  - id: getOrgRepoLabelSetting
    intent: Get a setting of a repository label
    question: What security or license policy is set on a repository label?
  phrasing_ops: 10
  slug: socket-repo-labels-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The repos API from Socket — 2 operation(s) for repos.
  name: Socket Repos API
  phrasing_intents:
  - id: getOrgRepoList
    intent: List an organization's repositories
    question: Which repositories does an organization have in Socket?
  - id: createOrgRepo
    intent: Create a repository
    question: How do I create a new repository for an organization?
  - id: getOrgRepo
    intent: Get an organization repository
    question: What are the details of one repository in an organization?
  - id: updateOrgRepo
    intent: Update an organization repository
    question: How do I rename or change the visibility of an existing repository?
  - id: deleteOrgRepo
    intent: Delete an organization repository
    question: How do I delete a repository and all its scans?
  phrasing_ops: 5
  slug: socket-repos-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The security-policy API from Socket — 1 operation(s) for security-policy.
  name: Socket Security Policy API
  phrasing_intents:
  - id: getOrgSecurityPolicy
    intent: Get an organization's security policy
    question: What security policy is configured for my organization?
  - id: updateOrgSecurityPolicy
    intent: Update an organization's security policy
    question: How do I change the security policy of an organization?
  phrasing_ops: 2
  slug: socket-security-policy-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The telemetry API from Socket — 1 operation(s) for telemetry.
  name: Socket Telemetry API
  phrasing_intents:
  - id: getOrgTelemetryConfig
    intent: Get an organization's telemetry config
    question: Is telemetry enabled for my organization?
  - id: updateOrgTelemetryConfig
    intent: Update an organization's telemetry config
    question: How do I turn telemetry on or off for an organization?
  phrasing_ops: 2
  slug: socket-telemetry-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The threat-feed API from Socket — 1 operation(s) for threat-feed.
  name: Socket Threat Feed API
  phrasing_intents:
  - id: getOrgThreatFeedItems
    intent: List package threats in the threat feed
    question: Which packages in my organization's threat feed have malware or vulnerabilities?
  phrasing_ops: 1
  slug: socket-threat-feed-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The triage API from Socket — 2 operation(s) for triage.
  name: Socket Triage API
  phrasing_intents:
  - id: getOrgTriage
    intent: List an organization's alert triage
    question: Which alerts has my organization triaged?
  - id: updateOrgAlertTriage
    intent: Create or update an organization's alert triage
    question: How do I mark an alert as triaged for my organization?
  - id: deleteOrgAlertTriage
    intent: Delete an organization alert triage
    question: How do I remove a triage rule from my organization?
  phrasing_ops: 3
  slug: socket-triage-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The webhooks API from Socket — 2 operation(s) for webhooks.
  name: Socket Webhooks API
  phrasing_intents:
  - id: getOrgWebhooksList
    intent: List an organization's webhooks
    question: Which webhooks are configured in my organization?
  - id: createOrgWebhook
    intent: Create a webhook
    question: How do I send events to my own URL when something happens?
  - id: getOrgWebhook
    intent: Get one webhook
    question: What URL and events does a specific webhook use?
  - id: updateOrgWebhook
    intent: Update a webhook
    question: Can I change the URL or events a webhook listens for?
  - id: deleteOrgWebhook
    intent: Delete a webhook
    question: How do I stop events being sent to a URL?
  phrasing_ops: 5
  slug: socket-webhooks-api
artifact_total: 56
asyncapis:
- description: ''
  name: Socket Webhooks
  slug: socket-webhooks
collections:
- collection_type: open
  name: API Endpoints alerts API
  slug: open-socket-alerts-api
- collection_type: open
  name: API Endpoints alerts api-tokens API
  slug: open-socket-api-tokens-api
- collection_type: open
  name: API Endpoints alerts audit-log API
  slug: open-socket-audit-log-api
- collection_type: open
  name: API Endpoints alerts dependencies API
  slug: open-socket-dependencies-api
- collection_type: open
  name: API Endpoints alerts deprecated API
  slug: open-socket-deprecated-api
- collection_type: open
  name: API Endpoints alerts diff-scans API
  slug: open-socket-diff-scans-api
- collection_type: open
  name: API Endpoints alerts fixes API
  slug: open-socket-fixes-api
- collection_type: open
  name: API Endpoints alerts full-scans API
  slug: open-socket-full-scans-api
- collection_type: open
  name: API Endpoints alerts license-policy API
  slug: open-socket-license-policy-api
- collection_type: open
  name: API Endpoints alerts metadata API
  slug: open-socket-metadata-api
- collection_type: open
  name: API Endpoints alerts org-settings API
  slug: open-socket-org-settings-api
- collection_type: open
  name: API Endpoints alerts org-snapshots API
  slug: open-socket-org-snapshots-api
- collection_type: open
  name: API Endpoints alerts packages API
  slug: open-socket-packages-api
- collection_type: open
  name: API Endpoints alerts repo-labels API
  slug: open-socket-repo-labels-api
- collection_type: open
  name: API Endpoints alerts repos API
  slug: open-socket-repos-api
- collection_type: open
  name: API Endpoints alerts security-policy API
  slug: open-socket-security-policy-api
- collection_type: open
  name: API Endpoints alerts telemetry API
  slug: open-socket-telemetry-api
- collection_type: open
  name: API Endpoints alerts threat-feed API
  slug: open-socket-threat-feed-api
- collection_type: open
  name: API Endpoints alerts triage API
  slug: open-socket-triage-api
- collection_type: open
  name: API Endpoints alerts webhooks API
  slug: open-socket-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/socket/plans/socket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socket-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/socket/capabilities/socket-capability-edges.yml
  title: Socket Business Capability Map
  type: CapabilityMap
  url: capabilities/socket-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/socket/overlays/socket-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/socket-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/socket/security/socket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socket-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socket/security/socket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socket-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/socket/agentic-access/socket-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socket-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://socket.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.socket.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.socket.dev/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.socket.dev/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.socket.dev/reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://docs.socket.dev/docs/contact-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SocketDev
- group: agent
  href: https://artifacts.apis.io/socket/llms/socket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socket-llms.txt
- group: auth
  href: https://artifacts.apis.io/socket/authentication/socket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socket-authentication.yml
- group: auth
  href: https://artifacts.apis.io/socket/scopes/socket-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/socket-scopes.yml
- group: design
  href: https://artifacts.apis.io/socket/conventions/socket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/socket-conventions.yml
- group: operate
  href: https://artifacts.apis.io/socket/rate-limits/socket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socket-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/socket/errors/socket-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socket-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socket/data-model/socket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socket-data-model.yml
- group: design
  href: https://artifacts.apis.io/socket/conformance/socket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socket-conformance.yml
- group: design
  href: https://artifacts.apis.io/socket/lifecycle/socket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/socket-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.socket.dev/reference/api-lifecycle-and-deprecation-process
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socket.dev
- group: operate
  href: https://artifacts.apis.io/socket/changelog/socket-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socket-changelog.yml
- group: build
  href: https://artifacts.apis.io/socket/cli/socket-cli.yml
  title: ''
  type: CLI
  url: cli/socket-cli.yml
- group: build
  href: https://artifacts.apis.io/socket/packages/socket-packages.yml
  title: ''
  type: Packages
  url: packages/socket-packages.yml
- group: build
  href: https://artifacts.apis.io/socket/packages/socket-packages.yml
  title: ''
  type: SDKs
  url: packages/socket-packages.yml
- group: agent
  title: Socket MCP Server
  type: MCPServer
  url: https://mcp.socket.dev/
- group: design
  href: https://artifacts.apis.io/socket/asyncapi/socket-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/socket-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/socket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/socket/well-known/socket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socket-security.txt
- group: agent
  href: https://artifacts.apis.io/socket/well-known/socket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socket-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://socket.dev/security/disclosure
- group: company
  title: ''
  type: Blog
  url: https://socket.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://socket.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://socket.dev/login
- group: operate
  href: https://artifacts.apis.io/socket/deprecation/socket-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/socket-deprecation-policy.yml
created: '2026-07-17'
description: Socket is a developer-first software supply chain security platform that protects applications from supply chain attacks by deeply inspecting open source dependencies across npm, PyPI, Maven, Go, NuGet, RubyGems, Cargo and more. Socket detects malware, hidden code, typosquats, install scripts, protestware, and risky capabilities in packages, scores their quality and risk, and enforces security and license policies across repositories through a REST API, CLI, GitHub App, MCP server, and static reachability analysis. Founded by Feross Aboukhadijeh and backed by a16z, Socket is used by engineering teams at organizations including Vercel, Replit, and Brave.
finops:
- has_sources: true
  method: derived
  name: Socket Finops
  primary_unit: dev seat
  service_category: ''
  slug: socket-finops
  template: false
image: https://socket.dev/favicon.ico
layout: provider
mcp_servers:
- description: Socket's official MCP server exposes the depscore tool so AI assistants can query dependency scores from the Socket API; hosted at https://mcp.socket.dev/ or run locally.
  name: Socket MCP Server
  slug: socket-mcp-server
modified: '2026-07-21'
name: Socket
nav: Providers
network: true
overview: 'Socket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Alerts API, API Tokens API, Audit Log API, and 17 more. Tagged areas include Company, Security, Software Supply Chain Security, Dependency Scanning, and Software Composition Analysis.


  The Socket catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Socket''s developer surface includes documentation, getting-started guide, API reference, support, authentication, changelog, CLI, and 31 more developer resources.'
plans:
- name: Socket Plans Pricing
  plan_count: 4
  slug: socket-plans-pricing
- name: Socket Price Estimates
  plan_count: 0
  slug: socket-price-estimates
random_paper: 9
rate_limits:
- limit_count: 0
  name: Socket Rate Limits
  slug: socket-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Socket API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 14
  slug: socket-rules
scopes:
- name: Socket Scopes
  scope_count: 34
  slug: socket-scopes
  summary_line: 34 scopes
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/socket/socket-2026-08-17T081947.png
security:
- kind: authentication
  name: Socket Authentication
  slug: socket-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Socket Domain Security
  slug: socket-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Socket Vulnerability Disclosure
  slug: socket-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Check a package's risk score before adding it
  slug: socket-check-package-risk-score
  url: https://artifacts.apis.io/socket/skills/socket-check-package-risk-score.md
- name: Diff-scan a pull request
  slug: socket-diff-scan-a-pull-request
  url: https://artifacts.apis.io/socket/skills/socket-diff-scan-a-pull-request.md
- name: Export an SBOM and fetch fixes
  slug: socket-export-sbom-and-fetch-fixes
  url: https://artifacts.apis.io/socket/skills/socket-export-sbom-and-fetch-fixes.md
- name: Scan a project for supply chain risk
  slug: socket-scan-project-for-supply-chain-risk
  url: https://artifacts.apis.io/socket/skills/socket-scan-project-for-supply-chain-risk.md
slug: socket
tags:
- Company
- Security
- Software Supply Chain Security
- Dependency Scanning
- Software Composition Analysis
- Vulnerability Management
- Open Source Security
- DevSecOps
- SBOM
- Package Analysis
website: https://socket.dev
---
