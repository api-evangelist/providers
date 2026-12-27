---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/julienne-bruno/security/julienne-bruno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/julienne-bruno-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/julienne-bruno/well-known/julienne-bruno-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/julienne-bruno-well-known.yml
- group: agent
  href: https://artifacts.apis.io/julienne-bruno/llms/julienne-bruno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/julienne-bruno-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.juliennebruno.com
- group: company
  title: Content & Journal
  type: Blog
  url: https://www.juliennebruno.com/blogs/content
- group: operate
  title: Contact
  type: Support
  url: https://www.juliennebruno.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juliennebruno.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juliennebruno.com/pages/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/julienne-bruno/terms/julienne-bruno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/julienne-bruno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/julienne-bruno/privacy/julienne-bruno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/julienne-bruno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/julienne-bruno/eligibility/julienne-bruno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/julienne-bruno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/julienne-bruno/ai-preferences/julienne-bruno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/julienne-bruno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/julienne-bruno/data-license/julienne-bruno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/julienne-bruno-data-license.yml
created: '2026-07-17'
description: JULIENNE BRUNO is a London-based food company that creates, develops and produces naturally plant-based fresh cheeses. Its Collection 01 comprises Burrella, Superstraccia and Crematta - dairy-free, fermented products positioned as original foods in their own category rather than vegan imitations. Products are sold direct-to-consumer through a Shopify storefront and stocked at Ocado, Whole Foods, Planet Organic, Harrods and Selfridges, and featured on the menus of 800+ restaurants, pubs and cafes. Founded in 2020 and backed by Seedcamp, the brand and assets were later acquired by Harvey & Brockless (The Compleat Food Group). This is a consumer packaged goods company; it publishes no developer API - the profile is enriched from its public web surface.
image: https://www.juliennebruno.com/cdn/shop/files/HEADER_1920_1080_PIZZA2.jpg?v=1732110413
layout: provider
mcp_servers:
- description: Remote MCP server at www.juliennebruno.com over HTTP; 13 tools listed.
  name: Julienne Bruno MCP Server
  slug: julienne-bruno
modified: '2026-07-19'
name: Julienne Bruno
nav: Providers
network: true
overview: 'Julienne Bruno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Plant-Based, Vegan Cheese, and Consumer Packaged Goods.


  Julienne Bruno''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/julienne-bruno/julienne-bruno-2026-08-07T171030.png
security:
- kind: domain-security
  name: Julienne Bruno Domain Security
  slug: julienne-bruno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: julienne-bruno
tags:
- Company
- Food and Beverage
- Plant-Based
- Vegan Cheese
- Consumer Packaged Goods
- Direct to Consumer
- London
website: https://www.juliennebruno.com
---
