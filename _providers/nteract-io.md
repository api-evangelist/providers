---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Semiotic React data visualization library's component API (LineChart, ForceDirectedGraph, StackedBarChart and other chart, network, geo and streaming components) as documented in the API reference
  name: Semiotic Component API
  slug: semiotic
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/nteract-io/components/nteract-io-components.yml
  title: ''
  type: Components
  url: components/nteract-io-components.yml
- group: build
  href: https://artifacts.apis.io/nteract-io/cli/nteract-io-cli.yml
  title: ''
  type: CLI
  url: cli/nteract-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/nteract-io/changelog/nteract-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nteract-io-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nteract-io/lifecycle/nteract-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nteract-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nteract-io/lifecycle/nteract-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nteract-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nteract-io/conformance/nteract-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nteract-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nteract-io/llms/nteract-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nteract-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nteract-io/mcp/nteract-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nteract-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nteract-io/hosts/nteract-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nteract-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nteract-io/vendors/nteract-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nteract-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://nteract.io/blog/security
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nteract.io/
- group: auth
  href: https://artifacts.apis.io/nteract-io/security/nteract-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nteract-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semiotic.nteract.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://semiotic.nteract.io/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://semiotic.nteract.io/api-reference.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://semiotic.nteract.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://semiotic.nteract.io/blog
- group: build
  title: ''
  type: Examples
  url: https://semiotic.nteract.io/examples
- group: other
  title: ''
  type: Playground
  url: https://semiotic.nteract.io/playground
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/nteract/semiotic
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nteract
- group: operate
  title: ''
  type: Support
  url: https://github.com/nteract/semiotic/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/nteract/semiotic/releases
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/semiotic
- group: other
  title: ''
  type: ParentProject
  url: https://nteract.io/
created: '2026-12-25'
description: Semiotic is an open-source (Apache-2.0) React data visualization framework from the nteract project, published on npm as the semiotic package. It provides composable components for interactive charts, network diagrams, geo maps, streaming visualizations and coordinated dashboards, together with machine-readable schemas, executable examples, diagnostics, a semiotic-ai CLI and a locally run MCP tool server (semiotic-mcp) that help AI agents generate, check and repair chart code. nteract, the parent open-source project at nteract.io, also builds native interactive notebooks.
image: https://semiotic.nteract.io/assets/img/semiotic-social.png
json_schemas:
- name: Nteract Io Semiotic Component
  property_count: 0
  slug: nteract-io-semiotic-component
layout: provider
mcp_servers:
- description: Official MCP server shipped by the nteract Semiotic project as the semiotic-mcp binary inside the semiotic npm package (MCP Registry name io.github.nteract/semiotic). It runs locally over stdio, and t
  name: Semiotic MCP Server
  slug: semiotic
modified: '2026-12-25'
name: Semiotic
nav: Providers
network: true
overview: 'Semiotic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Visualization, React, Charts, Open Source, and JavaScript.


  Semiotic''s developer surface includes CLI, changelog, documentation, getting-started guide, API reference, engineering blog, code examples, and 19 more developer resources.'
plans:
- name: Semiotic Plans Pricing
  plan_count: 0
  slug: nteract-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Semiotic Rate Limits
  slug: nteract-io-rate-limits
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 30.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 22.1
    developer_ergonomics: 58.1
    discoverability: 66.7
    operational_transparency: 35.7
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Semiotic Domain Security
  slug: nteract-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nteract-io
tags:
- Data Visualization
- React
- Charts
- Open Source
- JavaScript
- MCP
- Network Graphs
- Streaming Data
website: https://semiotic.nteract.io/
---
