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
- description: API for animating paintings and illustrations, providing short animated clips from static artwork.
  name: Animate AI API
  slug: animate-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/animateai-art/plans/animateai-art-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/animateai-art-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/animateai-art/llms/animateai-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animateai-art-llms.txt
- group: agent
  href: https://artifacts.apis.io/animateai-art/well-known/animateai-art-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/animateai-art-well-known.yml
- group: other
  href: https://artifacts.apis.io/animateai-art/hosts/animateai-art-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/animateai-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/animateai-art/vendors/animateai-art-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/animateai-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://animateai.art/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://animateai.art/support
- group: start
  title: ''
  type: SignUp
  url: https://animateai.art/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://animateai.art/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://animateai.art/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://animateai.art/pricing
- group: auth
  href: https://artifacts.apis.io/animateai-art/security/animateai-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animateai-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://animateai.art
- group: docs
  title: ''
  type: Documentation
  url: https://animateai.art/llms.txt
coverage:
  checked: '2026-12-23'
  detail: Documentation at https://animateai.art/guides provides API description but no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://animateai.art/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Animate AI for Paintings and Illustrations offers AI-powered animation of static artwork, turning paintings and illustrations into short 6‑10 second clips where water moves, clouds drift, and portraits breathe. Users receive 294 free credits to experiment, with multilingual support and easy sign‑up. The service targets painters, illustrators, and creators showcasing their work, providing a simple web interface to upload images and generate animated previews.
image: https://animateai.art/og.jpg
layout: provider
modified: '2026-12-23'
name: animateai.art
nav: Providers
network: true
overview: 'animateai.art is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Animation, Art, Creative Tools, and Image Processing.


  animateai.art''s developer surface includes support, signup flow, engineering blog, pricing, documentation, and 9 more developer resources.'
plans:
- name: animateai.art Plans Pricing
  plan_count: 8
  slug: animateai-art-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: animateai.art Domain Security
  slug: animateai-art-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: animateai-art
tags:
- Artificial Intelligence
- Animation
- Art
- Creative Tools
- Image Processing
website: https://animateai.art
---
