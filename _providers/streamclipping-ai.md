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
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://streamclipping.ai/es/support
- group: commercial
  href: https://artifacts.apis.io/streamclipping-ai/plans/streamclipping-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamclipping-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/streamclipping-ai/llms/streamclipping-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamclipping-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/streamclipping-ai/hosts/streamclipping-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streamclipping-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamclipping-ai/vendors/streamclipping-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streamclipping-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.streamclipping.ai/login
- group: auth
  href: https://artifacts.apis.io/streamclipping-ai/security/streamclipping-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamclipping-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamclipping.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://streamclipping.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://streamclipping.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamclipping.ai/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamclipping.ai/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://streamclipping.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: StreamClipping AI is a platform that uses artificial intelligence to automatically generate short, vertical video clips from livestreams and VODs for creators. Users can connect their Twitch, YouTube, or Kick streams, and the AI selects highlight moments, adds captions, and formats clips for TikTok, Shorts, and Reels. The service offers a free tier with 15 minutes of video per month and paid plans for higher volumes. It also supports a community of clippers who can earn revenue by posting clips on their own channels. StreamClipping AI emphasizes user ownership of content and provides tools for scheduling, publishing, and monetizing clips across multiple social platforms.
image: https://streamclipping.ai/og-card-en.jpg?v=2
layout: provider
modified: '2026-11-25'
name: StreamClipping AI
nav: Providers
network: true
overview: 'StreamClipping AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Streaming, Automation, and Content Creation.


  StreamClipping AI''s developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: StreamClipping AI Plans Pricing
  plan_count: 4
  slug: streamclipping-ai-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.37
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    mcp: unknown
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
  name: StreamClipping AI Domain Security
  slug: streamclipping-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streamclipping-ai
tags:
- Artificial Intelligence
- Video
- Streaming
- Automation
- Content Creation
website: https://streamclipping.ai/
---
