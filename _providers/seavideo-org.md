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
- description: Provides AI video generation capabilities as described in the documentation and pricing pages.
  name: AI Video Generator API
  slug: ai-video-generator-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/seavideo-org/plans/seavideo-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seavideo-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/seavideo-org/llms/seavideo-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seavideo-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/seavideo-org/well-known/seavideo-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seavideo-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/seavideo-org/hosts/seavideo-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seavideo-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/seavideo-org/vendors/seavideo-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seavideo-org-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://seavideo.org/sign-up
- group: auth
  href: https://artifacts.apis.io/seavideo-org/security/seavideo-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seavideo-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seavideo.org
- group: docs
  title: ''
  type: Documentation
  url: https://seavideo.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://seavideo.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://seavideo.org/pricing
- group: operate
  title: ''
  type: Support
  url: https://seavideo.org/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seavideo.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seavideo.org/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://seavideo.org/mcp
  - status: 200
    url: https://seavideo.org
  reason: partner-login
  state: gated
created: '2026-12-13'
description: seavideo.org is an independent browser‑based AI video generator that lets users create short videos by drafting up to three cheap AI‑generated drafts and then rendering a final version. Users input text prompts or start images, choose from models such as Grok Imagine, MiniMax, Hailuo for drafts, and Kling Turbo for final renders. The service operates on a credit system, offering free credits for sign‑up and charging for final renders, with refunds for failed clips. It provides documentation, pricing, blog, support, and terms of service on its website.
image: https://seavideo.org/og.jpg
layout: provider
modified: '2026-12-13'
name: seavideo.org
nav: Providers
network: true
overview: 'seavideo.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Generation and Video Models.


  seavideo.org''s developer surface includes signup flow, documentation, engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: seavideo.org Plans Pricing
  plan_count: 9
  slug: seavideo-org-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 17.9
      score: 15.7
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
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
  previous_composite: 20.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: seavideo.org Domain Security
  slug: seavideo-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seavideo-org
tags:
- Video Generation
- Video Models
website: https://seavideo.org
---
