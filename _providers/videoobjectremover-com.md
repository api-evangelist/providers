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
- group: agent
  href: https://artifacts.apis.io/videoobjectremover-com/llms/videoobjectremover-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videoobjectremover-com-llms.txt
- group: other
  href: https://artifacts.apis.io/videoobjectremover-com/hosts/videoobjectremover-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videoobjectremover-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/videoobjectremover-com/vendors/videoobjectremover-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videoobjectremover-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videoobjectremover.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videoobjectremover.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://videoobjectremover.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://videoobjectremover.com/blog
- group: auth
  href: https://artifacts.apis.io/videoobjectremover-com/security/videoobjectremover-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videoobjectremover-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videoobjectremover.com
- group: docs
  title: ''
  type: Documentation
  url: https://videoobjectremover.com/workspace/developers
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://videoobjectremover.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Video Object Remover provides an AI-powered online service that removes unwanted objects, people, or logos from any video. Users can upload a video, specify what to eliminate, and receive a cleaned version instantly, all without watermarks, sign‑up, or subscription. The platform offers a free preview with limited duration and size, and paid credits for longer or higher‑resolution processing. It emphasizes privacy by erasing uploaded files within 24 hours.
image: https://videoobjectremover.com/home-og.png
layout: provider
modified: '2026-11-26'
name: Video Object Remover
nav: Providers
network: true
overview: 'Video Object Remover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Artificial Intelligence, Media, Object Removal, and Free Trial.


  Video Object Remover''s developer surface includes pricing, engineering blog, documentation, and 7 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Video Object Remover Domain Security
  slug: videoobjectremover-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: videoobjectremover-com
tags:
- Video
- Artificial Intelligence
- Media
- Object Removal
- Free Trial
website: https://videoobjectremover.com
---
