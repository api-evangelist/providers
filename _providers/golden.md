---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Golden Agentic Access
  operation_count: 8
  slug: golden-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://golden.com/api/v2/public
  baseurl_source: declared
  description: The Entity API API from Golden — 2 operation(s) for entity api.
  name: Golden Entity API
  phrasing_intents:
  - id: public_api_entities_list
    intent: List entities
    question: Which entities exist in Golden?
  - id: public_api_entities_retrieve
    intent: Get an entity
    question: How do I look up one entity by ID?
  phrasing_ops: 2
  slug: golden-entity-api-api
- baseURL: https://golden.com/api/v2/public
  baseurl_source: declared
  description: The Query API API from Golden — 2 operation(s) for query api.
  name: Golden Query API
  phrasing_intents:
  - id: public_api_queries_results_list
    intent: Get the results of a saved query
    question: How do I fetch the results of a saved query by its ID?
  - id: public_api_queries_permalink_list
    intent: Get the results of a query from its permalink
    question: How do I run a query using its permalink?
  phrasing_ops: 2
  slug: golden-query-api-api
- baseURL: https://golden.com/api/v2/public
  baseurl_source: declared
  description: The Schema API API from Golden — 4 operation(s) for schema api.
  name: Golden Schema API
  phrasing_intents:
  - id: public_api_schema_entityTypes_list
    intent: List entity types in the data schema
    question: Which entity types are defined in the Golden data schema?
  - id: public_api_schema_entityTypes_retrieve
    intent: Get an entity type's schema
    question: What fields does a particular entity type define?
  - id: public_api_schema_predicates_list
    intent: List predicates in the data schema
    question: Which predicates are available in the data schema?
  - id: public_api_schema_predicates_retrieve
    intent: Get a predicate's schema
    question: What does a particular predicate define?
  phrasing_ops: 4
  slug: golden-schema-api-api
artifact_total: 16
collections:
- collection_type: open
  name: Golden API v2 Entity API API
  slug: open-golden-entity-api-api
- collection_type: open
  name: Golden API v2 Entity API Query API API
  slug: open-golden-query-api-api
- collection_type: open
  name: Golden API v2 Entity API Schema API API
  slug: open-golden-schema-api-api
common:
- group: company
  title: ''
  type: Blog
  url: https://golden.com/news/
- group: company
  title: ''
  type: Website
  url: https://www.golden.com/
- group: other
  href: https://artifacts.apis.io/golden/overlays/golden-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/golden-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.golden.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.golden.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.golden.com
- group: start
  title: ''
  type: GettingStarted
  url: https://goldenhq.notion.site/goldenhq/Golden-Guide-1eef7518f3ca43da8d6ee4d54307801b
- group: operate
  title: ''
  type: Support
  url: https://support.golden.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://golden.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://golden.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goldenrecursion
- group: commercial
  title: ''
  type: TermsOfService
  url: https://golden.com/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://golden.com/about/privacy-policy
- group: auth
  href: https://artifacts.apis.io/golden/authentication/golden-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golden-authentication.yml
- group: design
  href: https://artifacts.apis.io/golden/errors/golden-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/golden-problem-types.yml
- group: design
  href: https://artifacts.apis.io/golden/conventions/golden-conventions.yml
  title: ''
  type: Conventions
  url: conventions/golden-conventions.yml
- group: design
  href: https://artifacts.apis.io/golden/data-model/golden-data-model.yml
  title: ''
  type: DataModel
  url: data-model/golden-data-model.yml
- group: design
  href: https://artifacts.apis.io/golden/lifecycle/golden-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/golden-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golden/conformance/golden-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golden-conformance.yml
- group: agent
  href: https://artifacts.apis.io/golden/mcp/golden-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/golden-mcp.yml
- group: build
  href: https://artifacts.apis.io/golden/mcp/golden-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/golden-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/golden/llms/golden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golden-llms.txt
- group: agent
  href: https://artifacts.apis.io/golden/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/golden/packages/golden-packages.yml
  title: ''
  type: Packages
  url: packages/golden-packages.yml
- group: commercial
  href: https://artifacts.apis.io/golden/plans/golden-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golden-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/golden/rate-limits/golden-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/golden-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/golden/agentic-access/golden-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/golden-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/golden/security/golden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golden-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/golden/terms/golden-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/golden-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/golden/privacy/golden-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/golden-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/golden/eligibility/golden-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/golden-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/golden/ai-preferences/golden-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/golden-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/golden/data-license/golden-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/golden-data-license.yml
created: '2026-07-17'
description: 'Golden is a company-data and knowledge-graph platform that builds a continuously updated, citation-backed map of companies, technologies, people, and the relationships between them. The Golden Public API v2 gives developers programmatic, read access to that knowledge graph: retrieve entities and their properties, resolve the schema of entity types and predicates, and run natural-language Queries that return curated, source-cited lists of entities (for example, "companies in the artificial intelligence industry"). Authentication is via an API key passed in the `apikey` header, responses are cursor-paginated, and the API is documented with an OpenAPI 3.1 specification. Golden was founded in San Francisco in 2017 by Jude Gomila, raised roughly $59.5M led by a16z with DCVC, Founders Fund, Gigafund and SV Angel participating, and was acquired by financial- crime-intelligence firm ComplyAdvantage in April 2024; the product site, self-serve plans and the Public API v2 host remain
  live and reachable.'
finops:
- has_sources: true
  method: derived
  name: Golden Finops
  primary_unit: subscription
  service_category: ''
  slug: golden-finops
  template: false
image: https://golden.com/static/images/38d57130206f78fb48c9.png
layout: provider
modified: '2026-10-06'
name: Golden
nav: Providers
network: true
overview: 'Golden publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Entity API, Query API, and Schema API. Tagged areas include Company, Knowledge Graph, Company Data, Data, and Entities.


  The Golden catalog on APIs.io includes 1 Spectral governance ruleset.


  Golden''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Golden Plans Pricing
  plan_count: 4
  slug: golden-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Golden Rate Limits
  slug: golden-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Golden API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: golden-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 46.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.24
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 21.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/golden/golden-2026-07-25T220025.png
security:
- kind: authentication
  name: Golden Authentication
  slug: golden-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Golden Domain Security
  slug: golden-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Explore the Golden schema (entity types and predicates)
  slug: golden-explore-schema
  url: https://artifacts.apis.io/golden/skills/golden-explore-schema.md
- name: Look up an entity and its properties
  slug: golden-lookup-entity
  url: https://artifacts.apis.io/golden/skills/golden-lookup-entity.md
- name: Run a Golden Query and read its results
  slug: golden-run-query
  url: https://artifacts.apis.io/golden/skills/golden-run-query.md
slug: golden
tags:
- Company
- Knowledge Graph
- Company Data
- Data
- Entities
- Artificial Intelligence
- Search
- Business Intelligence
website: https://www.golden.com/
---
