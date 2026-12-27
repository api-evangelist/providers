---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AXF packages local repo know-how as agent capabilities - small, self-describing capabilities an agent can inspect and run (scout, inspect, run, scaffold, promote) - exposed through a CLI (axf) and a s
  name: AXF - Agent eXoskeleton Framework
  slug: axf-agent-exoskeleton-framework
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/smartergpt-dev/cli/smartergpt-dev-cli.yml
  title: ''
  type: CLI
  url: cli/smartergpt-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/smartergpt-dev/changelog/smartergpt-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smartergpt-dev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/smartergpt-dev/mcp/smartergpt-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smartergpt-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/smartergpt-dev/hosts/smartergpt-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartergpt-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartergpt-dev/integrations/smartergpt-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smartergpt-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smartergpt-dev/vendors/smartergpt-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smartergpt-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/smartergpt-dev/packages/smartergpt-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/smartergpt-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/smartergpt-dev/packages/smartergpt-dev-packages.yml
  title: ''
  type: Packages
  url: packages/smartergpt-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/smartergpt-dev/security/smartergpt-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartergpt-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartergpt.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://smartergpt.dev/docs/how-to-use/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://smartergpt.dev/docs/research/index.html
- group: operate
  title: ''
  type: Roadmap
  url: https://smartergpt.dev/roadmap.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmarterGPT
created: '2026-12-24'
description: SmarterGPT (smartergpt.dev), founded by Joseph Gustavson (Guffawaffle), builds local-first agent infrastructure for reviewable integration of agent work. Its open-source stack includes Lex (repo-local memory and policy context with a CLI, MCP server and TypeScript API, MIT), AXF - the Agent eXoskeleton Framework, which packages workspace know-how as self-describing capabilities agents inspect and run through a single MCP tool (Apache-2.0, published on npm as @smartergpt/axf) - plus LexRunner, LexSona and the unreleased ContextForge. This record was surfaced from the MCP registry under the AXF listing.
image: https://github.com/SmarterGPT.png
layout: provider
mcp_servers:
- description: AXF (Agent eXoskeleton Framework) ships a local stdio MCP server in the npm package @smartergpt/axf. It is launched with `axf mcp` (or the `axf-mcp` bin) and exposes exactly one MCP tool, named `axf`,
  name: AXF MCP Server
  slug: axf-mcp-server
modified: '2026-12-24'
name: SmarterGPT
nav: Providers
network: true
overview: 'SmarterGPT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Developer Tools, and Open Source.


  SmarterGPT''s developer surface includes CLI, changelog, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: SmarterGPT Plans Pricing
  plan_count: 0
  slug: smartergpt-dev-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: SmarterGPT Rate Limits
  slug: smartergpt-dev-rate-limits
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 56.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SmarterGPT Authentication
  slug: smartergpt-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SmarterGPT Domain Security
  slug: smartergpt-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smartergpt-dev
tags:
- Company
- AI Agents
- MCP
- Developer Tools
- Open Source
- Agent Memory
- Local-First
website: https://smartergpt.dev/
---
