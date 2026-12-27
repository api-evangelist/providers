---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: open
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Within Agentic Access
  operation_count: 44
  slug: shopwithin-co-agentic-access
  summary_line: 44 operations
api_count: 2
apis:
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: The boutiques that sell on Within and their shelves, a wider directory of independent shops by city, and each shop's address, hours, delivery, pickup and return terms.
  name: Within Boutiques API
  slug: shopwithin-co-boutiques-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: 'Facts, stock, prices and stockists for a designer: where to buy, what it costs now, how often it is marked down, whether a size is in stock, and similar designers.'
  name: Within Designers API
  slug: shopwithin-co-designers-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: Estimates duty, tax and fees on an order shipped across a border, and the tax refund and customs due on a piece bought abroad and carried home.
  name: Within Duty API
  slug: shopwithin-co-duty-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: Gift ideas in stock by recipient and budget, and whole outfits put together by Within with the items in stock.
  name: Within Ideas API
  slug: shopwithin-co-ideas-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: Search over Within's own guides, notes and edits, for how a designer's sizes run or where to shop in a city.
  name: Within Notes API
  slug: shopwithin-co-notes-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: 'Search and read the pieces on the boutiques'' shelves right now: live sizes, price, fit, similar items, photo search, comparison, pickup and delivered cost.'
  name: Within Pieces API
  slug: shopwithin-co-pieces-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: Converts sizes between systems from named charts, compares one designer's sizes with another's or with a garment you own, and lists designers with a size in stock.
  name: Within Sizes API
  slug: shopwithin-co-sizes-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: Lists every Within tool with its input and output schemas, and calls any of them by name over plain HTTPS.
  name: Within Tools API
  slug: shopwithin-co-tools-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: Within's daily chart of the designer pieces trending at independent boutiques, with the reason for each.
  name: Within Trending API
  slug: shopwithin-co-trending-api
- baseURL: https://shopwithin.co/api/v1
  baseurl_source: declared
  description: One item's price history, whether a markdown is real, marked-down items by budget and size, and the day's Canadian dollar rate.
  name: Within Prices API
  slug: shopwithin-co-prices-api
- baseURL: https://shopwithin.co/ucp/v1
  baseurl_source: declared
  description: 'Within''s shelves as a Universal Commerce Protocol catalog service: search, lookup and get product. Read only, with no account and no key.'
  name: Within Catalog API
  slug: shopwithin-co-catalog-api
- description: Within's hosted Model Context Protocol server. An assistant connects to one address over Streamable HTTP and can search boutique stock, check sizes and fit, compare prices and estimate delivered cost.
  name: Within MCP Server
  slug: shopwithin-co-mcp
artifact_total: 46
common:
- group: operate
  href: https://artifacts.apis.io/shopwithin-co/rate-limits/shopwithin-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopwithin-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopwithin-co/plans/shopwithin-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopwithin-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/components/shopwithin-co-components.yml
  title: ''
  type: Components
  url: components/shopwithin-co-components.yml
- group: operate
  href: https://artifacts.apis.io/shopwithin-co/changelog/shopwithin-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shopwithin-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/conventions/shopwithin-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopwithin-co-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/startupbuilders777/within-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/shopwithin-co/security/shopwithin-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shopwithin-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shopwithin-co/authentication/shopwithin-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopwithin-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/lifecycle/shopwithin-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shopwithin-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/errors/shopwithin-co-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopwithin-co-error-codes.yml
- group: other
  href: https://artifacts.apis.io/shopwithin-co/overlays/shopwithin-co-boutiques-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shopwithin-co-boutiques-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shopwithin-co/well-known/shopwithin-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopwithin-co-well-known.yml
- group: build
  href: https://artifacts.apis.io/shopwithin-co/integrations/shopwithin-co-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shopwithin-co-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/shopwithin-co/packages/shopwithin-co-packages.yml
  title: ''
  type: SDKs
  url: packages/shopwithin-co-packages.yml
- group: build
  href: https://artifacts.apis.io/shopwithin-co/packages/shopwithin-co-packages.yml
  title: ''
  type: Packages
  url: packages/shopwithin-co-packages.yml
- group: other
  href: https://artifacts.apis.io/shopwithin-co/capabilities/shopwithin-co-capability-edges.yml
  title: Within Business Capability Map
  type: X-CapabilityMap
  url: capabilities/shopwithin-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shopwithin-co/agentic-access/shopwithin-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopwithin-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/rules/shopwithin-co-rules.yml
  title: ''
  type: Spectral
  url: rules/shopwithin-co-rules.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/json-ld/shopwithin-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopwithin-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopwithin-co/vocabulary/shopwithin-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopwithin-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shopwithin-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/data-model/shopwithin-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopwithin-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/errors/shopwithin-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopwithin-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopwithin-co/conformance/shopwithin-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopwithin-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopwithin-co/llms/shopwithin-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopwithin-co-llms.txt
- group: build
  href: https://artifacts.apis.io/shopwithin-co/mcp/shopwithin-co-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shopwithin-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shopwithin-co/mcp/shopwithin-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shopwithin-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/shopwithin-co/hosts/shopwithin-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shopwithin-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/shopwithin-co/vendors/shopwithin-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shopwithin-co-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://shopwithin.co/news
- group: auth
  href: https://artifacts.apis.io/shopwithin-co/security/shopwithin-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopwithin-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopwithin.co
- group: operate
  title: ''
  type: Support
  url: https://shopwithin.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopwithin.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopwithin.co/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/startupbuilders777/within-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://shopwithin.co/agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shopwithin.co/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://shopwithin.co/agents
- group: docs
  title: OpenAPI (provider-hosted)
  type: APIReference
  url: https://shopwithin.co/openapi.json
- group: agent
  title: within MCP server (hosted)
  type: MCPServer
  url: https://shopwithin.co/mcp
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/startupbuilders777/within-mcp
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/startupbuilders777/within-mcp/tree/main/examples
- group: commercial
  title: ''
  type: Pricing
  url: https://shopwithin.co/agents
- group: company
  title: ''
  type: Blog
  url: https://shopwithin.co/journal
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://shopwithin.co/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shopwithin.co/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://shopwithin.co/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://shopwithin.co/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://shopwithin.co/privacy
- group: company
  title: ''
  type: About
  url: https://shopwithin.co/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopwithin/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/shop_within
- group: other
  title: ''
  type: Pinterest
  url: https://www.pinterest.com/shopwithinco/
created: '2026-11-21'
description: 'Within is a marketplace of independent luxury boutiques, run by ShopWithin LLC. It started in Toronto and works with boutiques in Toronto, New York and London. Shoppers search designer clothes, shoes, bags, jewellery and watches held in stock by named shops, new and pre-owned, and buy through the boutique''s own checkout. The same live stock is open to software through a free, remote MCP server and a matching REST API: search, sizes and fit, prices and markdowns, designers, boutiques, duty and delivered cost. There is no account and no key, and every operation only reads.'
image: https://shopwithin.co/og-within.png
json_schemas:
- name: Boutique
  property_count: 5
  slug: shopwithin-co-boutique
- name: Boutique2
  property_count: 11
  slug: shopwithin-co-boutique2
- name: Boutiques
  property_count: 0
  slug: shopwithin-co-boutiques
- name: Brands
  property_count: 0
  slug: shopwithin-co-brands
- name: Cite
  property_count: 3
  slug: shopwithin-co-cite
- name: Cities
  property_count: 0
  slug: shopwithin-co-cities
- name: Close
  property_count: 0
  slug: shopwithin-co-close
- name: Country
  property_count: 0
  slug: shopwithin-co-country
- name: Directory
  property_count: 0
  slug: shopwithin-co-directory
- name: From
  property_count: 0
  slug: shopwithin-co-from
- name: Item
  property_count: 0
  slug: shopwithin-co-item
- name: Item2
  property_count: 20
  slug: shopwithin-co-item2
- name: Kinds
  property_count: 0
  slug: shopwithin-co-kinds
- name: Months
  property_count: 0
  slug: shopwithin-co-months
- name: Neighbourhoods
  property_count: 0
  slug: shopwithin-co-neighbourhoods
- name: OtherShops
  property_count: 5
  slug: shopwithin-co-other-shops
- name: OwnStores
  property_count: 0
  slug: shopwithin-co-own-stores
- name: Pieces
  property_count: 0
  slug: shopwithin-co-pieces
- name: Prices
  property_count: 0
  slug: shopwithin-co-prices
- name: Quote
  property_count: 2
  slug: shopwithin-co-quote
- name: Sources
  property_count: 0
  slug: shopwithin-co-sources
jsonld:
- class_count: 8
  name: Shopwithin Co Context
  property_count: 38
  slug: shopwithin-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at shopwithin.co over streamable HTTP; 36 tools listed.
  name: Within MCP Server
  slug: co-shopwithin-within
modified: '2026-12-24'
name: Within
nav: Providers
network: true
overview: 'Within publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Boutiques API, Designers API, Duty API, and 9 more. Tagged areas include Fashion, Marketplace, Luxury, Boutique, and E-Commerce.


  The Within catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Within''s developer surface includes changelog, authentication, support, documentation, getting-started guide, API reference, code examples, and 47 more developer resources.'
plans:
- name: Within Plans Pricing
  plan_count: 1
  slug: shopwithin-co-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Within Rate Limits
  slug: shopwithin-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Within API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 9
  slug: shopwithin-co-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.15
      facet: regulatory
      mean: 15.1
      score: 49.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.23
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.9
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 69.8
    discoverability: 76.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Within Authentication
  slug: shopwithin-co-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Within Domain Security
  slug: shopwithin-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Within Vulnerability Disclosure
  slug: shopwithin-co-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: shop-the-boutiques
  slug: shop-the-boutiques
  url: https://artifacts.apis.io/shopwithin-co/skills/shop-the-boutiques.md
- name: find-and-check-a-piece
  slug: shopwithin-co-find-and-check-a-piece
  url: https://artifacts.apis.io/shopwithin-co/skills/shopwithin-co-find-and-check-a-piece.md
- name: price-a-piece-delivered
  slug: shopwithin-co-price-a-piece-delivered
  url: https://artifacts.apis.io/shopwithin-co/skills/shopwithin-co-price-a-piece-delivered.md
- name: shop-a-designer
  slug: shopwithin-co-shop-a-designer
  url: https://artifacts.apis.io/shopwithin-co/skills/shopwithin-co-shop-a-designer.md
slug: shopwithin-co
tags:
- Fashion
- Marketplace
- Luxury
- Boutique
- E-Commerce
- Shopping
- MCP
website: https://shopwithin.co
---
