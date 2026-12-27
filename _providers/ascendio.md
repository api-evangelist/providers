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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: false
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
- description: REST API (/api/v1) for managing Ascend workspaces, deployments, environments, projects, profiles, flows, flow runs, and Otto. Service-account Bearer authentication.
  name: Ascend Instance API
  slug: ascend-instance-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ascend.io/blog/
- group: company
  title: ''
  type: Website
  url: https://www.ascend.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ascend.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ascend.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ascend.io/reference/api/ascend-api
- group: start
  title: ''
  type: Quickstart
  url: https://docs.ascend.io/getting-started/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ascend-io
- group: start
  title: ''
  type: SignUp
  url: https://app.ascend.io/signup
- group: operate
  title: ''
  type: Support
  url: https://docs.ascend.io/support
- group: build
  href: https://artifacts.apis.io/ascendio/packages/ascendio-packages.yml
  title: ''
  type: Packages
  url: packages/ascendio-packages.yml
- group: build
  href: https://artifacts.apis.io/ascendio/packages/ascendio-packages.yml
  title: ''
  type: SDKs
  url: packages/ascendio-packages.yml
- group: build
  href: https://artifacts.apis.io/ascendio/cli/ascendio-cli.yml
  title: ''
  type: CLI
  url: cli/ascendio-cli.yml
- group: agent
  href: https://artifacts.apis.io/ascendio/mcp/ascendio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ascendio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ascendio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ascendio/authentication/ascendio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ascendio-authentication.yml
- group: design
  href: https://artifacts.apis.io/ascendio/conventions/ascendio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ascendio-conventions.yml
- group: design
  href: https://artifacts.apis.io/ascendio/errors/ascendio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ascendio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ascendio/lifecycle/ascendio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ascendio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ascendio/data-model/ascendio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ascendio-data-model.yml
- group: design
  href: https://artifacts.apis.io/ascendio/conformance/ascendio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ascendio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ascendio/security/ascendio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascendio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ascendio/llms/ascendio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ascendio-llms.txt
created: '2026-07-17'
description: Ascend.io is a data engineering platform for building declarative, DataAware data pipelines that unify ingestion, transformation, and orchestration across warehouses like BigQuery, Snowflake, Databricks, and MotherDuck. Pipelines are authored in SQL, Python, and YAML and operated through Otto, Ascend's agentic AI assistant. Its developer surface is the Ascend Instance web API (/api/v1, service-account Bearer auth) exposed through the ascend-tools CLI, first-party Python/JavaScript/Rust SDKs, and an official 25-tool MCP server. Ascend announced in 2026 that it is winding down operations; the open-source tooling and documentation remain published at capture time. Added to the API Evangelist network as an Accel portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ascendio.png
layout: provider
mcp_servers:
- description: Official MCP server for the Ascend Instance web API. Exposes 25 tools for managing workspaces, deployments, environments, projects, profiles, flows, flow runs, and Otto (Ascend's agentic AI assistant)
  name: Ascend.io MCP Server
  slug: ascend-tools
modified: '2026-10-06'
name: Ascend.io
nav: Providers
network: true
overview: 'Ascend.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Data Engineering, Data Pipeline, and ETL.


  Ascend.io''s developer surface includes engineering blog, documentation, API reference, quickstart, signup flow, support, CLI, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 22.5
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ascendio/ascendio-2026-07-25T201409.png
security:
- kind: authentication
  name: Ascend.io Authentication
  slug: ascendio-authentication
  summary_line: http-bearer/service-account · 1 scheme
- kind: domain-security
  name: Ascend.io Domain Security
  slug: ascendio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: ascend-tools-cli
  slug: ascendio-tools-cli
  url: https://artifacts.apis.io/ascendio/skills/ascendio-tools-cli.md
- name: ascend-tools-javascript
  slug: ascendio-tools-javascript
  url: https://artifacts.apis.io/ascendio/skills/ascendio-tools-javascript.md
- name: ascend-tools-mcp
  slug: ascendio-tools-mcp
  url: https://artifacts.apis.io/ascendio/skills/ascendio-tools-mcp.md
- name: ascend-tools-python
  slug: ascendio-tools-python
  url: https://artifacts.apis.io/ascendio/skills/ascendio-tools-python.md
- name: ascend-tools-rust
  slug: ascendio-tools-rust
  url: https://artifacts.apis.io/ascendio/skills/ascendio-tools-rust.md
slug: ascendio
tags:
- Company
- Big Data
- Data Engineering
- Data Pipeline
- ETL
- Orchestration
- Data Automation
- MCP
- Developer Tools
website: https://www.ascend.io
---
