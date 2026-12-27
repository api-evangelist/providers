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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 6
  name: Fivenines Agentic Access
  operation_count: 219
  slug: fivenines-io-agentic-access
  summary_line: 219 operations · 123 acting · 6 human-in-the-loop
api_count: 3
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that connects Claude, ChatGPT, Cursor or any MCP client to Fivenines monitoring, with read tools for servers, incidents, uptime monitors, cron jo
  name: Fivenines MCP Server
  slug: fivenines-mcp-server
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: 'The monitoring agent itself: its published releases and what changed in each, so an instance''s client_version can be read against what upgrading would bring (read-only)'
  name: Fivenines Agent API
  slug: fivenines-io-agent-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Mint, list and revoke your own API tokens - automated key rotation - plus the kill switch for your AI agent (OAuth/MCP) connections
  name: Fivenines API Tokens API
  slug: fivenines-io-api-tokens-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: 'Ceph and Proxmox clusters and MongoDB deployments - the integrations whose subject is a cluster, not a host: inventory, health derived from the reporter set with its provenance, and the Proxmox guest '
  name: Fivenines Clusters API
  slug: fivenines-io-clusters-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage partner customer organizations
  name: Fivenines Customers API
  slug: fivenines-io-customers-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Read and provision dashboards, their sections and their panels - dashboards as code
  name: Fivenines Dashboards API
  slug: fivenines-io-dashboards-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage hosts within customer organizations
  name: Fivenines Hosts API
  slug: fivenines-io-hosts-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: View and manage incidents
  name: Fivenines Incidents API
  slug: fivenines-io-incidents-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage monitored server instances
  name: Fivenines Instances API
  slug: fivenines-io-instances-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage notification channels. Webhook, PagerDuty, Pushover and Mattermost are creatable here; Slack, Discord, Teams and Telegram need the dashboard
  name: Fivenines Integrations API
  slug: fivenines-io-integrations-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Read an instance's collector state rows - the inventory the dashboard renders, which metrics/query cannot return - plus the organization-wide QEMU/KVM fleet (read-only)
  name: Fivenines Inventory API
  slug: fivenines-io-inventory-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage MQTT brokers and the per-topic monitors watched on them - the endpoint an IoT fleet is provisioned through
  name: Fivenines MQTT API
  slug: fivenines-io-mqtt-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage SNMP-monitored network devices (switches, routers)
  name: Fivenines Network Devices API
  slug: fivenines-io-network-devices-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Discover available alert node types and their schemas
  name: Fivenines Node Types API
  slug: fivenines-io-node-types-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Organization settings, members and invitations - automated on/offboarding. SAML and the two-factor policy are read-only here; the operations that would let a bearer token weaken the org's authenticati
  name: Fivenines Organization API
  slug: fivenines-io-organization-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Define the capacity plans you assign customers to (plan_id)
  name: Fivenines Plans API
  slug: fivenines-io-plans-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: The Probe Regions API from Fivenines, for probe regions.
  name: Fivenines Probe Regions API
  slug: fivenines-io-probe-regions-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Read OSV vulnerability findings for instances and container images, and the container-image inventory. Pro plan and above (read-only)
  name: Fivenines Security API
  slug: fivenines-io-security-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: The Services API from Fivenines, for services.
  name: Fivenines Services API
  slug: fivenines-io-services-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Generate single sign-on URLs for customer users
  name: Fivenines SSO API
  slug: fivenines-io-sso-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage public and private status pages
  name: Fivenines Status Pages API
  slug: fivenines-io-status-pages-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage cron and heartbeat task monitors
  name: Fivenines Tasks API
  slug: fivenines-io-tasks-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: The Uptime Monitors API from Fivenines, for uptime monitors.
  name: Fivenines Uptime Monitors API
  slug: fivenines-io-uptime-monitors-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: 'View wholesale consumption: real-time stats, per-customer breakdown, and 30-day usage history'
  name: Fivenines Usage API
  slug: fivenines-io-usage-api
- baseURL: https://your-webhook-endpoint.com
  baseurl_source: declared
  description: Webhook events sent to your endpoint for monitoring alerts
  name: Fivenines Webhooks API
  slug: fivenines-io-webhooks-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage alerts, their versions and their runs (the API keeps the name `workflows`)
  name: Fivenines Workflows API
  slug: fivenines-io-workflows-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Manage enrollment tokens for host registration
  name: Fivenines Enrollment Tokens API
  slug: fivenines-io-enrollment-tokens-api
- baseURL: https://fivenines.io
  baseurl_source: declared
  description: Read a customer's metric values (read-only)
  name: Fivenines Metrics API
  slug: fivenines-io-metrics-api
artifact_total: 53
common:
- group: agent
  href: https://artifacts.apis.io/fivenines-io/agentic-access/fivenines-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fivenines-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fivenines-io/rate-limits/fivenines-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fivenines-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fivenines-io/plans/fivenines-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fivenines-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/rules/fivenines-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fivenines-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/json-ld/fivenines-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fivenines-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fivenines-io/vocabulary/fivenines-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fivenines-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fivenines-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/data-model/fivenines-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fivenines-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fivenines-io/changelog/fivenines-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fivenines-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/conventions/fivenines-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fivenines-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/conventions/fivenines-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fivenines-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://fivenines.io/security-policy
- group: auth
  href: https://artifacts.apis.io/fivenines-io/security/fivenines-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fivenines-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/fivenines-io/lifecycle/fivenines-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fivenines-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/lifecycle/fivenines-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fivenines-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/errors/fivenines-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fivenines-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/errors/fivenines-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fivenines-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fivenines-io/conformance/fivenines-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fivenines-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fivenines-io/llms/fivenines-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fivenines-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fivenines-io/mcp/fivenines-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fivenines-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fivenines-io/well-known/fivenines-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fivenines-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fivenines-io/hosts/fivenines-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fivenines-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fivenines-io/integrations/fivenines-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fivenines-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fivenines-io/vendors/fivenines-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fivenines-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fivenines-io/packages/fivenines-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fivenines-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fivenines-io/packages/fivenines-io-packages.yml
  title: ''
  type: Packages
  url: packages/fivenines-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fivenines.io/hc/wiki/articles/1763798544-how-to-setup-docker
- group: auth
  href: https://artifacts.apis.io/fivenines-io/authentication/fivenines-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fivenines-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fivenines.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fivenines.io/
- group: docs
  title: ''
  type: APIReference
  url: https://fivenines.io/api-docs/index.html
- group: company
  title: ''
  type: Blog
  url: https://fivenines.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Five-Nines-io
- group: start
  title: ''
  type: Login
  url: https://app.fivenines.io/
- group: start
  title: ''
  type: SignUp
  url: https://fivenines.io/users/sign_up
- group: commercial
  title: ''
  type: Pricing
  url: https://fivenines.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fivenines.io/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fivenines.io/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fivenines.io/
- group: operate
  title: ''
  type: Support
  url: https://fivenines.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://fivenines.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://fivenines.io/roadmap
- group: auth
  href: https://artifacts.apis.io/fivenines-io/security/fivenines-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fivenines-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fivenines.io/privacy_policy
- group: other
  title: ''
  type: Subprocessors
  url: https://fivenines.io/privacy_policy
- group: other
  title: ''
  type: DataResidency
  url: https://fivenines.io/security-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fivenines.io/security-policy
created: '2026-12-25'
description: Fivenines is a monitoring platform built in Montpellier, France and hosted in the EU, covering Linux and Windows servers (via an open-source agent), uptime checks, SNMP network devices, cron/heartbeat tasks, incidents, workflows and public status pages. It publishes a Public REST API with an OpenAPI spec, a Partner API for hosting providers and MSPs that resell white-labelled monitoring, a documented webhook surface, a Terraform provider and a remote OAuth-protected MCP server at https://fivenines.io/mcp.
image: https://fivenines.io/img/fivenines-instance.webp
json_schemas:
- name: CustomerDetail
  property_count: 17
  slug: fivenines-io-customer-detail
- name: Customer
  property_count: 14
  slug: fivenines-io-customer
- name: DockerImage
  property_count: 26
  slug: fivenines-io-docker-image
- name: EnrollmentToken
  property_count: 10
  slug: fivenines-io-enrollment-token
- name: InstanceInput
  property_count: 94
  slug: fivenines-io-instance-input
- name: Instance
  property_count: 114
  slug: fivenines-io-instance
- name: MetricsQueryRequest
  property_count: 7
  slug: fivenines-io-metrics-query-request
- name: PartnerHost
  property_count: 12
  slug: fivenines-io-partner-host
- name: Plan
  property_count: 7
  slug: fivenines-io-plan
- name: ProxmoxCluster
  property_count: 25
  slug: fivenines-io-proxmox-cluster
- name: UptimeMonitorInput
  property_count: 23
  slug: fivenines-io-uptime-monitor-input
- name: UsageResponse
  property_count: 3
  slug: fivenines-io-usage-response
- name: WorkflowWebhookEvent
  property_count: 7
  slug: fivenines-io-workflow-webhook-event
jsonld:
- class_count: 120
  name: Fivenines Io Context
  property_count: 824
  slug: fivenines-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at fivenines.io over streamable HTTP requiring OAuth.
  name: Fivenines MCP Server
  slug: io-fivenines-mcp
modified: '2026-12-25'
name: Fivenines
nav: Providers
network: true
overview: 'Fivenines publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Agent API, API Tokens API, Clusters API, and 25 more. Tagged areas include Monitoring, Infrastructure Monitoring, Uptime Monitoring, Status Pages, and Incident Management.


  The Fivenines catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fivenines'' developer surface includes changelog, getting-started guide, authentication, documentation, API reference, engineering blog, signup flow, and 40 more developer resources.'
plans:
- name: Fivenines Plans Pricing
  plan_count: 4
  slug: fivenines-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Fivenines Rate Limits
  slug: fivenines-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Fivenines API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 15
  slug: fivenines-io-rules
score:
  band: exemplar
  composite: 73.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    - against: peer mean
      contribution: 7.07
      facet: upsert
      mean: 7.06
      score: 77.8
      weight: 0.1
    base: 61.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 83.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 3.7
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 77.8
security:
- kind: authentication
  name: Fivenines Authentication
  slug: fivenines-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fivenines Domain Security
  slug: fivenines-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fivenines Vulnerability Disclosure
  slug: fivenines-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: fivenines-network-device-maintenance
  slug: fivenines-io-network-device-maintenance
  url: https://artifacts.apis.io/fivenines-io/skills/fivenines-io-network-device-maintenance.md
- name: fivenines-partner-customer-onboarding
  slug: fivenines-io-partner-customer-onboarding
  url: https://artifacts.apis.io/fivenines-io/skills/fivenines-io-partner-customer-onboarding.md
- name: fivenines-status-page-maintenance
  slug: fivenines-io-status-page-maintenance
  url: https://artifacts.apis.io/fivenines-io/skills/fivenines-io-status-page-maintenance.md
slug: fivenines-io
tags:
- Monitoring
- Infrastructure Monitoring
- Uptime Monitoring
- Status Pages
- Incident Management
- Server Monitoring
- MCP
- DevOps
website: https://fivenines.io/
---
