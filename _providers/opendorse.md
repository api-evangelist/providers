---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/opendorse/security/opendorse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendorse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendorse.com/
- group: operate
  title: ''
  type: Support
  url: https://help.opendorse.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.opendorse.com/
- group: company
  title: ''
  type: Blog
  url: https://biz.opendorse.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://biz.opendorse.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://biz.opendorse.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.opendorse.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biz.opendorse.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biz.opendorse.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Opendorse
- group: agent
  href: https://artifacts.apis.io/opendorse/llms/opendorse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opendorse-llms.txt
- group: commercial
  href: https://artifacts.apis.io/opendorse/plans/opendorse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opendorse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opendorse/rate-limits/opendorse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opendorse-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/opendorse/packages/opendorse-packages.yml
  title: ''
  type: Packages
  url: packages/opendorse-packages.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/opendorse-stock
- group: commercial
  href: https://artifacts.apis.io/opendorse/terms/opendorse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opendorse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opendorse/privacy/opendorse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opendorse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opendorse/eligibility/opendorse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opendorse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opendorse/ai-preferences/opendorse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opendorse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opendorse/data-license/opendorse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opendorse-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Opendorse runs a live API host at api.opendorse.com behind Azure Front Door, but it is the private backend for its own web and mobile apps: the root serves a stock "Your app is up and running." page, every /swagger* path is refused 403 at the edge, /openapi.json and /v1/openapi.json 404, the biz.opendorse.com page sitemap lists no developer or API page among its 80 published pages, the help-center llms.txt index of 146 articles contains zero mentions of "API", "webhook" or "developer", and the Opendorse GitHub organization has no public repositories.'
  evidence:
  - status: 404
    url: https://api.opendorse.com/openapi.json
  - status: 403
    url: https://api.opendorse.com/swagger/v1/swagger.json
  - status: 200
    url: https://api.opendorse.com/
  - status: 404
    url: https://opendorse.com/.well-known/api-catalog
  - status: 200
    url: https://biz.opendorse.com/page-sitemap.xml
  - status: 200
    url: https://api.github.com/orgs/Opendorse/repos
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Opendorse is an athlete marketplace and name, image and likeness (NIL) technology company headquartered in Lincoln, Nebraska. Its platform lets brands, fans, schools, collectives and sponsors send endorsement deals to athletes, and lets athletes understand, price, accept and fulfill those deals. The product set spans Opendorse Deals (an open athlete endorsement marketplace), Opendorse Social (branded social content scheduling, delivery and publishing across X, Facebook, Instagram, TikTok and LinkedIn), Opendorse Ready (athlete NIL education), Opendorse Compliance and Disclosure (deal disclosure workflows and reporting for athletic departments), Contracts, Team Builder, and data products including Market Intel and the Athlete Rate Card fair-market-value estimate. Opendorse works with more than 100 NCAA athletic departments and with the USOPC, NFLPA, MLBPA, NBPA, NHLPA, PGA TOUR and LPGA. It ships an end-user product only: as of this profile Opendorse publishes no public developer
  portal, API reference or machine-readable contract.'
image: https://biz.opendorse.com/wp-content/uploads/2026/04/OpendorseHomePage_04292026.jpg
layout: provider
modified: '2026-08-26'
name: Opendorse
nav: Providers
network: true
overview: 'Opendorse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Athletes, Name Image Likeness, and NIL.


  Opendorse''s developer surface includes support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Opendorse Plans Pricing
  plan_count: 3
  slug: opendorse-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Opendorse Rate Limits
  slug: opendorse-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 24.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 23.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendorse/opendorse-2026-09-02T150852.png
security:
- kind: domain-security
  name: Opendorse Domain Security
  slug: opendorse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: opendorse
tags:
- Company
- Sports
- Athletes
- Name Image Likeness
- NIL
- Marketplace
- Endorsements
- Social Media
- Compliance
- Higher Education
- Payments
- Marketing
website: https://opendorse.com/
---
