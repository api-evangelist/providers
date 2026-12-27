---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Boldo Agentic Access
  operation_count: 45
  slug: boldo-io-agentic-access
  summary_line: 45 operations · 24 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that connects compatible AI clients to a Boldo organization through OAuth. Tools read assets, relationships, the metamodel, views, diagrams, charts, timelines, flow
  name: Boldo MCP Server
  slug: boldo-mcp-server
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Access Domains API from Boldo, for access domains.
  name: Boldo Access Domains API
  slug: boldo-io-access-domains-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Analytics API from Boldo, for analytics.
  name: Boldo Analytics API
  slug: boldo-io-analytics-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The API Keys API from Boldo, for api keys.
  name: Boldo API Keys API
  slug: boldo-io-api-keys-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Assets API from Boldo, for assets.
  name: Boldo Assets API
  slug: boldo-io-assets-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Bulk Operations API from Boldo, for bulk operations.
  name: Boldo Bulk Operations API
  slug: boldo-io-bulk-operations-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Meta API from Boldo, for meta.
  name: Boldo Meta API
  slug: boldo-io-meta-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Metamodel API from Boldo, for metamodel.
  name: Boldo Metamodel API
  slug: boldo-io-metamodel-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Relationships API from Boldo, for relationships.
  name: Boldo Relationships API
  slug: boldo-io-relationships-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Roles API from Boldo, for roles.
  name: Boldo Roles API
  slug: boldo-io-roles-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Scenarios API from Boldo, for scenarios.
  name: Boldo Scenarios API
  slug: boldo-io-scenarios-api
- baseURL: https://app.boldo.io/api/v1
  baseurl_source: declared
  description: The Users API from Boldo, for users.
  name: Boldo Users API
  slug: boldo-io-users-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/boldo-io/agentic-access/boldo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boldo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/boldo-io/rate-limits/boldo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boldo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boldo-io/plans/boldo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boldo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/rules/boldo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/boldo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/json-ld/boldo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boldo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/boldo-io/vocabulary/boldo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boldo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boldo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/data-model/boldo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boldo-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/boldo-io/changelog/boldo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boldo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/conventions/boldo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boldo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/conventions/boldo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boldo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/boldo-io/security/boldo-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boldo-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boldo-io/scopes/boldo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boldo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/lifecycle/boldo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boldo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/errors/boldo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boldo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boldo-io/conformance/boldo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boldo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boldo-io/llms/boldo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boldo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/boldo-io/mcp/boldo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/boldo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/boldo-io/mcp/boldo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boldo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boldo-io/well-known/boldo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boldo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/boldo-io/hosts/boldo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boldo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/boldo-io/integrations/boldo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/boldo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/boldo-io/vendors/boldo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/boldo-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boldo-io/authentication/boldo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boldo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boldo-io/security/boldo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boldo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boldo.io/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.boldo.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.boldo.io/integrate/
- group: docs
  title: ''
  type: APIReference
  url: https://app.boldo.io/api-doc
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.boldo.io/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.boldo.io/start/help
- group: company
  title: ''
  type: Blog
  url: https://www.boldo.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.boldo.io/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.boldo.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boldo.io/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boldo.io/en/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.boldo.io/en/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/boldoarchi
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.boldo.io/whats-new
- group: company
  title: ''
  type: BlogRSS
  url: https://docs.boldo.io/whats-new/rss.xml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boldo.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.boldo.io/en
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.boldo.io/en/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://trust.boldo.io/en/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trust.boldo.io/en/requests
created: '2026-12-24'
description: Boldo (Boldo SAS, Neuilly-sur-Seine, France) is an enterprise architecture and IT landscape mapping platform, hosted in France, that turns an organization's applications, data, processes and capabilities into a single repository with views, diagrams, impact analysis, scenarios and repository-quality workflows. It exposes a public REST API v1 with a published OpenAPI 3.1 contract for reading, synchronizing and writing assets and relationships, and a remote OAuth-protected MCP server that lets assistants such as Claude, ChatGPT and Microsoft Copilot read the repository, submit suggestions or make direct changes.
image: https://www.boldo.io/og-image.png
json_schemas:
- name: AssetResponse
  property_count: 1
  slug: boldo-io-asset-response
- name: ImpactResponse
  property_count: 2
  slug: boldo-io-impact-response
- name: ListAssetsResponse
  property_count: 2
  slug: boldo-io-list-assets-response
- name: ListRelationshipTypesResponse
  property_count: 1
  slug: boldo-io-list-relationship-types-response
- name: MetamodelBundleResponse
  property_count: 1
  slug: boldo-io-metamodel-bundle-response
- name: RelationshipTypeResponse
  property_count: 1
  slug: boldo-io-relationship-type-response
jsonld:
- class_count: 49
  name: Boldo Io Context
  property_count: 63
  slug: boldo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.boldo.io over streamable HTTP requiring OAuth; 48 tools listed.
  name: Boldo MCP Server
  slug: boldo-mcp-server
modified: '2026-12-24'
name: Boldo
nav: Providers
network: true
overview: 'Boldo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Access Domains API, Analytics API, API Keys API, and 9 more. Tagged areas include Company, Enterprise Architecture, IT Mapping, Application Portfolio Management, and CMDB.


  The Boldo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Boldo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 38 more developer resources.'
plans:
- name: Boldo Plans Pricing
  plan_count: 2
  slug: boldo-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Boldo Rate Limits
  slug: boldo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Boldo API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 10
  slug: boldo-io-rules
scopes:
- name: Boldo Scopes
  scope_count: 4
  slug: boldo-io-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Boldo Authentication
  slug: boldo-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Boldo Domain Security
  slug: boldo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Boldo Trust Center
  slug: boldo-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: archive-and-restore-assets
  slug: boldo-io-archive-and-restore-assets
  url: https://artifacts.apis.io/boldo-io/skills/boldo-io-archive-and-restore-assets.md
- name: run-an-impact-analysis
  slug: boldo-io-run-an-impact-analysis
  url: https://artifacts.apis.io/boldo-io/skills/boldo-io-run-an-impact-analysis.md
- name: sync-inventory-from-another-system
  slug: boldo-io-sync-inventory-from-another-system
  url: https://artifacts.apis.io/boldo-io/skills/boldo-io-sync-inventory-from-another-system.md
slug: boldo-io
tags:
- Company
- Enterprise Architecture
- IT Mapping
- Application Portfolio Management
- CMDB
- MCP
- Software-as-a-Service
- France
website: https://www.boldo.io/en
---
