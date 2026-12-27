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
  name: Golden Recursion Agentic Access
  operation_count: 8
  slug: golden-recursion-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://golden.com/api/v2/public
  baseurl_source: declared
  description: The Entity API API from Golden Recursion — 2 operation(s) for entity api.
  name: Golden Recursion Entity API
  phrasing_intents:
  - id: public_api_entities_list
    intent: List entities
    question: Which entities exist in my Golden account?
  - id: public_api_entities_retrieve
    intent: Get an entity
    question: How do I look up one entity by ID?
  phrasing_ops: 2
  slug: golden-recursion-entity-api-api
- baseURL: https://golden.com/api/v2/public
  baseurl_source: declared
  description: The Query API API from Golden Recursion — 2 operation(s) for query api.
  name: Golden Recursion Query API
  phrasing_intents:
  - id: public_api_queries_results_list
    intent: Get the results of a saved query
    question: How do I fetch the results of a saved query by its ID?
  - id: public_api_queries_permalink_list
    intent: Get the results of a query from its permalink
    question: How do I run a query using its permalink?
  phrasing_ops: 2
  slug: golden-recursion-query-api-api
- baseURL: https://golden.com/api/v2/public
  baseurl_source: declared
  description: The Schema API API from Golden Recursion — 4 operation(s) for schema api.
  name: Golden Recursion Schema API
  phrasing_intents:
  - id: public_api_schema_entityTypes_list
    intent: List entity types in the schema
    question: Which entity types are defined in the Golden schema?
  - id: public_api_schema_entityTypes_retrieve
    intent: Get one entity type definition
    question: What fields and constraints does a specific entity type have?
  - id: public_api_schema_predicates_list
    intent: List predicates in the schema
    question: Which predicates are defined in the Golden schema?
  - id: public_api_schema_predicates_retrieve
    intent: Get one predicate definition
    question: What does a specific predicate constrain in the schema?
  phrasing_ops: 4
  slug: golden-recursion-schema-api-api
arazzos:
- description: Introspect the predicate schema, search entities by type, then retrieve the full cited entity.
  name: Golden — discover schema then enrich an entity
  slug: golden-recursion-enrich-entity
- description: Resolve a saved Golden query by its permalink and page through its entity results.
  name: Golden — run a saved query by permalink
  slug: golden-recursion-saved-query
artifact_total: 18
collections:
- collection_type: open
  name: Golden API v2 Entity API API
  slug: open-golden-recursion-entity-api-api
- collection_type: open
  name: Golden API v2 Entity API Query API API
  slug: open-golden-recursion-query-api-api
- collection_type: open
  name: Golden API v2 Entity API Schema API API
  slug: open-golden-recursion-schema-api-api
common:
- group: company
  title: ''
  type: Blog
  url: https://golden.com/news/
- group: company
  title: ''
  type: Website
  url: https://www.golden.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://golden.com/product/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.golden.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.golden.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://golden.com/product/api
- group: operate
  title: ''
  type: Support
  url: https://goldenhq.notion.site/goldenhq/Golden-Guide-1eef7518f3ca43da8d6ee4d54307801b
- group: operate
  title: ''
  type: HelpCenter
  url: https://goldenhq.notion.site/goldenhq/Golden-Guide-1eef7518f3ca43da8d6ee4d54307801b
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goldenrecursion
- group: commercial
  title: ''
  type: Pricing
  url: https://golden.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://golden.com/signup
- group: start
  title: ''
  type: Login
  url: https://golden.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://golden.com/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://golden.com/about/privacy-policy
- group: auth
  href: https://artifacts.apis.io/golden-recursion/authentication/golden-recursion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golden-recursion-authentication.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/conventions/golden-recursion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/golden-recursion-conventions.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/errors/golden-recursion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/golden-recursion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/lifecycle/golden-recursion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/golden-recursion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/conformance/golden-recursion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golden-recursion-conformance.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/data-model/golden-recursion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/golden-recursion-data-model.yml
- group: build
  href: https://artifacts.apis.io/golden-recursion/packages/golden-recursion-packages.yml
  title: ''
  type: Packages
  url: packages/golden-recursion-packages.yml
- group: build
  href: https://artifacts.apis.io/golden-recursion/packages/golden-recursion-packages.yml
  title: ''
  type: SDKs
  url: packages/golden-recursion-packages.yml
- group: agent
  href: https://artifacts.apis.io/golden-recursion/mcp/golden-recursion-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/golden-recursion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/golden-recursion/llms/golden-recursion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golden-recursion-llms.txt
- group: other
  href: https://artifacts.apis.io/golden-recursion/overlays/golden-recursion-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/golden-recursion-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/golden-recursion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/arazzo/golden-recursion-enrich-entity.yml
  title: Discover schema then enrich an entity
  type: Arazzo
  url: arazzo/golden-recursion-enrich-entity.yml
- group: design
  href: https://artifacts.apis.io/golden-recursion/arazzo/golden-recursion-saved-query.yml
  title: Run a saved query by permalink
  type: Arazzo
  url: arazzo/golden-recursion-saved-query.yml
- group: agent
  href: https://artifacts.apis.io/golden-recursion/agentic-access/golden-recursion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/golden-recursion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/golden-recursion/security/golden-recursion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golden-recursion-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/golden-recursion/plans/golden-recursion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golden-recursion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/golden-recursion/rate-limits/golden-recursion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/golden-recursion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/golden-recursion/terms/golden-recursion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/golden-recursion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/golden-recursion/privacy/golden-recursion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/golden-recursion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/golden-recursion/eligibility/golden-recursion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/golden-recursion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/golden-recursion/ai-preferences/golden-recursion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/golden-recursion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/golden-recursion/data-license/golden-recursion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/golden-recursion-data-license.yml
created: '2026-07-17'
description: 'Golden Recursion Inc. builds Golden, a San Francisco company using machine intelligence to construct a self-building knowledge graph of millions of connected entities — companies, people, venture-capital firms and products — each described by structured, cited properties. The Golden API v2 gives developers read-only, programmatic access to the same data that powers the Golden Query Tool: retrieve entities and their cited properties, pull the results of saved queries by ID or permalink, and introspect the entity-type and predicate schema. Responses are structured JSON with underlying source citations so every value can be traced. Authentication is a simple apikey header. Golden also published godel, an open-source Python SDK for its separate golden.xyz protocol GraphQL API. Backed by a16z ($59.5M raised); Golden was acquired by ComplyAdvantage on 2024-04-24 and golden.com now serves an acquisition notice, though the API v2 endpoints and the Scalar API reference at docs.golden.com
  remain live and were re-verified 2026-08-14.'
finops:
- has_sources: true
  method: derived
  name: Golden Recursion Finops
  primary_unit: subscription
  service_category: ''
  slug: golden-recursion-finops
  template: false
image: https://golden.com/static/images/38d57130206f78fb48c9.png
layout: provider
modified: '2026-10-06'
name: Golden Recursion
nav: Providers
network: true
overview: 'Golden Recursion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Entity API, Query API, and Schema API. Tagged areas include Company, Knowledge Graph, Data Enrichment, Entity Data, and Company Data.


  The Golden Recursion catalog on APIs.io includes 1 Spectral governance ruleset.


  Golden Recursion''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Golden Recursion Plans Pricing
  plan_count: 4
  slug: golden-recursion-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Golden Recursion Rate Limits
  slug: golden-recursion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Golden Recursion API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: golden-recursion-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 55.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.82
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 55.8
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
screenshot: https://apis.io/screenshots/golden-recursion/golden-recursion-2026-07-25T220029.png
security:
- kind: authentication
  name: Golden Recursion Authentication
  slug: golden-recursion-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Golden Recursion Domain Security
  slug: golden-recursion-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Enrich an entity from Golden
  slug: golden-recursion-enrich-entity
  url: https://artifacts.apis.io/golden-recursion/skills/golden-recursion-enrich-entity.md
- name: Explore the Golden schema
  slug: golden-recursion-explore-schema
  url: https://artifacts.apis.io/golden-recursion/skills/golden-recursion-explore-schema.md
- name: Run a saved Golden query
  slug: golden-recursion-run-saved-query
  url: https://artifacts.apis.io/golden-recursion/skills/golden-recursion-run-saved-query.md
slug: golden-recursion
tags:
- Company
- Knowledge Graph
- Data Enrichment
- Entity Data
- Company Data
- Artificial Intelligence
- Semantic Web
- Data
website: https://www.golden.com/
---
