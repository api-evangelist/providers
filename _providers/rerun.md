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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://rerun.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://rerun.io
- group: docs
  title: ''
  type: Documentation
  url: https://rerun.io/docs/overview/what-is-rerun
- group: docs
  title: ''
  type: APIReference
  url: https://rerun.io/docs/reference/types/archetypes
- group: start
  title: ''
  type: GettingStarted
  url: https://rerun.io/docs/getting-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://rerun.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rerun.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rerun-io
- group: start
  title: ''
  type: SignUp
  url: https://rerun.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/PXtCgFBSmH
- group: build
  href: https://artifacts.apis.io/rerun/packages/rerun-packages.yml
  title: ''
  type: Packages
  url: packages/rerun-packages.yml
- group: build
  href: https://artifacts.apis.io/rerun/packages/rerun-packages.yml
  title: ''
  type: SDKs
  url: packages/rerun-packages.yml
- group: build
  href: https://artifacts.apis.io/rerun/cli/rerun-cli.yml
  title: ''
  type: CLI
  url: cli/rerun-cli.yml
- group: design
  href: https://artifacts.apis.io/rerun/components/rerun-components.yml
  title: ''
  type: Components
  url: components/rerun-components.yml
- group: agent
  href: https://artifacts.apis.io/rerun/mcp/rerun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rerun-mcp.yml
- group: operate
  href: https://artifacts.apis.io/rerun/changelog/rerun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rerun-changelog.yml
- group: design
  href: https://artifacts.apis.io/rerun/lifecycle/rerun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rerun-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rerun/conformance/rerun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rerun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rerun/well-known/rerun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rerun-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rerun/security/rerun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rerun-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rerun/llms/rerun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rerun-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rerun-io/rerun
created: '2026-07-17'
description: Rerun is an open-source data platform — "the unified data layer for physical AI" — for multimodal, multi-rate time-series data from robotics and computer vision. It provides the data primitives to log, store, query, transform, and visualize images, point clouds, tensors, transforms, and other sensor streams from initial recording through production scale. The open-source toolchain (a logging SDK across Python, Rust, and C++, an interactive desktop/web viewer, SQL/dataframe queries, a PyTorch dataloader, the columnar .rrd file format, and a local catalog) is free and dual-licensed MIT OR Apache-2.0; Rerun Hub is the commercial managed backend adding a persistent catalog, byte-range indexing across object stores, dataset streaming to GPUs, SSO, and single-tenant deployment. Rerun's programmatic surface is an SDK plus a gRPC data server and a Viewer MCP server, rather than a hosted REST API. Backed by Costanoa Ventures, Point Nine, and Seedcamp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rerun.png
layout: provider
mcp_servers:
- description: Rerun ships a first-party local (stdio) MCP server that lets LLM agents see and interact with a running Rerun Viewer. Introduced in Rerun 0.34.0 (2026-07-06) and exposed through the bundled CLI as `re
  name: Rerun MCP Server
  slug: rerun-mcp-yml
modified: '2026-10-06'
name: Rerun
nav: Providers
network: true
overview: 'Rerun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dev Tools Ai, Robotics, Computer Vision, and Physical AI.


  Rerun''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.4
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rerun/rerun-2026-09-02T153600.png
security:
- kind: domain-security
  name: Rerun Domain Security
  slug: rerun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rerun
tags:
- Company
- Dev Tools Ai
- Robotics
- Computer Vision
- Physical AI
- Data Visualization
- SDK
- Open Source
- MCP
website: https://rerun.io
---
