---
access_model:
  confidence: medium
  label: Public read-only content API, no signup, no published pricing
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - plans
  - https://corporate.americangreetings.com/wp-json/wp/v2/products
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: An api. host that resolves through Akamai but returns an identical "Access Denied" 403 HTML body to every non-browser client on every path, including the site root. No documentation, no contract and n
  name: American Greetings API
  slug: american-greetings-api
- description: 'The public WordPress REST API (wp-json) of the American Greetings website at corporate.americangreetings.com: the route index of the site''s content management system, catalogued as one site surface ra'
  name: American Greetings Website (WordPress REST)
  slug: corporate-americangreetings-com-website-wordpress-rest
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/american-greetings/authentication/american-greetings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/american-greetings-authentication.yml
- group: design
  href: https://artifacts.apis.io/american-greetings/conventions/american-greetings-conventions.yml
  title: ''
  type: Conventions
  url: conventions/american-greetings-conventions.yml
- group: design
  href: https://artifacts.apis.io/american-greetings/errors/american-greetings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/american-greetings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/american-greetings/data-model/american-greetings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/american-greetings-data-model.yml
- group: design
  href: https://artifacts.apis.io/american-greetings/lifecycle/american-greetings-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/american-greetings-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/american-greetings/conformance/american-greetings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/american-greetings-conformance.yml
- group: agent
  href: https://artifacts.apis.io/american-greetings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/american-greetings/llms/american-greetings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/american-greetings-llms.txt
- group: commercial
  href: https://artifacts.apis.io/american-greetings/plans/american-greetings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/american-greetings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/american-greetings/rate-limits/american-greetings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/american-greetings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/american-greetings/finops/american-greetings-finops.yml
  title: ''
  type: FinOps
  url: finops/american-greetings-finops.yml
- group: auth
  href: https://artifacts.apis.io/american-greetings/security/american-greetings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-greetings-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aginteractive
- group: company
  title: ''
  type: Blog
  url: https://corporate.americangreetings.com/latest-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://corporate.americangreetings.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://corporate.americangreetings.com/about-us/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/american-greetings
- group: company
  title: ''
  type: Website
  url: https://www.americangreetings.com
created: '2026-04-19'
description: 'American Greetings is a privately held American manufacturer and marketer of social expression products — greeting cards, gift packaging, party goods, stationery, stickers and decals, and digital greetings — headquartered in Westlake, Ohio, and selling through mass retail, grocery, drug and specialty channels in North America and internationally. Its brand portfolio includes American Greetings, Papyrus, Carlton Cards, Jacquie Lawson and Blue Mountain. The company operates no public developer programme: there is no developer portal, no published API documentation, no SDK in any package registry, and no API pricing. The one machine-readable API it serves in public is the WordPress REST API on its corporate site, which exposes the company''s own brand and product-line catalogue as custom post types alongside its press releases and media library, readable anonymously.'
finops:
- has_sources: true
  method: generated
  name: American Greetings Finops
  primary_unit: ''
  service_category: Consumer Goods / Retail
  slug: american-greetings-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/american-greetings.png
layout: provider
modified: '2026-09-02'
name: American Greetings
nav: Providers
network: true
overview: 'American Greetings publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Greeting Cards, Gift Wrap, Celebration, Consumer Products, and Retail.


  American Greetings'' developer surface includes authentication, engineering blog, support, and 15 more developer resources.'
plans:
- name: American Greetings Plans Pricing
  plan_count: 1
  slug: american-greetings-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: American Greetings Rate Limits
  slug: american-greetings-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/american-greetings/american-greetings-2026-06-20T171917.png
security:
- kind: authentication
  name: American Greetings Authentication
  slug: american-greetings-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: American Greetings Domain Security
  slug: american-greetings-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: american-greetings-brand-and-product-catalog
  slug: american-greetings-brand-and-product-catalog
  url: https://artifacts.apis.io/american-greetings/skills/american-greetings-brand-and-product-catalog.md
- name: american-greetings-corporate-news
  slug: american-greetings-corporate-news
  url: https://artifacts.apis.io/american-greetings/skills/american-greetings-corporate-news.md
slug: american-greetings
tags:
- Greeting Cards
- Gift Wrap
- Celebration
- Consumer Products
- Retail
- Stationery
- Party Supplies
- Digital Greetings
- Content API
- WordPress REST API
website: https://www.americangreetings.com
---
