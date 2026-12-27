---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 116
  human_in_the_loop: 0
  name: data.world Agentic Access
  operation_count: 191
  slug: data-world-agentic-access
  summary_line: 191 operations · 116 acting
api_count: 1
apis:
- description: Create, retrieve, update, delete, and download datasets. Manage dataset metadata, links, contributors, and access permissions.
  name: data.world Datasets API
  slug: dataworld-datasets-api
- description: Create, retrieve, update, and delete projects. Link datasets to projects, manage contributors and access controls.
  name: data.world Projects API
  slug: dataworld-projects-api
- description: Execute SQL queries against datasets and projects, describe columns, manage saved queries, and retrieve results in multiple formats.
  name: data.world SQL Query API
  slug: dataworld-sql-query-api
- description: Execute SPARQL queries via GET or POST against datasets. Supports multiple output formats for semantic data querying.
  name: data.world SPARQL Query API
  slug: dataworld-sparql-query-api
- description: Create, search, update, and delete catalog resources by IRI. Manage tables, columns, relationships, collections, business glossaries, and data quality badges.
  name: data.world Metadata Management API
  slug: dataworld-metadata-management-api
- description: Subscribe to dataset, project, and account events to automatically respond to activity on data.world.
  name: data.world Webhooks API
  slug: dataworld-webhooks-api
- description: Ask natural language questions against structured data and receive answers. Enables AI-powered data exploration within the catalog.
  name: data.world Answer API
  slug: dataworld-answer-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: Manage relationships between catalog resources
  name: data.world catalog relationships API
  slug: data-world-catalog-relationships-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The catalog resources API from data.world — 7 operation(s) for catalog resources.
  name: data.world catalog resources API
  slug: data-world-catalog-resources-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The connections API from data.world — 3 operation(s) for connections.
  name: data.world Connections API
  slug: data-world-connections-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: Manage data quality of metadata resources
  name: data.world data quality API
  slug: data-world-data-quality-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The datasets API from data.world — 5 operation(s) for datasets.
  name: data.world Datasets API
  slug: data-world-datasets-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: This API is in active development. Its definition may change frequently and without notice.
  name: data.world Experimental API
  slug: data-world-experimental-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The files API from data.world — 7 operation(s) for files.
  name: data.world Files API
  slug: data-world-files-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The insights API from data.world — 3 operation(s) for insights.
  name: data.world Insights API
  slug: data-world-insights-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The instance admin API from data.world — 3 operation(s) for instance admin.
  name: data.world instance admin API
  slug: data-world-instance-admin-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The legacy catalog - analysis API from data.world — 3 operation(s) for legacy catalog - analysis.
  name: data.world legacy catalog - analysis API
  slug: data-world-legacy-catalog-analysis-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The legacy catalog - collections API from data.world — 2 operation(s) for legacy catalog - collections.
  name: data.world legacy catalog - collections API
  slug: data-world-legacy-catalog-collections-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The legacy catalog - data API from data.world — 8 operation(s) for legacy catalog - data.
  name: data.world legacy catalog - data API
  slug: data-world-legacy-catalog-data-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The legacy catalog - glossary API from data.world — 3 operation(s) for legacy catalog - glossary.
  name: data.world legacy catalog - glossary API
  slug: data-world-legacy-catalog-glossary-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The legacy catalog - properties API from data.world — 1 operation(s) for legacy catalog - properties.
  name: data.world legacy catalog - properties API
  slug: data-world-legacy-catalog-properties-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The legacy catalog - relationships API from data.world — 4 operation(s) for legacy catalog - relationships.
  name: data.world legacy catalog - relationships API
  slug: data-world-legacy-catalog-relationships-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The organizations API from data.world — 2 operation(s) for organizations.
  name: data.world Organizations API
  slug: data-world-organizations-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The projects API from data.world — 4 operation(s) for projects.
  name: data.world Projects API
  slug: data-world-projects-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The queries API from data.world — 14 operation(s) for queries.
  name: data.world Queries API
  slug: data-world-queries-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: Manage authorization requests
  name: data.world requests - authorization API
  slug: data-world-requests-authorization-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: Manage resource requests
  name: data.world requests - resource API
  slug: data-world-requests-resource-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The search API from data.world — 2 operation(s) for search.
  name: data.world Search API
  slug: data-world-search-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The streams API from data.world — 3 operation(s) for streams.
  name: data.world Streams API
  slug: data-world-streams-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The tables API from data.world — 1 operation(s) for tables.
  name: data.world Tables API
  slug: data-world-tables-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The telemetry API from data.world — 1 operation(s) for telemetry.
  name: data.world Telemetry API
  slug: data-world-telemetry-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The topics and comments - resource API from data.world — 7 operation(s) for topics and comments - resource.
  name: data.world topics and comments - resource API
  slug: data-world-topics-and-comments-resource-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The user API from data.world — 8 operation(s) for user.
  name: data.world User API
  slug: data-world-user-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The users API from data.world — 1 operation(s) for users.
  name: data.world Users API
  slug: data-world-users-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The webhooks API from data.world — 4 operation(s) for webhooks.
  name: data.world Webhooks API
  slug: data-world-webhooks-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The DOIs API from data.world — 2 operation(s) for dois.
  name: data.world DO Is API
  slug: data-world-dois-api
- baseURL: https://api.data.world/v0
  baseurl_source: declared
  description: The Service Account API from data.world — 3 operation(s) for service account.
  name: data.world Service Account API
  slug: data-world-service-account-api
artifact_total: 80
collections:
- collection_type: open
  name: data.world Public catalog relationships API
  slug: open-data-world-catalog-relationships-api
- collection_type: open
  name: data.world Public catalog relationships catalog resources API
  slug: open-data-world-catalog-resources-api
- collection_type: open
  name: data.world Public catalog relationships connections API
  slug: open-data-world-connections-api
- collection_type: open
  name: data.world Public catalog relationships data quality API
  slug: open-data-world-data-quality-api
- collection_type: open
  name: data.world Public catalog relationships datasets API
  slug: open-data-world-datasets-api
- collection_type: open
  name: data.world Public catalog relationships DOIs API
  slug: open-data-world-dois-api
- collection_type: open
  name: data.world Public catalog relationships experimental API
  slug: open-data-world-experimental-api
- collection_type: open
  name: data.world Public catalog relationships files API
  slug: open-data-world-files-api
- collection_type: open
  name: data.world Public catalog relationships insights API
  slug: open-data-world-insights-api
- collection_type: open
  name: data.world Public catalog relationships instance admin API
  slug: open-data-world-instance-admin-api
- collection_type: open
  name: data.world Public catalog relationships legacy catalog - analysis API
  slug: open-data-world-legacy-catalog-analysis-api
- collection_type: open
  name: data.world Public catalog relationships legacy catalog - collections API
  slug: open-data-world-legacy-catalog-collections-api
- collection_type: open
  name: data.world Public catalog relationships legacy catalog - data API
  slug: open-data-world-legacy-catalog-data-api
- collection_type: open
  name: data.world Public catalog relationships legacy catalog - glossary API
  slug: open-data-world-legacy-catalog-glossary-api
- collection_type: open
  name: data.world Public catalog relationships legacy catalog - properties API
  slug: open-data-world-legacy-catalog-properties-api
- collection_type: open
  name: data.world Public catalog relationships legacy catalog - relationships API
  slug: open-data-world-legacy-catalog-relationships-api
- collection_type: open
  name: data.world Public catalog relationships organizations API
  slug: open-data-world-organizations-api
- collection_type: open
  name: data.world Public catalog relationships projects API
  slug: open-data-world-projects-api
- collection_type: open
  name: data.world Public catalog relationships queries API
  slug: open-data-world-queries-api
- collection_type: open
  name: data.world Public catalog relationships requests - authorization API
  slug: open-data-world-requests-authorization-api
- collection_type: open
  name: data.world Public catalog relationships requests - resource API
  slug: open-data-world-requests-resource-api
- collection_type: open
  name: data.world Public catalog relationships search API
  slug: open-data-world-search-api
- collection_type: open
  name: data.world Public catalog relationships serviceaccount API
  slug: open-data-world-serviceaccount-api
- collection_type: open
  name: data.world Public catalog relationships streams API
  slug: open-data-world-streams-api
- collection_type: open
  name: data.world Public catalog relationships tables API
  slug: open-data-world-tables-api
- collection_type: open
  name: data.world Public catalog relationships telemetry API
  slug: open-data-world-telemetry-api
- collection_type: open
  name: data.world Public catalog relationships topics and comments - resource API
  slug: open-data-world-topics-and-comments-resource-api
- collection_type: open
  name: data.world Public catalog relationships user API
  slug: open-data-world-user-api
- collection_type: open
  name: data.world Public catalog relationships users API
  slug: open-data-world-users-api
- collection_type: open
  name: data.world Public catalog relationships webhooks API
  slug: open-data-world-webhooks-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.data.world/
- group: other
  href: https://artifacts.apis.io/data-world/capabilities/data-world-capability-edges.yml
  title: data.world Business Capability Map
  type: CapabilityMap
  url: capabilities/data-world-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/data-world/agentic-access/data-world-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/data-world-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/data-world/security/data-world-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/data-world-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/data-world/security/data-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-world-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/data-world/authentication/data-world-authentication.yml
  title: ''
  type: Authentication
  url: authentication/data-world-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.data.world/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.data.world/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.data.world/docs/api-getting-started
- group: build
  title: ''
  type: SDKs
  url: https://developer.data.world/docs/data-world-for-developers
- group: build
  title: ''
  type: PythonSDK
  url: https://developer.data.world/docs/data-world-for-developers
- group: build
  title: ''
  type: RSDK
  url: https://developer.data.world/docs/data-world-for-developers
- group: build
  title: ''
  type: GoSDK
  url: https://developer.data.world/docs/data-world-for-developers
- group: other
  title: ''
  type: JDBC
  url: https://developer.data.world/docs/data-world-for-developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://whatsnew.data.world/
- group: operate
  title: ''
  type: Status
  url: https://status.data.world
- group: operate
  title: ''
  type: Support
  url: https://dataworld.atlassian.net/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://data.world/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.world/legal/terms/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/data-world/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/data-world/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/data-world/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/data-world/terms/data-world-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/data-world-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/data-world/eligibility/data-world-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/data-world-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/data-world/ai-preferences/data-world-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/data-world-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/data-world/data-license/data-world-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/data-world-data-license.yml
created: '2026-06-13'
description: Collaborative data catalog platform with REST APIs for accessing public and private datasets, running SQL and SPARQL queries, managing metadata, and integrating data across projects and organizations. Provides enterprise data governance, lineage, and business glossary capabilities.
examples:
- key_count: 3
  name: Api Examples
  slug: api-examples
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-world.png
json_schemas:
- name: data.world API Schemas
  property_count: 0
  slug: schemas
jsonld:
- class_count: 0
  name: Api Context
  property_count: 17
  slug: api
- class_count: 0
  name: context Context
  property_count: 17
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at api.data.world over HTTP.
  name: data.world MCP Server
  slug: data-world
modified: '2026-06-13'
name: data.world
nav: Providers
network: true
overview: 'data.world publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including catalog relationships API, catalog resources API, Connections API, and 34 more. Tagged areas include Data Catalog, Data Governance, Metadata Management, SPARQL, and SQL.


  The data.world catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  data.world''s developer surface includes authentication, developer portal, documentation, changelog, status page, support, engineering blog, and 19 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 7
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: data.world — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: data-world-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 53.7
    developer_ergonomics: 62.8
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/data-world/data-world-2026-06-20T175628.png
security:
- kind: authentication
  name: data.world Authentication
  slug: data-world-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: data.world Domain Security
  slug: data-world-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: data.world Trust Center
  slug: data-world-trust-center
  summary_line: SOC 2, ISO 27001
slug: data-world
tags:
- Data Catalog
- Data Governance
- Metadata Management
- SPARQL
- SQL
- Open Data
- Collaboration
website: https://www.data.world/
---
