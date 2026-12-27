---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 255
  human_in_the_loop: 17
  name: Cruma Agentic Access
  operation_count: 525
  slug: cruma-io-agentic-access
  summary_line: 525 operations · 255 acting · 17 human-in-the-loop
api_count: 8
apis:
- description: 'Hosted MCP server that works with a signed-in Cruma account: plan and subscription, account tunnels and hostnames, DNS zones and records, meshes and the other services on the account, exposed as <serv'
  name: Cruma Cloud MCP Server
  slug: cruma-cloud-mcp-server
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The AdminCustomers API from Cruma, for admincustomers.
  name: Cruma Admin Customers API
  slug: cruma-io-admincustomers-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Agent Access API from Cruma, for agent access.
  name: Cruma Agent Access API
  slug: cruma-io-agent-access-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Agent Inbox Policy API from Cruma, for agent inbox policy.
  name: Cruma Agent Inbox Policy API
  slug: cruma-io-agent-inbox-policy-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Aliases API from Cruma, for aliases.
  name: Cruma Aliases API
  slug: cruma-io-aliases-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The API Keys API from Cruma, for api keys.
  name: Cruma API Keys API
  slug: cruma-io-api-keys-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Automatic Mailbox Policy API from Cruma, for automatic mailbox policy.
  name: Cruma Automatic Mailbox Policy API
  slug: cruma-io-automatic-mailbox-policy-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Banned IPs API from Cruma, for banned ips.
  name: Cruma Banned IPs API
  slug: cruma-io-banned-ips-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Client errors API from Cruma, for client errors.
  name: Cruma Client errors API
  slug: cruma-io-client-errors-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Coding Agents API from Cruma, for coding agents.
  name: Cruma Coding Agents API
  slug: cruma-io-coding-agents-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The crate::admin_usage API from Cruma, for crate::admin_usage.
  name: Cruma Crate::admin Usage API
  slug: cruma-io-crate-admin-usage-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Developer APIs API from Cruma, for developer apis.
  name: Cruma Developer APIs API
  slug: cruma-io-developer-apis-api
- baseURL: https://api.cruma.io/dns
  baseurl_source: declared
  description: DNS domain and record management
  name: Cruma Dns Management API
  slug: cruma-io-dns-management-api
- baseURL: https://api.cruma.io/dns
  baseurl_source: declared
  description: DNS query operations
  name: Cruma Dns Query API
  slug: cruma-io-dns-query-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Domains API from Cruma, for domains.
  name: Cruma Domains API
  slug: cruma-io-domains-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Emails API from Cruma, for emails.
  name: Cruma Emails API
  slug: cruma-io-emails-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Events API from Cruma, for events.
  name: Cruma Events API
  slug: cruma-io-events-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The FeatureToggles API from Cruma, for featuretoggles.
  name: Cruma Feature Toggles API
  slug: cruma-io-featuretoggles-api
- baseURL: https://api.cruma.io/dns
  baseurl_source: declared
  description: The Geo API from Cruma, for geo.
  name: Cruma Geo API
  slug: cruma-io-geo-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Hosted sites API from Cruma, for hosted sites.
  name: Cruma Hosted sites API
  slug: cruma-io-hosted-sites-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Image Proxy API from Cruma, for image proxy.
  name: Cruma Image Proxy API
  slug: cruma-io-image-proxy-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Ingress API from Cruma, for ingress.
  name: Cruma Ingress API
  slug: cruma-io-ingress-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Internal Cockpit API from Cruma, for internal cockpit.
  name: Cruma Internal Cockpit API
  slug: cruma-io-internal-cockpit-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Internal directory API from Cruma, for internal directory.
  name: Cruma Internal directory API
  slug: cruma-io-internal-directory-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Internal Mail API from Cruma, for internal mail.
  name: Cruma Internal Mail API
  slug: cruma-io-internal-mail-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Jobs API from Cruma, for jobs.
  name: Cruma Jobs API
  slug: cruma-io-jobs-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The library_api API from Cruma, for library_api.
  name: Cruma Library API
  slug: cruma-io-library-api-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Mailboxes API from Cruma, for mailboxes.
  name: Cruma Mailboxes API
  slug: cruma-io-mailboxes-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Members API from Cruma, for members.
  name: Cruma Members API
  slug: cruma-io-members-api
- baseURL: https://api.cruma.io/dns
  baseurl_source: declared
  description: Service metadata and build info
  name: Cruma Meta API
  slug: cruma-io-meta-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Metrics API from Cruma, for metrics.
  name: Cruma Metrics API
  slug: cruma-io-metrics-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Notices API from Cruma, for notices.
  name: Cruma Notices API
  slug: cruma-io-notices-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Notification Rules API from Cruma, for notification rules.
  name: Cruma Notification Rules API
  slug: cruma-io-notification-rules-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The notifications_api API from Cruma, for notifications_api.
  name: Cruma Notifications API
  slug: cruma-io-notifications-api-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Org Api Keys API from Cruma, for org api keys.
  name: Cruma Org Api Keys API
  slug: cruma-io-org-api-keys-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Organization Members API from Cruma, for organization members.
  name: Cruma Organization Members API
  slug: cruma-io-organization-members-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The owner_settings_api API from Cruma, for owner_settings_api.
  name: Cruma Owner Settings API
  slug: cruma-io-owner-settings-api-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages admin API from Cruma, for pages admin.
  name: Cruma Pages admin API
  slug: cruma-io-pages-admin-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages analytics API from Cruma, for pages analytics.
  name: Cruma Pages analytics API
  slug: cruma-io-pages-analytics-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages MCP API from Cruma, for pages mcp.
  name: Cruma Pages MCP API
  slug: cruma-io-pages-mcp-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages public API from Cruma, for pages public.
  name: Cruma Pages public API
  slug: cruma-io-pages-public-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages site content API from Cruma, for pages site content.
  name: Cruma Pages site content API
  slug: cruma-io-pages-site-content-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages site moves API from Cruma, for pages site moves.
  name: Cruma Pages site moves API
  slug: cruma-io-pages-site-moves-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Pages sites API from Cruma, for pages sites.
  name: Cruma Pages sites API
  slug: cruma-io-pages-sites-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Permissions API from Cruma, for permissions.
  name: Cruma Permissions API
  slug: cruma-io-permissions-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Private site sign-in API from Cruma, for private site sign-in.
  name: Cruma Private site sign-in API
  slug: cruma-io-private-site-sign-in-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Public API from Cruma, for public.
  name: Cruma Public API
  slug: cruma-io-public-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Queue API from Cruma, for queue.
  name: Cruma Queue API
  slug: cruma-io-queue-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The reminders_api API from Cruma, for reminders_api.
  name: Cruma Reminders API
  slug: cruma-io-reminders-api-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The routes API from Cruma, for routes.
  name: Cruma Routes API
  slug: cruma-io-routes-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Runner Capabilities API from Cruma, for runner capabilities.
  name: Cruma Runner Capabilities API
  slug: cruma-io-runner-capabilities-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Runner Sessions API from Cruma, for runner sessions.
  name: Cruma Runner Sessions API
  slug: cruma-io-runner-sessions-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The standup_api API from Cruma, for standup_api.
  name: Cruma Standup API
  slug: cruma-io-standup-api-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Subscriptions API from Cruma, for subscriptions.
  name: Cruma Subscriptions API
  slug: cruma-io-subscriptions-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The System API from Cruma, for system.
  name: Cruma System API
  slug: cruma-io-system-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The tags_api API from Cruma, for tags_api.
  name: Cruma Tags API
  slug: cruma-io-tags-api-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Teams API from Cruma, for teams.
  name: Cruma Teams API
  slug: cruma-io-teams-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The todos_api API from Cruma, for todos_api.
  name: Cruma Todos API
  slug: cruma-io-todos-api-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Tunnel Tiers API from Cruma, for tunnel tiers.
  name: Cruma Tunnel Tiers API
  slug: cruma-io-tunnel-tiers-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Tunnels API from Cruma, for tunnels.
  name: Cruma Tunnels API
  slug: cruma-io-tunnels-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The User API from Cruma, for user.
  name: Cruma User API
  slug: cruma-io-user-api
- baseURL: https://api.cruma.io/cockpit
  baseurl_source: declared
  description: The user_settings_api API from Cruma, for user_settings_api.
  name: Cruma User Settings API
  slug: cruma-io-user-settings-api-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Version.json API from Cruma, for version.json.
  name: Cruma Version.json API
  slug: cruma-io-version-json-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Visitor sign-in API from Cruma, for visitor sign-in.
  name: Cruma Visitor sign-in API
  slug: cruma-io-visitor-sign-in-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Webhook Signature Verification API from Cruma, for webhook signature verification.
  name: Cruma Webhook Signature Verification API
  slug: cruma-io-webhook-signature-verification-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Webhooks API from Cruma, for webhooks.
  name: Cruma Webhooks API
  slug: cruma-io-webhooks-api
- baseURL: https://api.cruma.io/dns
  baseurl_source: declared
  description: The Whoami API from Cruma, for whoami.
  name: Cruma Whoami API
  slug: cruma-io-whoami-api
- baseURL: https://api.cruma.io/tron
  baseurl_source: declared
  description: The Worker Api Keys API from Cruma, for worker api keys.
  name: Cruma Worker Api Keys API
  slug: cruma-io-worker-api-keys-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Admin API from Cruma, for admin.
  name: Cruma Admin API
  slug: cruma-io-admin-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Config API from Cruma, for config.
  name: Cruma Config API
  slug: cruma-io-config-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Health API from Cruma, for health.
  name: Cruma Health API
  slug: cruma-io-health-api
- baseURL: https://api.cruma.io/mail
  baseurl_source: declared
  description: The Me API from Cruma, for me.
  name: Cruma Me API
  slug: cruma-io-me-api
- baseURL: https://api.cruma.io/pages
  baseurl_source: declared
  description: The Open API API from Cruma, for open api.
  name: Cruma Open API
  slug: cruma-io-open-api-api
- baseURL: https://api.cruma.io/core
  baseurl_source: declared
  description: The Organizations API from Cruma, for organizations.
  name: Cruma Organizations API
  slug: cruma-io-organizations-api
artifact_total: 121
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://cruma.io/book/cockpit/releases/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cruma.io`
- group: build
  href: https://artifacts.apis.io/cruma-io/integrations/cruma-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cruma-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cruma-io/agentic-access/cruma-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cruma-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cruma-io/rate-limits/cruma-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cruma-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cruma-io/plans/cruma-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cruma-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/rules/cruma-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cruma-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/json-ld/cruma-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cruma-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cruma-io/vocabulary/cruma-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cruma-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cruma-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/data-model/cruma-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cruma-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/cruma-io/cli/cruma-io-cli.yml
  title: ''
  type: CLI
  url: cli/cruma-io-cli.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/conventions/cruma-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cruma-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/conventions/cruma-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cruma-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/lifecycle/cruma-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cruma-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/errors/cruma-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cruma-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cruma-io/conformance/cruma-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cruma-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cruma-io/overlays/cruma-io-dns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cruma-io-dns-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cruma-io/llms/cruma-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cruma-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cruma-io/mcp/cruma-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cruma-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cruma-io/mcp/cruma-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cruma-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cruma-io/well-known/cruma-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cruma-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cruma-io/hosts/cruma-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cruma-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cruma-io/vendors/cruma-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cruma-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cruma-io/packages/cruma-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cruma-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cruma-io/packages/cruma-io-packages.yml
  title: ''
  type: Packages
  url: packages/cruma-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://cruma.io/book/cruma-tunnels/security/
- group: auth
  href: https://artifacts.apis.io/cruma-io/scopes/cruma-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cruma-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cruma-io/authentication/cruma-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cruma-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cruma-io/security/cruma-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cruma-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cruma.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cruma.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.cruma.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://cruma.io/book/cruma-tunnels/quick-start/
- group: commercial
  title: ''
  type: Pricing
  url: https://cruma.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dash.cruma.io
- group: company
  title: ''
  type: Blog
  url: https://cruma.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/umbra-yurei
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cruma.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://cruma.io/bugs/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cruma.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://cruma.io/privacy
created: '2026-12-24'
description: 'Cruma, a Swedish developer-tools company, gives anything running on a developer''s machine a public HTTPS URL: a tunnel agent that works as a CLI, terminal UI, desktop app or headless service on Windows, macOS and Linux, with anonymous tunnels that need no account. Around the tunnels it runs hosted DNS, email, Cruma Pages static sites, the Tron scheduled webhook and runner job service and the Cockpit workspace, all exposed under one API host (api.cruma.io) with a published OpenAPI document per service, scoped API keys, and two MCP servers for coding agents: a local stdio server (cruma mcp) and a hosted OAuth-protected cloud connector.'
image: https://cruma.io/images/og-card.png?v=5edf6679cf3b1b8f
json_schemas:
- name: AdminCustomerListRequest
  property_count: 10
  slug: cruma-io-admin-customer-list-request
- name: AdminPersonOrganizationLimitsResponse
  property_count: 10
  slug: cruma-io-admin-person-organization-limits-response
- name: AdminPersonResponse
  property_count: 9
  slug: cruma-io-admin-person-response
- name: AdminSiteRow
  property_count: 15
  slug: cruma-io-admin-site-row
- name: ApiTunnel
  property_count: 12
  slug: cruma-io-api-tunnel
- name: Comment
  property_count: 8
  slug: cruma-io-comment
- name: CreateRecordRequest
  property_count: 5
  slug: cruma-io-create-record-request
- name: DomainSettingsResponse
  property_count: 4
  slug: cruma-io-domain-settings-response
- name: DomainVerificationResponse
  property_count: 13
  slug: cruma-io-domain-verification-response
- name: FirstOpenOutcome
  property_count: 0
  slug: cruma-io-first-open-outcome
- name: InternalZoneProvisionRequest
  property_count: 4
  slug: cruma-io-internal-zone-provision-request
- name: JobRequest
  property_count: 14
  slug: cruma-io-job-request
- name: JobResponse
  property_count: 26
  slug: cruma-io-job-response
- name: JobRunResponse
  property_count: 20
  slug: cruma-io-job-run-response
- name: LiveRunnerSession
  property_count: 0
  slug: cruma-io-live-runner-session
- name: MessageDetail
  property_count: 24
  slug: cruma-io-message-detail
- name: MessageSummary
  property_count: 13
  slug: cruma-io-message-summary
- name: MyAgentInboxOptions
  property_count: 7
  slug: cruma-io-my-agent-inbox-options
- name: OutboundMessageTrace
  property_count: 10
  slug: cruma-io-outbound-message-trace
- name: OverviewView
  property_count: 9
  slug: cruma-io-overview-view
- name: PreviewResult
  property_count: 5
  slug: cruma-io-preview-result
- name: PublicConfig
  property_count: 12
  slug: cruma-io-public-config
- name: Question
  property_count: 11
  slug: cruma-io-question
- name: QueueEntry
  property_count: 11
  slug: cruma-io-queue-entry
- name: RrsetResponse
  property_count: 9
  slug: cruma-io-rrset-response
- name: SiteMoveOffer
  property_count: 9
  slug: cruma-io-site-move-offer
- name: SiteRow
  property_count: 8
  slug: cruma-io-site-row
- name: TodoBoard
  property_count: 4
  slug: cruma-io-todo-board
- name: Todo
  property_count: 18
  slug: cruma-io-todo
- name: TokenSummary
  property_count: 8
  slug: cruma-io-token-summary
- name: TrashedItem
  property_count: 8
  slug: cruma-io-trashed-item
- name: TunnelResponse
  property_count: 16
  slug: cruma-io-tunnel-response
- name: TunnelTierResponse
  property_count: 17
  slug: cruma-io-tunnel-tier-response
- name: UpdateRecordRequest
  property_count: 3
  slug: cruma-io-update-record-request
- name: UserSettingsResponse
  property_count: 6
  slug: cruma-io-user-settings-response
- name: WebhookSignatureVerificationResponse
  property_count: 10
  slug: cruma-io-webhook-signature-verification-response
jsonld:
- class_count: 120
  name: Cruma Io Context
  property_count: 153
  slug: cruma-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cruma.io requiring OAuth.
  name: Cruma MCP servers
  slug: cruma-mcp-servers
modified: '2026-12-24'
name: Cruma
nav: Providers
network: true
overview: 'Cruma publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 74 APIs, including Admin Customers API, Agent Access API, Agent Inbox Policy API, and 71 more. Tagged areas include Company, Tunnels, Localhost, Reverse Proxy, and DNS.


  The Cruma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cruma''s developer surface includes changelog, CLI, authentication, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Cruma Plans Pricing
  plan_count: 4
  slug: cruma-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 6
  name: Cruma Rate Limits
  slug: cruma-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Cruma API Rules
  rule_count: 61
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 15
  slug: cruma-io-rules
scopes:
- name: Cruma Scopes
  scope_count: 15
  slug: cruma-io-scopes
  summary_line: 15 scopes
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 60.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.64
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.5
      total: 73
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Cruma Authentication
  slug: cruma-io-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 6 schemes
- kind: domain-security
  name: Cruma Domain Security
  slug: cruma-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: bind-tunnel-hostname
  slug: cruma-io-bind-tunnel-hostname
  url: https://artifacts.apis.io/cruma-io/skills/cruma-io-bind-tunnel-hostname.md
- name: manage-dns-records
  slug: cruma-io-manage-dns-records
  url: https://artifacts.apis.io/cruma-io/skills/cruma-io-manage-dns-records.md
slug: cruma-io
tags:
- Company
- Tunnels
- Localhost
- Reverse Proxy
- DNS
- Email
- Static Sites
- Webhook
- MCP
- Developer Tools
website: https://cruma.io/
---
