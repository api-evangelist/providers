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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Visual Sandbox provides a pay‑per‑use AI media generation platform. The API is documented on the pricing page.
  name: Visual Sandbox API
  slug: visual-sandbox-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/visualsandbox-com/plans/visualsandbox-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visualsandbox-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/visualsandbox-com/llms/visualsandbox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visualsandbox-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/visualsandbox-com/well-known/visualsandbox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visualsandbox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/visualsandbox-com/hosts/visualsandbox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visualsandbox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/visualsandbox-com/vendors/visualsandbox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visualsandbox-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visualsandbox.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://visualsandbox.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://visualsandbox.com/auth/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visualsandbox.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://visualsandbox.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://visualsandbox.com/blog/
- group: auth
  href: https://artifacts.apis.io/visualsandbox-com/security/visualsandbox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visualsandbox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visualsandbox.com/
coverage:
  checked: '2026-11-28'
  detail: The provider's documentation is only a pricing page with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://visualsandbox.com/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Visual Sandbox provides a pay‑per‑use workspace for AI‑generated images, video, vectors, 3D models, and audio. It integrates flagship models from Google, OpenAI, ByteDance, Tencent, ElevenLabs and others, offering creators a versatile platform to produce high‑quality media with flexible pricing and extensive toolsets.
image: https://visualsandbox.com/static/image/og-visualsandbox.png
layout: provider
modified: '2026-11-28'
name: Visual Sandbox
nav: Providers
network: true
overview: 'Visual Sandbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Media Generation, Image, Video, and Audio.


  Visual Sandbox''s developer surface includes support, signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Visual Sandbox Plans Pricing
  plan_count: 3
  slug: visualsandbox-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Visual Sandbox Domain Security
  slug: visualsandbox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visualsandbox-com
tags:
- Artificial Intelligence
- Media Generation
- Image
- Video
- Audio
- 3D
website: https://visualsandbox.com/
---
