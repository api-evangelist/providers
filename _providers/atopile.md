---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: half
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
  score: 14.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/atopile/plans/atopile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atopile-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/atopile/cli/atopile-cli.yml
  title: ''
  type: CLI
  url: cli/atopile-cli.yml
- group: operate
  href: https://artifacts.apis.io/atopile/changelog/atopile-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atopile-changelog.yml
- group: operate
  href: https://artifacts.apis.io/atopile/lifecycle/atopile-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/atopile-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atopile/lifecycle/atopile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atopile-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/atopile/llms/atopile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atopile-llms.txt
- group: agent
  href: https://artifacts.apis.io/atopile/mcp/atopile-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atopile-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atopile/well-known/atopile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atopile-well-known.yml
- group: other
  href: https://artifacts.apis.io/atopile/hosts/atopile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atopile-hosts.yml
- group: build
  href: https://artifacts.apis.io/atopile/integrations/atopile-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/atopile-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atopile/vendors/atopile-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atopile-vendors.yml
- group: build
  href: https://artifacts.apis.io/atopile/packages/atopile-packages.yml
  title: ''
  type: SDKs
  url: packages/atopile-packages.yml
- group: build
  href: https://artifacts.apis.io/atopile/packages/atopile-packages.yml
  title: ''
  type: Packages
  url: packages/atopile-packages.yml
- group: auth
  href: https://artifacts.apis.io/atopile/security/atopile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atopile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atopile.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atopile.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atopile
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/atopile/atopile
- group: operate
  title: ''
  type: Support
  url: https://github.com/atopile/atopile/issues
- group: commercial
  title: ''
  type: Pricing
  url: https://atopile.io/start
- group: start
  title: ''
  type: SignUp
  url: https://app.atopile.io/
- group: company
  title: ''
  type: Blog
  url: https://atopile.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://atopile.io/blog/feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atopile.io/privacy
created: '2026-12-09'
description: 'atopile, Inc. builds atopile, a code-native electronics design platform: circuits are written in the ato language, compiled and checked against manufacturing, physical and design rules, and laid out by the atopile AI agent in a browser workspace at app.atopile.io. The compiler and graph core are open source (MIT) and ship as the `ato` CLI on PyPI, a VS Code/Cursor extension and a local MCP server; atopile publishes no hosted HTTP API. Backed by Y Combinator.'
layout: provider
mcp_servers:
- description: The open-source atopile CLI ships an MCP server (FastMCP, server name "atopile") started with `ato mcp start`. It runs on the user's machine over stdio by default, or as a local streamable-HTTP server
  name: atopile MCP server
  slug: atopile-mcp-server
modified: '2026-12-09'
name: atopile
nav: Providers
network: true
overview: 'atopile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics Design, PCB Design, Hardware, and Open Source.


  atopile''s developer surface includes CLI, changelog, documentation, support, pricing, signup flow, engineering blog, and 17 more developer resources.'
plans:
- name: atopile Plans Pricing
  plan_count: 3
  slug: atopile-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: atopile Rate Limits
  slug: atopile-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.7
    operational_transparency: 26.2
  previous_composite: 25.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: atopile Domain Security
  slug: atopile-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atopile
tags:
- Company
- Electronics Design
- PCB Design
- Hardware
- Open Source
- Compilers
- AI Agents
- Developer Tools
website: https://atopile.io/
---
