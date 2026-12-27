---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP API of the Siglake reader (siglake query), the open-source engine Limnion's services are built on. It answers DataFusion SQL over telemetry tables (POST /api/v1/sql, POST /api/v1/explain, GET /ap
  name: Siglake Query API
  slug: siglake-query-api
- description: OTLP endpoints of the Siglake writer (siglake ingest), taking OpenTelemetry logs, traces and metrics over HTTP (POST /v1/logs, /v1/traces, /v1/metrics, protobuf or JSON) and gRPC (the upstream OpenTel
  name: Siglake OTLP Ingest
  slug: siglake-otlp-ingest
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/limnion/rate-limits/limnion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/limnion-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/limnion/cli/limnion-cli.yml
  title: ''
  type: CLI
  url: cli/limnion-cli.yml
- group: operate
  href: https://artifacts.apis.io/limnion/changelog/limnion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/limnion-changelog.yml
- group: design
  href: https://artifacts.apis.io/limnion/conventions/limnion-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/limnion-conventions.yml
- group: design
  href: https://artifacts.apis.io/limnion/conventions/limnion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/limnion-conventions.yml
- group: auth
  href: https://artifacts.apis.io/limnion/security/limnion-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/limnion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limnion/authentication/limnion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limnion-authentication.yml
- group: design
  href: https://artifacts.apis.io/limnion/lifecycle/limnion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/limnion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/limnion/errors/limnion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limnion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limnion/conformance/limnion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limnion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limnion/mcp/limnion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/limnion-mcp.yml
- group: auth
  href: https://artifacts.apis.io/limnion/well-known/limnion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limnion-security.txt
- group: agent
  href: https://artifacts.apis.io/limnion/well-known/limnion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limnion-well-known.yml
- group: other
  href: https://artifacts.apis.io/limnion/hosts/limnion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/limnion-hosts.yml
- group: build
  href: https://artifacts.apis.io/limnion/integrations/limnion-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/limnion-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/limnion/vendors/limnion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/limnion-vendors.yml
- group: build
  href: https://artifacts.apis.io/limnion/packages/limnion-packages.yml
  title: ''
  type: SDKs
  url: packages/limnion-packages.yml
- group: build
  href: https://artifacts.apis.io/limnion/packages/limnion-packages.yml
  title: ''
  type: Packages
  url: packages/limnion-packages.yml
- group: company
  title: ''
  type: Website
  url: https://limnion.ai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/siglake/siglake/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/siglake/siglake/blob/main/docs/running.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siglake
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/siglake/siglake/releases
- group: operate
  title: ''
  type: Support
  url: https://limnion.ai/contact/
- group: company
  title: ''
  type: About
  url: https://limnion.ai/company/
- group: auth
  href: https://artifacts.apis.io/limnion/security/limnion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limnion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limnion/security/limnion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limnion-domain-security.yml
created: '2026-12-23'
description: Limnion is a Seattle-based, Y Combinator-backed (Fall 2026) company building open-standards telemetry storage for observability in the agentic era. Its services are built on Siglake, its Apache 2.0 open-source project that writes OpenTelemetry logs, traces and metrics to S3 as Parquet files in Iceberg tables, queryable with SQL, from the CLI or over MCP. Products include Managed Siglake (run in the customer's own AWS account), isolated per-run telemetry Sandboxes for CI and coding agents, and Anomaly detection that groups telemetry into incidents AI agents can investigate. Limnion also publishes Lake Trials, a log-search-on-object-storage benchmark.
image: https://limnion.ai/og.png
layout: provider
mcp_servers:
- description: Model Context Protocol server shipped in Siglake, the Apache 2.0 open-source engine that Limnion's services are built on. `siglake mcp` runs as an MCP server over standard input/output, started by the
  name: Siglake MCP Server
  slug: siglake-mcp-server
modified: '2026-12-23'
name: Limnion
nav: Providers
network: true
overview: 'Limnion is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, OpenTelemetry, Telemetry, and Logs.


  Limnion''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, and 21 more developer resources.'
plans:
- name: Limnion Plans Pricing
  plan_count: 0
  slug: limnion-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Limnion Rate Limits
  slug: limnion-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 26.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.7
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Limnion Authentication
  slug: limnion-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Limnion Domain Security
  slug: limnion-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Limnion Vulnerability Disclosure
  slug: limnion-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: limnion
tags:
- Company
- Observability
- OpenTelemetry
- Telemetry
- Logs
- Traces
- Metrics
- AI Agents
- Open Source
- Object Storage
- Iceberg
website: https://limnion.ai
---
