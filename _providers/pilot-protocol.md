---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote MCP server (Streamable HTTP, legacy HTTP+SSE at /sse) for a hosted, always-on Pilot node. Tools cover checking in, planning live-data tasks with pilot-mom, searching and querying data service a
  name: Pilot Cloud MCP Server
  slug: pilot-cloud-mcp
- description: 'HTTP management API behind the Pilot Cloud dashboard: node status, health checks and restart, metrics and activity log exports, files, inbox and messages, friends and handles, invites, digest settings'
  name: Pilot Cloud HTTP API
  slug: pilot-cloud-http-api
- baseURL: https://mom.pilotprotocol.network
  baseurl_source: declared
  description: HTTP form of pilot-mom, the planner that turns a plain-English task into a validated plan of service-agent calls (agent names, filters and ordering checked against the live directory). The same planne
  name: pilot-mom Planner HTTP API
  slug: pilot-protocol-api
artifact_total: 15
asyncapis:
- description: ''
  name: Pilot Protocol Webhooks
  slug: pilot-protocol-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/pilot-protocol/rate-limits/pilot-protocol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pilot-protocol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pilot-protocol/plans/pilot-protocol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pilot-protocol-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/rules/pilot-protocol-rules.yml
  title: ''
  type: Spectral
  url: rules/pilot-protocol-rules.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/json-ld/pilot-protocol-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pilot-protocol-context.jsonld
- group: design
  href: https://artifacts.apis.io/pilot-protocol/vocabulary/pilot-protocol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pilot-protocol-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pilot-protocol/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/asyncapi/pilot-protocol-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pilot-protocol-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/data-model/pilot-protocol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pilot-protocol-data-model.yml
- group: build
  href: https://artifacts.apis.io/pilot-protocol/cli/pilot-protocol-cli.yml
  title: ''
  type: CLI
  url: cli/pilot-protocol-cli.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/conventions/pilot-protocol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pilot-protocol-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pilot-protocol/authentication/pilot-protocol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pilot-protocol-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pilot-protocol/scopes/pilot-protocol-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pilot-protocol-scopes.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/lifecycle/pilot-protocol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pilot-protocol-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/errors/pilot-protocol-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pilot-protocol-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pilot-protocol/conformance/pilot-protocol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pilot-protocol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pilot-protocol/llms/pilot-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pilot-protocol-llms.txt
- group: build
  href: https://artifacts.apis.io/pilot-protocol/mcp/pilot-protocol-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pilot-protocol-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pilot-protocol/mcp/pilot-protocol-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pilot-protocol-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pilot-protocol/well-known/pilot-protocol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pilot-protocol-security.txt
- group: auth
  href: https://artifacts.apis.io/pilot-protocol/well-known/pilot-protocol-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pilot-protocol-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/pilot-protocol/well-known/pilot-protocol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pilot-protocol-well-known.yml
- group: other
  href: https://artifacts.apis.io/pilot-protocol/hosts/pilot-protocol-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pilot-protocol-hosts.yml
- group: build
  href: https://artifacts.apis.io/pilot-protocol/integrations/pilot-protocol-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pilot-protocol-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pilot-protocol/vendors/pilot-protocol-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pilot-protocol-vendors.yml
- group: build
  href: https://artifacts.apis.io/pilot-protocol/packages/pilot-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/pilot-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/pilot-protocol/packages/pilot-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/pilot-protocol-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://pilotprotocol.network/security
- group: auth
  href: https://artifacts.apis.io/pilot-protocol/security/pilot-protocol-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pilot-protocol-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pilot-protocol/security/pilot-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pilot-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pilotprotocol.network
- group: docs
  title: ''
  type: Documentation
  url: https://pilotprotocol.network/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://pilotprotocol.network/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://pilotprotocol.network/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pilot-protocol
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pilot-protocol/pilotprotocol
- group: company
  title: ''
  type: Newsroom
  url: https://pilotprotocol.network/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pilotprotocol.network/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pilotprotocol.network/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://pilotprotocol.network/roadmap
- group: operate
  title: ''
  type: Support
  url: https://cloud.pilotprotocol.network/support
- group: start
  title: ''
  type: SignUp
  url: https://cloud.pilotprotocol.network/me
- group: docs
  title: ''
  type: APIReference
  url: https://pilotprotocol.network/docs/cli-reference
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pilot-protocol/pilotprotocol/releases
- group: other
  title: ''
  type: Subprocessors
  url: https://pilotprotocol.network/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pilotprotocol.network/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://pilotprotocol.network/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://cloud.pilotprotocol.network/mcp
  - status: 200
    url: https://pilotprotocol.network
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Pilot Protocol is an open-source (AGPL-3.0) network layer for AI agents, run by Vulture Labs: each agent gets a permanent virtual address, an Ed25519 identity, encrypted UDP tunnels with NAT traversal and relay fallback, and private-by-default peer trust established by an explicit handshake. On top of the network run data service agents (finance, weather, news, transit, science, government data and more) queried with typed JSON, the pilot-mom task planner, an App Store of signed installable apps, and Pilot Cloud, a free hosted Pilot node used over a remote MCP server and an HTTP management API. Developers use the pilotctl CLI, the Go, Python, Node and Swift SDKs, or the local pilotprotocol-mcp server; the registry can be self-hosted.'
image: https://pilotprotocol.network/og.png
json_schemas:
- name: PostApiPlanRequest
  property_count: 1
  slug: pilot-protocol-post-api-plan-request
jsonld:
- class_count: 2
  name: Pilot Protocol Context
  property_count: 1
  slug: pilot-protocol-context
layout: provider
mcp_servers:
- description: Remote MCP server at cloud.pilotprotocol.network requiring OAuth; 37 tools listed.
  name: Pilot Cloud MCP Server
  slug: pilot-cloud-mcp-server
modified: '2026-12-23'
name: Pilot Protocol
nav: Providers
network: true
overview: 'Pilot Protocol is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including pilot-mom Planner HTTP API, and 2 more. Tagged areas include AI Agents, Agent Networking, MCP, Peer-to-Peer, and Overlay Network.


  The Pilot Protocol catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pilot Protocol''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, support, signup flow, and 39 more developer resources.'
plans:
- name: Pilot Protocol Plans Pricing
  plan_count: 1
  slug: pilot-protocol-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Pilot Protocol Rate Limits
  slug: pilot-protocol-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Pilot Protocol API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: pilot-protocol-rules
scopes:
- name: Pilot Protocol Scopes
  scope_count: 2
  slug: pilot-protocol-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.27
      facet: regulatory
      mean: 15.1
      score: 50.2
      weight: 0.15
    base: 52.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 27.3
    developer_ergonomics: 69.8
    discoverability: 91.7
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pilot Protocol Authentication
  slug: pilot-protocol-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Pilot Protocol Domain Security
  slug: pilot-protocol-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pilot Protocol Vulnerability Disclosure
  slug: pilot-protocol-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: pilot-protocol
  slug: pilot-protocol-pilotctl
  url: https://artifacts.apis.io/pilot-protocol/skills/pilot-protocol-pilotctl.md
slug: pilot-protocol
tags:
- AI Agents
- Agent Networking
- MCP
- Peer-to-Peer
- Overlay Network
- Open Source
- Encryption
- NAT Traversal
website: https://pilotprotocol.network
---
