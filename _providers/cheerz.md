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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cheerz/security/cheerz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheerz-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cheerz/well-known/cheerz-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/cheerz-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/cheerz/plans/cheerz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cheerz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cheerz/rate-limits/cheerz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cheerz-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cheerz/llms/cheerz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cheerz-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.cheerz.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.cheerz.com/hc/fr
- group: operate
  title: ''
  type: Contact
  url: https://www.cheerz.com/en/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.cheerz.com/fr/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cheerz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cheerz.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cheerz.com/en/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.cheerz.com/en/legal
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.cheerz.com/en/code-of-conduct
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/cheerz-photo-printing/id690875126
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.printklub.polabox
- group: other
  title: ''
  type: ParentCompany
  url: https://www.cewe-group.com/en/about-us/corporate-group/sites/paris-site-cheerz.html
- group: build
  title: ''
  type: IntegrationModel
  url: ''
- group: other
  title: ''
  type: Products
  url: ''
- group: commercial
  href: https://artifacts.apis.io/cheerz/terms/cheerz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cheerz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cheerz/privacy/cheerz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cheerz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cheerz/eligibility/cheerz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cheerz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cheerz/data-license/cheerz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cheerz-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Cheerz is a consumer photo-printing retailer with no developer surface of any kind — the only HTTP 200 on any API-shaped path is www.cheerz.com/api-docs, which is the Google-OAuth sign-in screen for the internal "Cheerz Admin" back office rather than an API reference, no api. or developer. or docs. subdomain of cheerz.com resolves in DNS, the 418-URL English and 464-URL French sitemaps contain nothing but products, categories, collections, blog posts and four legal pages, robots.txt Disallows the /*/api/* private JSON backend its own SPA and mobile apps call, and no first-party client library exists on npm, PyPI, RubyGems or Packagist.
  evidence:
  - status: 404
    url: https://www.cheerz.com/openapi.json
  - status: 404
    url: https://www.cheerz.com/developers
  - status: 404
    url: https://www.cheerz.com/graphql
  - status: 200
    url: https://www.cheerz.com/api-docs
  - status: 404
    url: https://www.cheerz.com/.well-known/agent-card.json
  - status: 404
    url: https://support.cheerz.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Cheerz is a French direct-to-consumer photo-printing brand. Customers pick photos from their phone camera roll or a connected cloud gallery in the Cheerz iOS/Android app or on cheerz.com, and Cheerz prints and ships the result as photo prints, fridge magnets, photo books and albums, wall canvases, framed prints and posters, calendars including advent calendars, puzzles, greeting and invitation cards, and the branded Cheerz Box and Memory Box gift formats. Founded in Paris in 2012 under the legal entity Printklub, backed by Serena Capital and Iron Capital, and acquired by the German photo-finishing group CEWE Stiftung & Co. KGaA in February 2018 for roughly EUR 45 million; it continues to operate as CEWE's Paris site. Cheerz publishes no public API, developer portal, SDK or machine-readable contract of any kind — it is an end-user retail product, and partnership, bulk-order and affiliate enquiries are handled by a human contact channel rather than a developer programme.
image: https://avatars.githubusercontent.com/u/2437868?v=4
layout: provider
modified: '2026-08-17'
name: Cheerz
nav: Providers
network: true
overview: 'Cheerz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Photo Printing, E-Commerce, and Personalized Gifts.


  Cheerz''s developer surface includes engineering blog, legal docs, and 19 more developer resources.'
plans:
- name: Cheerz Plans Pricing
  plan_count: 0
  slug: cheerz-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Cheerz Rate Limits
  slug: cheerz-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cheerz/cheerz-2026-09-02T145034.png
security:
- kind: domain-security
  name: Cheerz Domain Security
  slug: cheerz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cheerz
tags:
- Company
- Consumer
- Photo Printing
- E-Commerce
- Personalized Gifts
- Mobile Commerce
- Print on Demand
- France
website: https://www.cheerz.com/en
---
