---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wooden-street/security/wooden-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wooden-street-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wooden-street/llms/wooden-street-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wooden-street-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wooden-street/plans/wooden-street-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wooden-street-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wooden-street/rate-limits/wooden-street-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wooden-street-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.woodenstreet.com/
- group: company
  title: ''
  type: Blog
  url: https://www.woodenstreet.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.woodenstreet.com/grievance-redressal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.woodenstreet.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.woodenstreet.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/wooden-street/terms/wooden-street-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wooden-street-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wooden-street/privacy/wooden-street-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wooden-street-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wooden-street/eligibility/wooden-street-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wooden-street-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wooden-street/ai-preferences/wooden-street-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wooden-street-ai-preferences.yml
coverage:
  checked: '2026-09-04'
  detail: 'Wooden Street is a physical-goods retailer — an Indian direct-to-consumer furniture brand that manufactures and sells solid-wood furniture through woodenstreet.com and 100+ company-owned experience stores — so there is no product to expose as an API and no developer program to find: its own robots.txt disallows /api/, its 345-URL information sitemap contains no developer, API, partner or integration page, no public package registry, Postman workspace or GitHub organization carries a first-party client, and the one first-party backend host that does resolve (api.woodenstreet.com, behind Cloudflare) answers every discovery path with its private JSON envelope {"status":"error","message":"Route not found"}.'
  evidence:
  - status: 200
    url: https://www.woodenstreet.com/
  - status: 404
    url: https://www.woodenstreet.com/openapi.json
  - status: 404
    url: https://www.woodenstreet.com/.well-known/agent-card.json
  - status: 404
    url: https://api.woodenstreet.com/openapi.json
  - status: 404
    url: https://api.woodenstreet.com/graphql
  - status: 404
    url: https://api.woodenstreet.com/.well-known/agent-card.json
  - status: 404
    url: https://www.woodenstreet.com/developers
  reason: not-a-software-company
  state: none
created: '2026-09-04'
description: 'Wooden Street (operated by Ufurnish Technology Pvt. Ltd.) is an Indian direct-to-consumer furniture and home-furnishing brand founded in 2015 in Jaipur, Rajasthan by Lokendra Ranawat, Virendra Ranawat, Dinesh Pratap Singh and Vikas Baheti. It sells solid-wood and custom-made furniture, mattresses, home decor, modular kitchens and wardrobes through woodenstreet.com and a company-owned, company-operated network of experience stores across more than 100 Indian cities, backed by its own manufacturing and warehousing. The company is venture-backed (Indian Angel Network and Rajasthan Venture Capital Funds, then WestBridge Capital in 2022 and a Series C led by Premji Invest) and appears in the API Evangelist network via the secondary-market harvest, where it is listed on EquityZen and Nasdaq Private Market. As of this enrichment pass Wooden Street publishes no public developer program: there is no developer portal, API reference, OpenAPI/GraphQL/AsyncAPI definition, SDK, Postman collection,
  MCP server or agent card anywhere on its public surface, and its robots.txt explicitly disallows /api/. A first-party backend host, api.woodenstreet.com, is reachable and answers with a JSON envelope, but it is the undocumented private backend for the retail storefront and mobile apps rather than a published API product.'
image: https://www.woodenstreet.com/apple-touch-icon.png
layout: provider
modified: '2026-09-04'
name: Wooden Street
nav: Providers
network: true
overview: 'Wooden Street is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Furniture, Home Furnishings, E-Commerce, and Retail.


  Wooden Street''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Wooden Street Plans Pricing
  plan_count: 0
  slug: wooden-street-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Wooden Street Rate Limits
  slug: wooden-street-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wooden-street/wooden-street-2026-10-11T195738.png
security:
- kind: domain-security
  name: Wooden Street Domain Security
  slug: wooden-street-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wooden-street
tags:
- Company
- Furniture
- Home Furnishings
- E-Commerce
- Retail
- Direct to Consumer
- Interior Design
- India
website: https://www.woodenstreet.com/
---
