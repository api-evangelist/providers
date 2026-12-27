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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Superlog Agentic Access
  operation_count: 17
  slug: superlog-agentic-access
  summary_line: 17 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.superlog.sh
  baseurl_source: declared
  description: The API keys API from Superlog — 1 operation(s) for api keys.
  name: Superlog API keys API
  phrasing_intents:
  - id: postApiV1ProjectsByProjectIdApiKeys
    intent: Mint a new ingest API key
    question: How do I generate a fresh ingest key for a project?
  - id: getApiV1ProjectsByProjectIdApiKeys
    intent: List a project's ingest API keys
    question: Which ingest keys exist for my Superlog project?
  phrasing_ops: 2
  slug: superlog-api-keys-api
- baseURL: https://api.superlog.sh
  baseurl_source: declared
  description: The GitHub integration API from Superlog — 6 operation(s) for github integration.
  name: Superlog GitHub integration API
  phrasing_intents:
  - id: postApiV1IntegrationsGithubInstallUrl
    intent: Get an org-wide GitHub App install URL
    question: How do I install the Superlog GitHub App across my whole organization?
  - id: postApiV1ProjectsByProjectIdIntegrationsGithubInstallUrl
    intent: Get a project-scoped GitHub App install URL
    question: Can I install the GitHub App on just one project?
  - id: getApiV1IntegrationsGithubInstallations
    intent: List org-scoped GitHub App installs
    question: Which org-wide GitHub App installations exist?
  - id: getApiV1IntegrationsGithubInstallationsByInstallationRowIdRepos
    intent: List repos covered by a GitHub App install
    question: Which repos does a given GitHub App installation cover?
  - id: postApiV1ProjectsByProjectIdGithubRepos
    intent: Grant a project access to a repo
    question: How do I give a project access to a specific GitHub repo?
  - id: getApiV1ProjectsByProjectIdGithubRepos
    intent: List repo grants on a project
    question: Which repos has a project been granted access to?
  - id: deleteApiV1ProjectsByProjectIdGithubReposByRepoId
    intent: Revoke a project's grant on a repo
    question: Can I take a project's access away from a repo?
  phrasing_ops: 7
  slug: superlog-github-integration-api
- baseURL: https://api.superlog.sh
  baseurl_source: declared
  description: The Projects API from Superlog — 3 operation(s) for projects.
  name: Superlog Projects API
  phrasing_intents:
  - id: postApiV1Projects
    intent: Create a project and ingest key
    question: How do I create a new project and get an ingest key in one call?
  - id: getApiV1Projects
    intent: List projects in the org
    question: Which Superlog projects exist in my organization?
  - id: getApiV1ProjectsByProjectId
    intent: Get a project
    question: What are the settings of one project?
  - id: patchApiV1ProjectsByProjectId
    intent: Update a project
    question: How do I rename a project?
  - id: postApiV1ProjectsByProjectIdSourcemaps
    intent: Upload a source map for symbolication
    question: How do I upload a source map so errors can be symbolicated?
  phrasing_ops: 5
  slug: superlog-projects-api
- baseURL: https://api.superlog.sh
  baseurl_source: declared
  description: The Telemetry read API from Superlog — 3 operation(s) for telemetry read.
  name: Superlog Telemetry read API
  phrasing_intents:
  - id: getApiV1ProjectsByProjectIdTracesByTraceId
    intent: Get a trace and its spans
    question: How do I see all spans and logs for one trace?
  - id: getApiV1ProjectsByProjectIdLogs
    intent: Query a project's logs
    question: Can I search a project's logs for a trace or service?
  - id: getApiV1ProjectsByProjectIdMetrics
    intent: Query metric data points
    question: How do I get metric data points for a service over time?
  phrasing_ops: 3
  slug: superlog-telemetry-read-api
arazzos:
- description: Create a new Superlog project, then mint a project-scoped OTLP ingest key so a service can start sending OpenTelemetry telemetry.
  name: Provision a Superlog project and mint an ingest key
  slug: superlog-provision-project
artifact_total: 22
asyncapis:
- description: ''
  name: Superlog Webhooks
  slug: superlog-webhooks
collections:
- collection_type: open
  name: Superlog Management API keys API
  slug: open-superlog-api-keys-api
- collection_type: open
  name: Superlog Management API keys GitHub integration API
  slug: open-superlog-github-integration-api
- collection_type: open
  name: Superlog Management API keys Projects API
  slug: open-superlog-projects-api
- collection_type: open
  name: Superlog Management API keys Telemetry read API
  slug: open-superlog-telemetry-read-api
common:
- group: commercial
  href: https://artifacts.apis.io/superlog/plans/superlog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superlog-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://superlog.sh/blog
- group: other
  href: https://artifacts.apis.io/superlog/capabilities/superlog-capability-edges.yml
  title: Superlog Business Capability Map
  type: CapabilityMap
  url: capabilities/superlog-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.superlog.sh/
- group: other
  href: https://artifacts.apis.io/superlog/overlays/superlog-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/superlog-management-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/superlog/security/superlog-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superlog-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.superlog.sh/
- group: design
  href: https://artifacts.apis.io/superlog/arazzo/superlog-provision-project.yml
  title: Provision a Superlog project and mint an ingest key
  type: Arazzo
  url: arazzo/superlog-provision-project.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.superlog.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superlog.sh/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api.superlog.sh/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superlog.sh/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superloglabs
- group: start
  title: ''
  type: SignUp
  url: https://app.superlog.sh
- group: auth
  href: https://artifacts.apis.io/superlog/authentication/superlog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superlog-authentication.yml
- group: auth
  href: https://artifacts.apis.io/superlog/scopes/superlog-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/superlog-scopes.yml
- group: agent
  href: https://artifacts.apis.io/superlog/mcp/superlog-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superlog-mcp.yml
- group: build
  href: https://artifacts.apis.io/superlog/packages/superlog-packages.yml
  title: ''
  type: Packages
  url: packages/superlog-packages.yml
- group: build
  href: https://artifacts.apis.io/superlog/packages/superlog-packages.yml
  title: ''
  type: SDKs
  url: packages/superlog-packages.yml
- group: build
  href: https://artifacts.apis.io/superlog/cli/superlog-cli.yml
  title: ''
  type: CLI
  url: cli/superlog-cli.yml
- group: agent
  href: https://artifacts.apis.io/superlog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/superlog/well-known/superlog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superlog-well-known.yml
- group: design
  href: https://artifacts.apis.io/superlog/asyncapi/superlog-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superlog-webhooks.yml
- group: design
  href: https://artifacts.apis.io/superlog/conventions/superlog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superlog-conventions.yml
- group: design
  href: https://artifacts.apis.io/superlog/conformance/superlog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superlog-conformance.yml
- group: design
  href: https://artifacts.apis.io/superlog/lifecycle/superlog-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superlog-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/superlog/security/superlog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superlog-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/superlog/llms/superlog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superlog-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superloglabs/skills
created: '2026-07-17'
description: Superlog is an AI-native, open-core observability platform (Y Combinator, Spring 2026) that ingests OpenTelemetry traces, logs, and metrics over OTLP, groups noisy signals into incidents, and dispatches AI agents to investigate root causes and open fix pull requests automatically. It offers a Management REST API for provisioning projects and ingest keys, OTLP ingest endpoints, a hosted Model Context Protocol (MCP) server so coding assistants like Claude and Cursor can query telemetry and incidents, signed incident webhooks, and GitHub/Slack/Linear/AWS integrations. The Community edition is Apache-2.0 licensed and self-hostable via Docker Compose; Superlog Cloud is the managed offering.
finops:
- has_sources: true
  method: derived
  name: Superlog Finops
  primary_unit: subscription
  service_category: ''
  slug: superlog-finops
  template: false
image: https://media.brand.dev/b517a2c9-12a7-4caa-9afc-34d21e942292.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.superlog.sh over HTTP; 34 tools listed.
  name: Superlog MCP Server
  slug: superlog
modified: '2026-10-06'
name: Superlog
nav: Providers
network: true
overview: 'Superlog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including API keys API, GitHub integration API, Projects API, and 1 more. Tagged areas include Company, Observability, OpenTelemetry, Monitoring, and Logging.


  The Superlog catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Superlog''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, authentication, CLI, and 22 more developer resources.'
plans:
- name: Superlog Plans Pricing
  plan_count: 4
  slug: superlog-plans-pricing
- name: Superlog Price Estimates
  plan_count: 0
  slug: superlog-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Superlog API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: superlog-rules
scopes:
- name: Superlog Scopes
  scope_count: 3
  slug: superlog-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 15.1
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 59.7
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/superlog/superlog-2026-08-17T082159.png
security:
- kind: authentication
  name: Superlog Authentication
  slug: superlog-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Superlog Domain Security
  slug: superlog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Superlog Trust Center
  slug: superlog-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: superlog-debug
  slug: superlog-debug
  url: https://artifacts.apis.io/superlog/skills/superlog-debug.md
- name: superlog-onboard
  slug: superlog-onboard
  url: https://artifacts.apis.io/superlog/skills/superlog-onboard.md
slug: superlog
tags:
- Company
- Observability
- OpenTelemetry
- Monitoring
- Logging
- Tracing
- Metrics
- Incident Management
- AI Agents
- MCP
- Developer Tools
website: https://www.superlog.sh/
---
