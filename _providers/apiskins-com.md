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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: API Skins Agentic Access
  operation_count: 27
  slug: apiskins-com-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: The highest buy order of CS2 items on DMarket, Market.CSGO and Steam
  name: API Skins Buy orders API
  slug: apiskins-com-buy-orders-api
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: 'What each CS2 item is: type, weapon, wear, quality, rarity, collections and cases'
  name: API Skins Items API
  slug: apiskins-com-items-api
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: The cheapest offer of CS2 items on every marketplace
  name: API Skins Offers API
  slug: apiskins-com-offers-api
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: Your DMarket offers and orders, run by the robot
  name: API Skins Robot for DMarket API
  slug: apiskins-com-robot-for-dmarket-api
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: Your Market.CSGO offers and orders, run by the robot
  name: API Skins Robot for market.csgo.com API
  slug: apiskins-com-robot-for-market-csgo-com-api
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: A summary of CS2 items' sales on DMarket and Market.CSGO
  name: API Skins Sales history API
  slug: apiskins-com-sales-history-api
- baseURL: https://api.apiskins.com
  baseurl_source: declared
  description: The CS2 items in a Steam inventory, by Steam ID or trade URL, read from Steam live
  name: API Skins Steam inventory API
  slug: apiskins-com-steam-inventory-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/apiskins-com/capabilities/apiskins-com-capability-edges.yml
  title: API Skins Business Capability Map
  type: CapabilityMap
  url: capabilities/apiskins-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apiskins-com/agentic-access/apiskins-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiskins-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/apiskins-com/plans/apiskins-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiskins-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apiskins-com/rules/apiskins-com-rules.yml
  title: ''
  type: Spectral
  url: rules/apiskins-com-rules.yml
- group: design
  href: https://artifacts.apis.io/apiskins-com/json-ld/apiskins-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiskins-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/apiskins-com/vocabulary/apiskins-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiskins-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apiskins-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apiskins-com/data-model/apiskins-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiskins-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiskins-com/errors/apiskins-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiskins-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiskins-com/conformance/apiskins-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiskins-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiskins-com/llms/apiskins-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiskins-com-llms.txt
- group: build
  href: https://artifacts.apis.io/apiskins-com/mcp/apiskins-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apiskins-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apiskins-com/mcp/apiskins-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiskins-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/apiskins-com/hosts/apiskins-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiskins-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiskins-com/vendors/apiskins-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiskins-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/apiskins-com/packages/apiskins-com-packages.yml
  title: ''
  type: SDKs
  url: packages/apiskins-com-packages.yml
- group: build
  href: https://artifacts.apis.io/apiskins-com/packages/apiskins-com-packages.yml
  title: ''
  type: Packages
  url: packages/apiskins-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiskins
- group: auth
  href: https://artifacts.apis.io/apiskins-com/authentication/apiskins-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiskins-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apiskins-com/security/apiskins-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiskins-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiskins.com
- group: docs
  title: ''
  type: Documentation
  url: https://apiskins.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://apiskins.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apiskins.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apiskins.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://apiskins.com/pricing
created: '2026-11-21'
description: API Skins provides price comparison, API access, and trading robots for CS2 skin markets. It aggregates data from major marketplaces, offering pricing guides, market indexes, and automated trading bots for platforms like DMarket and market.csgo.com. Users can access real-time skin price data via its API, integrate it into AI agents, and leverage bots for arbitrage across marketplaces. The service includes documentation, pricing plans, and a blog covering market trends. Contact is available via email. Not affiliated with Valve or Steam.
json_schemas:
- name: ItemOffers
  property_count: 2
  slug: apiskins-com-item-offers
- name: Item
  property_count: 20
  slug: apiskins-com-item
- name: Monitor
  property_count: 4
  slug: apiskins-com-monitor
- name: Order
  property_count: 13
  slug: apiskins-com-order
- name: Robot
  property_count: 5
  slug: apiskins-com-robot
- name: SalesSummary
  property_count: 2
  slug: apiskins-com-sales-summary
jsonld:
- class_count: 13
  name: Apiskins Com Context
  property_count: 50
  slug: apiskins-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.apiskins.com requiring an API key.
  name: API Skins MCP Server
  slug: apiskins-com-mcp-yml
modified: '2026-11-21'
name: API Skins
nav: Providers
network: true
overview: 'API Skins publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Buy orders API, Items API, Offers API, and 4 more. Tagged areas include Company, CS2, Skin Trading, and Price Comparison.


  The API Skins catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  API Skins'' developer surface includes authentication, documentation, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: API Skins Plans Pricing
  plan_count: 4
  slug: apiskins-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: API Skins API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: apiskins-com-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 32.0
    discoverability: 70.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiskins-com/apiskins-com-2026-12-08T192440.png
security:
- kind: authentication
  name: API Skins Authentication
  slug: apiskins-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: API Skins Domain Security
  slug: apiskins-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: apiskins-com-manage-dmarket-offers
  slug: apiskins-com-manage-dmarket-offers
  url: https://artifacts.apis.io/apiskins-com/skills/apiskins-com-manage-dmarket-offers.md
- name: apiskins-com-manage-offers
  slug: apiskins-com-manage-offers
  url: https://artifacts.apis.io/apiskins-com/skills/apiskins-com-manage-offers.md
slug: apiskins-com
tags:
- Company
- CS2
- Skin Trading
- Price Comparison
website: https://apiskins.com
---
