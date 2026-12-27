---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: other
  href: https://artifacts.apis.io/ground/hosts/ground-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ground-hosts.yml
- group: build
  href: https://artifacts.apis.io/ground/integrations/ground-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ground-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ground/vendors/ground-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ground-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.ground.news/
- group: operate
  href: https://artifacts.apis.io/ground/rate-limits/ground-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ground-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://ground.news/
- group: company
  title: ''
  type: About
  url: https://ground.news/about
- group: company
  title: ''
  type: Blog
  url: https://ground.news/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ground.news/blog/rss
- group: company
  title: ''
  type: Careers
  url: https://ground.news/careers
- group: commercial
  title: ''
  type: Pricing
  url: https://ground.news/subscribe
- group: start
  title: ''
  type: SignUp
  url: https://ground.news/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ground.news/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ground.news/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://ground.news/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ground.news
- group: operate
  title: ''
  type: FAQ
  url: https://ground.news/frequently-asked-questions
- group: company
  title: ''
  type: Newsletter
  url: https://ground.news/newsletters/daily-ground
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/apple-store/id1324203419
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.checkitt
- group: auth
  href: https://artifacts.apis.io/ground/security/ground-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ground-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ground/components/ground-components.yml
  title: ''
  type: Components
  url: components/ground-components.yml
- group: commercial
  href: https://artifacts.apis.io/ground/plans/ground-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ground-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/ground/terms/ground-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ground-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ground/privacy/ground-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ground-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ground/eligibility/ground-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ground-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ground/ai-preferences/ground-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ground-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ground/data-license/ground-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ground-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Ground News ships only a consumer news app: its single live machine surface, api.ground.news, is the private Express backend of that app and answers HTTP 418 "I''m a Teapot" to every path including the root, while developer., developers., docs., status. and trust.ground.news do not resolve at all and every well-known, OpenAPI and agent-card path on the four hosts it does serve returns 404 — the only third-party integration point it publishes is a single unauthenticated iframe story widget.'
  evidence:
  - status: 418
    url: https://api.ground.news/openapi.json
  - status: 418
    url: https://api.ground.news/
  - status: 404
    url: https://ground.news/openapi.json
  - status: 404
    url: https://ground.news/graphql
  - status: 404
    url: https://ground.news/.well-known/agent-card.json
  - status: 404
    url: https://ground.news/.well-known/agent.json
  - status: 404
    url: https://ground.news/llms.txt
  - status: 404
    url: https://about.ground.news/.well-known/security.txt
  - status: 404
    url: https://help.ground.news/openapi.json
  - status: 404
    url: https://api.github.com/orgs/groundnews
  - status: 200
    url: https://ground.news/widget/story?offset=1
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Ground News is a news aggregation platform, built by Snapwise Inc. and backed by Techstars, that helps readers see every side of every story. It gathers coverage of each news event from across the political spectrum and pairs every story with media bias ratings, factuality assessments, and source‑ownership transparency. Signature features include the Blindspot Feed that surfaces stories disproportionately covered by the left or right, a per‑story bias‑distribution bar, local news customization, daily briefing newsletters, browser extensions, and iOS/Android apps. Ground News does not currently publish a public developer API, developer portal, or API documentation, and its one live machine surface, api.ground.news, is the private backend of its own apps. The single integration point it does publish is an unauthenticated embeddable iframe story widget. This profile captures that widget, the company's public web and commercial surface, the contract‑discovery probe record, and its
  domain‑security posture, providing a comprehensive overview of its consumer‑focused services and the limited integration options it offers.
image: https://groundnews.b-cdn.net/assets/logo4/GN_Square.png
layout: provider
modified: '2026-08-13'
name: Ground News
nav: Providers
network: true
overview: 'Ground News is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, Media, Media Bias, and News Aggregation.


  Ground News'' developer surface includes documentation, engineering blog, pricing, signup flow, support, FAQ, and 22 more developer resources.'
plans:
- name: Ground News Plans Pricing
  plan_count: 2
  slug: ground-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Ground News Rate Limits
  slug: ground-rate-limits
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 22.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 24
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ground/ground-2026-07-25T220344.png
security:
- kind: domain-security
  name: Ground News Domain Security
  slug: ground-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ground
tags:
- Company
- News
- Media
- Media Bias
- News Aggregation
- Journalism
- Media Monitoring
- Consumer App
website: https://ground.news/
---
