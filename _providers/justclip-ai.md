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
- description: API for JustClip video clipping platform (MCP server).
  name: JustClip API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/justclip-ai/plans/justclip-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justclip-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/justclip-ai/well-known/justclip-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justclip-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/justclip-ai/hosts/justclip-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justclip-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/justclip-ai/vendors/justclip-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justclip-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://justclip.ai/signup
- group: auth
  href: https://artifacts.apis.io/justclip-ai/security/justclip-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justclip-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justclip.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://justclip.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://justclip.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://justclip.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://justclip.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justclip.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justclip.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://justclip.ai/contact
coverage:
  checked: '2026-11-13'
  detail: Provider's website offers API information but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts are publicly accessible.
  evidence:
  - status: 200
    url: https://justclip.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: JustClip is an AI-powered video clipping platform that lets creators upload or link Twitch, Kick, and YouTube streams to automatically generate short, captioned clips optimized for social media. Users can try a free 3‑day trial with 180 credits, then purchase credit packs for longer footage. The service includes AI‑driven hook generation, multilingual captions, and B‑roll matching, and offers a marketplace where creators can earn revenue from clipped content. JustClip provides a web dashboard, API via MCP server, and integrates with Claude, ChatGPT, and Cursor for AI‑assisted clipping.
image: https://justclip.ai/og-image.jpg
layout: provider
modified: '2026-11-13'
name: JustClip
nav: Providers
network: true
overview: 'JustClip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Clipping, and Social Media.


  JustClip''s developer surface includes signup flow, API reference, getting-started guide, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: JustClip Plans Pricing
  plan_count: 3
  slug: justclip-ai-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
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
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justclip-ai/justclip-ai-2026-12-08T222220.png
security:
- kind: domain-security
  name: JustClip Domain Security
  slug: justclip-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: justclip-ai
tags:
- Company
- Artificial Intelligence
- Video
- Clipping
- Social Media
website: https://justclip.ai/
---
