---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    mcp_server: templated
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
  score: 13.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'A special admin database, reached over the PostgreSQL wire protocol with any Postgres client, that accepts custom SQL commands to inspect clients, servers, pools, stats and configuration, and to make '
  name: PgDog Admin Database
  slug: pgdog-admin-database
- description: 'An HTTP endpoint, disabled by default and enabled by setting openmetrics_port, that exposes PgDog pool, client, server and query metrics in OpenMetrics text format for Prometheus, Datadog and similar '
  name: PgDog OpenMetrics Endpoint
  slug: pgdog-openmetrics
- description: A read-only Model Context Protocol server built into the PgDog Enterprise control plane, served under /mcp on the control plane host with Bearer token authentication, letting coding agents fetch runni
  name: PgDog Enterprise MCP Server
  slug: pgdog-enterprise-mcp
artifact_total: 9
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.pgdog.dev/enterprise_edition/plans/
- group: commercial
  href: https://artifacts.apis.io/pgdog/plans/pgdog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pgdog-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/pgdog/cli/pgdog-cli.yml
  title: ''
  type: CLI
  url: cli/pgdog-cli.yml
- group: operate
  href: https://artifacts.apis.io/pgdog/changelog/pgdog-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pgdog-changelog.yml
- group: design
  href: https://artifacts.apis.io/pgdog/conventions/pgdog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pgdog-conventions.yml
- group: start
  href: https://artifacts.apis.io/pgdog/sandbox/pgdog-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pgdog-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/pgdogdev/pgdog/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/pgdog/security/pgdog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pgdog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pgdog/authentication/pgdog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pgdog-authentication.yml
- group: design
  href: https://artifacts.apis.io/pgdog/lifecycle/pgdog-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pgdog-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pgdog/conformance/pgdog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pgdog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pgdog/llms/pgdog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pgdog-llms.txt
- group: agent
  href: https://artifacts.apis.io/pgdog/mcp/pgdog-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pgdog-mcp.yml
- group: other
  href: https://artifacts.apis.io/pgdog/hosts/pgdog-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pgdog-hosts.yml
- group: build
  href: https://artifacts.apis.io/pgdog/integrations/pgdog-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pgdog-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pgdog/vendors/pgdog-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pgdog-vendors.yml
- group: build
  href: https://artifacts.apis.io/pgdog/packages/pgdog-packages.yml
  title: ''
  type: SDKs
  url: packages/pgdog-packages.yml
- group: build
  href: https://artifacts.apis.io/pgdog/packages/pgdog-packages.yml
  title: ''
  type: Packages
  url: packages/pgdog-packages.yml
- group: auth
  href: https://artifacts.apis.io/pgdog/security/pgdog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pgdog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pgdog.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pgdog.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pgdog.dev/administration/database/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pgdog.dev/installation/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.pgdog.dev/roadmap/
- group: company
  title: ''
  type: Blog
  url: https://pgdog.dev/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://pgdog.dev/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pgdogdev
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/pgdogdev/pgdog/releases
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/CcBZkjSJdd
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pgdog.dev/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pgdog.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pgdog.dev/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pgdog.dev/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/pgdogdev/pgdog/blob/main/SECURITY.md
created: '2026-12-23'
description: PgDog offers a drop‑in PostgreSQL proxy that combines a connection pooler, load balancer, and distributed sharding layer. It enables enterprises to share a small number of PostgreSQL connections across many clients, route reads to replicas, and shard data without application changes while preserving ACID compliance.
image: https://pgdog.dev/assets/images/logo_social.png?v=b2c435b048
layout: provider
mcp_servers:
- description: Read-only MCP server built into the PgDog Enterprise control plane; lets coding agents fetch real-time PgDog metrics, logs, instance lists and configuration. Disabled by default; enabled with mcp.enab
  name: PgDog Enterprise MCP server
  slug: pgdog-enterprise-mcp-server
modified: '2026-12-23'
name: PgDog
nav: Providers
network: true
overview: 'PgDog is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database sharding, PostgreSQL scaling, Distributed Database, ACID compliance, and Open Source.


  PgDog''s developer surface includes pricing, CLI, changelog, sandbox, authentication, documentation, API reference, and 27 more developer resources.'
plans:
- name: PgDog Plans Pricing
  plan_count: 1
  slug: pgdog-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: PgDog Rate Limits
  slug: pgdog-rate-limits
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    base: 34.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 73.3
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PgDog Authentication
  slug: pgdog-authentication
  summary_line: 8 schemes
- kind: domain-security
  name: PgDog Domain Security
  slug: pgdog-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PgDog Vulnerability Disclosure
  slug: pgdog-vulnerability-disclosure
  summary_line: contact published
slug: pgdog
tags:
- Database sharding
- PostgreSQL scaling
- Distributed Database
- ACID compliance
- Open Source
- Enterprise
- Connection Pooling
- Load Balancing
- PostgreSQL
- MCP
website: https://pgdog.dev
---
