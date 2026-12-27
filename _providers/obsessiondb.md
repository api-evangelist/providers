---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted Model Context Protocol server over streamable HTTP that lets coding agents list the ClickHouse services in their organizations, run SQL against a service, read the monitoring archive (table siz
  name: ObsessionDB MCP Server
  slug: obsessiondb-mcp-server
- description: Each ObsessionDB service speaks the native ClickHouse wire protocol and the ClickHouse HTTP interface with no proxy, translation layer or dialect, so every ClickHouse client and driver connects unchan
  name: ObsessionDB ClickHouse Interface
  slug: obsessiondb-clickhouse-interface
artifact_total: 15
asyncapis:
- description: ''
  name: Obsessiondb Webhooks
  slug: obsessiondb-webhooks
common:
- group: auth
  title: ''
  type: Security
  url: https://obsessiondb.com/security
- group: auth
  href: https://artifacts.apis.io/obsessiondb/security/obsessiondb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obsessiondb-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/obsessiondb/rate-limits/obsessiondb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/obsessiondb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/obsessiondb/plans/obsessiondb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obsessiondb-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/obsessiondb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/obsessiondb/asyncapi/obsessiondb-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/obsessiondb-webhooks.yml
- group: build
  href: https://artifacts.apis.io/obsessiondb/cli/obsessiondb-cli.yml
  title: ''
  type: CLI
  url: cli/obsessiondb-cli.yml
- group: operate
  href: https://artifacts.apis.io/obsessiondb/changelog/obsessiondb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/obsessiondb-changelog.yml
- group: design
  href: https://artifacts.apis.io/obsessiondb/conventions/obsessiondb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/obsessiondb-conventions.yml
- group: auth
  href: https://artifacts.apis.io/obsessiondb/authentication/obsessiondb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obsessiondb-authentication.yml
- group: auth
  href: https://artifacts.apis.io/obsessiondb/scopes/obsessiondb-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/obsessiondb-scopes.yml
- group: design
  href: https://artifacts.apis.io/obsessiondb/lifecycle/obsessiondb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/obsessiondb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/obsessiondb/conformance/obsessiondb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obsessiondb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obsessiondb/llms/obsessiondb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obsessiondb-llms.txt
- group: agent
  href: https://artifacts.apis.io/obsessiondb/llms/obsessiondb-chkit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obsessiondb-chkit-llms.txt
- group: build
  href: https://artifacts.apis.io/obsessiondb/mcp/obsessiondb-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/obsessiondb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/obsessiondb/mcp/obsessiondb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/obsessiondb-mcp.yml
- group: agent
  href: https://artifacts.apis.io/obsessiondb/well-known/obsessiondb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obsessiondb-well-known.yml
- group: other
  href: https://artifacts.apis.io/obsessiondb/hosts/obsessiondb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/obsessiondb-hosts.yml
- group: build
  href: https://artifacts.apis.io/obsessiondb/integrations/obsessiondb-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/obsessiondb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/obsessiondb/vendors/obsessiondb-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/obsessiondb-vendors.yml
- group: build
  href: https://artifacts.apis.io/obsessiondb/packages/obsessiondb-packages.yml
  title: ''
  type: SDKs
  url: packages/obsessiondb-packages.yml
- group: build
  href: https://artifacts.apis.io/obsessiondb/packages/obsessiondb-packages.yml
  title: ''
  type: Packages
  url: packages/obsessiondb-packages.yml
- group: company
  title: ''
  type: Website
  url: https://obsessiondb.com
- group: docs
  title: ''
  type: Documentation
  url: https://obsessiondb.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://obsessiondb.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://obsessiondb.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://obsessiondb.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://obsessiondb.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obsessiondb.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obsessiondb.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/obsessiondb
- group: start
  title: ''
  type: Login
  url: https://console.obsessiondb.com
- group: build
  title: ''
  type: Integrations
  url: https://obsessiondb.com/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://obsessiondb.com/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://obsessiondb.com/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://obsessiondb.com/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://obsessiondb.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://obsessiondb.com/security
- group: auth
  href: https://artifacts.apis.io/obsessiondb/security/obsessiondb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/obsessiondb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/obsessiondb/security/obsessiondb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obsessiondb-domain-security.yml
- group: docs
  title: chkit Documentation
  type: Documentation
  url: https://chkit.obsessiondb.com/
created: '2026-12-23'
description: ObsessionDB is a Y Combinator-backed managed hosting service for the official ClickHouse engine, rebuilt around compute-storage separation with a distributed NVMe cache in front of object storage. It runs fully managed on AWS, Google Cloud and Azure or as BYOC inside a customer's own cloud account. Applications connect over the standard ClickHouse native and HTTP interfaces, coding agents connect through a hosted OAuth-secured MCP server, and the company publishes the chkit schema-as-code CLI and open agent skills for ClickHouse.
image: https://obsessiondb.com/og-image.png
layout: provider
mcp_servers:
- description: ObsessionDB runs a hosted Model Context Protocol server so coding agents can list the ClickHouse services in an organization, run SQL against a service and read the monitoring archive and alerts. It s
  name: ObsessionDB MCP Server
  slug: obsessiondb-mcp-server
modified: '2026-12-23'
name: ObsessionDB
nav: Providers
network: true
overview: 'ObsessionDB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ClickHouse, Database, Data Warehouse, and Analytics.


  The ObsessionDB catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ObsessionDB''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: ObsessionDB Plans Pricing
  plan_count: 3
  slug: obsessiondb-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: ObsessionDB Rate Limits
  slug: obsessiondb-rate-limits
scopes:
- name: ObsessionDB Scopes
  scope_count: 8
  slug: obsessiondb-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.23
      facet: regulatory
      mean: 15.1
      score: 63.3
      weight: 0.15
    base: 50.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 66.7
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 63.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ObsessionDB Authentication
  slug: obsessiondb-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ObsessionDB Domain Security
  slug: obsessiondb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ObsessionDB Vulnerability Disclosure
  slug: obsessiondb-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: ObsessionDB Trust Center
  slug: obsessiondb-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: clickhouse-materialized-views
  slug: obsessiondb-clickhouse-materialized-views
  url: https://artifacts.apis.io/obsessiondb/skills/obsessiondb-clickhouse-materialized-views.md
- name: clickhouse-query-optimization
  slug: obsessiondb-clickhouse-query-optimization
  url: https://artifacts.apis.io/obsessiondb/skills/obsessiondb-clickhouse-query-optimization.md
- name: clickhouse-query
  slug: obsessiondb-clickhouse-query
  url: https://artifacts.apis.io/obsessiondb/skills/obsessiondb-clickhouse-query.md
- name: clickhouse-schema-design
  slug: obsessiondb-clickhouse-schema-design
  url: https://artifacts.apis.io/obsessiondb/skills/obsessiondb-clickhouse-schema-design.md
slug: obsessiondb
tags:
- Company
- ClickHouse
- Database
- Data Warehouse
- Analytics
- OLAP
- MCP
- Agents
- Cloud
- Schema Management
website: https://obsessiondb.com
---
