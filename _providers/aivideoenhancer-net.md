---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI Video Enhancer provides an online AI-powered video upscaling and frame interpolation service with pricing per second.
  name: AI Video Enhancer API
  slug: ai-video-enhancer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aivideoenhancer-net/plans/aivideoenhancer-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aivideoenhancer-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aivideoenhancer-net/llms/aivideoenhancer-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivideoenhancer-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/aivideoenhancer-net/well-known/aivideoenhancer-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivideoenhancer-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/aivideoenhancer-net/hosts/aivideoenhancer-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aivideoenhancer-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivideoenhancer-net/vendors/aivideoenhancer-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aivideoenhancer-net-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://aivideoenhancer.net/sign-up
- group: auth
  href: https://artifacts.apis.io/aivideoenhancer-net/security/aivideoenhancer-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivideoenhancer-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivideoenhancer.net
- group: docs
  title: ''
  type: Documentation
  url: https://aivideoenhancer.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aivideoenhancer.net/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivideoenhancer.net/terms-of-service.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivideoenhancer.net/privacy-policy.md
- group: company
  title: ''
  type: Blog
  url: https://aivideoenhancer.net/blog.md
- group: operate
  title: ''
  type: Support
  url: https://aivideoenhancer.net/support.md
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aivideoenhancer.net/mcp
  - status: 200
    url: https://aivideoenhancer.net
  reason: partner-login
  state: gated
created: '2026-12-23'
description: AI Video Enhancer provides an online AI-powered video upscaling and frame interpolation service. Users can upscale clips to 1080p, 2K, or 4K, and smooth video to 60 fps, with pricing per second of video. The platform offers various subscription plans, credit packs, and a free credit trial for new accounts. It emphasizes no watermarks on results and privacy, deleting uploads after 7 days and results after 30 days.
image: https://aivideoenhancer.net/og.jpg
layout: provider
modified: '2026-12-23'
name: AI Video Enhancer
nav: Providers
network: true
overview: 'AI Video Enhancer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Upscaling, Frame Interpolation, and AI Video Enhancement.


  AI Video Enhancer''s developer surface includes signup flow, documentation, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: AI Video Enhancer Plans Pricing
  plan_count: 1
  slug: aivideoenhancer-net-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Video Enhancer Domain Security
  slug: aivideoenhancer-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aivideoenhancer-net
tags:
- Video Upscaling
- Frame Interpolation
- AI Video Enhancement
website: https://aivideoenhancer.net
---
