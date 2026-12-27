---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anonymous, read-only remote MCP endpoint (JSON-RPC 2.0 over Streamable HTTP) that lists ColdData dataset packs, previews public samples, and compares verified developer API costs for transactional ema
  name: ColdData MCP Server
  slug: colddata-mcp
- description: Open-source (Apache-2.0), zero-dependency local stdio MCP memory server and CLI for coding agents such as Claude Code, Codex and Cursor. It returns short briefs with exact file:line citations from a l
  name: ColdMemory MCP Server
  slug: coldmemory-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/coldstack-dev/plans/coldstack-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coldstack-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/coldstack-dev/cli/coldstack-dev-cli.yml
  title: ''
  type: CLI
  url: cli/coldstack-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/coldstack-dev/changelog/coldstack-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coldstack-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/coldstack-dev/conventions/coldstack-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coldstack-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coldstack-dev/authentication/coldstack-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coldstack-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/coldstack-dev/conformance/coldstack-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coldstack-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coldstack-dev/llms/coldstack-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldstack-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/coldstack-dev/llms/coldstack-dev-colddata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldstack-dev-colddata-llms.txt
- group: agent
  href: https://artifacts.apis.io/coldstack-dev/mcp/coldstack-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coldstack-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/coldstack-dev/hosts/coldstack-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coldstack-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/coldstack-dev/integrations/coldstack-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coldstack-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coldstack-dev/vendors/coldstack-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coldstack-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/coldstack-dev/packages/coldstack-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/coldstack-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/coldstack-dev/packages/coldstack-dev-packages.yml
  title: ''
  type: Packages
  url: packages/coldstack-dev-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://coldstack.dev/business/security/
- group: start
  title: ''
  type: Sandbox
  url: https://coldstack.dev/sandbox/
- group: auth
  href: https://artifacts.apis.io/coldstack-dev/security/coldstack-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coldstack-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coldstack-dev/security/coldstack-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coldstack-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coldstack.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://coldstack.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://coldstack.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coldstack-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://coldstack.dev/business/pricing/
- group: operate
  title: ''
  type: Roadmap
  url: https://coldstack.dev/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://coldstack.dev/start
created: '2026-12-24'
description: ColdStack builds local-first AI memory, voice and skills infrastructure for coding agents and teams. Its open-source ColdMemory is a zero-dependency local stdio MCP memory server and CLI that answers agents with exact file:line quotes from your own notes, ColdVoice compiles signed .cold voice cartridges, and ColdData (data.coldstack.dev) sells verified business data packs and exposes an anonymous, read-only remote MCP endpoint for comparing developer API costs (email, LLM, scraping, databases) and previewing datasets. Hosted plans add managed memory and voice.
image: https://coldstack.dev/share-summit-v1.png
layout: provider
mcp_servers:
- description: Remote MCP server at data.coldstack.dev.
  name: ColdStack MCP servers
  slug: coldstack-mcp-servers
modified: '2026-12-24'
name: ColdStack
nav: Providers
network: true
overview: 'ColdStack is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Memory, MCP, AI Agents, and Developer Tools.


  ColdStack''s developer surface includes CLI, changelog, authentication, sandbox, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: ColdStack Plans Pricing
  plan_count: 4
  slug: coldstack-dev-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: ColdStack Rate Limits
  slug: coldstack-dev-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 32.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ColdStack Authentication
  slug: coldstack-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ColdStack Domain Security
  slug: coldstack-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ColdStack Trust Center
  slug: coldstack-dev-trust-center
  summary_line: trust center published
slug: coldstack-dev
tags:
- Company
- AI Memory
- MCP
- AI Agents
- Developer Tools
- Datasets
- API Pricing
- Open Source
website: https://coldstack.dev/
---
