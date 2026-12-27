---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Interactive AI avatar video FAQ service API.
  name: LiveAvatar API
  slug: liveavatar-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/liveavatar-pro/plans/liveavatar-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveavatar-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/liveavatar-pro/llms/liveavatar-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveavatar-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/liveavatar-pro/well-known/liveavatar-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liveavatar-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/liveavatar-pro/hosts/liveavatar-pro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liveavatar-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/liveavatar-pro/vendors/liveavatar-pro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liveavatar-pro-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://liveavatar.pro/sign-up
- group: auth
  href: https://artifacts.apis.io/liveavatar-pro/security/liveavatar-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveavatar-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liveavatar.pro
- group: docs
  title: ''
  type: Documentation
  url: https://liveavatar.pro/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://liveavatar.pro/pricing.md
- group: company
  title: ''
  type: Blog
  url: https://liveavatar.pro/blog.md
- group: operate
  title: ''
  type: Support
  url: https://liveavatar.pro/support.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveavatar.pro/terms-of-service.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveavatar.pro/privacy-policy.md
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://liveavatar.pro/acceptable-use.md
- group: other
  title: ''
  type: RefundPolicy
  url: https://liveavatar.pro/refund-policy.md
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published; only llms.txt documentation is available.
  evidence:
  - status: 200
    url: https://liveavatar.pro/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: LiveAvatar.pro provides an interactive AI avatar video FAQ service for website owners. Users import or paste their knowledge base, approve AI‑generated short answer scripts, and the platform renders pre‑recorded video clips with a synthetic presenter. Visitors can tap suggested questions or type queries, receiving instant playback of the relevant clip with captions. The service operates on a credit system, offering free starter credits and tiered paid plans for higher usage, and includes tools for multilingual support, widget integration, and various credit packs. It is an independent offering, not affiliated with HeyGen, and emphasizes transparency by labeling all AI‑generated content.
image: https://liveavatar.pro/og.jpg
layout: provider
modified: '2026-12-23'
name: LiveAvatar.pro
nav: Providers
network: true
overview: 'LiveAvatar.pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Avatar, Video FAQ, Website Widget, and Digital Human.


  LiveAvatar.pro''s developer surface includes signup flow, documentation, pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: LiveAvatar.pro Plans Pricing
  plan_count: 3
  slug: liveavatar-pro-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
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
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LiveAvatar.pro Domain Security
  slug: liveavatar-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liveavatar-pro
tags:
- AI Avatar
- Video FAQ
- Website Widget
- Digital Human
website: https://liveavatar.pro
---
