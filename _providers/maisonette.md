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
  band: agent-ready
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
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Maisonette''s agent-facing commerce surface: a Universal Commerce Protocol (2026-04-08) MCP server exposing thirteen tools across catalog search and lookup, cart, checkout and order. tools/list answers'
  name: Maisonette UCP Commerce MCP
  slug: maisonette-ucp-commerce-mcp
- description: The lighter read-and-cart Shopify Storefront MCP surface on Maisonette's own host — five anonymous tools covering catalog search, product detail, cart read and update, and a grounded search over the s
  name: Maisonette Storefront MCP
  slug: maisonette-storefront-mcp
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.maisonette.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.maisonette.com/agents.md
- group: agent
  href: https://artifacts.apis.io/maisonette/llms/maisonette-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maisonette-llms.txt
- group: agent
  href: https://artifacts.apis.io/maisonette/mcp/maisonette-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maisonette-mcp.yml
- group: agent
  href: https://artifacts.apis.io/maisonette/well-known/maisonette-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maisonette-well-known.yml
- group: auth
  href: https://artifacts.apis.io/maisonette/authentication/maisonette-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maisonette-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maisonette/scopes/maisonette-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/maisonette-scopes.yml
- group: design
  href: https://artifacts.apis.io/maisonette/conformance/maisonette-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maisonette-conformance.yml
- group: design
  href: https://artifacts.apis.io/maisonette/errors/maisonette-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maisonette-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maisonette/lifecycle/maisonette-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maisonette-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maisonette/conventions/maisonette-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maisonette-conventions.yml
- group: design
  href: https://artifacts.apis.io/maisonette/conventions/maisonette-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/maisonette-conventions.yml
- group: design
  href: https://artifacts.apis.io/maisonette/data-model/maisonette-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maisonette-data-model.yml
- group: operate
  href: https://artifacts.apis.io/maisonette/rate-limits/maisonette-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maisonette-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maisonette/plans/maisonette-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maisonette-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/maisonette/packages/maisonette-packages.yml
  title: ''
  type: Packages
  url: packages/maisonette-packages.yml
- group: agent
  href: https://artifacts.apis.io/maisonette/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/maisonette/security/maisonette-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maisonette-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.maisonette.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.maisonette.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maisonette.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maisonette.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.maisonette.com/account/register
- group: commercial
  href: https://artifacts.apis.io/maisonette/terms/maisonette-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maisonette-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maisonette/privacy/maisonette-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maisonette-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maisonette/eligibility/maisonette-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maisonette-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maisonette/ai-preferences/maisonette-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maisonette-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maisonette/data-license/maisonette-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maisonette-data-license.yml
created: '2026-08-25'
description: 'Maisonette is a New York-based online marketplace for babies and children, founded in 2017 by Sylvana Ward Durrett and Luisana Mendoza de Roccia, selling clothing, toys, furniture and decor for ages 0-12 from a curated network of independent boutiques and 800+ brands. It is a marketplace rather than a single seller: each item ships directly from its brand and is returned separately. Maisonette publishes no OpenAPI and runs no developer program, but its Shopify-hosted storefront exposes a real, live, unauthenticated agent surface — a Universal Commerce Protocol MCP endpoint with thirteen catalog, cart, checkout and order tools, a five-tool storefront MCP endpoint, an llms.txt and agents.md with explicit agent instructions, an agent-discovery sitemap, and OAuth 2.0/OIDC and RFC 9728 discovery documents served from its own host.'
image: https://www.maisonette.com/cdn/shop/files/Favicon_Maisonette_ac4c0de7-1fd8-4114-b034-f15a8d57ac59.png?v=1776358749&width=512
layout: provider
mcp_servers:
- description: Remote MCP server at www.maisonette.com.
  name: Maisonette MCP Server
  slug: maisonette-mcp-yml
modified: '2026-08-25'
name: Maisonette
nav: Providers
network: true
overview: 'Maisonette is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Marketplace, and Shopping.


  Maisonette''s developer surface includes documentation, authentication, support, signup flow, and 24 more developer resources.'
plans:
- name: Maisonette Plans Pricing
  plan_count: 0
  slug: maisonette-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Maisonette Rate Limits
  slug: maisonette-rate-limits
scopes:
- name: Maisonette Scopes
  scope_count: 4
  slug: maisonette-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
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
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maisonette/maisonette-2026-09-02T150417.png
security:
- kind: authentication
  name: Maisonette Authentication
  slug: maisonette-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Maisonette Domain Security
  slug: maisonette-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: maisonette-catalog-research
  slug: maisonette-catalog-research
  url: https://artifacts.apis.io/maisonette/skills/maisonette-catalog-research.md
- name: maisonette-shop-and-checkout
  slug: maisonette-shop-and-checkout
  url: https://artifacts.apis.io/maisonette/skills/maisonette-shop-and-checkout.md
slug: maisonette
tags:
- Company
- Retail
- E-Commerce
- Marketplace
- Shopping
- Children
- Baby
- Apparel
- Homes
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
website: https://www.maisonette.com/
---
