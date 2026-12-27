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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 1
  name: WarpSearch Agentic Access
  operation_count: 114
  slug: warpsearch-io-agentic-access
  summary_line: 114 operations · 66 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Auth API from WarpSearch, for auth.
  name: WarpSearch Auth API
  slug: warpsearch-io-auth-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Collections API from WarpSearch, for collections.
  name: WarpSearch Collections API
  slug: warpsearch-io-collections-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Compat API from WarpSearch, for compat.
  name: WarpSearch Compat API
  slug: warpsearch-io-compat-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Count API from WarpSearch, for count.
  name: WarpSearch Count API
  slug: warpsearch-io-count-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Graph API from WarpSearch, for graph.
  name: WarpSearch Graph API
  slug: warpsearch-io-graph-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Match API from WarpSearch, for match.
  name: WarpSearch Match API
  slug: warpsearch-io-match-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Mcp API from WarpSearch, for mcp.
  name: WarpSearch MCP API
  slug: warpsearch-io-mcp-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Openapi.yaml API from WarpSearch, for openapi.yaml.
  name: WarpSearch Openapi.yaml API
  slug: warpsearch-io-openapi-yaml-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Search API from WarpSearch, for search.
  name: WarpSearch Search API
  slug: warpsearch-io-search-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The Usage API from WarpSearch, for usage.
  name: WarpSearch Usage API
  slug: warpsearch-io-usage-api
- baseURL: https://api.warpsearch.io
  baseurl_source: declared
  description: The WarpSearch Gateway Search API API from WarpSearch, for warpsearch gateway search api.
  name: WarpSearch WarpSearch Gateway Search API
  slug: warpsearch-io-warpsearch-gateway-search-api-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/warpsearch-io/agentic-access/warpsearch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warpsearch-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/warpsearch-io/plans/warpsearch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warpsearch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warpsearch-io/rules/warpsearch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/warpsearch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/warpsearch-io/json-ld/warpsearch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/warpsearch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/warpsearch-io/vocabulary/warpsearch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warpsearch-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/warpsearch-io/data-model/warpsearch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warpsearch-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/warpsearch-io/authentication/warpsearch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warpsearch-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/warpsearch-io/errors/warpsearch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warpsearch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warpsearch-io/conformance/warpsearch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warpsearch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/warpsearch-io/llms/warpsearch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warpsearch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/warpsearch-io/mcp/warpsearch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/warpsearch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/warpsearch-io/well-known/warpsearch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warpsearch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/warpsearch-io/hosts/warpsearch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/warpsearch-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://warpsearch.io/terms
- group: start
  title: ''
  type: Sandbox
  url: https://warpsearch.io/console/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://warpsearch.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://warpsearch.io/pricing
- group: start
  title: ''
  type: Login
  url: https://warpsearch.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://warpsearch.io/docs/
- group: company
  title: ''
  type: Blog
  url: https://warpsearch.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://warpsearch.io/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.warpsearch.io`
- group: docs
  title: ''
  type: APIReference
  url: https://warpsearch.io/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/warpsearch-io/security/warpsearch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warpsearch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warpsearch.io/
created: '2026-12-24'
description: WarpSearch provides serverless keyword and vector search APIs designed for AI‑enabled applications. It offers usage‑based pricing starting at $10 per month and supports Elasticsearch, OpenSearch, and Solr query interfaces. The platform emphasizes low‑cost, scalable search with features like geo‑search, graph queries, and customizable ranking, targeting developers building intelligent search experiences.
image: https://warpsearch.io/assets/og/default-v4.webp
json_schemas:
- name: CollectionInfo
  property_count: 28
  slug: warpsearch-io-collection-info
- name: GraphExpandRequest
  property_count: 24
  slug: warpsearch-io-graph-expand-request
- name: GraphPathsRequest
  property_count: 17
  slug: warpsearch-io-graph-paths-request
- name: SearchRequest
  property_count: 31
  slug: warpsearch-io-search-request
- name: SearchResult
  property_count: 18
  slug: warpsearch-io-search-result
- name: TextQuery
  property_count: 24
  slug: warpsearch-io-text-query
jsonld:
- class_count: 40
  name: Warpsearch Io Context
  property_count: 261
  slug: warpsearch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.warpsearch.io.
  name: WarpSearch MCP Server
  slug: warpsearch-io-mcp-yml
modified: '2026-12-24'
name: WarpSearch
nav: Providers
network: true
overview: 'WarpSearch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Collections API, Compat API, and 8 more. Tagged areas include Search, Artificial Intelligence, Serverless, Vectors, and Keyword.


  The WarpSearch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WarpSearch''s developer surface includes authentication, sandbox, pricing, documentation, engineering blog, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: WarpSearch Plans Pricing
  plan_count: 3
  slug: warpsearch-io-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: WarpSearch API Rules
  rule_count: 40
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 9
  slug: warpsearch-io-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 58.1
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: WarpSearch Authentication
  slug: warpsearch-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: WarpSearch Domain Security
  slug: warpsearch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: warpsearch-io
tags:
- Search
- Artificial Intelligence
- Serverless
- Vectors
- Keyword
website: https://warpsearch.io/
---
