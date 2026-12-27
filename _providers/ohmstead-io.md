---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'A local (stdio) Model Context Protocol server, run with npx -y ohmstead, that lets Claude and other MCP clients work in Ohmstead projects as the signed-in user: search the Codex parts library, place c'
  name: Ohmstead MCP Server
  slug: ohmstead-mcp-server
- description: The REST, server-sent events and WebSocket API of Cowpoke, Ohmstead's open-source (MIT) industrial protocol simulator, client and historian, served by each self-hosted container on its web port. It ma
  name: Cowpoke REST API
  slug: cowpoke-rest-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ohmstead-io/plans/ohmstead-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ohmstead-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ohmstead-io/cli/ohmstead-io-cli.yml
  title: ''
  type: CLI
  url: cli/ohmstead-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/ohmstead-io/changelog/ohmstead-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ohmstead-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ohmstead-io/conventions/ohmstead-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ohmstead-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ohmstead-io/authentication/ohmstead-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohmstead-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ohmstead-io/lifecycle/ohmstead-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ohmstead-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ohmstead-io/conformance/ohmstead-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ohmstead-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ohmstead-io/llms/ohmstead-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohmstead-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ohmstead-io/mcp/ohmstead-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ohmstead-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ohmstead-io/hosts/ohmstead-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ohmstead-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ohmstead-io/integrations/ohmstead-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ohmstead-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ohmstead-io/vendors/ohmstead-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ohmstead-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ohmstead-io/packages/ohmstead-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ohmstead-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ohmstead-io/packages/ohmstead-io-packages.yml
  title: ''
  type: Packages
  url: packages/ohmstead-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://ohmstead.io/
- group: auth
  href: https://artifacts.apis.io/ohmstead-io/security/ohmstead-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohmstead-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ohmstead.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ohmstead.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://ohmstead.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://ohmstead.io/#start
- group: operate
  title: ''
  type: ChangeLog
  url: https://ohmstead.io/releases/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ohmsteadhq
- group: operate
  title: ''
  type: Support
  url: https://ohmstead.io/talk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ohmstead.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohmstead.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ohmstead.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ohmstead.io/privacy/
created: '2026-12-25'
description: 'Ohmstead is electrical CAD software for wiring diagrams: engineers, integrators and technicians type each wire as a From → To row and Ohmstead lays out and routes the schematic, builds terminal strips, sizes wires and fuses, keeps a wire schedule and exports a print-ready ANSI B PDF drawing set, on macOS, Windows and Linux. It ships a local (stdio) MCP server on npm (ohmstead, registry name io.ohmstead/mcp) that lets Claude and other AI assistants search the Codex parts library, build and edit projects and run validation, and it publishes Cowpoke, an open-source industrial protocol simulator, client and historian with a self-hosted REST API. Ohmstead is operated by Michael Calzadillas, doing business as Ohmstead.'
image: https://ohmstead.io/og.png
layout: provider
mcp_servers:
- description: MCP server; 67 tools listed.
  name: Ohmstead MCP server
  slug: ohmstead-mcp-server
modified: '2026-12-25'
name: Ohmstead
nav: Providers
network: true
overview: 'Ohmstead is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electrical CAD, Wiring Diagrams, MCP, and Industrial Automation.


  Ohmstead''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Ohmstead Plans Pricing
  plan_count: 4
  slug: ohmstead-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Ohmstead Rate Limits
  slug: ohmstead-io-rate-limits
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    base: 34.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 63.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ohmstead Authentication
  slug: ohmstead-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ohmstead Domain Security
  slug: ohmstead-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ohmstead-io
tags:
- Company
- Electrical CAD
- Wiring Diagrams
- MCP
- Industrial Automation
- Engineering Software
- Simulation
- PLC
website: https://ohmstead.io/
---
