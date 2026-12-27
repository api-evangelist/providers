---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tenmomo Agentic Access
  operation_count: 6
  slug: tenmomo-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: Generate a cashback activation link for a store on behalf of a Tenmomo user, authenticated with the user's Tenmomo API key (bearer sk-tm-...).
  name: Tenmomo Activate API
  slug: tenmomo-com-activate-api
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: List Tenmomo shopping categories and the cashback-eligible stores in each, read-only and with no authentication required.
  name: Tenmomo Categories API
  slug: tenmomo-com-categories-api
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: Find active, checkout-tested coupon codes and deals, optionally filtered by store or keyword, read-only and with no authentication required.
  name: Tenmomo Deals API
  slug: tenmomo-com-deals-api
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: Search cashback-eligible stores and read a store's cashback rates, tiers and active coupons, read-only and with no authentication required.
  name: Tenmomo Stores API
  slug: tenmomo-com-stores-api
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI agents search cashback stores, read live cashback rates and deals, list categories, and generate cashback activation links. Advertis
  name: Tenmomo MCP Server
  slug: tenmomo-com-mcp
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/tenmomo-com/rate-limits/tenmomo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tenmomo-com-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/tenmomo-com/capabilities/tenmomo-com-capability-edges.yml
  title: Tenmomo Business Capability Map
  type: CapabilityMap
  url: capabilities/tenmomo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/well-known/tenmomo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenmomo-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/tenmomo-com/integrations/tenmomo-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tenmomo-com-integration-edges.yml
- group: company
  title: ''
  type: X-PressOpenData
  url: https://tenmomo.com/press
- group: agent
  title: ''
  type: LLMsTxt
  url: https://tenmomo.com/llms.txt
- group: build
  title: ''
  type: X-CheckoutTestedCodesFeed
  url: https://tenmomo.com/ext/v1/codes.json
- group: other
  title: ''
  type: X-StoresFeed
  url: https://tenmomo.com/feed/stores.json
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/agentic-access/tenmomo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenmomo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/rules/tenmomo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tenmomo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/json-ld/tenmomo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenmomo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenmomo-com/vocabulary/tenmomo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenmomo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/data-model/tenmomo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenmomo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/errors/tenmomo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenmomo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/conformance/tenmomo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenmomo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/llms/tenmomo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenmomo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tenmomo-com/hosts/tenmomo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenmomo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenmomo-com/vendors/tenmomo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenmomo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenmomo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenmomo.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://tenmomo.com/login
- group: company
  title: ''
  type: Blog
  url: https://tenmomo.com/blog
- group: auth
  href: https://artifacts.apis.io/tenmomo-com/authentication/tenmomo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenmomo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tenmomo-com/security/tenmomo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenmomo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenmomo.com/
- group: other
  title: ''
  type: APIsJSON
  url: https://tenmomo.com/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://tenmomo.com/.well-known/api-catalog
created: '2026-11-26'
description: Tenmomo is a cashback site operated by Tenmomo LLC that offers shoppers discount codes and cash‑back at checkout across a wide range of online retailers. The platform curates deals in categories such as software, financial services, health, beauty, electronics, and more, allowing users to save money while earning 100% of the affiliate commission back as cashback. Tenmomo provides a searchable catalog, shopping guides, a blog, and a loyalty program for repeat users, emphasizing transparency and user‑centric value.
image: https://tenmomo.com/frontend/img/open-graph.png
json_schemas:
- name: ActivationResult
  property_count: 6
  slug: tenmomo-com-activation-result
- name: Category
  property_count: 3
  slug: tenmomo-com-category
- name: Deal
  property_count: 7
  slug: tenmomo-com-deal
- name: Pagination
  property_count: 4
  slug: tenmomo-com-pagination
- name: StoreDetail
  property_count: 10
  slug: tenmomo-com-store-detail
- name: StoreSummary
  property_count: 6
  slug: tenmomo-com-store-summary
jsonld:
- class_count: 6
  name: Tenmomo Com Context
  property_count: 25
  slug: tenmomo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at tenmomo.com over streamable HTTP; 7 tools listed.
  name: Tenmomo MCP Server
  slug: tenmomo-mcp-server
modified: '2026-12-06'
name: Tenmomo
nav: Providers
network: true
overview: 'Tenmomo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activate API, Categories API, Deals API, and 2 more. Tagged areas include Cashback, Coupons, Shopping, Deals, and E-Commerce.


  The Tenmomo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tenmomo''s developer surface includes engineering blog, authentication, and 26 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: Tenmomo Rate Limits
  slug: tenmomo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Tenmomo API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: tenmomo-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.18
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 15.7
    discoverability: 91.7
    operational_transparency: 19.0
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tenmomo Authentication
  slug: tenmomo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tenmomo Domain Security
  slug: tenmomo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tenmomo-com-activate-cashback-for-store
  slug: tenmomo-com-activate-cashback-for-store
  url: https://artifacts.apis.io/tenmomo-com/skills/tenmomo-com-activate-cashback-for-store.md
- name: tenmomo-com-get-store-details
  slug: tenmomo-com-get-store-details
  url: https://artifacts.apis.io/tenmomo-com/skills/tenmomo-com-get-store-details.md
slug: tenmomo-com
tags:
- Cashback
- Coupons
- Shopping
- Deals
- E-Commerce
website: https://tenmomo.com/
---
