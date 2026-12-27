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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 239
  human_in_the_loop: 14
  name: DevHelm Agentic Access
  operation_count: 452
  slug: devhelm-io-agentic-access
  summary_line: 452 operations · 239 acting · 14 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server (streamable HTTP) that gives AI coding assistants access to DevHelm monitors, incidents, alerting and status pages; also published to PyPI as devhelm-mcp-server fo
  name: DevHelm MCP Server
  slug: devhelm-mcp-server
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Alert channel CRUD and connectivity testing
  name: DevHelm Alert Channels API
  slug: devhelm-io-alert-channels-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: 'Delivery audit trail: inspect per-attempt details for alert deliveries'
  name: DevHelm Alert Deliveries API
  slug: devhelm-io-alert-deliveries-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Identity and quota info for API key authentication
  name: DevHelm API Auth API
  slug: devhelm-io-api-auth-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Organization API key management
  name: DevHelm API Keys API
  slug: devhelm-io-api-keys-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Run evidence file content
  name: DevHelm Artifacts API
  slug: devhelm-io-artifacts-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Organization audit trail
  name: DevHelm Audit Log API
  slug: devhelm-io-audit-log-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Upload code for browser and multi-step checks
  name: DevHelm Bundles API
  slug: devhelm-io-bundles-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Query raw check results, uptime statistics, and summary data
  name: DevHelm Check Results API
  slug: devhelm-io-check-results-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Overview dashboard aggregates
  name: DevHelm Dashboard API
  slug: devhelm-io-dashboard-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The dashboard-demo-booking-controller API from DevHelm, for dashboard-demo-booking-controller.
  name: DevHelm Dashboard Demo Booking Controller API
  slug: devhelm-io-dashboard-demo-booking-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Code-monitor definition catalog and revisions
  name: DevHelm Definitions API
  slug: devhelm-io-definitions-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Mutex for CLI deploy operations
  name: DevHelm Deploy Lock API
  slug: devhelm-io-deploy-lock-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Dashboard approval for CLI device-code logins
  name: DevHelm Device Login API
  slug: devhelm-io-device-login-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Receive domains, captured mail, and JSON inject
  name: DevHelm Email Testing API
  slug: devhelm-io-email-testing-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Plan entitlements and usage limits
  name: DevHelm Entitlements API
  slug: devhelm-io-entitlements-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Variable namespace management for monitors
  name: DevHelm Environments API
  slug: devhelm-io-environments-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Detection engine event-sourced history (policy snapshots, rule evaluations, state transitions)
  name: DevHelm Forensics API
  slug: devhelm-io-forensics-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Public ping endpoint for heartbeat monitors
  name: DevHelm Heartbeat API
  slug: devhelm-io-heartbeat-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Manage trigger, confirmation, and recovery rules for monitors
  name: DevHelm Incident Policies API
  slug: devhelm-io-incident-policies-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Incident management and lifecycle
  name: DevHelm Incidents API
  slug: devhelm-io-incidents-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Static catalog of supported alert channel integrations
  name: DevHelm Integrations API
  slug: devhelm-io-integrations-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Organization invite management
  name: DevHelm Invites API
  slug: devhelm-io-invites-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Schedule alert-suppression windows for monitors
  name: DevHelm Maintenance Windows API
  slug: devhelm-io-maintenance-windows-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Organization member management
  name: DevHelm Members API
  slug: devhelm-io-members-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Manage alert channel mappings for a monitor
  name: DevHelm Monitor Alert Channels API
  slug: devhelm-io-monitor-alert-channels-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Manage assertions for a monitor
  name: DevHelm Monitor Assertions API
  slug: devhelm-io-monitor-assertions-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Manage authentication configuration for a monitor
  name: DevHelm Monitor Auth API
  slug: devhelm-io-monitor-auth-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Publish, rollback, and revision history for code monitors
  name: DevHelm Monitor definitions API
  slug: devhelm-io-monitor-definitions-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The monitor-export-controller API from DevHelm, for monitor-export-controller.
  name: DevHelm Monitor Export Controller API
  slug: devhelm-io-monitor-export-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Scheduled ticks that did not run
  name: DevHelm Monitor History API
  slug: devhelm-io-monitor-history-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The monitor-run-diagnostics-controller API from DevHelm, for monitor-run-diagnostics-controller.
  name: DevHelm Monitor Run Diagnostics Controller API
  slug: devhelm-io-monitor-run-diagnostics-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Per-monitor code run history and run-now
  name: DevHelm Monitor Runs API
  slug: devhelm-io-monitor-runs-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Secret keys a monitor requires and how they are fulfilled
  name: DevHelm Monitor secret requests API
  slug: devhelm-io-monitor-secret-requests-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Cached sign-in session for a monitor
  name: DevHelm Monitor session API
  slug: devhelm-io-monitor-session-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Monitor CRUD and lifecycle management
  name: DevHelm Monitors API
  slug: devhelm-io-monitors-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: 'Dispatch debugging API: inspect which policies matched an incident and track delivery status'
  name: DevHelm Notification Dispatches API
  slug: devhelm-io-notification-dispatches-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Org-level notification routing policies with JSONB match rules
  name: DevHelm Notification Policies API
  slug: devhelm-io-notification-policies-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: In-app notification center
  name: DevHelm Notifications API
  slug: devhelm-io-notifications-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The org-sso-connection-controller API from DevHelm, for org-sso-connection-controller.
  name: DevHelm Org SSO Connection Controller API
  slug: devhelm-io-org-sso-connection-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The org-sso-role-mapping-controller API from DevHelm, for org-sso-role-mapping-controller.
  name: DevHelm Org SSO Role Mapping Controller API
  slug: devhelm-io-org-sso-role-mapping-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The org-sso-settings-controller API from DevHelm, for org-sso-settings-controller.
  name: DevHelm Org SSO Settings Controller API
  slug: devhelm-io-org-sso-settings-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Organization management
  name: DevHelm Organizations API
  slug: devhelm-io-organizations-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Public regions
  name: DevHelm Regions API
  slug: devhelm-io-regions-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Resource group CRUD and member management
  name: DevHelm Resource Groups API
  slug: devhelm-io-resource-groups-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Definition revision packages
  name: DevHelm Revisions API
  slug: devhelm-io-revisions-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The run-list-read-controller API from DevHelm, for run-list-read-controller.
  name: DevHelm Run List Read Controller API
  slug: devhelm-io-run-list-read-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Code-monitor run list, snapshot, cases, events, and cancel
  name: DevHelm Runs API
  slug: devhelm-io-runs-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Organization environment secret management
  name: DevHelm Secrets API
  slug: devhelm-io-secrets-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Custom domains for status page email
  name: DevHelm Sender Domains API
  slug: devhelm-io-sender-domains-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Manage which services an organization tracks
  name: DevHelm Service Subscriptions API
  slug: devhelm-io-service-subscriptions-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The sso-connection-admin-controller API from DevHelm, for sso-connection-admin-controller.
  name: DevHelm SSO Connection Admin Controller API
  slug: devhelm-io-sso-connection-admin-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Public service status catalog, components, uptime, and incident history
  name: DevHelm Status Data API
  slug: devhelm-io-status-data-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-access-log-controller API from DevHelm, for status-page-access-log-controller.
  name: DevHelm Status Page Access Log Controller API
  slug: devhelm-io-status-page-access-log-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-access-policy-controller API from DevHelm, for status-page-access-policy-controller.
  name: DevHelm Status Page Access Policy Controller API
  slug: devhelm-io-status-page-access-policy-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-end-user-controller API from DevHelm, for status-page-end-user-controller.
  name: DevHelm Status Page End User Controller API
  slug: devhelm-io-status-page-end-user-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-export-controller API from DevHelm, for status-page-export-controller.
  name: DevHelm Status Page Export Controller API
  slug: devhelm-io-status-page-export-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-group-controller API from DevHelm, for status-page-group-controller.
  name: DevHelm Status Page Group Controller API
  slug: devhelm-io-status-page-group-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-report-controller API from DevHelm, for status-page-report-controller.
  name: DevHelm Status Page Report Controller API
  slug: devhelm-io-status-page-report-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-subscriber-bulk-controller API from DevHelm, for status-page-subscriber-bulk-controller.
  name: DevHelm Status Page Subscriber Bulk Controller API
  slug: devhelm-io-status-page-subscriber-bulk-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The Status Page Templates API from DevHelm, for status page templates.
  name: DevHelm Status Page Templates API
  slug: devhelm-io-status-page-templates-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The status-page-uptime-controller API from DevHelm, for status-page-uptime-controller.
  name: DevHelm Status Page Uptime Controller API
  slug: devhelm-io-status-page-uptime-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Status page management
  name: DevHelm Status Pages API
  slug: devhelm-io-status-pages-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The synthetics-inventory-controller API from DevHelm, for synthetics-inventory-controller.
  name: DevHelm Synthetics Inventory Controller API
  slug: devhelm-io-synthetics-inventory-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Measured metrics for the BROWSER and MULTI_STEP_API family
  name: DevHelm Synthetics metrics API
  slug: devhelm-io-synthetics-metrics-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The synthetics-runtime-profile-controller API from DevHelm, for synthetics-runtime-profile-controller.
  name: DevHelm Synthetics Runtime Profile Controller API
  slug: devhelm-io-synthetics-runtime-profile-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: The synthetics-usage-controller API from DevHelm, for synthetics-usage-controller.
  name: DevHelm Synthetics Usage Controller API
  slug: devhelm-io-synthetics-usage-controller-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Org-scoped tag management for monitors
  name: DevHelm Tags API
  slug: devhelm-io-tags-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Inboxes that capture inbound HTTP and wait for events
  name: DevHelm Webhook Testing API
  slug: devhelm-io-webhook-testing-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Webhook endpoint management, event catalog, and delivery history
  name: DevHelm Webhooks API
  slug: devhelm-io-webhooks-api
- baseURL: https://api.devhelm.io
  baseurl_source: declared
  description: Workspace management within an organization
  name: DevHelm Workspaces API
  slug: devhelm-io-workspaces-api
artifact_total: 92
common:
- group: agent
  href: https://artifacts.apis.io/devhelm-io/agentic-access/devhelm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/devhelm-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/devhelm-io/rate-limits/devhelm-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/devhelm-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/devhelm-io/plans/devhelm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devhelm-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/rules/devhelm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/devhelm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/json-ld/devhelm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/devhelm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/devhelm-io/vocabulary/devhelm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/devhelm-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/devhelm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/data-model/devhelm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devhelm-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/devhelm-io/cli/devhelm-io-cli.yml
  title: ''
  type: CLI
  url: cli/devhelm-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/devhelm-io/changelog/devhelm-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/devhelm-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/conventions/devhelm-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/devhelm-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/conventions/devhelm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devhelm-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/devhelm-io/scopes/devhelm-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/devhelm-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/devhelm-io/lifecycle/devhelm-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/devhelm-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/lifecycle/devhelm-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devhelm-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/errors/devhelm-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/devhelm-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/errors/devhelm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/devhelm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/devhelm-io/conformance/devhelm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devhelm-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/devhelm-io/overlays/devhelm-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devhelm-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/devhelm-io/llms/devhelm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devhelm-io-llms.txt
- group: other
  href: https://artifacts.apis.io/devhelm-io/a2a/devhelm-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/devhelm-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/devhelm-io/mcp/devhelm-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/devhelm-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/devhelm-io/mcp/devhelm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/devhelm-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/devhelm-io/well-known/devhelm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devhelm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/devhelm-io/hosts/devhelm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/devhelm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/devhelm-io/integrations/devhelm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/devhelm-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/devhelm-io/vendors/devhelm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/devhelm-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/devhelm-io/packages/devhelm-io-packages.yml
  title: ''
  type: SDKs
  url: packages/devhelm-io-packages.yml
- group: build
  href: https://artifacts.apis.io/devhelm-io/packages/devhelm-io-packages.yml
  title: ''
  type: Packages
  url: packages/devhelm-io-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://devhelm.io/status/category/media
- group: auth
  href: https://artifacts.apis.io/devhelm-io/authentication/devhelm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devhelm-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/devhelm-io/security/devhelm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devhelm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devhelm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devhelm.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.devhelm.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.devhelm.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://devhelm.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://devhelm.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://devhelm.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devhelmhq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.devhelm.io/
- group: auth
  title: ''
  type: Security
  url: https://devhelm.io/v2/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devhelm.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devhelm.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.devhelm.io/signup
- group: operate
  title: ''
  type: Support
  url: mailto:support@devhelm.io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/devhelm
created: '2026-12-24'
description: DevHelm (devhelm.io) is an uptime and API monitoring platform for developers and SaaS teams. It runs HTTP, DNS, TCP, ping, heartbeat and MCP checks from multiple regions, Playwright synthetic browser checks, dependency intelligence that tracks the status of third-party vendors such as Stripe, AWS and GitHub alongside your own checks, incident alerting, hosted status pages on your own domain, and webhook and email inboxes for testing. It is operated through a REST API, CLI, Terraform provider, Python and TypeScript SDKs, and the DevHelm MCP Server, which gives AI coding assistants access to monitors, incidents, alerting and status pages.
image: https://devhelm.io/icon.png
json_schemas:
- name: CreateAssertionRequest
  property_count: 2
  slug: devhelm-io-create-assertion-request
- name: CreateMonitorRequest
  property_count: 22
  slug: devhelm-io-create-monitor-request
- name: CreateResourceGroupRequest
  property_count: 15
  slug: devhelm-io-create-resource-group-request
- name: UpdateMonitorRequest
  property_count: 24
  slug: devhelm-io-update-monitor-request
- name: UpdateResourceGroupRequest
  property_count: 15
  slug: devhelm-io-update-resource-group-request
- name: UpdateStatusPageIncidentRequest
  property_count: 13
  slug: devhelm-io-update-status-page-incident-request
jsonld:
- class_count: 120
  name: Devhelm Io Context
  property_count: 347
  slug: devhelm-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.devhelm.io over streamable HTTP requiring an API key; 129 tools listed.
  name: DevHelm MCP Server
  slug: devhelm-mcp-server
modified: '2026-12-24'
name: DevHelm
nav: Providers
network: true
overview: 'DevHelm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 71 APIs, including Alert Channels API, Alert Deliveries API, API Auth API, and 68 more. Tagged areas include Company, API Monitoring, Uptime Monitoring, Synthetic Monitoring, and Status Pages.


  The DevHelm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DevHelm''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: DevHelm Plans Pricing
  plan_count: 6
  slug: devhelm-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: DevHelm Rate Limits
  slug: devhelm-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: DevHelm API Rules
  rule_count: 62
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 15
  slug: devhelm-io-rules
scopes:
- name: DevHelm Scopes
  scope_count: 23
  slug: devhelm-io-scopes
  summary_line: 23 scopes
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.11
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 81.1
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 70
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: DevHelm Authentication
  slug: devhelm-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DevHelm Domain Security
  slug: devhelm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: create-and-verify-a-monitor
  slug: devhelm-io-create-and-verify-a-monitor
  url: https://artifacts.apis.io/devhelm-io/skills/devhelm-io-create-and-verify-a-monitor.md
- name: deploy-with-lock-and-maintenance-window
  slug: devhelm-io-deploy-with-lock-and-maintenance-window
  url: https://artifacts.apis.io/devhelm-io/skills/devhelm-io-deploy-with-lock-and-maintenance-window.md
- name: investigate-and-resolve-an-incident
  slug: devhelm-io-investigate-and-resolve-an-incident
  url: https://artifacts.apis.io/devhelm-io/skills/devhelm-io-investigate-and-resolve-an-incident.md
- name: publish-a-status-page-incident
  slug: devhelm-io-publish-a-status-page-incident
  url: https://artifacts.apis.io/devhelm-io/skills/devhelm-io-publish-a-status-page-incident.md
- name: route-alerts-to-a-channel
  slug: devhelm-io-route-alerts-to-a-channel
  url: https://artifacts.apis.io/devhelm-io/skills/devhelm-io-route-alerts-to-a-channel.md
- name: track-a-third-party-dependency
  slug: devhelm-io-track-a-third-party-dependency
  url: https://artifacts.apis.io/devhelm-io/skills/devhelm-io-track-a-third-party-dependency.md
slug: devhelm-io
tags:
- Company
- API Monitoring
- Uptime Monitoring
- Synthetic Monitoring
- Status Pages
- Incident Management
- Observability
- MCP
website: https://devhelm.io/
---
