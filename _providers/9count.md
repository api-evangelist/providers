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
    consent_identity: signal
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
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/9count/security/9count-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/9count-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getwinkapp.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/9count
- group: company
  title: ''
  type: Blog
  url: https://blog.getwinkapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getwinkapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getwinkapp.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/9-count-inc
- group: agent
  href: https://artifacts.apis.io/9count/llms/9count-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/9count-llms.txt
- group: commercial
  href: https://artifacts.apis.io/9count/terms/9count-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/9count-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/9count/eligibility/9count-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/9count-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/9count/ai-preferences/9count-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/9count-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/9count/data-license/9count-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/9count-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 9 Count ships only end-user mobile apps — its corporate domain www.9count.co 301-redirects every path to the Wink consumer marketing site, its GitHub org holds 25 repositories of which 23 are forks of third-party vendor SDKs (Stream Chat, mParticle, OneSignal, RevenueCat) and none is an API contract, and api./developer./docs. subdomains do not resolve on any domain it owns.
  evidence:
  - status: 404
    url: https://www.getwinkapp.com/openapi.json
  - status: 404
    url: https://www.getwinkapp.com/llms.txt
  - status: 404
    url: https://www.getwinkapp.com/.well-known/api-catalog
  - status: 404
    url: https://www.lex.lgbt/.well-known/agent-card.json
  - status: 200
    url: https://github.com/9count
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: '9 Count, Inc. is a Los Angeles (Venice, CA) consumer mobile app studio founded in 2018 by Alex Hofmann, the former CEO of musical.ly, and Joe Viola. The company builds, tests and cross-promotes a portfolio of social-connection applications rather than a single product, iterating on each with usage data and customer feedback. Its flagship is Wink, an AI-assisted friend-making and dating app that matches on personality, stated intent and real-world interests instead of swipe-first selection, and it acquired the LGBTQ+ social and personals app Lex in September 2024. Earlier titles include the dating app Summer, social arcade app Juju and the creator-fan app Popstream. 9 Count has raised roughly $27.5M across three rounds. It is a business-to-consumer studio: its products ship as end-user mobile applications through the App Store and Google Play, and as of a 2026-09-05 probe it publishes no public API, SDK, webhook surface, developer portal or machine-readable specification of
  any kind.'
image: https://avatars.githubusercontent.com/u/45574631?v=4
layout: provider
modified: '2026-09-05'
name: 9 Count
nav: Providers
network: true
overview: '9 Count is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer App, Social Network, Dating, and Mobile App.


  9 Count''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/9count/9count-2026-10-11T092328.png
security:
- kind: domain-security
  name: 9 Count Domain Security
  slug: 9count-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 9count
tags:
- Company
- Consumer App
- Social Network
- Dating
- Mobile App
- Social Discovery
- Consumer Internet
- Media and Entertainment
website: https://www.getwinkapp.com/
---
