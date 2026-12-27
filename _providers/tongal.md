---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://tongal.com/
- group: company
  title: ''
  type: Blog
  url: https://tongal.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.tongal.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tongal.com/about/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tongal.com/about/privacy
- group: start
  title: ''
  type: Login
  url: https://tongal.com/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://tongal.com/auth/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tongal
- group: agent
  href: https://artifacts.apis.io/tongal/llms/tongal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tongal-llms.txt
- group: auth
  href: https://artifacts.apis.io/tongal/security/tongal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tongal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tongal/plans/tongal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tongal-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/tongal/terms/tongal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tongal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tongal/privacy/tongal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tongal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tongal/eligibility/tongal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tongal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tongal/ai-preferences/tongal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tongal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tongal/data-license/tongal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tongal-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Tongal ships only the end-user tongal.com creative-project platform; its sole live API is a private GraphQL endpoint at api.tongal.com/api/graphql that answers "introspection has been disabled" and backs nothing but its own web app.
  evidence:
  - status: 200
    url: https://api.tongal.com/api/graphql
  - status: 404
    url: https://api.tongal.com/openapi.json
  - status: 0
    url: https://developer.tongal.com/
  - status: 200
    url: https://tongal.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Tongal is a Santa Monica, California creative content platform ("your studio on demand") that connects brands and studios with a global community of writers, directors, and production companies. Founded in 2009 and backed by Insight Partners, Tongal runs branded video, advertising, and original-content projects through ideation, pitch, and production phases for clients such as LEGO, Procter & Gamble, Unilever, NASA, and Lucasfilm. Tongal publishes no public developer API — api.tongal.com is the private GraphQL backing API for its web app, with introspection disabled.
image: https://avatars.githubusercontent.com/u/2958380?v=4
layout: provider
modified: '2026-08-13'
name: Tongal
nav: Providers
network: true
overview: 'Tongal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Video, Creative, and Crowdsourcing.


  Tongal''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Tongal Plans Pricing
  plan_count: 0
  slug: tongal-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tongal/tongal-2026-09-02T163904.png
security:
- kind: domain-security
  name: Tongal Domain Security
  slug: tongal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tongal
tags:
- Company
- Consumer
- Video
- Creative
- Crowdsourcing
- Content Production
- Marketing
website: https://tongal.com/
---
