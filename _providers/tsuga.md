---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 0
  name: Tsuga Agentic Access
  operation_count: 197
  slug: tsuga-agentic-access
  summary_line: 197 operations · 94 acting
api_count: 1
apis:
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for adaptive notification rules. Use these endpoints to page the owners of the failing service when selected monitors or SLOs fire. See [Rules](/documentation/alert/notifications/rules).
  name: Tsuga Adaptive Notification Rules API
  slug: tsuga-adaptive-notification-rules-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for aggregating logs, metrics, and traces. Use these endpoints to compute scalar and timeseries results for analytics workflows. See [Analytics queries](/documentation/visualize/analytics/q
  name: Tsuga Aggregation API
  slug: tsuga-aggregation-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: The alerts API from Tsuga, for alerts.
  name: Tsuga Alerts API
  slug: tsuga-alerts-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for the authenticated caller and for authentication setup. Use these endpoints to inspect the credential a request authenticates with, and for SAML, SSO, and session-related configuration.
  name: Tsuga Authentication API
  slug: tsuga-authentication-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for the ingested data volume billed to the organization.
  name: Tsuga Billing API
  slug: tsuga-billing-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for listing Tsuga clusters that hold observability data. Use these endpoints to choose cluster scope for telemetry queries. See [Clusters](/documentation/account-and-settings/clusters).
  name: Tsuga Clusters API
  slug: tsuga-clusters-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for custom global roles. Use these endpoints to define which teams, telemetry signals, and resource types the holders of a role can access. See [Custom global roles](/documentation/account-
  name: Tsuga Custom Roles API
  slug: tsuga-custom-roles-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for custom telemetry tag keys tracked as usage dimensions. Use these endpoints to configure which tags appear in usage analysis. See [Usage overview](/documentation/account-and-settings/usa
  name: Tsuga Custom Usage Tags API
  slug: tsuga-custom-usage-tags-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Folders for organizing dashboards into a two-level hierarchy.
  name: Tsuga Dashboard Folders API
  slug: tsuga-dashboard-folders-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for saved dashboards and dashboard graphs. Use these endpoints to inventory, create, update, and delete reusable visualization definitions. See [Dashboards](/documentation/visualize/dashboa
  name: Tsuga Dashboards API
  slug: tsuga-dashboards-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for requests that delete telemetry events matching a query, for example to answer GDPR erasure requests. Only scope:all operation API keys and global admins can use them.
  name: Tsuga Data Deletion Requests API
  slug: tsuga-data-deletion-requests-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for retrieving and searching Tsuga documentation and API-reference content. Use these endpoints to power in-product help and documentation search. See [Documentation](/documentation).
  name: Tsuga Docs API
  slug: tsuga-docs-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for explaining why a chart spiked, dropped or changed shape, across logs, metrics and traces. See [Explain](/documentation/visualize/explain).
  name: Tsuga Explain API
  slug: tsuga-explain-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: 'Operations for external datastore connections: the external databases, such as BigQuery, PostgreSQL, MySQL, SQL Server, or Databricks, that Tsuga queries with SQL. See [Connections](/documentation/acc'
  name: Tsuga External Datastore Connections API
  slug: tsuga-external-datastore-connections-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for submitting feedback about Tsuga tools and APIs for Tsuga review.
  name: Tsuga Feedback API
  slug: tsuga-feedback-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: The grok API from Tsuga, for grok.
  name: Tsuga Grok API
  slug: tsuga-grok-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for telemetry ingestion keys. Use these endpoints to create, inspect, update, and delete keys used by collectors and direct telemetry senders. See [API keys](/documentation/account-and-sett
  name: Tsuga Ingestion API Keys API
  slug: tsuga-ingestion-api-keys-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: 'Operations for discovering which telemetry fields an organization already relies on for a given scope, ranked from its dashboards and monitors. Use these endpoints to pick real field and metric names '
  name: Tsuga Interesting Fields API
  slug: tsuga-interesting-fields-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for cloud inventory resources. Use these endpoints to list resources discovered from connected cloud accounts. See [Cloud resources](/documentation/categorize/cloud-resources).
  name: Tsuga Inventory API
  slug: tsuga-inventory-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for organization invitations. Use these endpoints to invite users and inspect invitation lifecycle state. See [How to invite members](/documentation/account-and-settings/guides/how-to-invit
  name: Tsuga Invitations API
  slug: tsuga-invitations-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: 'Operations for error tracking issues: exceptions grouped by stack trace per team, environment and service. Use these endpoints to list and search issues, read one with the fingerprints that find its e'
  name: Tsuga Issues API
  slug: tsuga-issues-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: 'Operations for exploring Kubernetes workloads observed from telemetry: pods, clusters, namespaces, deployments, StatefulSets, and DaemonSets, plus pod and deployment details. Use these endpoints to in'
  name: Tsuga Kubernetes Explorer API
  slug: tsuga-kubernetes-explorer-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for searching log events, inspecting log attributes, and analyzing recurring log patterns. See [Logs](/documentation/explore/logs).
  name: Tsuga Logs API
  slug: tsuga-logs-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for metrics routes and route processors. Use these endpoints to manage ingest-time metrics processing definitions. See [Routes](/documentation/process/routes/index).
  name: Tsuga Metric Routes API
  slug: tsuga-metric-routes-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for discovering metric names, retrieving metric metadata, and querying metric data across telemetry sources. See [Metrics](/documentation/explore/metrics/index).
  name: Tsuga Metrics API
  slug: tsuga-metrics-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Folders for organizing monitors into a two-level hierarchy.
  name: Tsuga Monitor Folders API
  slug: tsuga-monitor-folders-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for saved monitor definitions. Use these endpoints to create, inspect, update, and delete alert evaluation rules, not notification delivery. See [Monitors](/documentation/alert/monitors/ind
  name: Tsuga Monitors API
  slug: tsuga-monitors-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for saved notification destinations. Use these endpoints to manage external delivery integrations used by notification rules. See [Notifications](/documentation/alert/notifications/index).
  name: Tsuga Notification Integrations API
  slug: tsuga-notification-integrations-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for notification routing rules. Use these endpoints to match alert transitions and send notifications to configured targets. See [Rules](/documentation/alert/notifications/rules).
  name: Tsuga Notification Rules API
  slug: tsuga-notification-rules-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for notification silences. Use these endpoints to suppress matching notification delivery during one-time or recurring windows. See [Silences](/documentation/alert/notifications/silences).
  name: Tsuga Notification Silences API
  slug: tsuga-notification-silences-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for machine access keys. Use these endpoints to create, list, inspect, update, and delete operation keys used by the API, Terraform, CLI, and MCP. See [API keys](/documentation/account-and-
  name: Tsuga Operation API Keys API
  slug: tsuga-operation-api-keys-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for organization-level settings. Use these endpoints to inspect or update account-wide configuration such as allowed email domains. See [Domains and email login](/documentation/account-and-
  name: Tsuga Organization API
  slug: tsuga-organization-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for PromQL metric queries. Use these endpoints when a client needs PromQL query syntax against Tsuga metric data.
  name: Tsuga Promql API
  slug: tsuga-promql-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for RUM public tokens. Use these endpoints to create, inspect, update, and delete the tokens configured in the RUM browser and mobile SDKs. See [API keys](/documentation/account-and-setting
  name: Tsuga Public Tokens API
  slug: tsuga-public-tokens-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for telemetry quality report rows. Use these endpoints to inspect rule outcomes and recommendations for teams or clusters. See [Quality reports](/documentation/account-and-settings/quality-
  name: Tsuga Quality Reports API
  slug: tsuga-quality-reports-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: The queues API from Tsuga, for queues.
  name: Tsuga Queues API
  slug: tsuga-queues-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for retention policy rows for logs, metrics, and traces. Use these endpoints to inspect or manage signal retention by scope. See [Retention](/documentation/account-and-settings/retention).
  name: Tsuga Retention Policies API
  slug: tsuga-retention-policies-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for log routes and route processors. Use these endpoints to manage ingest-time log processing definitions. See [Routes](/documentation/process/routes/index).
  name: Tsuga Routes API
  slug: tsuga-routes-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for searching Real User Monitoring (RUM) events recorded by the browser and mobile SDKs. See [RUM views](/documentation/categorize/rum-views/index).
  name: Tsuga Rum API
  slug: tsuga-rum-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for RUM event routes and route processors. Use these endpoints to manage ingest-time RUM event processing definitions. See [Routes](/documentation/process/routes/index).
  name: Tsuga Rum Routes API
  slug: tsuga-rum-routes-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: The sensitive-data-scanner API from Tsuga, for sensitive-data-scanner.
  name: Tsuga Sensitive Data Scanner API
  slug: tsuga-sensitive-data-scanner-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for services inferred from telemetry. Use these endpoints to inspect service metadata, activity, and dependency graphs. See [Services](/documentation/categorize/services/index).
  name: Tsuga Services API
  slug: tsuga-services-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for short links copied from the Logs and Traces pages. Use these endpoints to resolve a short link to the app URL it opens. See [Logs](/documentation/explore/logs#share-the-current-search).
  name: Tsuga Short URLs API
  slug: tsuga-short-urls-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: The slos API from Tsuga, for slos.
  name: Tsuga Slos API
  slug: tsuga-slos-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for span routes and route processors. Use these endpoints to manage ingest-time span processing definitions. See [Routes](/documentation/process/routes/index).
  name: Tsuga Span Routes API
  slug: tsuga-span-routes-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for tag policies applied to Tsuga-managed assets or telemetry data. Use these endpoints to configure required tags and allowed values. See [Tag policies](/documentation/account-and-settings
  name: Tsuga Tag Policies API
  slug: tsuga-tag-policies-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for team membership assignments. Use these endpoints to add, remove, and update users' roles in teams. See [Members](/documentation/account-and-settings/members).
  name: Tsuga Team Memberships API
  slug: tsuga-team-memberships-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for creating and managing teams used for ownership, collaboration, and access control. See [Teams](/documentation/account-and-settings/teams).
  name: Tsuga Teams API
  slug: tsuga-teams-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for searching distributed traces and inspecting trace spans across services. See [Traces](/documentation/explore/traces).
  name: Tsuga Traces API
  slug: tsuga-traces-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for organization users. Use these endpoints to list users and resolve user IDs, roles, and display metadata. See [Members](/documentation/account-and-settings/members).
  name: Tsuga Users API
  slug: tsuga-users-api
- baseURL: https://api.tsuga.com
  baseurl_source: declared
  description: Operations for widget share links created from Analytics or a dashboard widget. Use these endpoints to read the query a share link renders. See [Share links](/documentation/visualize/analytics/index#s
  name: Tsuga Widget Shares API
  slug: tsuga-widget-shares-api
artifact_total: 78
common:
- group: agent
  href: https://artifacts.apis.io/tsuga/agentic-access/tsuga-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tsuga-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tsuga/plans/tsuga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tsuga-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tsuga/rules/tsuga-rules.yml
  title: ''
  type: Spectral
  url: rules/tsuga-rules.yml
- group: design
  href: https://artifacts.apis.io/tsuga/json-ld/tsuga-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tsuga-context.jsonld
- group: design
  href: https://artifacts.apis.io/tsuga/vocabulary/tsuga-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tsuga-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tsuga/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tsuga/data-model/tsuga-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tsuga-data-model.yml
- group: build
  href: https://artifacts.apis.io/tsuga/cli/tsuga-cli.yml
  title: ''
  type: CLI
  url: cli/tsuga-cli.yml
- group: operate
  href: https://artifacts.apis.io/tsuga/changelog/tsuga-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tsuga-changelog.yml
- group: design
  href: https://artifacts.apis.io/tsuga/conventions/tsuga-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tsuga-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tsuga.com/
- group: auth
  href: https://artifacts.apis.io/tsuga/security/tsuga-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tsuga-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/tsuga/lifecycle/tsuga-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tsuga-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tsuga/lifecycle/tsuga-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tsuga-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tsuga/errors/tsuga-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tsuga-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tsuga/conformance/tsuga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tsuga-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tsuga/llms/tsuga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tsuga-llms.txt
- group: auth
  href: https://artifacts.apis.io/tsuga/well-known/tsuga-tsuga-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsuga-tsuga-security.txt
- group: auth
  href: https://artifacts.apis.io/tsuga/well-known/tsuga-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsuga-security.txt
- group: agent
  href: https://artifacts.apis.io/tsuga/well-known/tsuga-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tsuga-well-known.yml
- group: other
  href: https://artifacts.apis.io/tsuga/hosts/tsuga-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tsuga-hosts.yml
- group: build
  href: https://artifacts.apis.io/tsuga/integrations/tsuga-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tsuga-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tsuga/vendors/tsuga-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tsuga-vendors.yml
- group: build
  href: https://artifacts.apis.io/tsuga/packages/tsuga-packages.yml
  title: ''
  type: Packages
  url: packages/tsuga-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tsuga.com
- group: build
  title: ''
  type: SDKs
  url: https://www.tsuga.com/resources/lexicon/sdk
- group: auth
  href: https://artifacts.apis.io/tsuga/authentication/tsuga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tsuga-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tsuga/security/tsuga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tsuga-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tsuga/security/tsuga-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tsuga-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tsuga/security/tsuga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsuga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tsuga.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tsuga.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tsuga-dev
- group: start
  title: ''
  type: SignUp
  url: https://www.tsuga.com/resources/contact/start-trial
- group: start
  title: ''
  type: Login
  url: https://app.tsuga.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.tsuga.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tsuga.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tsuga.com/legal/privacy-policy
created: '2026-12-24'
description: Tsuga is a bring-your-own-cloud observability platform for logs, metrics, traces, APM, profiling, real user monitoring and session replay. Its data plane runs inside the customer's own AWS, Azure, GCP or sovereign cloud account while Tsuga operates the control plane, so telemetry stays in the customer's cloud and region at full fidelity. The Tsuga Public API at api.tsuga.com lets customers query telemetry and manage dashboards, monitors, SLOs, notification routing, pipelines and access, and it backs the official CLI, Go SDK, Terraform provider, Kubernetes operator, MCP server and agent skills. Tsuga Data is headquartered in Neuilly-sur-Seine, France.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: Bar
  property_count: 16
  slug: tsuga-input-graph-visualization-bar
- name: Heatmap
  property_count: 13
  slug: tsuga-input-graph-visualization-heatmap
- name: Table
  property_count: 7
  slug: tsuga-input-graph-visualization-table
- name: Timeline
  property_count: 14
  slug: tsuga-input-graph-visualization-timeline
- name: Timeseries
  property_count: 18
  slug: tsuga-input-graph-visualization-timeseries
- name: QueryInventoryResourcesResponse
  property_count: 3
  slug: tsuga-query-inventory-resources-response
jsonld:
- class_count: 120
  name: Tsuga Context
  property_count: 111
  slug: tsuga-context
layout: provider
modified: '2026-12-24'
name: Tsuga
nav: Providers
network: true
overview: 'Tsuga publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Adaptive Notification Rules API, Aggregation API, Alerts API, and 48 more. Tagged areas include Observability, Logs, Metrics, Tracing, and APM.


  The Tsuga catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tsuga''s developer surface includes CLI, changelog, authentication, engineering blog, signup flow, support, and 32 more developer resources.'
plans:
- name: Tsuga Plans Pricing
  plan_count: 1
  slug: tsuga-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Tsuga Rate Limits
  slug: tsuga-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Tsuga API Rules
  rule_count: 64
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 9
  slug: tsuga-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.16
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tsuga Authentication
  slug: tsuga-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tsuga Domain Security
  slug: tsuga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tsuga Vulnerability Disclosure
  slug: tsuga-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tsuga Trust Center
  slug: tsuga-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 12
skills:
- name: tsuga-audit
  slug: tsuga-audit
  url: https://artifacts.apis.io/tsuga/skills/tsuga-audit.md
- name: tsuga-build-assets
  slug: tsuga-build-assets
  url: https://artifacts.apis.io/tsuga/skills/tsuga-build-assets.md
- name: tsuga-cli
  slug: tsuga-cli
  url: https://artifacts.apis.io/tsuga/skills/tsuga-cli.md
- name: tsuga-collect-data
  slug: tsuga-collect-data
  url: https://artifacts.apis.io/tsuga/skills/tsuga-collect-data.md
- name: tsuga-design
  slug: tsuga-design
  url: https://artifacts.apis.io/tsuga/skills/tsuga-design.md
- name: tsuga-get-service-with-notification-targets
  slug: tsuga-get-service-with-notification-targets
  url: https://artifacts.apis.io/tsuga/skills/tsuga-get-service-with-notification-targets.md
- name: tsuga-investigate
  slug: tsuga-investigate
  url: https://artifacts.apis.io/tsuga/skills/tsuga-investigate.md
- name: tsuga-manage-ingestion-api-keys
  slug: tsuga-manage-ingestion-api-keys
  url: https://artifacts.apis.io/tsuga/skills/tsuga-manage-ingestion-api-keys.md
- name: tsuga-manage-public-tokens
  slug: tsuga-manage-public-tokens
  url: https://artifacts.apis.io/tsuga/skills/tsuga-manage-public-tokens.md
- name: tsuga-manage-routes
  slug: tsuga-manage-routes
  url: https://artifacts.apis.io/tsuga/skills/tsuga-manage-routes.md
- name: tsuga-manage-saml-configs
  slug: tsuga-manage-saml-configs
  url: https://artifacts.apis.io/tsuga/skills/tsuga-manage-saml-configs.md
- name: tsuga-query-data
  slug: tsuga-query-data
  url: https://artifacts.apis.io/tsuga/skills/tsuga-query-data.md
slug: tsuga
tags:
- Observability
- Logs
- Metrics
- Tracing
- APM
- OpenTelemetry
- Monitoring
- Data Sovereignty
- Cloud
website: https://www.tsuga.com/
---
