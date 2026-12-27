---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Ad-hoc Search interface for complex queries
  name: Spyderbat Adhoc Search API
  slug: spyderbat-adhocsearch-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Agent Action defines actions that can be executed on remote agents in response to events.
  name: Spyderbat Agent Action API
  slug: spyderbat-agent-action-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Agents represent a sepecific agent which collects data for one or more sources.
  name: Spyderbat Agent API
  slug: spyderbat-agent-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Agents registrations are used to authorize and group agents by the registration.
  name: Spyderbat Agent Registration API
  slug: spyderbat-agent-registration-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: AgentWork API is intended for use by the UI to convey work & configuration to agents, this data can be specific to an agent or gloal to an organization. An example use case is configuration data for a
  name: Spyderbat Agent Work API
  slug: spyderbat-agentwork-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow management of the organizations analytics policies. These will be used throughout the system to take various actions.
  name: Spyderbat Analytics Policy API
  slug: spyderbat-analyticspolicy-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow the management of analytics rulesets. Analytics rulesets are used within some types of analytics rulesets.
  name: Spyderbat Analytics Ruleset API
  slug: spyderbat-analyticsruleset-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Access to raw agent archive data.
  name: Spyderbat Archive API
  slug: spyderbat-archive-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Cases management API
  name: Spyderbat Cases API
  slug: spyderbat-cases-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Cluster represents known clusters, such as Kubernetes clusters running an appropriate agent.
  name: Spyderbat Cluster API
  slug: spyderbat-cluster-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow the management of custom flags. Custom flags allow users to define custom detections within Spyderbat.
  name: Spyderbat Custom Flag API
  slug: spyderbat-customflag-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Each source may send fingerprint data which is stored and processed by the system.
  name: Spyderbat Fingerprint Data API
  slug: spyderbat-fingerprintdata-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow retrieval of observations for a SIEM.
  name: Spyderbat Forwarded Events API
  slug: spyderbat-forwardedevents-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Investigations can be created by users as a way to have an investigation into a potential attack, allowing users to associate data from one or more sources into a single investigation. An investigatio
  name: Spyderbat Investigation API
  slug: spyderbat-investigation-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API for retrieving, enabling, and disabling notification settings.
  name: Spyderbat Notifications API
  slug: spyderbat-notifications-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API for creating, retrieving, updating, and deleting agent health notification settings.
  name: Spyderbat Notifications Agent Health API
  slug: spyderbat-notificationsagenthealth-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow the management of notification targets. Notification targets allow users to define where notifications are sent.
  name: Spyderbat Notification Target API
  slug: spyderbat-notificationtarget-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Organizations hold resources & data associated with an organization, users must be associated via roles with an organization to have permissions to interact with the organization. Each user my have mu
  name: Spyderbat Org API
  slug: spyderbat-org-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Organizational types specify both limits and defaults for organizations, they are used by the system to determine the resource utilization for an organization and associated settings.
  name: Spyderbat Org Type API
  slug: spyderbat-orgtype-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: '# Introduction This RBAC model is based off of Amazon''s model with some simplifications and generic assumptions A user has some number of roles on some number of organizations, each role defines some '
  name: Spyderbat RBAC API
  slug: spyderbat-rbac-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow the management of search sets. Search sets can be used to augment queries in search.
  name: Spyderbat Search Set API
  slug: spyderbat-searchset-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Sources are used to represent a container for source of security data, such as a machine, or other potential source. The source itself has data associated with the source, see the 'Source Data' APIs f
  name: Spyderbat Source API
  slug: spyderbat-source-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: 'Each source may send data which is stored and processed by the system. So for example a machine will send data in a raw form which is then analyzed, both the raw machine data and the analyzed data is '
  name: Spyderbat Source Data API
  slug: spyderbat-sourcedata-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: A way to execute specific Spyctl logic via the API.
  name: Spyderbat Spyctl API
  slug: spyderbat-spyctl-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: Security Token Service endpoints. Trusted services assume a role on a single org and receive a short-lived, org-locked JWT for downstream consumers. The caller's authority to assume is gated by the st
  name: Spyderbat STS API
  slug: spyderbat-sts-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API that provides direct access to Spyderbat's tuning features.
  name: Spyderbat Suppress API
  slug: spyderbat-suppress-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to manage the watchlist for files within an organization.
  name: Spyderbat Watchlist API
  slug: spyderbat-watchlist-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow the management of notification templates. Notification templates allow users to define custom notifications within Spyderbat.
  name: Spyderbat Notification Template API
  slug: spyderbat-notification-template-api
- baseURL: https://api.prod.spyderbat.com/api/v1
  baseurl_source: declared
  description: An API to allow the management of saved queries. Saved queries are used to quickly run Athena searches.
  name: Spyderbat Saved Query API
  slug: spyderbat-saved-query-api
artifact_total: 42
asyncapis:
- description: ''
  name: Spyderbat Events Webhooks
  slug: spyderbat-events-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://spyderbat.com/-news
- group: company
  title: ''
  type: BlogRSS
  url: https://spyderbat.com/-news?format=rss
- group: other
  href: https://artifacts.apis.io/spyderbat/capabilities/spyderbat-capability-edges.yml
  title: Spyderbat Business Capability Map
  type: CapabilityMap
  url: capabilities/spyderbat-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://spyderbat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spyderbat.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.spyderbat.com/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spyderbat.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.spyderbat.com/getting-started/help-and-support
- group: company
  title: ''
  type: Blog
  url: https://spyderbat.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spyderbat
- group: start
  title: ''
  type: SignUp
  url: https://app.spyderbat.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spyderbat.com/privacy-en
- group: docs
  href: https://artifacts.apis.io/spyderbat/openapi/_original/spyderbat-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/spyderbat-openapi.json
- group: agent
  href: https://artifacts.apis.io/spyderbat/llms/spyderbat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spyderbat-llms.txt
- group: agent
  href: https://artifacts.apis.io/spyderbat/mcp/spyderbat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spyderbat-mcp.yml
- group: build
  href: https://artifacts.apis.io/spyderbat/mcp/spyderbat-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spyderbat-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spyderbat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/spyderbat/authentication/spyderbat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spyderbat-authentication.yml
- group: design
  href: https://artifacts.apis.io/spyderbat/conventions/spyderbat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spyderbat-conventions.yml
- group: design
  href: https://artifacts.apis.io/spyderbat/errors/spyderbat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spyderbat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spyderbat/data-model/spyderbat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spyderbat-data-model.yml
- group: design
  href: https://artifacts.apis.io/spyderbat/lifecycle/spyderbat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spyderbat-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/spyderbat/changelog/spyderbat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spyderbat-changelog.yml
- group: design
  href: https://artifacts.apis.io/spyderbat/conformance/spyderbat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spyderbat-conformance.yml
- group: design
  href: https://artifacts.apis.io/spyderbat/asyncapi/spyderbat-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spyderbat-events-webhooks.yml
- group: build
  href: https://artifacts.apis.io/spyderbat/packages/spyderbat-packages.yml
  title: ''
  type: Packages
  url: packages/spyderbat-packages.yml
- group: build
  href: https://artifacts.apis.io/spyderbat/cli/spyderbat-cli.yml
  title: ''
  type: CLI
  url: cli/spyderbat-cli.yml
- group: other
  href: https://artifacts.apis.io/spyderbat/overlays/spyderbat-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spyderbat-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/spyderbat/plans/spyderbat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spyderbat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spyderbat/rate-limits/spyderbat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spyderbat-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/spyderbat/security/spyderbat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spyderbat-domain-security.yml
- group: other
  href: https://artifacts.apis.io/spyderbat/privacy/spyderbat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spyderbat-privacy-policy.yml
created: '2026-08-29'
description: Spyderbat is an Austin, Texas cloud-native runtime security company whose platform delivers cloud detection and response (CDR) for Linux servers, containers and Kubernetes. A lightweight eBPF-based Nano Agent captures kernel-level process, connection, container and Kubernetes activity and streams it into Spyderbat's causal-graph backend, where Spydertraces link related processes, network connections and red flags into scored, attack-path units that analysts can replay at any point in the past. The platform spans Scout (behavioral detection and custom flags), Flashback (time-travel investigations), Guardian (workload and ruleset policies that lock down critical workloads), suppression, notifications, dashboards and SIEM forwarding. Everything the console does is backed by a public REST API at api.prod.spyderbat.com, documented by a published OpenAPI 3.0.1 contract of 197 operations across 30 resource groups, authenticated with a bearer API key bound to an RBAC role. Spyderbat
  also ships a remote Model Context Protocol server, the open-source spyctl CLI, spydertop, and an event forwarder for SIEM integration.
finops:
- has_sources: true
  method: derived
  name: Spyderbat Finops
  primary_unit: ''
  service_category: ''
  slug: spyderbat-finops
  template: true
image: https://spyderbat.com/favicon.ico
layout: provider
mcp_servers:
- description: A first-party, provider-hosted Model Context Protocol server that exposes Spyderbat's search, investigation and management surface to MCP-compatible AI clients. Documented and supported by Spyderbat w
  name: Spyderbat MCP Server
  slug: spyderbat-mcp-server
modified: '2026-10-06'
name: Spyderbat
nav: Providers
network: true
overview: 'Spyderbat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Adhoc Search API, Agent Action API, Agent API, and 26 more. Tagged areas include Company, Security, Cloud Security, Runtime Security, and Cloud Detection and Response.


  The Spyderbat catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spyderbat''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 25 more developer resources.'
plans:
- name: Spyderbat Plans Pricing
  plan_count: 0
  slug: spyderbat-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Spyderbat Rate Limits
  slug: spyderbat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Spyderbat API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 13
  slug: spyderbat-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.39
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 41.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spyderbat/spyderbat-2026-09-02T160632.png
security:
- kind: authentication
  name: Spyderbat Authentication
  slug: spyderbat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spyderbat Domain Security
  slug: spyderbat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: spyderbat-agent-response-actions
  slug: spyderbat-agent-response-actions
  url: https://artifacts.apis.io/spyderbat/skills/spyderbat-agent-response-actions.md
- name: spyderbat-api-key-and-org-setup
  slug: spyderbat-api-key-and-org-setup
  url: https://artifacts.apis.io/spyderbat/skills/spyderbat-api-key-and-org-setup.md
- name: spyderbat-forward-events-to-siem
  slug: spyderbat-forward-events-to-siem
  url: https://artifacts.apis.io/spyderbat/skills/spyderbat-forward-events-to-siem.md
- name: spyderbat-suppress-noisy-detections
  slug: spyderbat-suppress-noisy-detections
  url: https://artifacts.apis.io/spyderbat/skills/spyderbat-suppress-noisy-detections.md
- name: spyderbat-triage-spydertraces
  slug: spyderbat-triage-spydertraces
  url: https://artifacts.apis.io/spyderbat/skills/spyderbat-triage-spydertraces.md
slug: spyderbat
tags:
- Company
- Security
- Cloud Security
- Runtime Security
- Cloud Detection and Response
- Kubernetes
- Containers
- eBPF
- Linux
- Observability
- Threat Detection
- Incident Response
- DevSecOps
- SIEM
- Monitoring
website: https://spyderbat.com/
---
