---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GroundAPI Agentic Access
  operation_count: 5
  slug: groundapi-net-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.groundapi.net
  baseurl_source: declared
  description: The Finance - Data API from GroundAPI — 1 operation(s) for finance - data.
  name: GroundAPI Finance - Data API
  slug: groundapi-net-finance-data-api
- baseURL: https://api.groundapi.net
  baseurl_source: declared
  description: The Finance - Market API from GroundAPI — 1 operation(s) for finance - market.
  name: GroundAPI Finance - Market API
  slug: groundapi-net-finance-market-api
- baseURL: https://api.groundapi.net
  baseurl_source: declared
  description: The Finance - Search API from GroundAPI — 1 operation(s) for finance - search.
  name: GroundAPI Finance - Search API
  slug: groundapi-net-finance-search-api
- baseURL: https://api.groundapi.net
  baseurl_source: declared
  description: The Finance - Stock API from GroundAPI — 2 operation(s) for finance - stock.
  name: GroundAPI Finance - Stock API
  slug: groundapi-net-finance-stock-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/groundapi-net/capabilities/groundapi-net-capability-edges.yml
  title: GroundAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/groundapi-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/groundapi-net/data-model/groundapi-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groundapi-net-data-model.yml
- group: agent
  href: https://artifacts.apis.io/groundapi-net/agentic-access/groundapi-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groundapi-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/groundapi-net/plans/groundapi-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundapi-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groundapi-net/rules/groundapi-net-rules.yml
  title: ''
  type: Spectral
  url: rules/groundapi-net-rules.yml
- group: design
  href: https://artifacts.apis.io/groundapi-net/vocabulary/groundapi-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groundapi-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/groundapi-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/groundapi-net/authentication/groundapi-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groundapi-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/groundapi-net/errors/groundapi-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groundapi-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groundapi-net/conformance/groundapi-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundapi-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groundapi-net/llms/groundapi-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundapi-net-llms.txt
- group: other
  href: https://artifacts.apis.io/groundapi-net/hosts/groundapi-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groundapi-net-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://groundapi.net/support
- group: commercial
  title: ''
  type: Pricing
  url: https://groundapi.net/pricing
- group: start
  title: ''
  type: Login
  url: https://groundapi.net/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://groundapi.net/documentation
- group: company
  title: ''
  type: Blog
  url: https://groundapi.net/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://groundapi.net/documentation/quick-start
- group: auth
  href: https://artifacts.apis.io/groundapi-net/security/groundapi-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundapi-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groundapi.net/
created: '2026-11-10'
description: GroundAPI provides an AI-native financial data platform offering A‑share market data, technical indicators, financial reports, stock selection, macro data, search, and news. Designed for AI agents, it supports REST API and MCP integration, covering eleven endpoints for market analysis, stock picking, macro trends, and information retrieval. The service targets developers building AI-driven financial applications, delivering comprehensive Chinese market data with robust documentation and pricing plans.
layout: provider
modified: '2026-11-10'
name: GroundAPI
nav: Providers
network: true
overview: 'GroundAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Finance - Data API, Finance - Market API, Finance - Search API, and 1 more. Tagged areas include Company, Finance, Artificial Intelligence, Data, and Market Data.


  The GroundAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  GroundAPI''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: GroundAPI Plans Pricing
  plan_count: 2
  slug: groundapi-net-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: GroundAPI API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 1
  slug: groundapi-net-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 20.6
      score: 13.9
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 44.8
    developer_ergonomics: 45.8
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GroundAPI Authentication
  slug: groundapi-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GroundAPI Domain Security
  slug: groundapi-net-domain-security
  summary_line: TLSv1.3
slug: groundapi-net
tags:
- Company
- Finance
- Artificial Intelligence
- Data
- Market Data
- China
website: https://groundapi.net/
---
