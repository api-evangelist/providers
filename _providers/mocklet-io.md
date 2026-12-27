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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 11
  name: Mocklet Agentic Access
  operation_count: 110
  slug: mocklet-io-agentic-access
  summary_line: 110 operations · 63 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 or service token) and local stdio server that let AI assistants such as Claude, ChatGPT, Claude Code and Cursor validate HAR files, create and spawn mocks
  name: Mocklet MCP Server
  slug: mocklet-mcp-server
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Settings and telemetry of a self-hosted installation (instance admins only).
  name: Mocklet Admin API
  slug: mocklet-io-admin-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: User authentication and identity management.
  name: Mocklet Auth API
  slug: mocklet-io-auth-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Workspace contracts, traffic-derived patch proposals, and collaborative review.
  name: Mocklet Contracts API
  slug: mocklet-io-contracts-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Mock lifecycle, validation and user management.
  name: Mocklet Management API
  slug: mocklet-io-management-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: OAuth 2.1 authorization for AI clients (remote MCP) — consent, connected apps and the internal token exchange.
  name: Mocklet OAuth API
  slug: mocklet-io-oauth-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Hybrid runners that serve a workspace's cloud mocks inside the customer's network.
  name: Mocklet Runner API
  slug: mocklet-io-runner-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: First-run setup of a self-hosted installation.
  name: Mocklet Setup API
  slug: mocklet-io-setup-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Public links that let anyone start a short-lived mock from a template, without an account.
  name: Mocklet Sharing API
  slug: mocklet-io-sharing-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Mock usage statistics and historical data.
  name: Mocklet Stats API
  slug: mocklet-io-stats-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Template lifecycle, revisions, and public documentation exports.
  name: Mocklet Templates API
  slug: mocklet-io-templates-api
- baseURL: https://api.mocklet.io
  baseurl_source: declared
  description: Human collaboration, membership, roles, and invitations.
  name: Mocklet Workspaces API
  slug: mocklet-io-workspaces-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/mocklet-io/agentic-access/mocklet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mocklet-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mocklet-io/rate-limits/mocklet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mocklet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mocklet-io/plans/mocklet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mocklet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/rules/mocklet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mocklet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/json-ld/mocklet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mocklet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mocklet-io/vocabulary/mocklet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mocklet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mocklet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/data-model/mocklet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mocklet-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mocklet-io/cli/mocklet-io-cli.yml
  title: ''
  type: CLI
  url: cli/mocklet-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mocklet-io/changelog/mocklet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mocklet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/conventions/mocklet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mocklet-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.mocklet.io/help/security
- group: auth
  href: https://artifacts.apis.io/mocklet-io/scopes/mocklet-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mocklet-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mocklet-io/lifecycle/mocklet-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mocklet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/lifecycle/mocklet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mocklet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/errors/mocklet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mocklet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mocklet-io/conformance/mocklet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mocklet-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mocklet-io/overlays/mocklet-io-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mocklet-io-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mocklet-io/llms/mocklet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mocklet-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mocklet-io/mcp/mocklet-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mocklet-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mocklet-io/mcp/mocklet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mocklet-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mocklet-io/well-known/mocklet-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mocklet-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mocklet-io/well-known/mocklet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mocklet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mocklet-io/hosts/mocklet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mocklet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mocklet-io/integrations/mocklet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mocklet-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mocklet-io/vendors/mocklet-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mocklet-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mocklet-io/packages/mocklet-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mocklet-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mocklet-io/packages/mocklet-io-packages.yml
  title: ''
  type: Packages
  url: packages/mocklet-io-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://learning.postman.com/docs/design-apis/mock-apis/mock-server-calls/
- group: auth
  href: https://artifacts.apis.io/mocklet-io/authentication/mocklet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mocklet-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mocklet-io/security/mocklet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mocklet-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mocklet-io/security/mocklet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mocklet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mocklet.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mocklet.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mocklet.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mocklet.io/reference/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mocklet.io/get-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.mocklet.io/help/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://gitlab.com/keystr0ke
- group: commercial
  title: ''
  type: Pricing
  url: https://mocklet.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mocklet.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mocklet.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mocklet.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mocklet.io/help/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mocklet.io/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://docs.mocklet.io/self-hosting/support-policy
- group: other
  title: ''
  type: SBOM
  url: https://docs.mocklet.io/integrations/cli
created: '2026-12-25'
description: 'Mocklet is a HAR-driven API mocking and reverse-engineering platform: it turns recorded browser traffic and HAR files into hosted, shareable mock servers with request matching diagnostics, TTL and latency controls, network-fault injection, secret redaction, contract drift detection and OpenAPI 3.0.3 / Postman export. It ships a Management API, a CLI, a browser DevTools extension, Playwright/pytest/Insomnia plugins, a remote and local MCP server for AI assistants, and a free self-hosted edition.'
image: https://mocklet.io/images/mocklet-logo-240.webp
json_schemas:
- name: CreateMockResponse
  property_count: 13
  slug: mocklet-io-create-mock-response
- name: FaultRules
  property_count: 0
  slug: mocklet-io-fault-rules
- name: MockStatsResponse
  property_count: 6
  slug: mocklet-io-mock-stats-response
- name: MockSummary
  property_count: 21
  slug: mocklet-io-mock-summary
- name: RunnerMockSnapshot
  property_count: 4
  slug: mocklet-io-runner-mock-snapshot
- name: UnmatchedRequest
  property_count: 13
  slug: mocklet-io-unmatched-request
jsonld:
- class_count: 120
  name: Mocklet Io Context
  property_count: 244
  slug: mocklet-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mocklet.io requiring OAuth; 23 tools listed.
  name: Mocklet MCP Server
  slug: mocklet-mcp-server
modified: '2026-12-25'
name: Mocklet
nav: Providers
network: true
overview: 'Mocklet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Admin API, Auth API, Contracts API, and 9 more. Tagged areas include Company, API Mocking, Mock Servers, HAR, and Testing.


  The Mocklet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mocklet''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 40 more developer resources.'
plans:
- name: Mocklet Plans Pricing
  plan_count: 2
  slug: mocklet-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 10
  name: Mocklet Rate Limits
  slug: mocklet-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Mocklet API Rules
  rule_count: 73
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 15
  slug: mocklet-io-rules
scopes:
- name: Mocklet Scopes
  scope_count: 3
  slug: mocklet-io-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 76.2
    discoverability: 85.0
    operational_transparency: 64.3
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
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mocklet Authentication
  slug: mocklet-io-authentication
  summary_line: http/apiKey/oauth2 · 7 schemes
- kind: domain-security
  name: Mocklet Domain Security
  slug: mocklet-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mocklet Vulnerability Disclosure
  slug: mocklet-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: mocklet-io-contract-drift-patches
  slug: mocklet-io-contract-drift-patches
  url: https://artifacts.apis.io/mocklet-io/skills/mocklet-io-contract-drift-patches.md
- name: mocklet-io-create-mock-from-har
  slug: mocklet-io-create-mock-from-har
  url: https://artifacts.apis.io/mocklet-io/skills/mocklet-io-create-mock-from-har.md
- name: mocklet-io-network-fault-testing
  slug: mocklet-io-network-fault-testing
  url: https://artifacts.apis.io/mocklet-io/skills/mocklet-io-network-fault-testing.md
- name: mocklet-io-spawn-mocks-from-template
  slug: mocklet-io-spawn-mocks-from-template
  url: https://artifacts.apis.io/mocklet-io/skills/mocklet-io-spawn-mocks-from-template.md
slug: mocklet-io
tags:
- Company
- API Mocking
- Mock Servers
- HAR
- Testing
- API Contracts
- MCP
- Developer Tools
- Self-Hosted
website: https://mocklet.io/
---
