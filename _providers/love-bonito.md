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
  href: https://artifacts.apis.io/love-bonito/security/love-bonito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/love-bonito-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lovebonito.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lovebonito.com/intl/faq
- group: operate
  title: ''
  type: Support
  url: https://www.lovebonito.com/intl/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lovebonito.com/intl/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lovebonito.com/intl/pages/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/love-bonito
- group: commercial
  href: https://artifacts.apis.io/love-bonito/plans/love-bonito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/love-bonito-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/love-bonito/rate-limits/love-bonito-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/love-bonito-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/love-bonito/llms/love-bonito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/love-bonito-llms.txt
- group: commercial
  href: https://artifacts.apis.io/love-bonito/terms/love-bonito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/love-bonito-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/love-bonito/privacy/love-bonito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/love-bonito-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/love-bonito/eligibility/love-bonito-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/love-bonito-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/love-bonito/data-license/love-bonito-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/love-bonito-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Love, Bonito is a direct-to-consumer womenswear retailer whose product is clothing, not software; the only API host it runs, the Kong gateway at api.lovebonito.com, is undocumented private plumbing for its own storefront and mobile apps and returns 401 Unauthorized on every path including /.well-known/*, while no developers./docs. host resolves and its 2,472-URL sitemap contains no developer page.
  evidence:
  - status: 401
    url: https://api.lovebonito.com/
  - status: 401
    url: https://api.lovebonito.com/rest/all/schema
  - status: 401
    url: https://api.lovebonito.com/graphql
  - status: 0
    url: https://developers.lovebonito.com/
  - status: 404
    url: https://www.lovebonito.com/.well-known/api-catalog
  - status: 404
    url: https://www.lovebonito.com/.well-known/agent-card.json
  - status: 200
    url: https://www.lovebonito.com/media/sitemaps/sg_sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: Love, Bonito is a Singapore-headquartered direct-to-consumer womenswear brand, founded in 2010 out of the BonitoChico blogshop and now one of Southeast Asia's largest vertically integrated fashion labels. It designs, manufactures and retails women's apparel — Signatures, Staples and Capsule collections spanning tops, dresses, bottoms, matching sets, petites and maternity — through its own e-commerce storefront, iOS/Android shopping apps and physical stores across Singapore, Malaysia, Indonesia, Hong Kong, Cambodia and the Philippines. The commerce stack is a Next.js storefront on a Magento-derived backend with Storyblok for content, fronted by Cloudflare, with an internal Kong API gateway at api.lovebonito.com serving its own first-party apps. Love, Bonito publishes no public developer program, API reference, or machine-readable contract; its partner surface is an affiliate program run through third-party networks (Impact, FlexOffers), not a first-party API.
image: https://www.lovebonito.com/resources/favicons/192.png?v=3
layout: provider
modified: '2026-08-25'
name: Love Bonito
nav: Providers
network: true
overview: 'Love Bonito is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Fashion, and Apparel.


  Love Bonito''s developer surface includes support and 13 more developer resources.'
plans:
- name: Love Bonito Plans Pricing
  plan_count: 0
  slug: love-bonito-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Love Bonito Rate Limits
  slug: love-bonito-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/love-bonito/love-bonito-2026-09-02T150410.png
security:
- kind: domain-security
  name: Love Bonito Domain Security
  slug: love-bonito-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: love-bonito
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Apparel
- Direct to Consumer
- Singapore
- Southeast Asia
website: https://www.lovebonito.com/
---
