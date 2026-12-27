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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public Streamable HTTP MCP servers hosted by Holon Labs on holonlabs.ai: an aggregate endpoint exposing search, describe, call and execute across its public apps, a read-only docs server, a website co'
  name: Holon Labs MCP Servers
  slug: holon-mcp-servers
- description: Holon Cloud installation console and management surface, protected by OAuth 2.0 sign-in through the Holon identity realm; its protected-resource metadata advertises system dev/prod read and write scop
  name: Holon Cloud Console
  slug: holon-cloud-console
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/holonlabs-ai/plans/holonlabs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holonlabs-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/holonlabs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/holonlabs-ai/cli/holonlabs-ai-cli.yml
  title: ''
  type: CLI
  url: cli/holonlabs-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/holonlabs-ai/authentication/holonlabs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holonlabs-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/holonlabs-ai/scopes/holonlabs-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/holonlabs-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/holonlabs-ai/conformance/holonlabs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/holonlabs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/holonlabs-ai/llms/holonlabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holonlabs-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/holonlabs-ai/llms/holonlabs-ai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holonlabs-ai-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/holonlabs-ai/well-known/holonlabs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holonlabs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/holonlabs-ai/hosts/holonlabs-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/holonlabs-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/holonlabs-ai/integrations/holonlabs-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/holonlabs-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/holonlabs-ai/packages/holonlabs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/holonlabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/holonlabs-ai/packages/holonlabs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/holonlabs-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/holonlabs-ai/security/holonlabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holonlabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://holonlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://holonlabs.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://holonlabs.ai/docs/installation/index.md
- group: company
  title: ''
  type: Blog
  url: https://holonlabs.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holon-sh
- group: commercial
  title: ''
  type: Pricing
  url: https://holonlabs.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://console.holonlabs.ai/
- group: start
  title: ''
  type: SignUp
  url: https://holon.tools/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://holonlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://holonlabs.ai/privacy
- group: build
  title: ''
  type: Integrations
  url: https://holonlabs.ai/integrations
- group: other
  title: ''
  type: APICatalog
  url: https://holonlabs.ai/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/holonlabs-ai/mcp/holonlabs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/holonlabs-ai-mcp.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://holonlabs.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://holonlabs.ai/mcp
  - status: 401
    url: https://console.holonlabs.ai/mcp
  - status: 403
    url: https://api.holonlabs.ai/mcp
  - status: 403
    url: https://console.holonlabs.ai/graphql
  - status: 200
    url: https://holonlabs.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Holon Labs (Holon Systems, Inc., New York) builds Holon, an open-source framework and cloud for agentic apps in which every app is a type-safe MCP server, with development sessions, identity, authorization, egress control and OpenTelemetry call records, plus Odyssey, agent-readiness testing that has Claude attempt a customer's tasks through an API. It hosts public Streamable HTTP MCP servers on holonlabs.ai (docs, website, tutorial agent, design library and an aggregate search/describe/call/execute endpoint), ships a holon CLI and typed MCP client SDKs for TypeScript, Python and Go, and publishes llms.txt, an RFC 9727 API catalog, MCP server cards and OAuth protected-resource metadata. The brand MCP server it lists in the MCP Registry is its design library.
image: https://holonlabs.ai/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at holonlabs.ai; 9 tools listed.
  name: Holon Labs MCP Server
  slug: dev-holon-labs-holon
modified: '2026-12-24'
name: Holon Labs
nav: Providers
network: true
overview: 'Holon Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Agentic Apps, and Developer Tools.


  Holon Labs'' developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Holon Labs Plans Pricing
  plan_count: 3
  slug: holonlabs-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Holon Labs Rate Limits
  slug: holonlabs-ai-rate-limits
scopes:
- name: Holon Labs Scopes
  scope_count: 6
  slug: holonlabs-ai-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 35.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Holon Labs Authentication
  slug: holonlabs-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Holon Labs Domain Security
  slug: holonlabs-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: holon
  slug: holonlabs-ai-holon
  url: https://artifacts.apis.io/holonlabs-ai/skills/holonlabs-ai-holon.md
slug: holonlabs-ai
tags:
- Company
- MCP
- AI Agents
- Agentic Apps
- Developer Tools
- Agent Readiness
- Open Source
- Platform
website: https://holonlabs.ai/
---
