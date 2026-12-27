---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The developer interfaces to the HEAVY.AI platform: native SQL against the GPU-accelerated HeavyDB engine, an Apache Thrift API, JDBC/ODBC drivers, the heavysql CLI console, a Python client (heavyai) a'
  name: HEAVY.AI Platform APIs
  slug: heavyai-platform-apis
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.heavy.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nvidia.com/heavyai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nvidia.com/heavyai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nvidia.com/heavyai/apis-and-interfaces
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nvidia.com/heavyai/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heavyai
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nvidia.com/heavyai/release-notes
- group: operate
  href: https://artifacts.apis.io/heavyai/changelog/heavyai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heavyai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/heavyai/llms/heavyai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heavyai-llms.txt
- group: agent
  href: https://artifacts.apis.io/heavyai/mcp/heavyai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heavyai-mcp.yml
- group: build
  href: https://artifacts.apis.io/heavyai/packages/heavyai-packages.yml
  title: ''
  type: Packages
  url: packages/heavyai-packages.yml
- group: build
  href: https://artifacts.apis.io/heavyai/packages/heavyai-packages.yml
  title: ''
  type: SDKs
  url: packages/heavyai-packages.yml
- group: build
  href: https://artifacts.apis.io/heavyai/cli/heavyai-cli.yml
  title: ''
  type: CLI
  url: cli/heavyai-cli.yml
- group: auth
  href: https://artifacts.apis.io/heavyai/authentication/heavyai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heavyai-authentication.yml
- group: design
  href: https://artifacts.apis.io/heavyai/lifecycle/heavyai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heavyai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/heavyai/well-known/heavyai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heavyai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/heavyai/security/heavyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heavyai-domain-security.yml
created: '2026-07-17'
description: HEAVY.AI is a GPU-accelerated analytics platform (formerly OmniSci / MapD, now part of NVIDIA) built to interactively query and visualize very large, often geospatial and time-series, datasets. It pairs an open-source, GPU-accelerated SQL database (HeavyDB) with a server-side rendering engine (HeavyRender) and a web-based visual analytics application (Heavy Immerse). Developers interact with the platform through native SQL, an Apache Thrift API, JDBC/ODBC drivers, the heavysql command-line console, a Python data-science client (heavyai) and a JavaScript connector (@heavyai/connector), plus a Vega-based rendering API. The documentation is published on the NVIDIA docs site and exposes an llms.txt index and a hosted MCP server for AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heavyai.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.nvidia.com over HTTP.
  name: HEAVY.AI MCP Server
  slug: heavyai-docs
modified: '2026-07-19'
name: HEAVY.AI
nav: Providers
network: true
overview: 'HEAVY.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Database, and GPU.


  HEAVY.AI''s developer surface includes documentation, API reference, getting-started guide, changelog, CLI, authentication, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 63.3
    operational_transparency: 19.0
  previous_composite: 20.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heavyai/heavyai-2026-07-25T220902.png
security:
- kind: authentication
  name: HEAVY.AI Authentication
  slug: heavyai-authentication
  summary_line: username-password/tls · 2 schemes
- kind: domain-security
  name: HEAVY.AI Domain Security
  slug: heavyai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heavyai
tags:
- Company
- Artificial Intelligence
- Analytics
- Database
- GPU
- SQL
- Geospatial
- Data Visualization
- Data Science
- Business Intelligence
website: https://www.heavy.ai
---
