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
- group: auth
  href: https://artifacts.apis.io/ojo-labs/security/ojo-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ojo-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ojo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ojo.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ojo.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ojolabs
- group: operate
  title: ''
  type: Support
  url: https://help.movoto.com/
- group: company
  title: ''
  type: Blog
  url: https://www.movoto.com/blog/
- group: build
  href: https://artifacts.apis.io/ojo-labs/packages/ojo-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ojo-labs-packages.yml
- group: commercial
  href: https://artifacts.apis.io/ojo-labs/plans/ojo-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ojo-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ojo-labs/rate-limits/ojo-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ojo-labs-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ojo-labs/llms/ojo-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ojo-labs-llms.txt
coverage:
  checked: '2026-08-26'
  detail: OJO Labs ships only end-user products — ojo.com's own sitemap lists 31 URLs and not one is a developer, API or docs page, developer.ojo.com/docs.ojo.com/api.ojo.com do not resolve, and the only programmatic surface on any company host is Movoto's internal XHR /api/ path, which www.movoto.com/robots.txt disallows for every user agent.
  evidence:
  - status: 200
    url: https://ojo.com/sitemap.xml
  - status: 200
    url: https://ojo.com/openapi.json
  - status: 200
    url: https://www.movoto.com/robots.txt
  - status: 404
    url: https://www.movoto.com/.well-known/security.txt
  - status: 404
    url: https://www.movoto.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'OJO Labs is an Austin, Texas real estate technology company founded in 2015 that operates Movoto, one of the largest consumer real estate search portals in the United States, alongside OJO''s homeownership platform for buyers, sellers and existing homeowners. The company pairs AI-driven property search and home-value tracking with human real estate advisors, and monetizes primarily through an agent referral network that routes qualified consumers to licensed brokerages. OJO acquired Movoto in 2020 and The LEAD Syndicate in 2024, launching Lever by Movoto as its industry-facing agent platform, and was itself acquired by Columbus, Ohio mortgage lender Lower in May 2025. OJO Labs is an end-user product company: it publishes no public developer program, API reference, SDK or machine-readable API contract, and its lead delivery to agent CRMs is handled through email parsing and third-party middleware rather than a documented partner API.'
image: https://ojo.com/static/media/ojo-logo.c15e6d9a.svg
layout: provider
modified: '2026-08-26'
name: OJO Labs
nav: Providers
network: true
overview: 'OJO Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Home Search, and Mortgage.


  OJO Labs'' developer surface includes support, engineering blog, and 9 more developer resources.'
plans:
- name: OJO Labs Plans Pricing
  plan_count: 0
  slug: ojo-labs-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: OJO Labs Rate Limits
  slug: ojo-labs-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.0
  provenance: null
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
screenshot: https://apis.io/screenshots/ojo-labs/ojo-labs-2026-09-02T150831.png
security:
- kind: domain-security
  name: OJO Labs Domain Security
  slug: ojo-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ojo-labs
tags:
- Company
- Real Estate
- PropTech
- Home Search
- Mortgage
- Marketplace
- Lead Generation
- Consumer
website: https://ojo.com/
---
