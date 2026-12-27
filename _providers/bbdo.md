---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the BBDO Worldwide website at bbdo.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: BBDO Worldwide Website (WordPress REST)
  slug: bbdo-com-website-wordpress-rest
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/bbdo/security/bbdo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbdo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/bbdo/discovery/bbdo-discovery.yml
  title: ''
  type: Discovery
  url: discovery/bbdo-discovery.yml
- group: docs
  href: https://artifacts.apis.io/bbdo/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: auth
  href: https://artifacts.apis.io/bbdo/authentication/bbdo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bbdo-authentication.yml
- group: design
  href: https://artifacts.apis.io/bbdo/conventions/bbdo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bbdo-conventions.yml
- group: design
  href: https://artifacts.apis.io/bbdo/errors/bbdo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bbdo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bbdo/data-model/bbdo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bbdo-data-model.yml
- group: design
  href: https://artifacts.apis.io/bbdo/lifecycle/bbdo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bbdo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bbdo/rate-limits/bbdo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bbdo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bbdo/plans/bbdo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bbdo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bbdo/conformance/bbdo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bbdo-conformance.yml
- group: build
  href: https://artifacts.apis.io/bbdo/packages/bbdo-packages.yml
  title: ''
  type: Packages
  url: packages/bbdo-packages.yml
- group: agent
  href: https://artifacts.apis.io/bbdo/llms/bbdo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bbdo-llms.txt
- group: company
  title: ''
  type: Website
  url: https://bbdo.com
- group: other
  title: ''
  type: Work
  url: https://bbdo.com/work
- group: company
  title: ''
  type: News
  url: https://bbdo.com/news
- group: company
  title: ''
  type: About
  url: https://bbdo.com/about
- group: other
  title: Omnicom Group
  type: Parent
  url: https://omc.com/
- group: other
  title: Omnicom Group (legacy domain, redirects to omc.com)
  type: ParentLegacy
  url: https://www.omnicomgroup.com/
- group: other
  title: DDB Worldwide
  type: SisterNetwork
  url: https://www.ddb.com/
- group: other
  title: TBWA Worldwide
  type: SisterNetwork
  url: https://www.tbwa.com/
- group: other
  title: Proximity Worldwide (BBDO's customer-engagement sibling)
  type: SisterAgency
  url: https://www.proximityworldwide.com/
- group: build
  title: BBDO on GitHub — 31 public repos, all campaign experiments and forks last pushed 2010-2014
  type: GitHubOrganization
  url: https://github.com/BBDO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bbdo
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/BBDO
- group: other
  title: Do Big Things
  type: Tagline
  url: ''
- group: other
  title: New York, NY, USA
  type: HeadquartersCity
  url: ''
- group: other
  title: '1928'
  type: Founded
  url: ''
- group: other
  title: ~15,000 employees / ~289 offices / ~81 countries (per Wikipedia)
  type: Scale
  url: ''
- group: other
  title: Cannes Lions Network of the Decade (2020)
  type: Award
  url: ''
- group: other
  title: Cannes Lions Network of the Year (2007-2011, 2017-2018)
  type: Award
  url: ''
- group: other
  title: Most Effective Network in the World — Global Effie Index (multiple years)
  type: Award
  url: ''
- group: build
  title: Pepsi
  type: NotableClient
  url: ''
- group: build
  title: Budweiser
  type: NotableClient
  url: ''
- group: build
  title: McDonald's
  type: NotableClient
  url: ''
- group: build
  title: M&M's / Mars
  type: NotableClient
  url: ''
- group: build
  title: Snickers
  type: NotableClient
  url: ''
- group: build
  title: Visa
  type: NotableClient
  url: ''
- group: build
  title: AT&T Business
  type: NotableClient
  url: ''
- group: build
  title: Volkswagen
  type: NotableClient
  url: ''
- group: build
  title: Skoda
  type: NotableClient
  url: ''
- group: build
  title: Whiskas
  type: NotableClient
  url: ''
- group: other
  title: Pepsi — "The Choice" (Super Bowl 60, 2026)
  type: NotableCampaign
  url: ''
- group: other
  title: Budweiser — "American Icons" (Super Bowl 60, 2026)
  type: NotableCampaign
  url: ''
- group: other
  title: Snickers — "You're Not You When You're Hungry"
  type: NotableCampaign
  url: ''
- group: other
  title: Visa — "It's Everywhere You Want To Be"
  type: NotableCampaign
  url: ''
- group: other
  title: Burger King — "Have It Your Way"
  type: NotableCampaign
  url: ''
created: '2026-05-23'
description: 'BBDO Worldwide is a global advertising agency network founded in 1928 and headquartered in New York City. It is the largest of the creative-agency networks owned by Omnicom Group, with roughly 15,000 employees across approximately 289 offices in 81 countries (per Wikipedia, citing company data). The agency''s positioning is "Do Big Things," and its public work is campaign-led — Pepsi, Budweiser, McDonald''s, M&M''s, Snickers, Visa, AT&T Business, Volkswagen, Skoda, Whiskas, and many more. BBDO has been named Cannes Lions Network of the Year multiple times since 2007 and Network of the Decade in 2020. BBDO does not publish a developer portal, public REST APIs, OpenAPI specifications, SDKs, status page, or pricing — its product is creative work delivered to brand clients, not software offered to developers. The one machine-readable surface bbdo.com serves is the WordPress REST API behind the site itself: /wp-json/ answers anonymously with a 200-route discovery document, and the
  agency''s own `work` and `news` custom post types are readable without credentials — 46 campaign case studies and 60 press items with draft-04 JSON Schemas available from each collection''s OPTIONS response. That is a CMS byproduct, not a product BBDO designed, documents, prices, or supports. This repository indexes the public properties (homepage, network site, news, parent company, GitHub org, and notable agency network members), captures what the WordPress API actually serves, and links BBDO to its parent Omnicom and sibling networks (DDB Worldwide, TBWA Worldwide).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bbdo.png
json_schemas:
- name: news
  property_count: 20
  slug: bbdo-news
- name: page
  property_count: 26
  slug: bbdo-pages
- name: post
  property_count: 28
  slug: bbdo-posts
- name: work
  property_count: 20
  slug: bbdo-work
layout: provider
modified: '2026-08-12'
name: BBDO Worldwide
nav: Providers
network: true
overview: 'BBDO Worldwide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Creative, Agency, and Agency Network.


  BBDO Worldwide''s developer surface includes authentication, product news, and 23 more developer resources.'
plans:
- name: BBDO Worldwide Plans Pricing
  plan_count: 0
  slug: bbdo-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: BBDO Worldwide Rate Limits
  slug: bbdo-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.5
  provenance:
    conformance: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bbdo/bbdo-2026-06-20T173054.png
security:
- kind: authentication
  name: BBDO Worldwide Authentication
  slug: bbdo-authentication
  summary_line: none/http · 3 schemes
- kind: domain-security
  name: BBDO Worldwide Domain Security
  slug: bbdo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bbdo
tags:
- Advertising
- Marketing
- Creative
- Agency
- Agency Network
- Holding Company Subsidiary
- Brand Strategy
- Media
- Content
- WordPress
website: https://bbdo.com
---
