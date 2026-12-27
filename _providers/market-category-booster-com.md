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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Market Category Booster Agentic Access
  operation_count: 4
  slug: market-category-booster-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://market-category-booster.com
  baseurl_source: declared
  description: The Categorizations API from Market Category Booster — 1 operation(s) for categorizations.
  name: Market Category Booster Categorizations API
  slug: market-category-booster-com-categorizations-api
- baseURL: https://market-category-booster.com
  baseurl_source: declared
  description: The service API from Market Category Booster — 2 operation(s) for service.
  name: Market Category Booster Service API
  slug: market-category-booster-com-service-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/market-category-booster-com/agentic-access/market-category-booster-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/market-category-booster-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/market-category-booster-com/rules/market-category-booster-com-rules.yml
  title: ''
  type: Spectral
  url: rules/market-category-booster-com-rules.yml
- group: design
  href: https://artifacts.apis.io/market-category-booster-com/json-ld/market-category-booster-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/market-category-booster-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/market-category-booster-com/vocabulary/market-category-booster-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/market-category-booster-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/market-category-booster-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/market-category-booster-com/data-model/market-category-booster-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/market-category-booster-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/market-category-booster-com/errors/market-category-booster-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/market-category-booster-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/market-category-booster-com/conformance/market-category-booster-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/market-category-booster-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/market-category-booster-com/llms/market-category-booster-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/market-category-booster-com-llms.txt
- group: other
  href: https://artifacts.apis.io/market-category-booster-com/a2a/market-category-booster-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/market-category-booster-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/market-category-booster-com/mcp/market-category-booster-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/market-category-booster-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/market-category-booster-com/mcp/market-category-booster-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/market-category-booster-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/market-category-booster-com/hosts/market-category-booster-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/market-category-booster-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/market-category-booster-com/authentication/market-category-booster-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/market-category-booster-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/market-category-booster-com/security/market-category-booster-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/market-category-booster-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://market-category-booster.com/
- group: docs
  title: ''
  type: Documentation
  url: https://market-category-booster.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://market-category-booster.com/redoc
- group: operate
  title: ''
  type: Contact
  url: https://market-category-booster.com/
created: '2026-11-17'
description: Market Category Booster provides a marketplace taxonomy service that categorizes product descriptions into hierarchical category paths. It operates via a pay-per-call model without requiring user accounts or API keys, using MCP tools for payment and interaction. The API supports REST and MCP endpoints, offering up to 14,000 token budgets per request to traverse taxonomy levels. This service enables developers to integrate automated product categorization into their applications, supporting multiple store taxonomies such as Amazon, eBay, and Shopify.
json_schemas:
- name: ProductCategorizationOut
  property_count: 6
  slug: market-category-booster-com-product-categorization-out
- name: ProductQuery
  property_count: 2
  slug: market-category-booster-com-product-query
- name: Product
  property_count: 4
  slug: market-category-booster-com-product
jsonld:
- class_count: 6
  name: Market Category Booster Com Context
  property_count: 20
  slug: market-category-booster-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at market-category-booster.com.
  name: Market Category Booster MCP Server
  slug: market-category-booster-com-mcp-yml
modified: '2026-11-17'
name: Market Category Booster
nav: Providers
network: true
overview: 'Market Category Booster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Categorizations API and Service API. Tagged areas include Marketplace, Taxonomy, MCP, and Product Categorization.


  The Market Category Booster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Market Category Booster''s developer surface includes authentication, documentation, API reference, and 16 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Market Category Booster API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: market-category-booster-com-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 34.2
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/market-category-booster-com/market-category-booster-com-2026-12-08T230129.png
security:
- kind: authentication
  name: Market Category Booster Authentication
  slug: market-category-booster-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Market Category Booster Domain Security
  slug: market-category-booster-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: categorize-product
  slug: market-category-booster-com-categorize-product
  url: https://artifacts.apis.io/market-category-booster-com/skills/market-category-booster-com-categorize-product.md
slug: market-category-booster-com
tags:
- Marketplace
- Taxonomy
- MCP
- Product Categorization
website: https://market-category-booster.com/
---
