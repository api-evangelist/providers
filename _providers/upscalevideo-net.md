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
- description: API for Upscale Video services as described in the documentation. No machine‑readable contract was found; the provider only offers markdown documentation and an MCP endpoint.
  name: Upscale Video API
  slug: upscale-video-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/upscalevideo-net/plans/upscalevideo-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upscalevideo-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/upscalevideo-net/llms/upscalevideo-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upscalevideo-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/upscalevideo-net/well-known/upscalevideo-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upscalevideo-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/upscalevideo-net/hosts/upscalevideo-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upscalevideo-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/upscalevideo-net/vendors/upscalevideo-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upscalevideo-net-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://upscalevideo.net/sign-up
- group: auth
  href: https://artifacts.apis.io/upscalevideo-net/security/upscalevideo-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upscalevideo-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upscalevideo.net
- group: docs
  title: ''
  type: Documentation
  url: https://upscalevideo.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://upscalevideo.net/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upscalevideo.net/terms-of-service.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upscalevideo.net/privacy-policy.md
- group: operate
  title: ''
  type: Support
  url: https://upscalevideo.net/support.md
- group: company
  title: ''
  type: Blog
  url: https://upscalevideo.net/blog.md
coverage:
  checked: '2026-12-13'
  detail: Documentation is provided as markdown (llms.txt) but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is available.
  evidence:
  - status: 200
    url: https://upscalevideo.net/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Upscale Video provides AI-powered video upscaling and restoration services, converting old VHS, DV, early phone clips, and film scans into high‑definition 1080p or 4K video. Users upload MP4 or MOV files (up to 95 MB) and receive a watermark‑free, color‑corrected, noise‑reduced output, with a preview of the hardest segment. The platform offers tiered credit‑based pricing, free credits for new accounts, and team plans, while ensuring privacy by deleting uploads and results after 30 days.
image: https://upscalevideo.net/og.jpg
layout: provider
modified: '2026-12-13'
name: Upscale Video
nav: Providers
network: true
overview: 'Upscale Video is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Restoration and Upscaling.


  Upscale Video''s developer surface includes signup flow, documentation, pricing, support, engineering blog, and 9 more developer resources.'
plans:
- name: Upscale Video Plans Pricing
  plan_count: 12
  slug: upscalevideo-net-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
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
  previous_composite: 21.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upscale Video Domain Security
  slug: upscalevideo-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upscalevideo-net
tags:
- Video Restoration
- Upscaling
website: https://upscalevideo.net
---
