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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 4
  name: Dimensional Agentic Access
  operation_count: 104
  slug: dimensionalos-agentic-access
  summary_line: 104 operations · 57 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Activate API from Dimensional, for activate.
  name: Dimensional Activate API
  slug: dimensionalos-activate-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Auth API from Dimensional, for auth.
  name: Dimensional Auth API
  slug: dimensionalos-auth-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Compute API from Dimensional, for compute.
  name: Dimensional Compute API
  slug: dimensionalos-compute-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Console API from Dimensional, for console.
  name: Dimensional Console API
  slug: dimensionalos-console-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Data API from Dimensional, for data.
  name: Dimensional Data API
  slug: dimensionalos-data-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Dimos Cloud API from Dimensional, for dimos cloud.
  name: Dimensional Dimos Cloud API
  slug: dimensionalos-dimos-cloud-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Health API from Dimensional, for health.
  name: Dimensional Health API
  slug: dimensionalos-health-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Keys API from Dimensional, for keys.
  name: Dimensional Keys API
  slug: dimensionalos-keys-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Portal API from Dimensional, for portal.
  name: Dimensional Portal API
  slug: dimensionalos-portal-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The Session API from Dimensional, for session.
  name: Dimensional Session API
  slug: dimensionalos-session-api
- baseURL: https://api.dimensional.org
  baseurl_source: declared
  description: The sessions API from Dimensional, for sessions.
  name: Dimensional Sessions API
  slug: dimensionalos-sessions-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/dimensionalos/agentic-access/dimensionalos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dimensionalos-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/rules/dimensionalos-rules.yml
  title: ''
  type: Spectral
  url: rules/dimensionalos-rules.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/json-ld/dimensionalos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dimensionalos-context.jsonld
- group: design
  href: https://artifacts.apis.io/dimensionalos/vocabulary/dimensionalos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dimensionalos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dimensionalos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/data-model/dimensionalos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dimensionalos-data-model.yml
- group: build
  href: https://artifacts.apis.io/dimensionalos/cli/dimensionalos-cli.yml
  title: ''
  type: CLI
  url: cli/dimensionalos-cli.yml
- group: operate
  href: https://artifacts.apis.io/dimensionalos/changelog/dimensionalos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dimensionalos-changelog.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/conventions/dimensionalos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dimensionalos-conventions.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/lifecycle/dimensionalos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dimensionalos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/errors/dimensionalos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dimensionalos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dimensionalos/conformance/dimensionalos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dimensionalos-conformance.yml
- group: other
  href: https://artifacts.apis.io/dimensionalos/overlays/dimensionalos-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dimensionalos-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dimensionalos/llms/dimensionalos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dimensionalos-llms.txt
- group: build
  href: https://artifacts.apis.io/dimensionalos/mcp/dimensionalos-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dimensionalos-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dimensionalos/mcp/dimensionalos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dimensionalos-mcp.yml
- group: other
  href: https://artifacts.apis.io/dimensionalos/hosts/dimensionalos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dimensionalos-hosts.yml
- group: build
  href: https://artifacts.apis.io/dimensionalos/integrations/dimensionalos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dimensionalos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dimensionalos/vendors/dimensionalos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dimensionalos-vendors.yml
- group: build
  href: https://artifacts.apis.io/dimensionalos/packages/dimensionalos-packages.yml
  title: ''
  type: SDKs
  url: packages/dimensionalos-packages.yml
- group: build
  href: https://artifacts.apis.io/dimensionalos/packages/dimensionalos-packages.yml
  title: ''
  type: Packages
  url: packages/dimensionalos-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://console.dimensional.org/session/google?next=/console
- group: auth
  href: https://artifacts.apis.io/dimensionalos/authentication/dimensionalos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dimensionalos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dimensionalos/security/dimensionalos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dimensionalos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dimensional.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dimensional.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dimensional.org/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dimensional.org/usage/python-api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.dimensional.org/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dimensionalOS
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dimensionalOS/dimos
- group: start
  title: ''
  type: Login
  url: https://console.dimensional.org/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dimensional.org/
- group: company
  title: ''
  type: Blog
  url: https://research.dimensional.org/
- group: start
  title: ''
  type: Demos
  url: https://demos.dimensional.org/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/dimos
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/dimensional
- group: other
  title: ''
  type: X
  url: https://x.com/dimensionalos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dimensionalos
- group: other
  title: ''
  type: Email
  url: mailto:build@dimensional.org
created: '2026-12-15'
description: Dimensional (legal name Dimensional Inc., also known as DimensionalOS) builds dimOS, an open source, agent-native operating system and framework for generalist robotics. dimOS is Python-first and hardware-agnostic, letting developers program robots with on-robot agents, blueprints, data streams, a CLI and a Python API, with a hosted console, demos and published research on spatial programming, navigation and agents. Backed by Union Square Ventures.
image: https://dimensional.org/dimensional-icon.svg
json_schemas:
- name: BridgeDatachannelResponse
  property_count: 6
  slug: dimensionalos-bridge-datachannel-response
- name: CreateSessionRequest
  property_count: 5
  slug: dimensionalos-create-session-request
- name: CreateUpload
  property_count: 8
  slug: dimensionalos-create-upload
- name: HeartbeatRequest
  property_count: 5
  slug: dimensionalos-heartbeat-request
- name: LiveKitSessionResponse
  property_count: 6
  slug: dimensionalos-live-kit-session-response
- name: SessionInfo
  property_count: 10
  slug: dimensionalos-session-info
jsonld:
- class_count: 48
  name: Dimensionalos Context
  property_count: 79
  slug: dimensionalos-context
layout: provider
mcp_servers:
- description: dimOS ships McpServer, a module that exposes every @skill-annotated method on the deployed dimOS modules as Model Context Protocol tools over Streamable HTTP. It runs locally (on the robot or the deve
  name: dimOS MCP server (McpServer)
  slug: dimos-mcp-server-mcpserver
modified: '2026-12-15'
name: Dimensional
nav: Providers
network: true
overview: 'Dimensional publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activate API, Auth API, Compute API, and 8 more. Tagged areas include Company, Robotics, Open Source, Operating System, and Artificial Intelligence.


  The Dimensional catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dimensional''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, API reference, and 33 more developer resources.'
plans:
- name: Dimensional Plans Pricing
  plan_count: 0
  slug: dimensionalos-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Dimensional Rate Limits
  slug: dimensionalos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Dimensional API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 5
  slug: dimensionalos-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.16
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.2
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dimensional Authentication
  slug: dimensionalos-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Dimensional Domain Security
  slug: dimensionalos-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: dimensionalos-cloud-data-upload
  slug: dimensionalos-cloud-data-upload
  url: https://artifacts.apis.io/dimensionalos/skills/dimensionalos-cloud-data-upload.md
- name: dimensionalos-share-data
  slug: dimensionalos-share-data
  url: https://artifacts.apis.io/dimensionalos/skills/dimensionalos-share-data.md
- name: dimensionalos-teleop-session
  slug: dimensionalos-teleop-session
  url: https://artifacts.apis.io/dimensionalos/skills/dimensionalos-teleop-session.md
slug: dimensionalos
tags:
- Company
- Robotics
- Open Source
- Operating System
- Artificial Intelligence
- Agents
- Python
website: https://dimensional.org/
---
