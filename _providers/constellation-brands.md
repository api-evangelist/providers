---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Constellation Brands Agentic Access
  operation_count: 10
  slug: constellation-brands-agentic-access
  summary_line: 10 operations
api_count: 13
apis:
- description: Returns promotional bottle-shot imagery for Constellation Brands products in multiple formats (PNG, JPG) and resolutions for use on partner sites, e-commerce experiences, and printed materials.
  name: Bottle Shots API
  slug: bottle-shots
- description: Retrieves tasting-note documents for wine and spirits brands so partners can render or print structured tasting copy alongside bottle shots and pricing.
  name: Tasting Notes API
  slug: tasting-notes
- description: Delivers "hot sheets" containing critical-review scores, awards, and promotional copy that distributors use to merchandise Constellation brands at retail.
  name: Hot Sheets API
  slug: hot-sheets
- description: Provides point-of-sale shelf-talker artwork keyed to specific products and promotional periods.
  name: Shelf Talkers API
  slug: shelf-talkers
- description: Returns neck-hanger artwork that distributors and retailers attach to bottles for in-store merchandising and promotions.
  name: Neck Hangers API
  slug: neck-hangers
- description: Supplies cocktail and beverage recipes featuring Constellation brands so on-premise partners and digital experiences can surface branded drink ideas.
  name: Recipes API
  slug: recipes
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The BottleShots API from Constellation Brands — 2 operation(s) for bottleshots.
  name: Constellation Brands BottleShots API
  slug: constellation-brands-bottleshots-api
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The HotSheets API from Constellation Brands — 1 operation(s) for hotsheets.
  name: Constellation Brands HotSheets API
  slug: constellation-brands-hotsheets-api
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The Items API from Constellation Brands — 3 operation(s) for items.
  name: Constellation Brands Items API
  slug: constellation-brands-items-api
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The NeckHangers API from Constellation Brands — 1 operation(s) for neckhangers.
  name: Constellation Brands NeckHangers API
  slug: constellation-brands-neckhangers-api
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The Recipes API from Constellation Brands — 1 operation(s) for recipes.
  name: Constellation Brands Recipes API
  slug: constellation-brands-recipes-api
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The ShelfTalkers API from Constellation Brands — 1 operation(s) for shelftalkers.
  name: Constellation Brands ShelfTalkers API
  slug: constellation-brands-shelftalkers-api
- baseURL: https://api.cbrands.com/v3
  baseurl_source: declared
  description: The TastingNotes API from Constellation Brands — 1 operation(s) for tastingnotes.
  name: Constellation Brands TastingNotes API
  slug: constellation-brands-tastingnotes-api
artifact_total: 28
collections:
- collection_type: open
  name: Constellation Brands Partner BottleShots API
  slug: open-constellation-brands-bottleshots-api
- collection_type: open
  name: Constellation Brands Partner BottleShots HotSheets API
  slug: open-constellation-brands-hotsheets-api
- collection_type: open
  name: Constellation Brands Partner BottleShots Items API
  slug: open-constellation-brands-items-api
- collection_type: open
  name: Constellation Brands Partner BottleShots NeckHangers API
  slug: open-constellation-brands-neckhangers-api
- collection_type: open
  name: Constellation Brands Partner BottleShots Recipes API
  slug: open-constellation-brands-recipes-api
- collection_type: open
  name: Constellation Brands Partner BottleShots ShelfTalkers API
  slug: open-constellation-brands-shelftalkers-api
- collection_type: open
  name: Constellation Brands Partner BottleShots TastingNotes API
  slug: open-constellation-brands-tastingnotes-api
- collection_type: open
  name: Constellation Brands Partner API
  slug: open-constellation-brands
common:
- group: commercial
  href: https://artifacts.apis.io/constellation-brands/plans/constellation-brands-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/constellation-brands-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/constellation-brands/rate-limits/constellation-brands-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/constellation-brands-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/constellation-brands/finops/constellation-brands-finops.yml
  title: ''
  type: FinOps
  url: finops/constellation-brands-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cbrands.com/blogs/stories
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cbrands.com/blogs/stories.atom
- group: other
  href: https://artifacts.apis.io/constellation-brands/capabilities/constellation-brands-capability-edges.yml
  title: Constellation Brands Business Capability Map
  type: CapabilityMap
  url: capabilities/constellation-brands-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/constellation-brands/agentic-access/constellation-brands-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/constellation-brands-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/constellation-brands/security/constellation-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constellation-brands-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/constellation-brands/authentication/constellation-brands-authentication.yml
  title: ''
  type: Authentication
  url: authentication/constellation-brands-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/constellation-brands
- group: company
  title: ''
  type: Website
  url: https://www.cbrands.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cbrands.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConstellationBrands
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.cbrands.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.cbrands.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cbrands.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cbrands.com/terms-of-use
created: '2026-03-21'
description: Constellation Brands is a Fortune 500 producer and marketer of beer, wine, and spirits brands such as Corona, Modelo, Robert Mondavi, and Casa Noble. Constellation publishes a partner-oriented API catalog at dev.cbrands.com that exposes product, brand, and digital-asset data (bottle shots, tasting notes, hot sheets, shelf talkers, neck hangers, recipes, and an items product API) to distributors, retailers, and on-premise partners. Most endpoints require an API key issued through the developer registration process.
finops:
- has_sources: true
  method: generated
  name: Constellation Brands Finops
  primary_unit: ''
  service_category: Beverages / Product Data API
  slug: constellation-brands-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/constellation-brands.png
layout: provider
modified: '2026-10-06'
name: Constellation Brands
nav: Providers
network: true
overview: 'Constellation Brands is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including BottleShots API, HotSheets API, Items API, and 10 more. Tagged areas include Alcohol, Beer, Beverages, Digital Assets, and Fortune 500.


  The Constellation Brands catalog on APIs.io includes 1 Spectral governance ruleset.


  Constellation Brands'' developer surface includes engineering blog, authentication, and 15 more developer resources.'
plans:
- name: Constellation Brands Plans Pricing
  plan_count: 1
  slug: constellation-brands-plans-pricing
press:
- date: ''
  title: 'Constellation Brands (NYSE: STZ) shifts mix as beer gains ...'
  url: https://www.stocktitan.net/sec-filings/STZ/8-k-constellation-brands-inc-reports-material-event-b16203aed940.html
- date: ''
  title: 8-K - 04/09/2025
  url: https://ir.cbrands.com/sec-filings/all-sec-filings/content/0000016918-25-000017/0000016918-25-000017.pdf
- date: ''
  title: Constellation Brands Updates Fiscal 2025 Outlook
  url: https://www.cbrands.com/blogs/press-releases/constellation-brands-updates-fiscal-2025-outlook
- date: ''
  title: 'Constellation Brands: Markets Drunk On AI Leave Alcohol ...'
  url: https://seekingalpha.com/article/4836848-constellation-brands-markets-drunk-on-ai-leave-alcohol-giant-at-pandemic-level-lows
- date: ''
  title: 'Constellation Brands: Leveraging Technology, Data, and ...'
  url: https://cdotimes.com/2024/07/01/constellation-brands-leveraging-technology-data-and-ai-for-excellence/
random_paper: 6
rate_limits:
- limit_count: 1
  name: Constellation Brands Rate Limits
  slug: constellation-brands-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Constellation Brands API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: constellation-brands-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/constellation-brands/constellation-brands-2026-06-20T174911.png
security:
- kind: authentication
  name: Constellation Brands Authentication
  slug: constellation-brands-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Constellation Brands Domain Security
  slug: constellation-brands-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: constellation-brands
tags:
- Alcohol
- Beer
- Beverages
- Digital Assets
- Fortune 500
- Spirits
- Wine
- Food and Beverage
website: https://www.cbrands.com/
---
