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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Paradev Agentic Access
  operation_count: 13
  slug: paradev-formerly-superset-agentic-access
  summary_line: 13 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Early-alpha TypeScript SDK (@superset_sh/sdk) for the Paradev API: tasks, workspaces, agents, terminals, automations, hosts and projects, with automatic retries on network errors and 429/5xx responses'
  name: Paradev TypeScript SDK
  slug: paradev-sdk
- description: Public, unauthenticated MCP server for the Paradev documentation with read-only search and page-read tools, for agents that need to look up how Paradev works.
  name: Paradev Docs MCP
  slug: paradev-docs-mcp
- baseURL: https://api.superset.sh
  baseurl_source: declared
  description: Machine-readable metadata
  name: Paradev Discovery API
  slug: paradev-formerly-superset-discovery-api
- baseURL: https://api.superset.sh
  baseurl_source: declared
  description: Model Context Protocol server
  name: Paradev MCP API
  slug: paradev-formerly-superset-mcp-api
- baseURL: https://api.superset.sh
  baseurl_source: declared
  description: OAuth 2.1 / OpenID Connect endpoints
  name: Paradev OAuth API
  slug: paradev-formerly-superset-oauth-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/paradev-formerly-superset/overlays/paradev-formerly-superset-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paradev-formerly-superset-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/paradev-formerly-superset/agentic-access/paradev-formerly-superset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paradev-formerly-superset-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/paradev-formerly-superset/rate-limits/paradev-formerly-superset-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paradev-formerly-superset-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paradev-formerly-superset/plans/paradev-formerly-superset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paradev-formerly-superset-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/rules/paradev-formerly-superset-rules.yml
  title: ''
  type: Spectral
  url: rules/paradev-formerly-superset-rules.yml
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/json-ld/paradev-formerly-superset-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paradev-formerly-superset-context.jsonld
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/vocabulary/paradev-formerly-superset-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paradev-formerly-superset-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paradev-formerly-superset/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/data-model/paradev-formerly-superset-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paradev-formerly-superset-data-model.yml
- group: build
  href: https://artifacts.apis.io/paradev-formerly-superset/cli/paradev-formerly-superset-cli.yml
  title: ''
  type: CLI
  url: cli/paradev-formerly-superset-cli.yml
- group: operate
  href: https://artifacts.apis.io/paradev-formerly-superset/changelog/paradev-formerly-superset-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paradev-formerly-superset-changelog.yml
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/conventions/paradev-formerly-superset-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paradev-formerly-superset-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://paradev.com/security
- group: operate
  title: ''
  type: Deprecation
  url: https://paradev.com/changelog
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/lifecycle/paradev-formerly-superset-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paradev-formerly-superset-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/errors/paradev-formerly-superset-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paradev-formerly-superset-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paradev-formerly-superset/conformance/paradev-formerly-superset-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paradev-formerly-superset-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paradev-formerly-superset/llms/paradev-formerly-superset-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paradev-formerly-superset-llms.txt
- group: other
  href: https://artifacts.apis.io/paradev-formerly-superset/a2a/paradev-formerly-superset-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/paradev-formerly-superset-a2a.yml
- group: build
  href: https://artifacts.apis.io/paradev-formerly-superset/mcp/paradev-formerly-superset-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/paradev-formerly-superset-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paradev-formerly-superset/mcp/paradev-formerly-superset-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paradev-formerly-superset-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paradev-formerly-superset/well-known/paradev-formerly-superset-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paradev-formerly-superset-well-known.yml
- group: other
  href: https://artifacts.apis.io/paradev-formerly-superset/hosts/paradev-formerly-superset-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paradev-formerly-superset-hosts.yml
- group: build
  href: https://artifacts.apis.io/paradev-formerly-superset/integrations/paradev-formerly-superset-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paradev-formerly-superset-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paradev-formerly-superset/vendors/paradev-formerly-superset-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paradev-formerly-superset-vendors.yml
- group: build
  href: https://artifacts.apis.io/paradev-formerly-superset/packages/paradev-formerly-superset-packages.yml
  title: ''
  type: SDKs
  url: packages/paradev-formerly-superset-packages.yml
- group: build
  href: https://artifacts.apis.io/paradev-formerly-superset/packages/paradev-formerly-superset-packages.yml
  title: ''
  type: Packages
  url: packages/paradev-formerly-superset-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paradev.com
- group: auth
  href: https://artifacts.apis.io/paradev-formerly-superset/scopes/paradev-formerly-superset-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paradev-formerly-superset-scopes.yml
- group: auth
  href: https://artifacts.apis.io/paradev-formerly-superset/authentication/paradev-formerly-superset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paradev-formerly-superset-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paradev-formerly-superset/security/paradev-formerly-superset-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paradev-formerly-superset-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paradev-formerly-superset/security/paradev-formerly-superset-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paradev-formerly-superset-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paradev-formerly-superset/security/paradev-formerly-superset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradev-formerly-superset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paradev.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paradev.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paradev.com/sdk/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paradev.com/cli/getting-started
- group: company
  title: ''
  type: Blog
  url: https://paradev.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://paradev.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://paradev.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paradev.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paradev.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://paradev.com/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paradev.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paradevai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/paradevai/Paradev
- group: operate
  title: ''
  type: Support
  url: https://docs.paradev.com/community
- group: other
  title: ''
  type: Leadership
  url: https://paradev.com/team
- group: company
  title: ''
  type: Newsroom
  url: https://paradev.com/press
- group: auth
  title: ''
  type: Security
  url: https://paradev.com/security
- group: start
  title: ''
  type: Login
  url: https://app.paradev.com
- group: other
  title: ''
  type: Subprocessors
  url: https://paradev.com/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://paradev.com/privacy
- group: commercial
  title: ''
  type: X-DataProcessingAgreement
  url: https://paradev.com/dpa
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.paradev.com/llms.txt
created: '2026-12-23'
description: Paradev (formerly Superset; legal entity Superset Inc., Y Combinator-backed) makes an open-source (MIT) desktop app, CLI and cloud service for running parallel AI coding agents such as Claude Code, Codex and OpenCode, each in its own Git worktree and branch. Developers and agents drive it programmatically through a remote MCP server at api.paradev.com/mcp (OAuth 2.1 with PKCE and dynamic client registration, or API keys), a TypeScript SDK, the paradev CLI, and webhook-triggered automations, covering workspaces, agent sessions, terminals, tasks, pages, automations and hosts.
image: https://paradev.com/apple-touch-icon.png
json_schemas:
- name: AuthorizationServerMetadata
  property_count: 7
  slug: paradev-formerly-superset-authorization-server-metadata
- name: ClientRegistrationRequest
  property_count: 5
  slug: paradev-formerly-superset-client-registration-request
- name: JsonRpcRequest
  property_count: 4
  slug: paradev-formerly-superset-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: paradev-formerly-superset-json-rpc-response
- name: McpServerCard
  property_count: 8
  slug: paradev-formerly-superset-mcp-server-card
- name: ProtectedResourceMetadata
  property_count: 5
  slug: paradev-formerly-superset-protected-resource-metadata
jsonld:
- class_count: 14
  name: Paradev Formerly Superset Context
  property_count: 52
  slug: paradev-formerly-superset-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.paradev.com over streamable HTTP requiring OAuth; 95 tools listed.
  name: Paradev MCP Server
  slug: paradev-mcp-server
modified: '2026-12-23'
name: Paradev
nav: Providers
network: true
overview: 'Paradev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, MCP API, OAuth API, and 2 more. Tagged areas include Company, AI Coding Agents, Developer Tools, MCP, and Version Control.


  The Paradev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paradev''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 48 more developer resources.'
plans:
- name: Paradev Plans Pricing
  plan_count: 5
  slug: paradev-formerly-superset-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Paradev Rate Limits
  slug: paradev-formerly-superset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Paradev API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 5
    warn: 2
  slug: paradev-formerly-superset-rules
scopes:
- name: Paradev Scopes
  scope_count: 4
  slug: paradev-formerly-superset-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.13
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 79.1
    discoverability: 88.3
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Paradev Authentication
  slug: paradev-formerly-superset-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Paradev Domain Security
  slug: paradev-formerly-superset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paradev Vulnerability Disclosure
  slug: paradev-formerly-superset-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Paradev Trust Center
  slug: paradev-formerly-superset-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: connect-to-the-paradev-mcp-server
  slug: paradev-formerly-superset-connect-to-the-mcp-server
  url: https://artifacts.apis.io/paradev-formerly-superset/skills/paradev-formerly-superset-connect-to-the-mcp-server.md
slug: paradev-formerly-superset
tags:
- Company
- AI Coding Agents
- Developer Tools
- MCP
- Version Control
- Automation
- Open Source
- Agent Orchestration
website: https://paradev.com/
---
