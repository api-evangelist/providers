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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public, read-only JSON product search across Shopify brands (GET /products.json?q=...&limit=..., up to 24 per page) returning title, brand, seller, price, currency, stock, images, product_url, trust_m
  name: Coreplex Product Search Feed
  slug: product-search
- description: Public, read-only MCP server (Streamable HTTP, no sign-in) registered as ai.coreplex/shopping in the MCP Registry, with tools search_products, get_product, get_return_policy, get_passport, compare_pri
  name: Coreplex Shopping MCP Server
  slug: mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/coreplex-ai/rate-limits/coreplex-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coreplex-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coreplex-ai/conventions/coreplex-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coreplex-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/coreplex-ai/lifecycle/coreplex-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coreplex-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coreplex-ai/conformance/coreplex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coreplex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coreplex-ai/llms/coreplex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coreplex-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/coreplex-ai/mcp/coreplex-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coreplex-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/coreplex-ai/hosts/coreplex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coreplex-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/coreplex-ai/integrations/coreplex-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coreplex-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coreplex-ai/vendors/coreplex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coreplex-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coreplex-ai/security/coreplex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coreplex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coreplex.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://coreplex.ai/agents
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coreplex.ai/llms.txt
- group: company
  title: ''
  type: About
  url: https://coreplex.ai/about.html
- group: operate
  title: ''
  type: Support
  url: https://coreplex.ai/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coreplex.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coreplex.ai/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coreplex-ai/
- group: commercial
  href: https://artifacts.apis.io/coreplex-ai/terms/coreplex-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coreplex-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coreplex-ai/privacy/coreplex-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coreplex-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coreplex-ai/eligibility/coreplex-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coreplex-ai-eligibility.yml
created: '2026-11-04'
description: Coreplex (coreplex.ai), operated by Commerce Tap LLC, is a shopping discovery site for brands that sell on Shopify. Shoppers compare products across brands, see each seller's own price and stock with no added fees, open a Product Passport, and check out on the brand's own Shopify store. Coreplex also publishes a public, read-only MCP server (Streamable HTTP, no sign-in), listed in the MCP Registry as ai.coreplex/shopping, with tools for product search, price comparison, return policies and brand listings.
image: https://media.base44.com/images/public/6a9567482e969b1ab43e0c49/64183faef_generated_image.png
layout: provider
mcp_servers:
- description: Official public, read-only MCP server published by Coreplex (Commerce Tap LLC) for shopping discovery across Shopify brands. Endpoint documented in coreplex.ai/llms.txt (and listed in the MCP Registry
  name: Coreplex MCP Server
  slug: coreplex-mcp-server
modified: '2026-11-04'
name: Coreplex
nav: Providers
network: true
overview: 'Coreplex is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Shopping, Shopify, and Product Comparison.


  Coreplex''s developer surface includes documentation, support, and 19 more developer resources.'
plans:
- name: Coreplex Plans Pricing
  plan_count: 0
  slug: coreplex-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Coreplex Rate Limits
  slug: coreplex-ai-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.52
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coreplex Authentication
  slug: coreplex-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Coreplex Domain Security
  slug: coreplex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coreplex-ai
tags:
- Company
- E-Commerce
- Shopping
- Shopify
- Product Comparison
- Price Comparison
- MCP
- AI Agents
website: https://coreplex.ai/
---
