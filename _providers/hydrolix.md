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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Configure and manage a Hydrolix cluster — orgs, projects, tables, transforms, functions, jobs, and service accounts.
  name: Hydrolix Config API
  slug: hydrolix-config-api
- description: Real-time HTTP streaming data ingestion into Hydrolix tables.
  name: Hydrolix Stream API
  slug: hydrolix-stream-api
- description: Execute ClickHouse SQL queries against Hydrolix and retrieve results.
  name: Hydrolix Query API
  slug: hydrolix-query-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://hydrolix.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hydrolix.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hydrolix.io/latest/openapi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hydrolix
- group: operate
  title: ''
  type: StatusPage
  url: https://hydrolixstatus.com
- group: start
  title: ''
  type: SignUp
  url: https://hydrolix.io/aws-marketplace
- group: build
  href: https://artifacts.apis.io/hydrolix/packages/hydrolix-packages.yml
  title: ''
  type: Packages
  url: packages/hydrolix-packages.yml
- group: build
  href: https://artifacts.apis.io/hydrolix/packages/hydrolix-packages.yml
  title: ''
  type: SDKs
  url: packages/hydrolix-packages.yml
- group: build
  href: https://artifacts.apis.io/hydrolix/cli/hydrolix-cli.yml
  title: ''
  type: CLI
  url: cli/hydrolix-cli.yml
- group: agent
  href: https://artifacts.apis.io/hydrolix/mcp/hydrolix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hydrolix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hydrolix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/hydrolix/authentication/hydrolix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydrolix-authentication.yml
- group: design
  href: https://artifacts.apis.io/hydrolix/lifecycle/hydrolix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydrolix-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hydrolix/conformance/hydrolix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydrolix-conformance.yml
- group: design
  href: https://artifacts.apis.io/hydrolix/conventions/hydrolix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hydrolix-conventions.yml
- group: agent
  href: https://artifacts.apis.io/hydrolix/llms/hydrolix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrolix-llms.txt
- group: auth
  href: https://artifacts.apis.io/hydrolix/security/hydrolix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrolix-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hydrolix/grafana-datasource-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hydrolix/hydrolix-ai-toolkit
created: '2026-07-17'
description: 'Hydrolix is a real-time log analytics and observability platform built as a streaming data lake: it decouples ingest, storage, and compute so teams can retain full-fidelity log and event data cost-effectively for 15+ months while still serving low-latency queries and dashboards. Data is ingested through an HTTP Streaming API, Amazon Kinesis / Data Firehose, S3 autoingest, and OpenTelemetry, then queried with the ClickHouse SQL dialect via a Query API, MCP server, and connectors for Grafana, Trino, Spark/Databricks, and Splunk. Hydrolix deploys in the customer''s own cloud (BYOC on AWS/GCP/Kubernetes) and exposes a Config API, Stream API, and Query API, a hdxcli command-line tool, and an official Model Context Protocol server.'
image: https://avatars.githubusercontent.com/u/50281978?v=4
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: Hydrolix MCP Server
  slug: mcp-hydrolix
modified: '2026-07-19'
name: Hydrolix
nav: Providers
network: true
overview: 'Hydrolix is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Log Analytics, Data Lake, and Streaming.


  Hydrolix''s developer surface includes documentation, API reference, signup flow, CLI, authentication, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 76.7
    operational_transparency: 11.9
  previous_composite: 19.6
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
screenshot: https://apis.io/screenshots/hydrolix/hydrolix-2026-07-25T221832.png
security:
- kind: authentication
  name: Hydrolix Authentication
  slug: hydrolix-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Hydrolix Domain Security
  slug: hydrolix-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Explore databases and run a SELECT query
  slug: hydrolix-explore-and-query
  url: https://artifacts.apis.io/hydrolix/skills/hydrolix-explore-and-query.md
slug: hydrolix
tags:
- Company
- Observability
- Log Analytics
- Data Lake
- Streaming
- ClickHouse
- Monitoring
- Time Series
website: https://hydrolix.io
---
