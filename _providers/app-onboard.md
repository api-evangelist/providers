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
- group: operate
  href: https://artifacts.apis.io/app-onboard/rate-limits/app-onboard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/app-onboard-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.quvy.com
- group: other
  title: ''
  type: CompanyDomain
  url: https://apponboard.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quvy.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.quvy.com/all-blog-posts/
- group: operate
  title: ''
  type: Support
  url: https://www.quvy.com/contact/
- group: start
  title: ''
  type: Login
  url: https://www.quvy.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://public.quvy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://public.quvy.com/privacy
- group: other
  title: ''
  type: CaseStudies
  url: https://www.quvy.com/case-studies/
- group: auth
  href: https://artifacts.apis.io/app-onboard/security/app-onboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/app-onboard-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AppOnboard
- group: commercial
  href: https://artifacts.apis.io/app-onboard/plans/app-onboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/app-onboard-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/app-onboard/llms/app-onboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/app-onboard-llms.txt
coverage:
  checked: '2026-08-12'
  detail: Quvy's entire published site is five sitemap URLs (home, pricing, contact, login, blog) with no developer page of any kind, and the product's only machine surface is the web app's own AWS AppSync GraphQL backend, which is undocumented and answers anonymous introspection with HTTP 401 UnauthorizedException.
  evidence:
  - status: 200
    url: https://www.quvy.com/sitemap.xml
  - status: 401
    url: https://evlns23x7jdknaffuzd6ittk7a.appsync-api.us-east-1.amazonaws.com/graphql
  - status: 404
    url: https://www.quvy.com/api/openapi.json
  - status: 404
    url: https://www.quvy.com/.well-known/agent-card.json
  - status: 404
    url: https://www.quvy.com/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AppOnBoard, Inc. is a Los Angeles-based technology company founded in 2016 that builds AI-driven creative and advertising tools for app and game marketers. Its best-known product is Buildbox, a no-code platform for making games and apps without programming, and its current flagship is Quvy, an AI ad-creation and testing platform that generates static, video, and concept ad variations and predicts their performance against synthetic audiences before any real ad spend. Quvy targets marketers, indie and studio game developers, SaaS companies, and brands that want to replace slow, expensive A/B testing and agencies with fast simulation-based creative optimization. AppOnBoard is backed by 500 Global; its original apponboard.com domain now redirects to the Quvy product at quvy.com. This profile carries the company identity and website properties; AppOnBoard publishes no public API, developer portal, SDKs, or OpenAPI at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/app-onboard.png
layout: provider
modified: '2026-08-12'
name: App Onboard
nav: Providers
network: true
overview: 'App Onboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Artificial Intelligence, and Marketing.


  App Onboard''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: App Onboard Plans Pricing
  plan_count: 7
  slug: app-onboard-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: App Onboard Rate Limits
  slug: app-onboard-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/app-onboard/app-onboard-2026-07-25T200734.png
security:
- kind: domain-security
  name: App Onboard Domain Security
  slug: app-onboard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: app-onboard
tags:
- Company
- Advertising
- AdTech
- Artificial Intelligence
- Marketing
- Creative
- Game Development
- No-Code
- Synthetic Data
website: https://www.quvy.com
---
