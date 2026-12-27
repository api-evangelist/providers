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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://storytellit.com
- group: start
  title: ''
  type: Login
  url: https://app.storytellit.com/
- group: operate
  title: ''
  type: Support
  url: https://storytellit.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storytellit.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LikeableLocal
- group: auth
  href: https://artifacts.apis.io/likeable-local/security/likeable-local-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/likeable-local-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/likeable-local/llms/likeable-local-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/likeable-local-llms.txt
- group: commercial
  href: https://artifacts.apis.io/likeable-local/plans/likeable-local-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/likeable-local-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/likeable-local/rate-limits/likeable-local-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/likeable-local-rate-limits.yml
coverage:
  checked: '2026-08-12'
  detail: 'A live production API answers at api.storytellit.com and api.likeablelocal.com — the same host the company''s own app bundle calls — but it is the login-gated Storytellit application''s private backend: /users returns 401 NotAuthenticated, /graphql refuses introspection with its own 401, and no reference, portal, or specification is published for it anywhere, not even to customers.'
  evidence:
  - status: 401
    url: https://api.storytellit.com/users
  - status: 401
    url: https://api.storytellit.com/graphql
  - status: 404
    url: https://api.storytellit.com/openapi.json
  - status: 404
    url: https://storytellit.com/developers/
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Likeable Local is a social media marketing company that now operates publicly as Storytellit — likeablelocal.com and www.likeablelocal.com both redirect to storytellit.com, while the product application at app.likeablelocal.com and app.storytellit.com still identifies itself as "Likeable Local" in its web app manifest. Storytellit sells social media management as a white-label service to digital agencies — strategy, custom content creation and publishing, paid social advertising, lead capture, and monthly performance reporting for the agency's clients, across verticals including dental, medical, legal, real estate, insurance, finance, eCommerce, and local business. The company is based in Portland, Maine, and was surfaced in the API Evangelist network as a 500 Global portfolio company. As of this enrichment pass Likeable Local / Storytellit publishes no public API, no developer portal, no API documentation, and no machine-readable specification; the public web surface is a four-page
  marketing site plus a private, login-gated React application. A production API does exist but is an internal application backend rather than a developer product — api.storytellit.com and api.likeablelocal.com both resolve to the same Amazon load balancer and run Express over FeathersJS, and every service path, including a GraphQL endpoint, rejects anonymous callers with HTTP 401 while serving no specification and no documentation of any kind.
image: https://app.storytellit.com/apple-touch-icon.png
layout: provider
modified: '2026-08-12'
name: Likeable Local
nav: Providers
network: true
overview: 'Likeable Local is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Marketing, Social Media Management, and Advertising.


  Likeable Local''s developer surface includes support and 8 more developer resources.'
plans:
- name: Likeable Local Plans Pricing
  plan_count: 0
  slug: likeable-local-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Likeable Local Rate Limits
  slug: likeable-local-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.5
  provenance: null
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
screenshot: https://apis.io/screenshots/likeable-local/likeable-local-2026-07-25T225142.png
security:
- kind: authentication
  name: Likeable Local Authentication
  slug: likeable-local-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Likeable Local Domain Security
  slug: likeable-local-domain-security
  summary_line: TLSv1.3 · HSTS
slug: likeable-local
tags:
- Company
- Social Media
- Marketing
- Social Media Management
- Advertising
- Small Business
- Agencies
- Software-as-a-Service
website: https://storytellit.com
---
