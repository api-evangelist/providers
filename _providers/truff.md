---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The agent-facing commerce surface for TRUFF''s online store. A Model Context Protocol endpoint at https://shop.truff.com/api/ucp/mcp implements the Universal Commerce Protocol dev.ucp.shopping service '
  name: TRUFF Store UCP Shopping API
  slug: truff-ucp-shopping-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.truff.com/
- group: company
  title: ''
  type: About
  url: https://www.truff.com/pages/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.truff.com/blogs/the-sauce
- group: operate
  title: ''
  type: Support
  url: https://www.truff.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.truff.com/pages/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truff.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truff.com/pages/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://shop.truff.com/agents.md
- group: agent
  href: https://artifacts.apis.io/truff/mcp/truff-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truff-mcp.yml
- group: build
  href: https://artifacts.apis.io/truff/mcp/truff-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/truff-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/truff/llms/truff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truff-llms.txt
- group: agent
  href: https://artifacts.apis.io/truff/well-known/truff-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truff-well-known.yml
- group: other
  href: https://artifacts.apis.io/truff/well-known/truff-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/truff-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/truff/authentication/truff-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truff-authentication.yml
- group: design
  href: https://artifacts.apis.io/truff/conventions/truff-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truff-conventions.yml
- group: design
  href: https://artifacts.apis.io/truff/conventions/truff-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/truff-conventions.yml
- group: design
  href: https://artifacts.apis.io/truff/conformance/truff-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truff-conformance.yml
- group: operate
  href: https://artifacts.apis.io/truff/rate-limits/truff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truff/plans/truff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truff-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/truff/lifecycle/truff-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truff-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/truff/security/truff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truff-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/truff/terms/truff-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truff-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truff/privacy/truff-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truff-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truff/eligibility/truff-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truff-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/truff/ai-preferences/truff-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/truff-ai-preferences.yml
created: '2026-08-30'
description: 'TRUFF is a Los Angeles-based luxury condiments company founded in 2017 by Nick Ajluni and Nick Guillen, known for its black-truffle-infused hot sauce and a pantry line that has grown to include truffle oil, pasta sauce, aioli, mayonnaise and salt. The brand began as a digitally-native direct-to-consumer business selling through its own storefront at truff.com and has since expanded into a multichannel food business carried in more than 20,000 retail stores including Whole Foods, Kroger, Publix and Target, alongside foodservice collaborations with restaurant chains. SKKY Partners took a significant minority stake in the company in November 2023. TRUFF is a consumer packaged goods manufacturer, not a software vendor: it publishes no developer portal, no OpenAPI, no SDKs and issues no API keys. It does, however, expose a live and completely unauthenticated agent commerce surface at shop.truff.com — a Universal Commerce Protocol (UCP) shopping service reachable over MCP, advertised
  in the store''s own llms.txt and /.well-known/ucp, through which an agent can search the catalog, build a cart and complete a purchase. That surface is Shopify''s platform-native UCP implementation running under TRUFF''s merchant identity rather than something TRUFF engineered, and it is recorded here with that provenance.'
image: https://storefront-direct-upload.s3.amazonaws.com/8ee9e03b-afe7-492e-aaba-bee247bf97b3/favicon.png
layout: provider
mcp_servers:
- description: A live, unauthenticated Model Context Protocol endpoint on TRUFF's own storefront host that exposes the store's catalog, cart, checkout and order surface to agents. It is the Shopify platform's native
  name: TRUFF Store — UCP Shopping MCP
  slug: truff-store-ucp-shopping-mcp
modified: '2026-08-30'
name: TRUFF
nav: Providers
network: true
overview: 'TRUFF is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Food and Beverage, Condiments, and Direct to Consumer.


  TRUFF''s developer surface includes engineering blog, support, documentation, authentication, and 21 more developer resources.'
plans:
- name: TRUFF Plans Pricing
  plan_count: 0
  slug: truff-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: TRUFF Rate Limits
  slug: truff-rate-limits
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.9
  provenance:
    conformance: first-party
    mcp: platform-generated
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truff/truff-2026-09-02T164357.png
security:
- kind: authentication
  name: TRUFF Authentication
  slug: truff-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TRUFF Domain Security
  slug: truff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truff
tags:
- Company
- Consumer Packaged Goods
- Food and Beverage
- Condiments
- Direct to Consumer
- Retail
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- Shopify
website: https://www.truff.com/
---
