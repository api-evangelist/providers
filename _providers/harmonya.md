---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/harmonya/rate-limits/harmonya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harmonya-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.harmonya.com/
- group: company
  title: ''
  type: Blog
  url: https://www.harmonya.com/perspectives
- group: operate
  title: ''
  type: Support
  url: mailto:support@harmonya.com
- group: start
  title: ''
  type: SignUp
  url: https://app.harmonya.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harmonya.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harmonya.com/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/harmonya/authentication/harmonya-authentication.yml
  title: ''
  type: OpenIDConnect
  url: authentication/harmonya-authentication.yml
- group: auth
  href: https://artifacts.apis.io/harmonya/security/harmonya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/harmonya/llms/harmonya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harmonya-llms.txt
- group: commercial
  href: https://artifacts.apis.io/harmonya/plans/harmonya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harmonya-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/harmonya/privacy/harmonya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harmonya-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: 'Harmonya has a real programmatic surface — the app.harmonya.com tenant backend, protected by its own Auth0 tenant with a client_credentials grant enabled — but publishes no developer portal, reference or spec anywhere: api., docs., developer. and developers.harmonya.com are all NXDOMAIN, the 150-URL sitemap has no developer page, and every commercial path on the site ends at the /get-a-demo form.'
  evidence:
  - status: 200
    url: https://www.harmonya.com/sitemap.xml
  - status: 404
    url: https://www.harmonya.com/openapi.json
  - status: 404
    url: https://app.harmonya.com/openapi.json
  - status: 404
    url: https://www.harmonya.com/llms.txt
  - status: 404
    url: https://www.harmonya.com/.well-known/agent-card.json
  - status: 200
    url: https://harmonya.us.auth0.com/.well-known/openid-configuration
  - status: 200
    url: https://www.harmonya.com/get-a-demo
  reason: sales-gate
  state: gated
created: '2026-08-22'
description: Harmonya is a New York- and Tel Aviv-based product intelligence company for consumer packaged goods manufacturers and retailers. Founded in 2021, it reads live product listings, pack and label copy, manufacturer specs, syndicated feeds and consumer reviews, and turns them into normalized product attributes at the UPC level — claims, ingredients, flavors, pack, dietary positioning and measured nutrition values — plus demand themes and consumer-voice signals layered on top. The platform ships as four modules (Demand Intelligence, Consumer Intelligence, Attribute Intelligence and Product Catalog) delivered through a tenant web application at app.harmonya.com and as an enriched product feed into a customer's PIM, data lake and analytics stack. Harmonya publishes no public developer portal, API reference or machine-readable contract; access runs through a sales conversation and an Auth0-protected tenant.
image: https://cdn.prod.website-files.com/62399ef94090aecdfc702bde/62399ef94090ae5993702bfb_Harmonya_primaryLogo_256.png
layout: provider
modified: '2026-08-22'
name: Harmonya
nav: Providers
network: true
overview: 'Harmonya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Intelligence, Product Data, Data Enrichment, and Consumer Packaged Goods.


  Harmonya''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
plans:
- name: Harmonya Plans Pricing
  plan_count: 0
  slug: harmonya-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Harmonya Rate Limits
  slug: harmonya-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.6
  provenance: null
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
screenshot: https://apis.io/screenshots/harmonya/harmonya-2026-09-02T145705.png
security:
- kind: authentication
  name: Harmonya Authentication
  slug: harmonya-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Harmonya Domain Security
  slug: harmonya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harmonya
tags:
- Company
- Product Intelligence
- Product Data
- Data Enrichment
- Consumer Packaged Goods
- Retail
- Consumer Insights
- Retail Media
- Artificial Intelligence
website: https://www.harmonya.com/
---
