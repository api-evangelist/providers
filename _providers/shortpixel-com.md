---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Image optimization API documented at the developer portal.
  name: ShortPixel API
  slug: shortpixel-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/shortpixel-com/hosts/shortpixel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shortpixel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shortpixel-com/vendors/shortpixel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shortpixel-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.shortpixel.com/login
- group: start
  title: ''
  type: Login
  url: https://shortpixel.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/short-pixel-optimizer/
- group: auth
  href: https://artifacts.apis.io/shortpixel-com/security/shortpixel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortpixel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shortpixel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shortpixel.com/api-docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shortpixel.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://shortpixel.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://shortpixel.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shortpixel.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shortpixel.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shortpixel.com/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://api.shortpixel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShortPixel provides image optimization services, including compression, conversion to WebP and AVIF, and adaptive image delivery. Based in Bucharest, Romania, the company offers tools for developers and website owners such as online compression, background removal, upscaling, and WordPress plugins. Their platform also includes a CDN, API documentation, and various pricing plans for individuals and enterprises.
image: https://shortpixel.com/img/bighead.jpg
layout: provider
modified: '2026-11-24'
name: ShortPixel
nav: Providers
network: true
overview: 'ShortPixel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Optimization, WebP, AVIF, and WordPress.


  ShortPixel''s developer surface includes support, documentation, pricing, engineering blog, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShortPixel Domain Security
  slug: shortpixel-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shortpixel-com
tags:
- Company
- Image Optimization
- WebP
- AVIF
- WordPress
website: https://shortpixel.com/
---
