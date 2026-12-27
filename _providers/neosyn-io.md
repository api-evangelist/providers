---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: neosyn-fpga-mcp, part of the Neosyn SDK agent kit, is a local stdio Model Context Protocol server that lets AI agents write, check, lint, compile to Verilog, simulate and synthesis-check C⏚ (C-Ground)
  name: Neosyn FPGA MCP Server (Agent Kit)
  slug: neosyn-fpga-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/neosyn-io/plans/neosyn-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neosyn-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/neosyn-io/cli/neosyn-io-cli.yml
  title: ''
  type: CLI
  url: cli/neosyn-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/neosyn-io/changelog/neosyn-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neosyn-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/neosyn-io/conventions/neosyn-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neosyn-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/neosyn-io/lifecycle/neosyn-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neosyn-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neosyn-io/errors/neosyn-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/neosyn-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/neosyn-io/conformance/neosyn-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neosyn-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neosyn-io/mcp/neosyn-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neosyn-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/neosyn-io/hosts/neosyn-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neosyn-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/neosyn-io/integrations/neosyn-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/neosyn-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/neosyn-io/packages/neosyn-io-packages.yml
  title: ''
  type: Packages
  url: packages/neosyn-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/neosyn-io/security/neosyn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neosyn-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neosyn.io/
- group: docs
  title: ''
  type: Documentation
  url: https://neosyn.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://neosyn.io/docs/install
- group: learn
  title: ''
  type: Tutorials
  url: https://neosyn.io/docs/tutorial
- group: build
  title: ''
  type: SDKs
  url: https://neosyn.io/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://neosyn.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://neosyn.io/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Neosyn-Logic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neosyn.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neosyn.io/privacy
created: '2026-12-24'
description: Neosyn, based at Startup Lisboa in Lisbon, Portugal, builds C⏚ (C-Ground), an LLM-friendly, C-like hardware description language that compiles to clean, standard Verilog for any FPGA (Intel, Xilinx, Lattice, Microchip or a fully open-source Yosys/nextpnr flow). The Neosyn SDK bundles the compiler, a cycle-accurate high-speed simulator, a language server and VS Code extension, a CLI, FPGA-proven IP cores, and neosyn-fpga-mcp, a Model Context Protocol server that lets AI agents write, compile, simulate and synthesis-check C⏚ designs. The toolchain continues the Synflow compiler and IP cores previously used in production.
image: https://neosyn.io/opengraph-image?9c602c7536f3ae7b
layout: provider
mcp_servers:
- description: 'neosyn-fpga-mcp is Neosyn''s Model Context Protocol server that hands the C⏚ (C-Ground) toolchain to an AI agent: the agent writes C⏚ and the server checks, lints, compiles to Verilog (or VHDL with the'
  name: Neosyn FPGA MCP Server (neosyn-fpga-mcp)
  slug: cg
modified: '2026-12-24'
name: Neosyn
nav: Providers
network: true
overview: 'Neosyn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, FPGA, Hardware Description Language, Verilog, and EDA.


  Neosyn''s developer surface includes CLI, changelog, documentation, getting-started guide, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Neosyn Plans Pricing
  plan_count: 4
  slug: neosyn-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Neosyn Rate Limits
  slug: neosyn-io-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 56.7
    operational_transparency: 19.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neosyn Domain Security
  slug: neosyn-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neosyn-io
tags:
- Company
- FPGA
- Hardware Description Language
- Verilog
- EDA
- MCP
- AI Agents
- Developer Tools
- SDK
website: https://neosyn.io/
---
