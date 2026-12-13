---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-12'
api_count: 4
apis:
- baseURL: '{scheme}://{host}/lakekeeper/v1'
  baseurl_source: declared
  description: Lakekeeper's data-plane API served under /lakekeeper/v1, cataloging non-Iceberg table formats — Lance, Delta, CSV, Parquet — alongside Iceberg tables in the same Warehouse and Namespace, with the same
  name: Lakekeeper Generic Table (Data) API
  slug: lakekeeper-generic-table-data-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The authorization API from Lakekeeper — 1 operation(s) for authorization.
  name: Lakekeeper Authorization API
  slug: lakekeeper-authorization-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The Catalog API API from Lakekeeper — 16 operation(s) for catalog api.
  name: Lakekeeper Catalog API
  slug: lakekeeper-catalog-api-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The Configuration API API from Lakekeeper — 1 operation(s) for configuration api.
  name: Lakekeeper Configuration API
  slug: lakekeeper-configuration-api-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The OAuth2 API API from Lakekeeper — 1 operation(s) for oauth2 api.
  name: Lakekeeper OAuth2 API
  slug: lakekeeper-oauth2-api-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Cedar Authorization Management. Only available if Cedar authorization is enabled.
  name: Lakekeeper Permissions Cedar API
  slug: lakekeeper-permissions-cedar-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Authorization and permissions management using OpenFGA
  name: Lakekeeper Permissions Openfga API
  slug: lakekeeper-permissions-openfga-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Projects
  name: Lakekeeper Project API
  slug: lakekeeper-project-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Roles
  name: Lakekeeper Role API
  slug: lakekeeper-role-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Server
  name: Lakekeeper Server API
  slug: lakekeeper-server-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: View & Manage Tasks
  name: Lakekeeper Tasks API
  slug: lakekeeper-tasks-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Users
  name: Lakekeeper User API
  slug: lakekeeper-user-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Warehouses
  name: Lakekeeper Warehouse API
  slug: lakekeeper-warehouse-api
artifact_total: 25
asyncapis:
- description: ''
  name: Lakekeeper Events
  slug: lakekeeper-events
common:
- group: other
  href: https://artifacts.apis.io/lakekeeper/capabilities/lakekeeper-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lakekeeper-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lakekeeper/security/lakekeeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lakekeeper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lakekeeper.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lakekeeper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lakekeeper.io/docs/latest/api-overview/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lakekeeper.io/docs/latest/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lakekeeper.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.lakekeeper.io/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lakekeeper
- group: company
  title: ''
  type: Blog
  url: https://vakamo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://vakamo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.lakekeeper.io/about/license/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lakekeeper.io/about/release-notes/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.lakekeeper.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/lakekeeper/authentication/lakekeeper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lakekeeper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lakekeeper/scopes/lakekeeper-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lakekeeper-scopes.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/conventions/lakekeeper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lakekeeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/conventions/lakekeeper-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lakekeeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/errors/lakekeeper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lakekeeper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/data-model/lakekeeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lakekeeper-data-model.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/lifecycle/lakekeeper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lakekeeper-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/conformance/lakekeeper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lakekeeper-conformance.yml
- group: build
  href: https://artifacts.apis.io/lakekeeper/packages/lakekeeper-packages.yml
  title: ''
  type: Packages
  url: packages/lakekeeper-packages.yml
- group: build
  href: https://artifacts.apis.io/lakekeeper/packages/lakekeeper-packages.yml
  title: ''
  type: SDKs
  url: packages/lakekeeper-packages.yml
- group: build
  href: https://artifacts.apis.io/lakekeeper/cli/lakekeeper-cli.yml
  title: ''
  type: CLI
  url: cli/lakekeeper-cli.yml
- group: start
  href: https://artifacts.apis.io/lakekeeper/sandbox/lakekeeper-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lakekeeper-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/lakekeeper/plans/lakekeeper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lakekeeper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lakekeeper/rate-limits/lakekeeper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lakekeeper-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/lakekeeper/changelog/lakekeeper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lakekeeper-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lakekeeper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lakekeeper/llms/lakekeeper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lakekeeper-llms.txt
- group: other
  href: https://artifacts.apis.io/lakekeeper/overlays/lakekeeper-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lakekeeper-management-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/lakekeeper/terms/lakekeeper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lakekeeper-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/lakekeeper/data-license/lakekeeper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lakekeeper-data-license.yml
created: '2026-08-27'
description: Lakekeeper is an open-source Apache Iceberg REST Catalog written in Rust and maintained by Vakamo. It manages Iceberg tables, views and namespaces for query engines such as Apache Spark, Trino, StarRocks, DuckDB, Athena, Flink and PyIceberg, vending short-lived, prefix-scoped storage credentials for S3, GCS, Azure ADLS and Microsoft OneLake/Fabric instead of handing long-lived keys to engines. It exposes three distinct HTTP APIs — the standard Iceberg REST Catalog API at /catalog/v1, a Lakekeeper-specific Management API at /management/v1 for bootstrapping, projects, warehouses, users, roles, tasks and fine-grained permissions, and a Data API at /lakekeeper/v1 that catalogs non-Iceberg generic tables such as Lance, Delta and Parquet. Authorization is pluggable (OpenFGA for RBAC/ ReBAC, Open Policy Agent bridge, Cedar in the commercial Lakekeeper+ distribution), authentication is OIDC/OAuth2 or Kubernetes service accounts, and change events are published as CloudEvents to Kafka
  or NATS. Lakekeeper is self-hosted software under Apache 2.0; commercial Lakekeeper+ and Lakekeeper Cloud are sold by Vakamo.
finops:
- has_sources: true
  method: derived
  name: Lakekeeper Finops
  primary_unit: ''
  service_category: ''
  slug: lakekeeper-finops
  template: true
image: https://docs.lakekeeper.io/assets/logos/LAKEKEEPER_IMAGE_TEXT_SIDE.svg
layout: provider
modified: '2026-08-27'
name: Lakekeeper
nav: Providers
network: true
overview: 'Lakekeeper publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Generic Table (Data) API, Authorization API, Catalog API, and 10 more. Tagged areas include Apache Iceberg, Data Catalog, Lakehouse, Open Source, and Rust.


  The Lakekeeper catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lakekeeper''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 27 more developer resources.'
plans:
- name: Lakekeeper Plans Pricing
  plan_count: 2
  slug: lakekeeper-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Lakekeeper Rate Limits
  slug: lakekeeper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Lakekeeper API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 8
  slug: lakekeeper-rules
scopes:
- name: Lakekeeper Scopes
  scope_count: 1
  slug: lakekeeper-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 52.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 14.3
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/lakekeeper/lakekeeper-2026-09-02T150205.png
security:
- kind: authentication
  name: Lakekeeper Authentication
  slug: lakekeeper-authentication
  summary_line: http/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Lakekeeper Domain Security
  slug: lakekeeper-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: lakekeeper-grant-table-access
  slug: lakekeeper-grant-table-access
- name: lakekeeper-provision-warehouse
  slug: lakekeeper-provision-warehouse
- name: lakekeeper-read-table-with-vended-credentials
  slug: lakekeeper-read-table-with-vended-credentials
- name: lakekeeper-recover-dropped-table
  slug: lakekeeper-recover-dropped-table
slug: lakekeeper
tags:
- Apache Iceberg
- Data Catalog
- Lakehouse
- Open Source
- Rust
- Data Governance
- Access Control
- Object Storage
- Metadata
- Self-Hosted
- openfga
- Data Engineering
website: https://lakekeeper.io/
---
