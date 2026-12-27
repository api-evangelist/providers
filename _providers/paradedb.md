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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: ParadeDB Agentic Access
  operation_count: 24
  slug: paradedb-agentic-access
  summary_line: 24 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.paradedb.com
  baseurl_source: declared
  description: Serves the ParadeDB Cloud API OpenAPI description itself as JSON.
  name: ParadeDB Cloud API - Specification
  slug: paradedb-openapi-json-api
- baseURL: https://api.paradedb.com
  baseurl_source: declared
  description: Serves the ParadeDB Cloud API OpenAPI description itself as YAML.
  name: ParadeDB Cloud API - Specification (YAML)
  slug: paradedb-openapi-yaml-api
- baseURL: https://api.paradedb.com
  baseurl_source: declared
  description: Manages ParadeDB Cloud organizations and the managed clusters inside them - creating, inspecting, changing and backing up clusters on the fully managed platform.
  name: ParadeDB Cloud Organizations API
  slug: paradedb-organizations-api
- baseURL: https://api.paradedb.com
  baseurl_source: declared
  description: Returns the identity behind the ParadeDB Cloud API credential in use.
  name: ParadeDB Cloud Whoami API
  slug: paradedb-whoami-api
artifact_total: 25
collections:
- collection_type: open
  name: ParadeDB SQL Interface
  slug: open-paradedb
common:
- group: design
  href: https://artifacts.apis.io/paradedb/conventions/paradedb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paradedb-conventions.yml
- group: auth
  href: https://artifacts.apis.io/paradedb/security/paradedb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paradedb-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/paradedb/lifecycle/paradedb-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/paradedb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paradedb/lifecycle/paradedb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paradedb-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/paradedb/packages/paradedb-packages.yml
  title: ''
  type: SDKs
  url: packages/paradedb-packages.yml
- group: build
  href: https://artifacts.apis.io/paradedb/packages/paradedb-packages.yml
  title: ''
  type: Packages
  url: packages/paradedb-packages.yml
- group: agent
  href: https://artifacts.apis.io/paradedb/agentic-access/paradedb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paradedb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paradedb/rules/paradedb-rules.yml
  title: ''
  type: Spectral
  url: rules/paradedb-rules.yml
- group: design
  href: https://artifacts.apis.io/paradedb/json-ld/paradedb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paradedb-context.jsonld
- group: design
  href: https://artifacts.apis.io/paradedb/vocabulary/paradedb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paradedb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paradedb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paradedb/data-model/paradedb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paradedb-data-model.yml
- group: operate
  href: https://artifacts.apis.io/paradedb/changelog/paradedb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paradedb-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/paradedb/paradedb/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/paradedb/authentication/paradedb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paradedb-authentication.yml
- group: design
  href: https://artifacts.apis.io/paradedb/errors/paradedb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paradedb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paradedb/conformance/paradedb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paradedb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paradedb/llms/paradedb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paradedb-llms.txt
- group: other
  href: https://artifacts.apis.io/paradedb/a2a/paradedb-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/paradedb-a2a.yml
- group: build
  href: https://artifacts.apis.io/paradedb/mcp/paradedb-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/paradedb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paradedb/mcp/paradedb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paradedb-mcp.yml
- group: auth
  href: https://artifacts.apis.io/paradedb/well-known/paradedb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paradedb-security.txt
- group: auth
  href: https://artifacts.apis.io/paradedb/well-known/paradedb-paradedb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paradedb-paradedb-security.txt
- group: agent
  href: https://artifacts.apis.io/paradedb/well-known/paradedb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paradedb-well-known.yml
- group: other
  href: https://artifacts.apis.io/paradedb/hosts/paradedb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paradedb-hosts.yml
- group: build
  href: https://artifacts.apis.io/paradedb/integrations/paradedb-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paradedb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paradedb/vendors/paradedb-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paradedb-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paradedb.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paradedb.com/
- group: start
  title: ''
  type: SignUp
  url: https://auth.paradedb.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paradedb.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paradedb.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.paradedb.com/docs/project/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.paradedb.com/docs/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.paradedb.com/docs/start/create-your-first-index
- group: auth
  href: https://artifacts.apis.io/paradedb/security/paradedb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paradedb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paradedb/security/paradedb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradedb-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.paradedb.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paradedb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paradedb
- group: company
  title: ''
  type: Website
  url: https://www.paradedb.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paradedb.com/
- group: commercial
  href: https://artifacts.apis.io/paradedb/plans/paradedb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paradedb-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/paradedb/finops/paradedb-finops.yml
  title: ''
  type: FinOps
  url: finops/paradedb-finops.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.paradedb.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.paradedb.com/support
- group: operate
  title: ''
  type: Roadmap
  url: https://www.paradedb.com/docs/project/roadmap
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paradedb/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.paradedb.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.paradedb.com/.well-known/skills/index.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.paradedb.com/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.paradedb.com/legal/terms
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.paradedb.com/legal/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.paradedb.com/legal/dpa
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.paradedb.com/legal/privacy
created: '2026-06-20'
description: ParadeDB makes text and vector search, filters, facets, joins and aggregations fast inside Postgres through a single extension, pg_search, which handles both search and analytics with a custom index - writes update the index automatically, with nothing to sync to an external search engine. It is used over SQL on the PostgreSQL wire protocol and is open source under AGPL-3.0 (Community), with a commercial Enterprise edition to self-host and managed deployments in your own cloud (BYOC). ParadeDB Cloud is a fully managed service whose Cloud API (api.paradedb.com) manages organizations, clusters and backups. ParadeDB also runs a public MCP server for its docs and website content.
finops:
- has_sources: true
  method: searched
  name: ParadeDB Finops
  primary_unit: ''
  service_category: Databases
  slug: paradedb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paradedb.png
json_schemas:
- name: Actor
  property_count: 2
  slug: paradedb-actor
- name: BackupSchedule
  property_count: 3
  slug: paradedb-backup-schedule
- name: Backup
  property_count: 5
  slug: paradedb-backup
- name: ClusterChange
  property_count: 6
  slug: paradedb-cluster-change
- name: Cluster
  property_count: 15
  slug: paradedb-cluster
- name: ConnectionUris
  property_count: 0
  slug: paradedb-connection-uris
jsonld:
- class_count: 6
  name: Paradedb Context
  property_count: 28
  slug: paradedb-context
layout: provider
mcp_servers:
- description: Read-only server for ParadeDB documentation and website content. It does not execute database queries or manage Cloud clusters.
  name: ParadeDB MCP Server
  slug: paradedb-mcp-yml
modified: '2026-12-24'
name: ParadeDB
nav: Providers
network: true
overview: 'ParadeDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cloud API - Specification, Cloud API - Specification (YAML), Cloud Organizations API, and 1 more. Tagged areas include Search, Full-Text Search, Vector Search, Analytics, and PostgreSQL.


  The ParadeDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ParadeDB''s developer surface includes changelog, authentication, signup flow, pricing, API reference, getting-started guide, engineering blog, and 48 more developer resources.'
plans:
- name: ParadeDB Plans Pricing
  plan_count: 8
  slug: paradedb-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: ParadeDB Rate Limits
  slug: paradedb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ParadeDB API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 8
  slug: paradedb-rules
scopes:
- name: ParadeDB Scopes
  scope_count: 0
  slug: paradedb-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.4
      facet: regulatory
      mean: 15.1
      score: 64.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.1
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.4
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 54.8
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 64.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paradedb/paradedb-2026-06-20T191455.png
security:
- kind: authentication
  name: ParadeDB Authentication
  slug: paradedb-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ParadeDB Domain Security
  slug: paradedb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ParadeDB Vulnerability Disclosure
  slug: paradedb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ParadeDB Trust Center
  slug: paradedb-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: paradedb-create-cluster
  slug: paradedb-create-cluster
  url: https://artifacts.apis.io/paradedb/skills/paradedb-create-cluster.md
- name: paradedb
  slug: paradedb
  url: https://artifacts.apis.io/paradedb/skills/paradedb.md
slug: paradedb
tags:
- Search
- Full-Text Search
- Vector Search
- Analytics
- PostgreSQL
- Database
- Elasticsearch Alternative
- Cloud
website: https://www.paradedb.com
---
