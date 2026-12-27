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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The public WordPress REST API (wp-json) of the PlusMargin website at plusmargin.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate API'
  name: PlusMargin Website (WordPress REST)
  slug: plusmargin-com-website-wordpress-rest
- description: RSS 2.0 syndication feed for PlusMargin's editorial content — Thai-language articles across Marketing, Business, Advertising, Technology, Learning, Insurance, Science and Lifestyle. Served as applicat
  name: PlusMargin RSS Feed
  slug: rss-feed
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://plusmargin.com
- group: company
  title: ''
  type: About
  url: https://plusmargin.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://plusmargin.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plusmargin.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/plusmargin/security/plusmargin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plusmargin-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://plusmargin.com/feed/
- group: other
  title: ''
  type: Sitemap
  url: https://plusmargin.com/sitemap.xml
- group: auth
  href: https://artifacts.apis.io/plusmargin/authentication/plusmargin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plusmargin-authentication.yml
- group: design
  href: https://artifacts.apis.io/plusmargin/conventions/plusmargin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plusmargin-conventions.yml
- group: design
  href: https://artifacts.apis.io/plusmargin/errors/plusmargin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plusmargin-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/plusmargin/rate-limits/plusmargin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plusmargin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plusmargin/plans/plusmargin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plusmargin-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/plusmargin/packages/plusmargin-packages.yml
  title: ''
  type: Packages
  url: packages/plusmargin-packages.yml
- group: agent
  href: https://artifacts.apis.io/plusmargin/llms/plusmargin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plusmargin-llms.txt
- group: other
  href: https://artifacts.apis.io/plusmargin/privacy/plusmargin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plusmargin-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: PlusMargin runs a four-page WordPress consulting site — its own page sitemap lists only /, /about/, /contact/ and /privacy-policy/ — with no developer, API, docs or pricing page, no api/developer/docs subdomain (all NXDOMAIN), and no package on any registry; the only machine-readable surface is the CMS's own /wp-json route index.
  evidence:
  - status: 200
    url: https://plusmargin.com/page-sitemap.xml
  - status: 404
    url: https://plusmargin.com/openapi.json
  - status: 404
    url: https://plusmargin.com/.well-known/agent-card.json
  - status: 404
    url: https://plusmargin.com/llms.txt
  - status: 200
    url: https://plusmargin.com/wp-json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: PlusMargin (Plus Margin) is a Bangkok, Thailand based digital marketing and business consulting practice operating under the tagline "Connect | Engage | Convert." The firm focuses on inbound marketing strategy, personalized and AI-assisted marketing, buyer-persona development, and customer-journey mapping for its clients, and publishes Thai-language editorial content across marketing, business, advertising, technology, learning, insurance, and lifestyle topics. It was surfaced as a portfolio company of 500 Global — where secondary sources describe an earlier Singapore-founded "predictive persuasion" e-commerce personalization product — but the domain today serves a four-page consulting and content site with no trace of that platform. Enrichment on 2026-08-12 confirmed no product API, no developer portal, no SDKs on any package registry, no /.well-known/ discovery surface, no llms.txt and no agent card. The one callable, machine-readable surface is the stock WordPress REST API
  the marketing site exposes at /wp-json — 237 routes across 11 namespaces, anonymously readable for content — which is WordPress core's API rather than a product PlusMargin designed, documents, or supports.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plusmargin.png
layout: provider
modified: '2026-08-12'
name: PlusMargin
nav: Providers
network: true
overview: 'PlusMargin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Digital Marketing, Consulting, and Advertising.


  PlusMargin''s developer surface includes authentication and 14 more developer resources.'
plans:
- name: PlusMargin Plans Pricing
  plan_count: 0
  slug: plusmargin-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: PlusMargin Rate Limits
  slug: plusmargin-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 12.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plusmargin/plusmargin-2026-09-02T151555.png
security:
- kind: authentication
  name: PlusMargin Authentication
  slug: plusmargin-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: PlusMargin Domain Security
  slug: plusmargin-domain-security
  summary_line: TLSv1.3
slug: plusmargin
tags:
- Company
- Marketing
- Digital Marketing
- Consulting
- Advertising
- Customer Engagement
- Thailand
website: https://plusmargin.com
---
