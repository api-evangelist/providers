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
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Relesium direct-to-consumer storefront (a PanTheryx consumer brand, named on pantheryx.com/consumer-brands/) exposes a Universal Commerce Protocol shopping service over MCP. An anonymous POST of t
  name: Relesium Agentic Commerce (UCP / MCP)
  slug: relesium-agentic-commerce-ucp-mcp
- description: The Life's First Naturals storefront (a PanTheryx consumer brand; its UCP profile resolves to the Shopify shop handle pantheryxlfn.myshopify.com, which confirms PanTheryx ownership) exposes the same U
  name: Life's First Naturals Agentic Commerce (UCP / MCP)
  slug: lifes-first-naturals-agentic-commerce-ucp-mcp
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://pantheryx.com/
- group: company
  title: ''
  type: Blog
  url: https://pantheryx.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://pantheryx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pantheryx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pantheryx.com/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/pantheryx/well-known/pantheryx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pantheryx-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pantheryx/llms/pantheryx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pantheryx-llms.txt
- group: agent
  href: https://artifacts.apis.io/pantheryx/mcp/pantheryx-relesium-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pantheryx-relesium-mcp.yml
- group: design
  href: https://artifacts.apis.io/pantheryx/conformance/pantheryx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pantheryx-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pantheryx/authentication/pantheryx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pantheryx-authentication.yml
- group: design
  href: https://artifacts.apis.io/pantheryx/conventions/pantheryx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pantheryx-conventions.yml
- group: design
  href: https://artifacts.apis.io/pantheryx/lifecycle/pantheryx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pantheryx-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pantheryx/rate-limits/pantheryx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pantheryx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pantheryx/plans/pantheryx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pantheryx-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pantheryx/security/pantheryx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantheryx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pantheryx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/pantheryx/scopes/pantheryx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pantheryx-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/pantheryx/terms/pantheryx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pantheryx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pantheryx/privacy/pantheryx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pantheryx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pantheryx/eligibility/pantheryx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pantheryx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pantheryx/ai-preferences/pantheryx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pantheryx-ai-preferences.yml
created: '2026-08-26'
description: 'PanTheryx, Inc. is a Boulder, Colorado nutrition and biotechnology company, founded in 2007, that commercializes bovine colostrum-based products for human and animal health. Its proprietary ColostrumOne ingredient underpins DiaResQ, a Food for Special Dietary Use for acute infectious diarrhea, alongside the consumer brands Relesium, Life''s First Naturals and TruBiotics (acquired from Bayer HealthCare). PanTheryx sells physical nutrition products and publishes no developer program, OpenAPI, SDK or API reference of any kind; its corporate site is a WordPress marketing and news property. It does, however, operate two Shopify-hosted direct-to-consumer storefronts that expose a live, anonymous agentic-commerce surface: both relesium.com and lifesfirstnaturals.com serve an llms.txt, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a working MCP endpoint at /api/ucp/mcp answering tools/list with 13 catalog, cart, checkout and order tools.'
image: https://pantheryx.com/wp-content/uploads/2020/08/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at relesium.com; 13 tools listed.
  name: Relesium Universal Commerce Protocol shopping service (MCP)
  slug: relesium-universal-commerce-protocol-shopping-service-mcp
- description: Remote MCP server at www.lifesfirstnaturals.com; 13 tools listed.
  name: Life's First Naturals Universal Commerce Protocol shopping service (MCP)
  slug: life-s-first-naturals-universal-commerce-protocol-shopping-service-mcp
modified: '2026-08-26'
name: PanTheryx
nav: Providers
network: true
overview: 'PanTheryx is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Biotechnology, Life Sciences, and Consumer Health.


  PanTheryx''s developer surface includes engineering blog, support, authentication, and 18 more developer resources.'
plans:
- name: PanTheryx Plans Pricing
  plan_count: 0
  slug: pantheryx-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: PanTheryx Rate Limits
  slug: pantheryx-rate-limits
scopes:
- name: PanTheryx Scopes
  scope_count: 4
  slug: pantheryx-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pantheryx/pantheryx-2026-09-02T150905.png
security:
- kind: authentication
  name: PanTheryx Authentication
  slug: pantheryx-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PanTheryx Domain Security
  slug: pantheryx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: buy-a-relesium-product
  slug: pantheryx-buy-a-relesium-product
  url: https://artifacts.apis.io/pantheryx/skills/pantheryx-buy-a-relesium-product.md
slug: pantheryx
tags:
- Company
- Nutrition
- Biotechnology
- Life Sciences
- Consumer Health
- Dietary Supplements
- Colostrum
- Animal Health
- E-Commerce
- Agentic Commerce
website: https://pantheryx.com/
---
