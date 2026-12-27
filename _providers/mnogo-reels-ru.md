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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mnogo-reels-ru/vendors/mnogo-reels-ru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mnogo-reels-ru-vendors.yml
- group: operate
  href: https://artifacts.apis.io/mnogo-reels-ru/changelog/mnogo-reels-ru-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mnogo-reels-ru-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mnogo-reels-ru/llms/mnogo-reels-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mnogo-reels-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/mnogo-reels-ru/hosts/mnogo-reels-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mnogo-reels-ru-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mnogo-reels.ru/docs/plans-limits
- group: start
  title: ''
  type: Login
  url: https://mnogo-reels.ru/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://mnogo-reels.ru/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mnogo-reels.ru
- group: auth
  href: https://artifacts.apis.io/mnogo-reels-ru/security/mnogo-reels-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mnogo-reels-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mnogo-reels.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://mnogo-reels.ru/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mnogo-reels.ru/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mnogo-reels.ru/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://mnogo-reels.ru/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mnogo-reels.ru/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mnogo-reels.ru/privacy-policy
created: '2026-11-18'
description: MnogoReels is a Russian‑based video‑clip automation platform that transforms long videos into short reels, Shorts, and TikTok clips. Users submit video URLs, the AI‑driven service generates multiple short clips with subtitles, music, and branding, and can publish them directly to social platforms. The service offers credit‑based pricing, various generation settings, and hooks for custom workflows. It targets creators, schools, and small media teams looking to scale short‑form content production quickly.
image: https://mnogo-reels.ru/og/home.jpg?v=2
layout: provider
modified: '2026-11-18'
name: MnogoReels
nav: Providers
network: true
overview: 'MnogoReels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Automation, Artificial Intelligence, Content Creation, and Russian.


  MnogoReels'' developer surface includes changelog, pricing, documentation, API reference, getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MnogoReels Domain Security
  slug: mnogo-reels-ru-domain-security
  summary_line: TLSv1.3
slug: mnogo-reels-ru
tags:
- Video
- Automation
- Artificial Intelligence
- Content Creation
- Russian
website: https://mnogo-reels.ru/
---
