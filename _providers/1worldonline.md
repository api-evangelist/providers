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
api_count: 1
apis:
- description: The first-party HTTP backend behind the 1World Online publisher portal, widget frontend and loyalty applications. Its host is declared by 1World Online's own frontend configuration (URL_SERVER_API_NEW
  name: 1World Platform API
  slug: 1worldonline-platform
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://1worldonline.com/
- group: operate
  title: ''
  type: Support
  url: https://welcome.1worldonline.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://frontend-wleu.1worldonline.com/#!/become-partner
- group: commercial
  title: ''
  type: TermsOfService
  url: https://welcome.1worldonline.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://welcome.1worldonline.com/terms/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@1WorldOnline
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1worldonline-rnd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1world-online/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/1World_Online/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCFFAw-lm7sOEHjjKnt3OCaQ
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/1world-online/
- group: auth
  href: https://artifacts.apis.io/1worldonline/security/1worldonline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1worldonline-domain-security.yml
- group: design
  href: https://artifacts.apis.io/1worldonline/lifecycle/1worldonline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1worldonline-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/1worldonline/llms/1worldonline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1worldonline-llms.txt
- group: commercial
  href: https://artifacts.apis.io/1worldonline/plans/1worldonline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1worldonline-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1worldonline/rate-limits/1worldonline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1worldonline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1worldonline/terms/1worldonline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1worldonline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1worldonline/privacy/1worldonline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1worldonline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1worldonline/eligibility/1worldonline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1worldonline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/1worldonline/ai-preferences/1worldonline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1worldonline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1worldonline/data-license/1worldonline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1worldonline-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 1World Online's platform backend is live at app-wleu.1worldonline.com and its own frontend configuration names it, but the only route to it is the publisher/advertiser partner registration SPA at frontend-wleu.1worldonline.com — the formerly public Swagger UI host api.1worldonline.com no longer resolves in DNS, and the live backend returns 404 for every conventional specification path.
  evidence:
  - status: 0
    url: https://api.1worldonline.com/
  - status: 404
    url: https://app-wleu.1worldonline.com/openapi.json
  - status: 404
    url: https://app-wleu.1worldonline.com/v3/api-docs
  - status: 404
    url: https://app-wleu.1worldonline.com/swagger-ui.html
  - status: 200
    url: https://portal-wleu.1worldonline.com/
  - status: 200
    url: https://app-wleu.1worldonline.com/actuator
  reason: partner-login
  state: gated
created: '2026-09-05'
description: 1World Online is an audience-engagement and interactive-advertising company, operating since 2012, that serves media publishers, advertisers and travel brands. Its platform embeds Interactive Media Units — polls, quizzes, trivia, debates and surveys — into publisher pages in 30+ languages, turns the resulting engagement into interactive ad inventory and first-party audience insight, and rewards participants through a points-based loyalty program and Web3 collectables (TravelVerse). The company also operates a technology center offering custom development and integration services. Its platform backend is live at app-wleu.1worldonline.com and serves the publisher portal, widget frontend and loyalty applications, but 1World Online publishes no public developer portal, API reference or machine-readable contract today, and the historic public Swagger UI host api.1worldonline.com no longer resolves.
image: https://1worldonline.com/images/logo.svg
layout: provider
modified: '2026-09-05'
name: 1World Online
nav: Providers
network: true
overview: '1World Online is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Audience Engagement, Polls, Surveys, and Quizzes.


  1World Online''s developer surface includes support, signup flow, engineering blog, YouTube channel, and 17 more developer resources.'
plans:
- name: 1World Online Plans Pricing
  plan_count: 0
  slug: 1worldonline-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: 1World Online Rate Limits
  slug: 1worldonline-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/1worldonline/1worldonline-2026-10-11T092017.png
security:
- kind: domain-security
  name: 1World Online Domain Security
  slug: 1worldonline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 1worldonline
tags:
- Advertising
- Audience Engagement
- Polls
- Surveys
- Quizzes
- Loyalty
- Media
- Publishing
- Widgets
- Web3
website: https://1worldonline.com/
---
