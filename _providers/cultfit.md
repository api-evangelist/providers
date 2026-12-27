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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cultfit/security/cultfit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cultfit-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cult.fit/security
- group: company
  title: ''
  type: Website
  url: https://www.cult.fit
- group: company
  title: ''
  type: Blog
  url: https://blog.cult.fit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/curefit
- group: operate
  title: ''
  type: Support
  url: https://www.cult.fit/contactUs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.cult.fit/terms_cult.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.cult.fit/privacy__cult.html
- group: auth
  href: https://artifacts.apis.io/cultfit/security/cultfit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cultfit-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://www.cult.fit/login
- group: build
  href: https://artifacts.apis.io/cultfit/packages/cultfit-packages.yml
  title: ''
  type: Packages
  url: packages/cultfit-packages.yml
- group: agent
  href: https://artifacts.apis.io/cultfit/llms/cultfit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cultfit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cultfit/plans/cultfit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cultfit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cultfit/rate-limits/cultfit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cultfit-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/cultfit/privacy/cultfit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cultfit-privacy-policy.yml
coverage:
  checked: '2026-08-10'
  detail: 'Cult.fit ships only end-user apps — every spec path (/openapi.json, /swagger.json, /api-docs) 404s on www.cult.fit, api.cure.fit and www.cultsport.com, there is no developer.cult.fit or docs.cult.fit host at all (DNS does not resolve), and the private app backend at api.cure.fit is explicitly walled off by robots.txt "Disallow: /api/".'
  evidence:
  - status: 404
    url: https://api.cure.fit/openapi.json
  - status: 200
    url: https://www.cult.fit/robots.txt
  - status: 404
    url: https://www.cult.fit/.well-known/agent-card.json
  - status: 200
    url: https://www.cultsport.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Cult.fit (Curefit / cure.fit, operated by Diverse Retails Private Limited) is an Indian health and fitness company offering a connected consumer experience across group fitness classes, gyms, at-home workouts, mental well-being and meditation, healthy food, and diagnostics. Its flagship products include CultPass gym and class memberships, sport and fitness centers, live and on-demand digital workouts, and the cult.fit and cure.fit mobile and web apps. Backed by Accel and other investors, the company operates a large consumer platform but does not publish a public developer API program; this API Evangelist profile captures its company identity, corporate web properties, and engineering surface (the curefit GitHub organization and engineering blog).
image: https://static.cure.fit/assets/images/social/social-share.jpg
layout: provider
modified: '2026-08-10'
name: Cult.fit
nav: Providers
network: true
overview: 'Cult.fit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Health, and Wellness.


  Cult.fit''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Cult.fit Plans Pricing
  plan_count: 0
  slug: cultfit-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Cult.fit Rate Limits
  slug: cultfit-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cultfit/cultfit-2026-07-25T210923.png
security:
- kind: domain-security
  name: Cult.fit Domain Security
  slug: cultfit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cult.fit Vulnerability Disclosure
  slug: cultfit-vulnerability-disclosure
  summary_line: contact published
slug: cultfit
tags:
- Company
- Consumer
- Fitness
- Health
- Wellness
- Meditation
- Mobile
- India
- Subscription
website: https://www.cult.fit
---
