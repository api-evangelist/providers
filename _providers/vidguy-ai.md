---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to VidGuy snack generation. Register brands, kick off snack packs, optionally render to PNGs/MP4s server-side, and poll for completion.
  name: VidGuy Snacks API
  slug: vidguy-snacks-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/vidguy-ai/rate-limits/vidguy-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidguy-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vidguy-ai/plans/vidguy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidguy-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vidguy-ai/authentication/vidguy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidguy-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/vidguy-ai/conformance/vidguy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidguy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidguy-ai/llms/vidguy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidguy-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vidguy-ai/a2a/vidguy-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vidguy-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vidguy-ai/well-known/vidguy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidguy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidguy-ai/hosts/vidguy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidguy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidguy-ai/vendors/vidguy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidguy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vidguy-ai/security/vidguy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidguy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidguy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vidguy.ai
- group: docs
  title: ''
  type: APIReference
  url: https://www.vidguy.ai/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.vidguy.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vidguy.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vidguy.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vidguy.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vidguy.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.vidguy.ai/auth/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vidguy.ai/quickstart
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://vidguy.ai/openapi.json
  - status: null
    url: https://docs.vidguy.ai/openapi.json
  - status: null
    url: https://docs.vidguy.ai/mcp
  - status: null
    url: https://www.vidguy.ai/openapi.json
  - status: 401
    url: https://www.vidguy.ai/api/graphql
  - status: 401
    url: https://www.vidguy.ai/api/mcp
  reason: partner-login
  state: gated
created: '2026-11-28'
description: VidGuy is an AI‑powered marketing platform that creates video ads, influencer content, and brand‑centric media automatically. Users provide a website or brand assets and VidGuy generates scripts, videos, and social posts, offering tools like Reel Studio, AI Influencers, and Micro‑Drama Ads. The service includes an MCP & API for integration, a suite of AI agents, and a self‑service portal for pricing, documentation, and support.
image: https://www.vidguy.ai/LinkPreview-v3.jpg
layout: provider
modified: '2026-11-28'
name: VidGuy
nav: Providers
network: true
overview: 'VidGuy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Video, Automation, and Platform.


  VidGuy''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: VidGuy Plans Pricing
  plan_count: 4
  slug: vidguy-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: VidGuy Rate Limits
  slug: vidguy-ai-rate-limits
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VidGuy Authentication
  slug: vidguy-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VidGuy Domain Security
  slug: vidguy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidguy-ai
tags:
- Artificial Intelligence
- Marketing
- Video
- Automation
- Platform
website: https://vidguy.ai/
---
