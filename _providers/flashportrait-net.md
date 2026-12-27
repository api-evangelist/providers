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
- description: Integration API for FlashPortrait remote MCP server, documented on the MCP server guide page.
  name: FlashPortrait MCP API
  slug: flashportrait-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flashportrait-net/plans/flashportrait-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashportrait-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flashportrait-net/llms/flashportrait-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flashportrait-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/flashportrait-net/well-known/flashportrait-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flashportrait-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/flashportrait-net/hosts/flashportrait-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flashportrait-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/flashportrait-net/vendors/flashportrait-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flashportrait-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flashportrait-net/security/flashportrait-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashportrait-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flashportrait.net
- group: docs
  title: ''
  type: Documentation
  url: https://flashportrait.net/mcp-server
- group: docs
  title: ''
  type: APIReference
  url: https://flashportrait.net/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://flashportrait.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://flashportrait.net/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flashportrait.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flashportrait.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://flashportrait.net/support
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint requires OAuth 2.1 authentication, returning 401 Unauthorized.
  evidence:
  - status: 401
    url: https://flashportrait.net/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: FlashPortrait provides an AI-powered portrait generation service that uses studio flash lighting setups. Users upload selfies and select from six lighting presets to create high‑resolution portrait images. The platform offers a free tier with limited credits and paid plans for additional shoots, with features such as multiple lighting poses, credit packs, and downloadable high‑quality images. It also hosts a remote MCP server for integration via OAuth 2.1 and API keys, documented on the MCP server guide page.
image: https://flashportrait.net/og.jpg
layout: provider
modified: '2026-12-13'
name: FlashPortrait
nav: Providers
network: true
overview: 'FlashPortrait is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Portrait Generator, Studio Lighting, Selfie Upload, and Creative Teams.


  FlashPortrait''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: FlashPortrait Plans Pricing
  plan_count: 14
  slug: flashportrait-net-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: FlashPortrait Domain Security
  slug: flashportrait-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flashportrait-net
tags:
- AI Portrait Generator
- Studio Lighting
- Selfie Upload
- Creative Teams
website: https://flashportrait.net
---
