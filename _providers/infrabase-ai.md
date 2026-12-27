---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public read-only JSON API for querying the Infrabase.ai directory of AI infrastructure products.
  name: Infrabase AI Query API
  slug: infrabase-ai-query-api
- description: 'Andersson-Larsson Holding AB API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Andersson-Larsson Holding AB API
  slug: infrabase-ai-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/infrabase-ai/rules/infrabase-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/infrabase-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/infrabase-ai/json-ld/infrabase-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infrabase-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/infrabase-ai/vocabulary/infrabase-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infrabase-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infrabase-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infrabase-ai/data-model/infrabase-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infrabase-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/infrabase-ai/conformance/infrabase-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infrabase-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infrabase-ai/llms/infrabase-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infrabase-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/infrabase-ai/mcp/infrabase-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infrabase-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/infrabase-ai/hosts/infrabase-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infrabase-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/infrabase-ai/vendors/infrabase-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infrabase-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://infrabase.ai/api/query/docs
- group: auth
  href: https://artifacts.apis.io/infrabase-ai/security/infrabase-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infrabase-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infrabase.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://infrabase.ai/mcp
- group: company
  title: ''
  type: Blog
  url: https://infrabase.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infrabase.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infrabase.ai/terms
coverage:
  checked: '2026-11-12'
  detail: The provider offers a public read‑only query API but only plain‑text documentation without an OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://infrabase.ai/api/query/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Infrabase.ai is a directory for discovering AI infrastructure tools and services, operated by Andersson-Larsson Holding AB in Sweden. It aggregates information on agents, audio, fine‑tuning, frameworks, inference APIs, media generation, observability, prompt engineering, and vector databases, providing pricing, comparisons, and editorial content to help users select appropriate AI solutions.
image: https://infrabase.ai/opengraph.png
json_schemas:
- name: GetApiQueryPricesResponse
  property_count: 7
  slug: infrabase-ai-get-api-query-prices-response
- name: GetApiQueryResponse
  property_count: 5
  slug: infrabase-ai-get-api-query-response
- name: PostApiFeaturedRequestsRequest
  property_count: 5
  slug: infrabase-ai-post-api-featured-requests-request
- name: PostApiFeaturedRequestsResponse
  property_count: 3
  slug: infrabase-ai-post-api-featured-requests-response
jsonld:
- class_count: 4
  name: Infrabase Ai Context
  property_count: 19
  slug: infrabase-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at infrabase.ai.
  name: Andersson-Larsson Holding AB MCP Server
  slug: infrabase-ai-mcp-yml
modified: '2026-11-12'
name: Andersson-Larsson Holding AB
nav: Providers
network: true
overview: 'Andersson-Larsson Holding AB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Infrastructure, Tools, and Sweden.


  The Andersson-Larsson Holding AB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Andersson-Larsson Holding AB''s developer surface includes documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Andersson-Larsson Holding AB API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: infrabase-ai-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 23.3
    developer_ergonomics: 24.9
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infrabase-ai/infrabase-ai-2026-12-08T220530.png
security:
- kind: domain-security
  name: Andersson-Larsson Holding AB Domain Security
  slug: infrabase-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infrabase-ai
tags:
- Artificial Intelligence
- Directory
- Infrastructure
- Tools
- Sweden
website: https://infrabase.ai/
---
