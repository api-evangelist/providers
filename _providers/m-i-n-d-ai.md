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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 29.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RESTful developer API to query and write to a MIND personal knowledge graph programmatically and ingest documents, with webhook support for async processing (llms.txt). The MCP docs state it is a REST
  name: MIND Developer API
  slug: mind-developer-api
- description: 'First-party remote Model Context Protocol server at https://www.m-i-n-d.ai/mcp (OAuth sign-in or Authorization: Bearer mind_<key>), plus the local stdio package @astramindapp/mcp-server (source github'
  name: MIND MCP Server
  slug: mind-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/m-i-n-d-ai/rate-limits/m-i-n-d-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/m-i-n-d-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/m-i-n-d-ai/plans/m-i-n-d-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/m-i-n-d-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/m-i-n-d-ai/cli/m-i-n-d-ai-cli.yml
  title: ''
  type: CLI
  url: cli/m-i-n-d-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/m-i-n-d-ai/changelog/m-i-n-d-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/m-i-n-d-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/m-i-n-d-ai/conventions/m-i-n-d-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/m-i-n-d-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/m-i-n-d-ai/authentication/m-i-n-d-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/m-i-n-d-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/m-i-n-d-ai/scopes/m-i-n-d-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/m-i-n-d-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/m-i-n-d-ai/lifecycle/m-i-n-d-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/m-i-n-d-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/m-i-n-d-ai/lifecycle/m-i-n-d-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/m-i-n-d-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/m-i-n-d-ai/conformance/m-i-n-d-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/m-i-n-d-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/m-i-n-d-ai/llms/m-i-n-d-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m-i-n-d-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/m-i-n-d-ai/mcp/m-i-n-d-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/m-i-n-d-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/m-i-n-d-ai/well-known/m-i-n-d-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/m-i-n-d-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/m-i-n-d-ai/hosts/m-i-n-d-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/m-i-n-d-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/m-i-n-d-ai/integrations/m-i-n-d-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/m-i-n-d-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/m-i-n-d-ai/vendors/m-i-n-d-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/m-i-n-d-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/m-i-n-d-ai/packages/m-i-n-d-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/m-i-n-d-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/m-i-n-d-ai/packages/m-i-n-d-ai-packages.yml
  title: ''
  type: Packages
  url: packages/m-i-n-d-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.m-i-n-d.ai/mcp-memory-server/setup
- group: auth
  href: https://artifacts.apis.io/m-i-n-d-ai/security/m-i-n-d-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m-i-n-d-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.m-i-n-d.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.m-i-n-d.ai/mcp.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.m-i-n-d.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theastraway
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.m-i-n-d.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.m-i-n-d.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@theastraway.com
created: '2026-12-24'
description: MIND is an AI second brain built by Astra AI, LLC. Notes, files, documents and conversations are turned into a personal knowledge graph of entities and relationships that the user can query with many AI models. The graph is exposed through a first-party Model Context Protocol (MCP) server, a remote endpoint at https://www.m-i-n-d.ai/mcp with OAuth sign-in or a bearer API key, plus a local stdio package (@astramindapp/mcp-server), so Claude, GPT, Gemini, Cursor, Windsurf and custom agents can read and write the same persistent memory. Its llms.txt also describes a developer REST API for ingesting documents and querying the graph, with webhooks for async processing.
image: https://www.m-i-n-d.ai/logo.png
layout: provider
mcp_servers:
- description: First-party MIND (Astra AI, LLC) Model Context Protocol server exposing the user's personal knowledge graph and MIND apps (life, CRM, money, sign, email, etc.) to MCP clients. Offered as a hosted remo
  name: MIND MCP Server
  slug: mind-mcp-server
modified: '2026-12-24'
name: MIND
nav: Providers
network: true
overview: 'MIND is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Graph, Second Brain, and Personal Knowledge Management.


  MIND''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, pricing, support, and 20 more developer resources.'
plans:
- name: MIND Plans Pricing
  plan_count: 5
  slug: m-i-n-d-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: MIND Rate Limits
  slug: m-i-n-d-ai-rate-limits
scopes:
- name: MIND Scopes
  scope_count: 2
  slug: m-i-n-d-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 36.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 45.2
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
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MIND Authentication
  slug: m-i-n-d-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MIND Domain Security
  slug: m-i-n-d-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: m-i-n-d-ai
tags:
- Company
- Artificial Intelligence
- Knowledge Graph
- Second Brain
- Personal Knowledge Management
- Agent Memory
- MCP
website: https://www.m-i-n-d.ai/
---
