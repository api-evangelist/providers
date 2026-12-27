---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The store's Universal Commerce Protocol service, exposed over MCP at /api/ucp/mcp. An anonymous tools/list returns thirteen tools covering catalog search and lookup, product detail, cart create / read
  name: Ministry of Supply Agentic Commerce API (UCP / MCP)
  slug: ministry-of-supply-agentic-commerce-api-ucp-mcp
- description: Read-only, unauthenticated storefront JSON the store's own agents.md points agents at — /products.json, /collections.json, /products/{handle}.json, /collections/{handle}/products.json and /search. Sho
  name: Ministry of Supply Storefront JSON
  slug: ministry-of-supply-storefront-json
artifact_total: 10
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ministryofsupply.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/ministry-of-supply/security/ministry-of-supply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ministry-of-supply-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ministryofsupply.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ministryofsupply.com/agents.md
- group: agent
  href: https://artifacts.apis.io/ministry-of-supply/llms/ministry-of-supply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ministry-of-supply-llms.txt
- group: agent
  href: https://artifacts.apis.io/ministry-of-supply/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ministry-of-supply/mcp/ministry-of-supply-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ministry-of-supply-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ministry-of-supply/well-known/ministry-of-supply-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ministry-of-supply-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ministry-of-supply/authentication/ministry-of-supply-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ministry-of-supply-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ministry-of-supply/scopes/ministry-of-supply-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ministry-of-supply-scopes.yml
- group: design
  href: https://artifacts.apis.io/ministry-of-supply/conventions/ministry-of-supply-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ministry-of-supply-conventions.yml
- group: design
  href: https://artifacts.apis.io/ministry-of-supply/conventions/ministry-of-supply-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ministry-of-supply-conventions.yml
- group: design
  href: https://artifacts.apis.io/ministry-of-supply/conformance/ministry-of-supply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ministry-of-supply-conformance.yml
- group: design
  href: https://artifacts.apis.io/ministry-of-supply/lifecycle/ministry-of-supply-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ministry-of-supply-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ministry-of-supply/data-model/ministry-of-supply-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ministry-of-supply-data-model.yml
- group: design
  href: https://artifacts.apis.io/ministry-of-supply/errors/ministry-of-supply-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ministry-of-supply-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/ministry-of-supply/rate-limits/ministry-of-supply-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ministry-of-supply-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ministry-of-supply/plans/ministry-of-supply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ministry-of-supply-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ministry-of-supply/packages/ministry-of-supply-packages.yml
  title: ''
  type: Packages
  url: packages/ministry-of-supply-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ministryofsupply.com/pages/service
- group: company
  title: ''
  type: Blog
  url: https://www.ministryofsupply.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.ministryofsupply.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ministryofsupply.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ministryofsupply.com/policies/privacy-policy
created: '2026-08-25'
description: 'Ministry of Supply is a Boston-based performance apparel company founded in 2011 out of MIT, engineering technical dress shirts, pants, suits, knitwear and outerwear for work, travel and commuting using temperature-regulating, wrinkle-resistant and stretch-recovery fabrics. It sells direct to consumer from a Shopify storefront at ministryofsupply.com. Its API surface is not a developer program but an agentic commerce surface: the store publishes an agents.md / llms.txt instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a live, anonymously-callable Model Context Protocol endpoint at /api/ucp/mcp exposing thirteen catalog, cart, checkout and order tools with full JSON Schema inputs, plus Shopify customer-account OpenID Connect discovery documents. Checkout requires contemporaneous human approval; complete_checkout requires an idempotency key.'
image: https://www.ministryofsupply.com/cdn/shop/files/Ministry_of_Supply_-_Stacked_-_Square_-_Black.jpg?v=1728528819
layout: provider
mcp_servers:
- description: Remote MCP server at www.ministryofsupply.com over HTTP; 13 tools listed.
  name: Ministry of Supply MCP Server
  slug: ministry-of-supply-ucp
modified: '2026-10-06'
name: Ministry of Supply
nav: Providers
network: true
overview: 'Ministry of Supply is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Retail, E-Commerce, and Direct to Consumer.


  Ministry of Supply''s developer surface includes documentation, authentication, support, engineering blog, and 20 more developer resources.'
plans:
- name: Ministry of Supply Plans Pricing
  plan_count: 0
  slug: ministry-of-supply-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Ministry of Supply Rate Limits
  slug: ministry-of-supply-rate-limits
scopes:
- name: Ministry of Supply Scopes
  scope_count: 4
  slug: ministry-of-supply-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.9
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ministry-of-supply/ministry-of-supply-2026-09-02T150557.png
security:
- kind: authentication
  name: Ministry of Supply Authentication
  slug: ministry-of-supply-authentication
  summary_line: none/openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Ministry of Supply Domain Security
  slug: ministry-of-supply-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Browse the Ministry of Supply catalog
  slug: ministry-of-supply-browse-catalog
  url: https://artifacts.apis.io/ministry-of-supply/skills/ministry-of-supply-browse-catalog.md
- name: Build a cart and take a Ministry of Supply checkout to buyer approval
  slug: ministry-of-supply-cart-and-checkout
  url: https://artifacts.apis.io/ministry-of-supply/skills/ministry-of-supply-cart-and-checkout.md
slug: ministry-of-supply
tags:
- Company
- Apparel
- Retail
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
- Manufacturing
website: https://www.ministryofsupply.com/
---
