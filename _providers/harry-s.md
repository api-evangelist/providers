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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Anonymous Model Context Protocol server exposed by the Harry''s storefront at /api/mcp. Five tools — search_catalog, get_product_details, get_cart, update_cart and search_shop_policies_and_faqs — each '
  name: Harry's Storefront MCP Server
  slug: harrys-storefront-mcp-server
- description: Anonymous Model Context Protocol server exposed by the Flamingo storefront at /api/mcp, with the same five-tool surface as Harry's. Flamingo additionally publishes an llms.txt and an agents.md describ
  name: Flamingo Storefront MCP Server
  slug: flamingo-storefront-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/harry-s/security/harry-s-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harry-s-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mammothbrands.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mammothbrands.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mammothbrands.com/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mammothbrands.com/privacypolicy
- group: operate
  title: ''
  type: Support
  url: https://www.shopflamingo.com/pages/faq
- group: agent
  href: https://artifacts.apis.io/harry-s/mcp/harry-s-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harry-s-mcp.yml
- group: build
  href: https://artifacts.apis.io/harry-s/mcp/harry-s-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/harry-s-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/harry-s/well-known/harry-s-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harry-s-well-known.yml
- group: auth
  href: https://artifacts.apis.io/harry-s/authentication/harry-s-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harry-s-authentication.yml
- group: auth
  href: https://artifacts.apis.io/harry-s/scopes/harry-s-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/harry-s-scopes.yml
- group: design
  href: https://artifacts.apis.io/harry-s/conformance/harry-s-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harry-s-conformance.yml
- group: design
  href: https://artifacts.apis.io/harry-s/conventions/harry-s-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harry-s-conventions.yml
- group: design
  href: https://artifacts.apis.io/harry-s/lifecycle/harry-s-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harry-s-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harry-s/errors/harry-s-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harry-s-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/harry-s/llms/harry-s-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harry-s-llms.txt
- group: agent
  href: https://artifacts.apis.io/harry-s/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/harry-s/terms/harry-s-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harry-s-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harry-s/privacy/harry-s-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harry-s-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harry-s/eligibility/harry-s-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harry-s-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harry-s/ai-preferences/harry-s-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harry-s-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harry-s/data-license/harry-s-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harry-s-data-license.yml
created: '2026-07-31'
description: Mammoth Brands is the consumer packaged goods company formerly known as Harry's Inc., renamed in April 2025 to reflect a portfolio that now spans Harry's (men's shaving and grooming), Flamingo (women's hair removal and body care), Lume and Mando (whole-body deodorant) and Coterie (modern baby care). Founded in 2013 by Jeff Raider and Andy Katz-Mayfield and still privately held, it reported $835M in 2024 revenue. It runs no developer programme and publishes no OpenAPI, but two of its brands operate on Shopify and therefore expose a live, anonymous Model Context Protocol server plus a Universal Commerce Protocol merchant profile on their own domains — a real agentic-commerce surface with no documentation portal behind it.
image: https://cdn.sanity.io/images/xo0k3v4q/production/c4a04b0d2919757ff10fdc3d96d577a136c6fa2d-256x256.png?w=256&h=256
layout: provider
mcp_servers:
- description: Remote MCP server at www.harrys.com; 5 tools listed.
  name: Mammoth Brands MCP Server
  slug: harry-s-mcp-yml
modified: '2026-07-31'
name: Mammoth Brands
nav: Providers
network: true
overview: 'Mammoth Brands is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Retail, E-Commerce, and Personal Care.


  Mammoth Brands'' developer surface includes engineering blog, support, authentication, and 19 more developer resources.'
random_paper: 30
scopes:
- name: Mammoth Brands Scopes
  scope_count: 4
  slug: harry-s-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.1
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
screenshot: https://apis.io/screenshots/harry-s/harry-s-2026-08-07T170002.png
security:
- kind: authentication
  name: Mammoth Brands Authentication
  slug: harry-s-authentication
  summary_line: oauth2/openIdConnect/none · 4 schemes
- kind: domain-security
  name: Mammoth Brands Domain Security
  slug: harry-s-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Shop a Mammoth Brands storefront over MCP
  slug: harry-s-shop-a-storefront
  url: https://artifacts.apis.io/harry-s/skills/harry-s-shop-a-storefront.md
slug: harry-s
tags:
- Company
- Consumer Packaged Goods
- Retail
- E-Commerce
- Personal Care
- Agentic Commerce
- MCP
- Shopify
website: https://www.mammothbrands.com/
---
