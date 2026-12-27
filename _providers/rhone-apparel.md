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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rhone's agent-facing commerce surface, implementing the Universal Commerce Protocol over MCP (JSON-RPC 2.0). Thirteen tools cover catalog search and lookup, product detail, cart create / update / canc
  name: Rhone UCP Commerce (MCP)
  slug: rhone-ucp-commerce-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/rhone-apparel/rate-limits/rhone-apparel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rhone-apparel-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rhone-apparel/security/rhone-apparel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhone-apparel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rhone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rhone.myshopify.com/agents.md
- group: agent
  href: https://artifacts.apis.io/rhone-apparel/llms/rhone-apparel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhone-apparel-llms.txt
- group: agent
  href: https://artifacts.apis.io/rhone-apparel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rhone-apparel/well-known/rhone-apparel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rhone-apparel-well-known.yml
- group: design
  href: https://artifacts.apis.io/rhone-apparel/conformance/rhone-apparel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rhone-apparel-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/rhone-apparel/plans/rhone-apparel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rhone-apparel-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rhone.com/blogs/pursuit
- group: operate
  title: ''
  type: Support
  url: https://www.rhone.com/pages/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rhone.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rhone.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.rhone.com/account/login
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/rhone-apparel-stock
- group: other
  href: https://artifacts.apis.io/rhone-apparel/privacy/rhone-apparel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rhone-apparel-privacy-policy.yml
created: '2026-08-26'
description: 'Rhone Apparel, Inc. is a direct-to-consumer men''s premium performance apparel and activewear brand founded in 2014 by brothers Nate and Ben Checketts and headquartered in Stamford, Connecticut. It sells through its own storefront, wholesale partners including Nordstrom and Bloomingdale''s, and its own retail locations. Rhone runs no developer program and publishes no OpenAPI, SDK or API documentation. It does, however, operate a real and reachable agent-commerce surface: its Shopify storefront serves a store-specific llms.txt and agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an anonymous MCP endpoint exposing 13 catalog, cart, checkout and order tools with full JSON Schema inputSchemas, and Shopify Customer Accounts OIDC discovery branded on account.rhone.com. The company is profiled here as an agent-commerce participant rather than an API producer.'
image: https://rhone.myshopify.com/cdn/shop/files/Discount_auto_applied_1200x.png?v=1733928390
layout: provider
mcp_servers:
- description: Remote MCP server at rhone.myshopify.com over HTTP; 13 tools listed.
  name: Rhone Apparel MCP Server
  slug: rhone-ucp
modified: '2026-08-26'
name: Rhone Apparel
nav: Providers
network: true
overview: 'Rhone Apparel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, Retail, E-Commerce, Direct to Consumer, and Agentic Commerce.


  Rhone Apparel''s developer surface includes documentation, engineering blog, support, signup flow, and 12 more developer resources.'
plans:
- name: Rhone Apparel Plans Pricing
  plan_count: 0
  slug: rhone-apparel-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Rhone Apparel Rate Limits
  slug: rhone-apparel-rate-limits
scopes:
- name: Rhone Apparel Scopes
  scope_count: 4
  slug: rhone-apparel-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rhone-apparel/rhone-apparel-2026-09-02T153801.png
security:
- kind: authentication
  name: Rhone Apparel Authentication
  slug: rhone-apparel-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rhone Apparel Domain Security
  slug: rhone-apparel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: rhone-apparel-agent-commerce
  slug: rhone-apparel-agent-commerce
  url: https://artifacts.apis.io/rhone-apparel/skills/rhone-apparel-agent-commerce.md
slug: rhone-apparel
tags:
- Apparel
- Retail
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Activewear
- Company
website: https://www.rhone.com/
---
