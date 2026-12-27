---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 111
  human_in_the_loop: 3
  name: Paradigma Agentic Access
  operation_count: 187
  slug: paradigma-agentic-access
  summary_line: 187 operations · 111 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: A remote Model Context Protocol server (streamable HTTP) that lets agent hosts such as Claude, ChatGPT, Codex and Cursor call Flywheel tools for graph and node creation, node inspection and summarizat
  name: Flywheel MCP Server
  slug: flywheel-mcp-server
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The admin API from Paradigma, for admin.
  name: Paradigma Admin API
  slug: paradigma-admin-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The Auth API from Paradigma, for auth.
  name: Paradigma Auth API
  slug: paradigma-auth-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The author-links API from Paradigma, for author-links.
  name: Paradigma Author Links API
  slug: paradigma-author-links-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The blobs API from Paradigma, for blobs.
  name: Paradigma Blobs API
  slug: paradigma-blobs-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The credits API from Paradigma, for credits.
  name: Paradigma Credits API
  slug: paradigma-credits-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The feedback API from Paradigma, for feedback.
  name: Paradigma Feedback API
  slug: paradigma-feedback-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The graphs API from Paradigma, for graphs.
  name: Paradigma Graphs API
  slug: paradigma-graphs-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The mcp-api-keys API from Paradigma, for mcp-api-keys.
  name: Paradigma MCP API Keys API
  slug: paradigma-mcp-api-keys-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The mcp API from Paradigma, for mcp.
  name: Paradigma MCP API
  slug: paradigma-mcp-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The Nodes API from Paradigma, for nodes.
  name: Paradigma Nodes API
  slug: paradigma-nodes-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The repositories API from Paradigma, for repositories.
  name: Paradigma Repositories API
  slug: paradigma-repositories-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The resources API from Paradigma, for resources.
  name: Paradigma Resources API
  slug: paradigma-resources-api
- baseURL: https://flywheel.paradigma.inc/api
  baseurl_source: declared
  description: The updates API from Paradigma, for updates.
  name: Paradigma Updates API
  slug: paradigma-updates-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/paradigma/agentic-access/paradigma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paradigma-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/paradigma/rate-limits/paradigma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paradigma-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/paradigma/rules/paradigma-rules.yml
  title: ''
  type: Spectral
  url: rules/paradigma-rules.yml
- group: design
  href: https://artifacts.apis.io/paradigma/json-ld/paradigma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paradigma-context.jsonld
- group: design
  href: https://artifacts.apis.io/paradigma/vocabulary/paradigma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paradigma-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paradigma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paradigma/data-model/paradigma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paradigma-data-model.yml
- group: build
  href: https://artifacts.apis.io/paradigma/cli/paradigma-cli.yml
  title: ''
  type: CLI
  url: cli/paradigma-cli.yml
- group: design
  href: https://artifacts.apis.io/paradigma/conventions/paradigma-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paradigma-conventions.yml
- group: design
  href: https://artifacts.apis.io/paradigma/conventions/paradigma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paradigma-conventions.yml
- group: auth
  href: https://artifacts.apis.io/paradigma/scopes/paradigma-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paradigma-scopes.yml
- group: design
  href: https://artifacts.apis.io/paradigma/errors/paradigma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paradigma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paradigma/conformance/paradigma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paradigma-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paradigma/llms/paradigma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paradigma-llms.txt
- group: build
  href: https://artifacts.apis.io/paradigma/mcp/paradigma-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/paradigma-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paradigma/mcp/paradigma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paradigma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paradigma/well-known/paradigma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paradigma-well-known.yml
- group: other
  href: https://artifacts.apis.io/paradigma/hosts/paradigma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paradigma-hosts.yml
- group: build
  href: https://artifacts.apis.io/paradigma/integrations/paradigma-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paradigma-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paradigma/vendors/paradigma-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paradigma-vendors.yml
- group: build
  href: https://artifacts.apis.io/paradigma/packages/paradigma-packages.yml
  title: ''
  type: SDKs
  url: packages/paradigma-packages.yml
- group: build
  href: https://artifacts.apis.io/paradigma/packages/paradigma-packages.yml
  title: ''
  type: Packages
  url: packages/paradigma-packages.yml
- group: auth
  href: https://artifacts.apis.io/paradigma/authentication/paradigma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paradigma-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paradigma/security/paradigma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradigma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paradigma.inc/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flywheel.paradigma.inc/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flywheel.paradigma.inc/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flywheel.paradigma.inc/quickstart
- group: company
  title: ''
  type: Blog
  url: https://paradigma.inc/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paradigma-inc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flywheel.paradigma.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flywheel.paradigma.inc/privacy
- group: start
  title: ''
  type: Portal
  url: https://flywheel.paradigma.inc/
- group: company
  title: ''
  type: About
  url: https://paradigma.inc/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flywheel.paradigma.inc/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://flywheel.paradigma.inc/privacy
created: '2026-12-23'
description: 'Paradigma is an AI research company working to automate scientific discovery: it builds the models and the infrastructure for autonomous research, runs ''Discovery Wells'' (teams of AI agents doing private, continuous R&D for companies) and publishes Flywheel, a hosted research graph of hypotheses, experiments, artifacts and executions that people and agents can inspect and build on. Flywheel exposes a public HTTP API described by an OpenAPI 3.1 document, a remote MCP server with OAuth or API-key auth, and an npm-distributed CLI (@paradigma-inc/flywheel) that also wires MCP hosts such as Claude Code, Codex and Cursor. Backed by Partech.'
image: https://paradigma.inc/assets/images/og-paradigma.jpg
json_schemas:
- name: BranchNodeResponse
  property_count: 37
  slug: paradigma-branch-node-response
- name: FeedbackCreateResponse
  property_count: 35
  slug: paradigma-feedback-create-response
- name: NodeAncestryAllAncestorsResponse
  property_count: 15
  slug: paradigma-node-ancestry-all-ancestors-response
- name: NodeDetailResponse
  property_count: 49
  slug: paradigma-node-detail-response
- name: NodeResponse
  property_count: 36
  slug: paradigma-node-response
- name: UserMachineLeaseResponse
  property_count: 22
  slug: paradigma-user-machine-lease-response
jsonld:
- class_count: 120
  name: Paradigma Context
  property_count: 428
  slug: paradigma-context
layout: provider
mcp_servers:
- description: Paradigma's hosted Model Context Protocol server for the Flywheel research graph. It lets agent hosts read and write nodes, artifacts, hooks, sharing and managed compute without shelling out to the CL
  name: Flywheel MCP Server
  slug: flywheel-mcp-server
modified: '2026-12-23'
name: Paradigma
nav: Providers
network: true
overview: 'Paradigma publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Admin API, Auth API, Author Links API, and 11 more. Tagged areas include Company, Artificial Intelligence, Research, Scientific Discovery, and Knowledge Graph.


  The Paradigma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paradigma''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, developer portal, and 29 more developer resources.'
plans:
- name: Paradigma Plans Pricing
  plan_count: 0
  slug: paradigma-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Paradigma Rate Limits
  slug: paradigma-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Paradigma API Rules
  rule_count: 51
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 15
  slug: paradigma-rules
scopes:
- name: Paradigma Scopes
  scope_count: 3
  slug: paradigma-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 15.1
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.93
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Paradigma Authentication
  slug: paradigma-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Paradigma Domain Security
  slug: paradigma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: paradigma-edit-research-node
  slug: paradigma-edit-research-node
  url: https://artifacts.apis.io/paradigma/skills/paradigma-edit-research-node.md
- name: paradigma-export-graph-summary
  slug: paradigma-export-graph-summary
  url: https://artifacts.apis.io/paradigma/skills/paradigma-export-graph-summary.md
- name: paradigma-managed-compute
  slug: paradigma-managed-compute
  url: https://artifacts.apis.io/paradigma/skills/paradigma-managed-compute.md
slug: paradigma
tags:
- Company
- Artificial Intelligence
- Research
- Scientific Discovery
- Knowledge Graph
- MCP
- Agents
- Compute
website: https://paradigma.inc/
---
