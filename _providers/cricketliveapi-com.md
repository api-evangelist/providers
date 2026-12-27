---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cricket API provides live scores, scorecards, commentary, player and team data via a REST JSON interface.
  name: Cricket API
  slug: cricket-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cricketliveapi-com/plans/cricketliveapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cricketliveapi-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cricketliveapi-com/authentication/cricketliveapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cricketliveapi-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cricketliveapi-com/llms/cricketliveapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cricketliveapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cricketliveapi-com/hosts/cricketliveapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cricketliveapi-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://cricketliveapi.com/login
- group: auth
  href: https://artifacts.apis.io/cricketliveapi-com/security/cricketliveapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cricketliveapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cricketliveapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://cricketliveapi.com/how-it-works
- group: docs
  title: ''
  type: Documentation
  url: https://cricketliveapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://cricketliveapi.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://cricketliveapi.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cricketliveapi.com/terms
coverage:
  checked: '2026-11-22'
  detail: The provider’s documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files were found.
  evidence:
  - status: 200
    url: https://cricketliveapi.com/cricket-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: CricketLiveApi provides a comprehensive cricket data API for developers, offering live scores, ball‑by‑ball commentary, scorecards, player statistics, and fantasy points. The service updates data every two seconds, supports over 50 endpoints, and includes pricing plans starting at Rs 99 per month. It targets app developers, fantasy platforms, and cricket websites needing structured JSON data instead of scraped HTML.
layout: provider
modified: '2026-11-22'
name: Cricket API for Live Scores and Fantasy
nav: Providers
network: true
overview: 'Cricket API for Live Scores and Fantasy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cricket, Live Scores, Fantasy, Sports Data, and Developer Tools.


  Cricket API for Live Scores and Fantasy''s developer surface includes authentication, documentation, engineering blog, FAQ, and 8 more developer resources.'
plans:
- name: Cricket API for Live Scores and Fantasy Plans Pricing
  plan_count: 2
  slug: cricketliveapi-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 17.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cricket API for Live Scores and Fantasy Authentication
  slug: cricketliveapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cricket API for Live Scores and Fantasy Domain Security
  slug: cricketliveapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cricketliveapi-com
tags:
- Cricket
- Live Scores
- Fantasy
- Sports Data
- Developer Tools
website: https://cricketliveapi.com
---
