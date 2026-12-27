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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/icon-source/plans/icon-source-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icon-source-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/icon-source/rate-limits/icon-source-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icon-source-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/icon-source/security/icon-source-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icon-source-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/icon-source/llms/icon-source-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icon-source-llms.txt
- group: company
  title: ''
  type: Website
  url: https://iconsource.com/
- group: company
  title: ''
  type: Blog
  url: https://iconsource.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://iconsource.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://iconsource.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://prod.iconsource.app/r/signup
- group: start
  title: ''
  type: Login
  url: https://prod.iconsource.app/r/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iconsource.com/terms-of-service-brands/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prod.iconsource.app/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/icon-source
- group: commercial
  href: https://artifacts.apis.io/icon-source/terms/icon-source-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/icon-source-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/icon-source/privacy/icon-source-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icon-source-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/icon-source/eligibility/icon-source-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/icon-source-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/icon-source/data-license/icon-source-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/icon-source-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Icon Source ships its athlete-endorsement marketplace only as an end-user web and mobile product; iconsource.com/developers, /developer, /api and /docs all 404, no GitHub organization exists, and the app's sole backend is a private tRPC service at api.prod.iconsource.app that answers every path with 'No "query"-procedure on path' and publishes no OpenAPI or SDL.
  evidence:
  - status: 404
    url: https://iconsource.com/developers
  - status: 404
    url: https://iconsource.com/api
  - status: 404
    url: https://api.prod.iconsource.app/openapi.json
  - status: 404
    url: https://api.iconsource.com/swagger.json
  - status: 404
    url: https://iconsource.com/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Icon Source is a Denver, Colorado marketplace that connects brands, marketing agencies and universities with professional and college athletes for endorsement, appearance, speaking and social-media deals, including Name, Image and Likeness (NIL) engagements. Founded in 2018 by Chase Garrett, the platform lets brands search and filter verified athletes by location, interest, rate, audience size and demographics, build and send contracts, and pay athletes in-platform, charging a 10% transaction fee on each deal that is signed and closed. A companion product, Icon Suite (launched March 2022), gives universities NIL disclosure and compliance tooling. Icon Source is delivered strictly as an end-user product — a web application at prod.iconsource.app plus iOS and Android apps — and publishes no public API, SDK, developer portal or machine-readable contract of any kind.
image: https://iconsource.com/wp-content/uploads/2022/07/cropped-favicon-192x192.jpg
layout: provider
modified: '2026-08-22'
name: Icon Source
nav: Providers
network: true
overview: 'Icon Source is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Athletes, Marketing, and Advertising.


  Icon Source''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Icon Source Plans Pricing
  plan_count: 0
  slug: icon-source-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Icon Source Rate Limits
  slug: icon-source-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.4
      score: 7.4
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 13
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
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icon-source/icon-source-2026-09-02T145821.png
security:
- kind: domain-security
  name: Icon Source Domain Security
  slug: icon-source-domain-security
  summary_line: TLSv1.3 · DMARC
slug: icon-source
tags:
- Company
- Sports
- Athletes
- Marketing
- Advertising
- Influencer Marketing
- Marketplace
- NIL
- Sponsorship
- Higher Education
website: https://iconsource.com/
---
