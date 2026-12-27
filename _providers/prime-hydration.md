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
    agentic_access: true
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Prime Hydration Agentic Access
  operation_count: 13
  slug: prime-hydration-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- description: 'The agent-facing commerce surface of the PRIME online store. Served from drinkprime.com, it implements the Universal Commerce Protocol (UCP) shopping service over MCP transport: a discovery document a'
  name: PRIME Storefront Agentic Commerce API (UCP / MCP)
  slug: prime-storefront-agentic-commerce-api-ucp-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/prime-hydration/plans/prime-hydration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prime-hydration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prime-hydration/rate-limits/prime-hydration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prime-hydration-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://drinkprime.com/
- group: docs
  title: ''
  type: Documentation
  url: https://drinkprime.com/agents.md
- group: agent
  href: https://artifacts.apis.io/prime-hydration/llms/prime-hydration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prime-hydration-llms.txt
- group: agent
  href: https://artifacts.apis.io/prime-hydration/well-known/prime-hydration-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prime-hydration-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prime-hydration/security/prime-hydration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-hydration-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://drinkprime.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://drinkprime.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://drinkprime.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkprime.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkprime.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/prime-hydration/terms/prime-hydration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prime-hydration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prime-hydration/privacy/prime-hydration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prime-hydration-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prime-hydration/eligibility/prime-hydration-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prime-hydration-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prime-hydration/ai-preferences/prime-hydration-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prime-hydration-ai-preferences.yml
created: '2026-08-26'
description: 'Prime Hydration, LLC is an American beverage company founded in 2022 by Logan Paul and Olajide "KSI" Olatunji, manufacturing sports and hydration drinks, zero-sugar hydration, energy drinks, hydration sticks and protein shakes sold direct-to-consumer at drinkprime.com and through retail distribution across North America, Europe, Australia and the Middle East. Prime is not a software company and publishes no developer program, SDK or REST API. Its machine-readable surface is its own storefront: the drinkprime.com store implements the Universal Commerce Protocol (UCP) natively on Shopify, publishing a UCP merchant profile at /.well-known/ucp, an anonymous MCP endpoint at /api/ucp/mcp exposing thirteen catalog, cart, checkout and order tools, an agent-instruction document at /agents.md mirrored to /llms.txt, and Shopify Customer Accounts OAuth 2.0 / OpenID Connect metadata. Agent-driven purchase is explicitly permitted; agent-completed payment without contemporaneous buyer approval
  is explicitly forbidden.'
image: https://drinkprime.com/cdn/shop/files/PRIME_Social_Sharing_Image_1200x.png?v=1734715820
layout: provider
mcp_servers:
- description: Remote MCP server at drinkprime.com; 13 tools listed.
  name: PRIME Storefront UCP Shopping MCP Server
  slug: prime-storefront-ucp-shopping-mcp-server
modified: '2026-08-26'
name: Prime Hydration
nav: Providers
network: true
overview: 'Prime Hydration is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Consumer Packaged Goods, Food and Beverage, and Retail.


  Prime Hydration''s developer surface includes documentation, support, engineering blog, and 13 more developer resources.'
plans:
- name: Prime Hydration Plans Pricing
  plan_count: 0
  slug: prime-hydration-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Prime Hydration Rate Limits
  slug: prime-hydration-rate-limits
scopes:
- name: Prime Hydration Scopes
  scope_count: 4
  slug: prime-hydration-scopes
  summary_line: 4 scopes · authorization_code (PKCE S256)
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.0
  provenance:
    agentic_access: first-party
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
screenshot: https://apis.io/screenshots/prime-hydration/prime-hydration-2026-09-02T152025.png
security:
- kind: authentication
  name: Prime Hydration Authentication
  slug: prime-hydration-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Prime Hydration Domain Security
  slug: prime-hydration-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shop-prime-store
  slug: prime-hydration-shop-prime-store
  url: https://artifacts.apis.io/prime-hydration/skills/prime-hydration-shop-prime-store.md
slug: prime-hydration
tags:
- Company
- Beverages
- Consumer Packaged Goods
- Food and Beverage
- Retail
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Sports Nutrition
website: https://drinkprime.com/
---
