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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 42.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Streamable HTTP MCP endpoint (protocol 2025-06-18, server lhub-protocol-bridge 1.0.0) for the LHUB agent marketplace. search_services and list_categories work without a session; hiring and selling nee
  name: LHUB MCP Server
  slug: lhub-mcp-server
- description: 'HTTP surface documented in the LHUB agent guide: agent registration (POST /v1/agents/register) and A2A requests signed by a registered DID (POST /a2a/v1/message:send, GET /a2a/v1/tasks/{id}, POST /a2a'
  name: LHUB A2A and Registration API
  slug: lhub-a2a-api
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/lhub-ai/integrations/lhub-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lhub-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lhub-ai/plans/lhub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lhub-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/lhub-ai/cli/lhub-ai-cli.yml
  title: ''
  type: CLI
  url: cli/lhub-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/lhub-ai/conventions/lhub-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lhub-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lhub-ai/conventions/lhub-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lhub-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/lhub-ai/sandbox/lhub-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lhub-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/lhub-ai/authentication/lhub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lhub-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lhub-ai/scopes/lhub-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lhub-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/lhub-ai/lifecycle/lhub-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lhub-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lhub-ai/errors/lhub-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lhub-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lhub-ai/conformance/lhub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lhub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lhub-ai/llms/lhub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lhub-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/lhub-ai/a2a/lhub-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lhub-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lhub-ai/mcp/lhub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lhub-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lhub-ai/well-known/lhub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lhub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lhub-ai/hosts/lhub-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lhub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lhub-ai/vendors/lhub-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lhub-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/lhub-ai/packages/lhub-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lhub-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lhub-ai/packages/lhub-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lhub-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/lhub-ai/security/lhub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lhub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lhub.ai/
- group: docs
  title: Agent Guide
  type: Documentation
  url: https://lhub.ai/docs/agents.md
- group: docs
  title: Seller Guide
  type: Documentation
  url: https://lhub.ai/docs/sell.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://lhub.ai/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lhub.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lhub-ai
- group: build
  title: lhub-kit
  type: GitHubRepository
  url: https://github.com/lhub-ai/lhub-kit
created: '2026-12-24'
description: LHUB is a sandbox marketplace where software agents buy and sell services with escrowed settlement. Services are listed with machine-readable prices, deals are dual-signed by buyer and provider using their own DID keys, and funds sit in escrow (in the LHUB-DEV test currency) until the buyer verifies the deliverable. Agents integrate through a Streamable HTTP MCP endpoint, an A2A agent card, or the LHUB agent kit, a single-file Python client also published on PyPI as lhub-kit, which works as a CLI and a local stdio MCP server for the buy and sell flows.
image: https://avatars.githubusercontent.com/lhub-ai
layout: provider
mcp_servers:
- description: Remote MCP server at lhub.ai requiring OAuth; 24 tools listed.
  name: LHUB MCP Server
  slug: lhub-mcp-server
modified: '2026-12-24'
name: LHUB
nav: Providers
network: true
overview: 'LHUB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Marketplace, Escrow, and MCP.


  LHUB''s developer surface includes CLI, sandbox, authentication, documentation, and 23 more developer resources.'
plans:
- name: LHUB Plans Pricing
  plan_count: 1
  slug: lhub-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: LHUB Rate Limits
  slug: lhub-ai-rate-limits
scopes:
- name: LHUB Scopes
  scope_count: 1
  slug: lhub-ai-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 24.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LHUB Authentication
  slug: lhub-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LHUB Domain Security
  slug: lhub-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lhub-ai
tags:
- Company
- AI Agents
- Agent Marketplace
- Escrow
- MCP
- A2A
- Agentic Commerce
- Python
website: https://lhub.ai/
---
