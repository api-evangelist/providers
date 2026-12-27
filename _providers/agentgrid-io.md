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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted remote MCP server (streamable HTTP) that gives connected agents native tools to create, import, explore, edit, publish and review AgentGrid artifacts, list workspaces, and work on an open Agent
  name: AgentGrid MCP Server
  slug: agentgrid-mcp-server
- baseURL: https://api.agentgrid.io
  baseurl_source: declared
  description: 'Plain-HTTP surface documented in the AgentGrid agent connection contract for agents that cannot run commands: anonymous artifact creation through generation sessions that return an artifact URL and a '
  name: AgentGrid Agent HTTP API
  slug: agentgrid-agent-http-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/agentgrid-io/rate-limits/agentgrid-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentgrid-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentgrid-io/plans/agentgrid-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentgrid-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentgrid-io/rules/agentgrid-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentgrid-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentgrid-io/json-ld/agentgrid-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentgrid-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentgrid-io/vocabulary/agentgrid-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentgrid-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentgrid-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentgrid-io/data-model/agentgrid-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentgrid-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/agentgrid-io/cli/agentgrid-io-cli.yml
  title: ''
  type: CLI
  url: cli/agentgrid-io-cli.yml
- group: design
  href: https://artifacts.apis.io/agentgrid-io/conventions/agentgrid-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentgrid-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.animaapp.com/
- group: auth
  href: https://artifacts.apis.io/agentgrid-io/security/agentgrid-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentgrid-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://support.animaapp.com/en/articles/2726094-security-at-anima
- group: auth
  href: https://artifacts.apis.io/agentgrid-io/authentication/agentgrid-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentgrid-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentgrid-io/scopes/agentgrid-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentgrid-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/agentgrid-io/errors/agentgrid-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentgrid-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentgrid-io/conformance/agentgrid-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentgrid-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentgrid-io/llms/agentgrid-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentgrid-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agentgrid-io/mcp/agentgrid-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentgrid-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentgrid-io/mcp/agentgrid-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentgrid-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentgrid-io/well-known/agentgrid-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentgrid-io-security.txt
- group: agent
  href: https://artifacts.apis.io/agentgrid-io/well-known/agentgrid-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentgrid-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentgrid-io/hosts/agentgrid-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentgrid-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentgrid-io/integrations/agentgrid-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentgrid-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentgrid-io/vendors/agentgrid-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentgrid-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentgrid-io/packages/agentgrid-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentgrid-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentgrid-io/packages/agentgrid-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentgrid-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://agentgrid.io/
- group: auth
  href: https://artifacts.apis.io/agentgrid-io/security/agentgrid-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentgrid-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentgrid-io/security/agentgrid-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentgrid-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://agentgrid.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.agentgrid.io/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://agentgrid.io/docs/introduction/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.agentgrid.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentgrid.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://agentgrid.io/blog
- group: operate
  title: ''
  type: Support
  url: https://agentgrid.io/docs/help/contact-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AnimaApp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://animaapp.s3.amazonaws.com/home/TOS.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://animaapp.s3.amazonaws.com/home/TOS.pdf#page=9
- group: other
  title: ''
  type: APICatalog
  url: https://agentgrid.io/.well-known/api-catalog
- group: other
  title: ''
  type: Subprocessors
  url: https://agentgrid.io/blog/security-at-agentgrid-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentgrid.io/blog/security-at-agentgrid-io
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://agentgrid.io/mcp
  - status: 200
    url: https://agentgrid.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AgentGrid.io is a shared, git-backed workspace from Anima App where people and scoped AI agents create, edit, version, review and publish artifacts (live web apps, markdown documents and files). Agents connect through a hosted remote MCP server or the Anima CLI using OAuth 2.0 with dynamic client registration, can create anonymous artifacts over plain HTTP and hand them to a human to claim within 24 hours, and work under workspace-scoped, revocable grants. AgentGrid.io is a product of Anima App, Inc.
image: https://agentgrid.io/assets/agentgrid-cover.png
json_schemas:
- name: GetConnectResponse
  property_count: 1
  slug: agentgrid-io-get-connect-response
- name: GetGuideMdResponse
  property_count: 1
  slug: agentgrid-io-get-guide-md-response
- name: PostOauthTokenRequest
  property_count: 3
  slug: agentgrid-io-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 8
  slug: agentgrid-io-post-oauth-token-response
- name: PostV1GenerationsessionsRequest
  property_count: 5
  slug: agentgrid-io-post-v1-generationsessions-request
jsonld:
- class_count: 5
  name: Agentgrid Io Context
  property_count: 15
  slug: agentgrid-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.agentgrid.io requiring OAuth; 30 tools listed.
  name: AgentGrid MCP Server
  slug: agentgrid-mcp-server
modified: '2026-12-24'
name: AgentGrid.io
nav: Providers
network: true
overview: 'AgentGrid.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including AgentGrid Agent HTTP API, and 1 more. Tagged areas include Company, AI Agents, MCP, Collaboration, and Workspace.


  The AgentGrid.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentGrid.io''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 35 more developer resources.'
plans:
- name: AgentGrid.io Plans Pricing
  plan_count: 4
  slug: agentgrid-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: AgentGrid.io Rate Limits
  slug: agentgrid-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: AgentGrid.io API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: agentgrid-io-rules
scopes:
- name: AgentGrid.io Scopes
  scope_count: 1
  slug: agentgrid-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    base: 53.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AgentGrid.io Authentication
  slug: agentgrid-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AgentGrid.io Domain Security
  slug: agentgrid-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AgentGrid.io Vulnerability Disclosure
  slug: agentgrid-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AgentGrid.io Trust Center
  slug: agentgrid-io-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 1
skills:
- name: share-anonymous-artifact
  slug: agentgrid-io-share-anonymous-artifact
  url: https://artifacts.apis.io/agentgrid-io/skills/agentgrid-io-share-anonymous-artifact.md
slug: agentgrid-io
tags:
- Company
- AI Agents
- MCP
- Collaboration
- Workspace
- Artifacts
- Publishing
- Developer Tools
website: https://agentgrid.io/
---
