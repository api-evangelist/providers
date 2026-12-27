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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fed-Spend Agentic Access
  operation_count: 2
  slug: fed-spend-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://fed-spend.com/api/v1
  baseurl_source: declared
  description: Contract-specific endpoints
  name: Fed-Spend Contracts API
  slug: fed-spend-com-contracts-api
- baseURL: https://fed-spend.com/api/v1
  baseurl_source: declared
  description: Search for federal contracts, awards, and opportunities
  name: Fed-Spend Search API
  slug: fed-spend-com-search-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/fed-spend-com/capabilities/fed-spend-com-capability-edges.yml
  title: Fed-Spend Business Capability Map
  type: CapabilityMap
  url: capabilities/fed-spend-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fed-spend-com/data-model/fed-spend-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fed-spend-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fed-spend-com/agentic-access/fed-spend-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fed-spend-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fed-spend-com/rules/fed-spend-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fed-spend-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fed-spend-com/vocabulary/fed-spend-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fed-spend-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fed-spend-com/errors/fed-spend-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fed-spend-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fed-spend-com/conformance/fed-spend-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fed-spend-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fed-spend-com/llms/fed-spend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fed-spend-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fed-spend-com/hosts/fed-spend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fed-spend-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fed-spend-com/vendors/fed-spend-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fed-spend-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fed-spend.com/pricing
- group: start
  title: ''
  type: Login
  url: https://fed-spend.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://fed-spend.com/docs
- group: company
  title: ''
  type: Blog
  url: https://fed-spend.com/blog
- group: auth
  href: https://artifacts.apis.io/fed-spend-com/security/fed-spend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fed-spend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fed-spend.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fed-spend.com/openapi.json
  - status: 401
    url: https://fed-spend.com/api/mcp
  - status: 200
    url: https://fed-spend.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Fed-Spend provides a federal spending intelligence platform that aggregates and analyzes US government contract data, offering searchable databases, real-time alerts, and AI‑powered insights for contractors and analysts. It covers over $7 trillion in spending, includes CPARS, GAO protest history, and set‑aside opportunities, positioning itself as an alternative to Bloomberg Government and GovWin.
image: https://fed-spend.com/opengraph-image?76fdc4b597b6a299
json_schemas:
- name: ContractResponse
  property_count: 0
  slug: fed-spend-com-contract-response
- name: SearchRequest
  property_count: 0
  slug: fed-spend-com-search-request
- name: SearchResponse
  property_count: 0
  slug: fed-spend-com-search-response
layout: provider
modified: '2026-11-07'
name: Fed-Spend
nav: Providers
network: true
overview: 'Fed-Spend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Contracts API and Search API. Tagged areas include Business Intelligence, Government, Federal Spending, Data Analytics, and Contract Intelligence.


  The Fed-Spend catalog on APIs.io includes 1 Spectral governance ruleset.


  Fed-Spend''s developer surface includes pricing, documentation, engineering blog, and 13 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Fed-Spend API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: fed-spend-com-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 30.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Fed-Spend Domain Security
  slug: fed-spend-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fed-spend-com
tags:
- Business Intelligence
- Government
- Federal Spending
- Data Analytics
- Contract Intelligence
- Company
website: https://fed-spend.com/
---
