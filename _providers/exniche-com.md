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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: exNiche Agentic Access
  operation_count: 8
  slug: exniche-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: Remote streamable HTTP MCP server with tools to search products, check a product link, read price history and price drops, set price and restock watches, leave standing orders, find retailers and list
  name: exNiche MCP Server
  slug: exniche-mcp
- description: Agent2Agent JSON-RPC endpoint (message/send, no auth) where a text message is a product search and a product page address checks that page; described by the agent card on exniche.com.
  name: exNiche A2A Agent
  slug: exniche-a2a
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Check API from exNiche, for check.
  name: exNiche Check API
  slug: exniche-com-check-api
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Gaps API from exNiche, for gaps.
  name: exNiche Gaps API
  slug: exniche-com-gaps-api
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Keys API from exNiche, for keys.
  name: exNiche Keys API
  slug: exniche-com-keys-api
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Live API from exNiche, for live.
  name: exNiche Live API
  slug: exniche-com-live-api
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Requests API from exNiche, for requests.
  name: exNiche Requests API
  slug: exniche-com-requests-api
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Retailers API from exNiche, for retailers.
  name: exNiche Retailers API
  slug: exniche-com-retailers-api
- baseURL: https://exniche.com
  baseurl_source: declared
  description: The Search API from exNiche, for search.
  name: exNiche Search API
  slug: exniche-com-search-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/exniche-com/agentic-access/exniche-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exniche-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/exniche-com/rate-limits/exniche-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exniche-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exniche-com/plans/exniche-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exniche-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/rules/exniche-com-rules.yml
  title: ''
  type: Spectral
  url: rules/exniche-com-rules.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/json-ld/exniche-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exniche-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/exniche-com/vocabulary/exniche-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exniche-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exniche-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/data-model/exniche-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exniche-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/conventions/exniche-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exniche-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/exniche-com/authentication/exniche-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exniche-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/lifecycle/exniche-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exniche-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/errors/exniche-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/exniche-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/errors/exniche-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exniche-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exniche-com/conformance/exniche-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exniche-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exniche-com/llms/exniche-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exniche-com-llms.txt
- group: other
  href: https://artifacts.apis.io/exniche-com/a2a/exniche-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exniche-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/exniche-com/mcp/exniche-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/exniche-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/exniche-com/well-known/exniche-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exniche-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exniche-com/hosts/exniche-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exniche-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/exniche-com/integrations/exniche-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exniche-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exniche-com/vendors/exniche-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exniche-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exniche-com/security/exniche-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exniche-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exniche.com/
- group: docs
  title: ''
  type: Documentation
  url: https://exniche.com/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://exniche.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://exniche.com/llms-full.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://exniche.com/gateway
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exniche.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exniche.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://exniche.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://exniche.com/privacy
created: '2026-12-23'
description: exNiche is product search built for AI shopping agents, operated by Lucas James trading as exNiche in Victoria, Australia. It searches recorded listings from big retailers and well-known brand stores (deepest in Australia, then the US), keeps its own price history for each listing, reports real price drops this week, and emails shoppers when a price falls or a product comes back. It is served as a free keyless REST API, a remote MCP server and an A2A agent, with paid live reads over x402.
json_schemas:
- name: Product
  property_count: 12
  slug: exniche-com-product
jsonld:
- class_count: 1
  name: Exniche Com Context
  property_count: 12
  slug: exniche-com-context
layout: provider
mcp_servers:
- description: ''
  name: exNiche MCP Server
  slug: mcp
modified: '2026-12-23'
name: exNiche
nav: Providers
network: true
overview: 'exNiche publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Check API, Gaps API, Keys API, and 6 more. Tagged areas include Company, Shopping, Product Search, E-Commerce, and Price Tracking.


  The exNiche catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  exNiche''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, and 26 more developer resources.'
plans:
- name: exNiche Plans Pricing
  plan_count: 2
  slug: exniche-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: exNiche Rate Limits
  slug: exniche-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: exNiche API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: exniche-com-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.2
    catalog_earned_first_party: 20.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: exNiche Authentication
  slug: exniche-com-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: exNiche Domain Security
  slug: exniche-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: explore-product-gaps
  slug: exniche-com-explore-product-gaps
  url: https://artifacts.apis.io/exniche-com/skills/exniche-com-explore-product-gaps.md
- name: find-and-verify-product
  slug: exniche-com-find-and-verify-product
  url: https://artifacts.apis.io/exniche-com/skills/exniche-com-find-and-verify-product.md
slug: exniche-com
tags:
- Company
- Shopping
- Product Search
- E-Commerce
- Price Tracking
- AI Agents
- MCP
- Retail
website: https://exniche.com/
---
