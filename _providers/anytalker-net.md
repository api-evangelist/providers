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
- description: Remote MCP server for integrating AnyTalker video podcast generation.
  name: AnyTalker MCP
  slug: anytalker-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/anytalker-net/plans/anytalker-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anytalker-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/anytalker-net/llms/anytalker-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anytalker-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/anytalker-net/well-known/anytalker-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anytalker-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/anytalker-net/hosts/anytalker-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anytalker-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/anytalker-net/vendors/anytalker-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anytalker-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anytalker.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://anytalker.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anytalker.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://anytalker.net/pricing
- group: auth
  href: https://artifacts.apis.io/anytalker-net/security/anytalker-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anytalker-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anytalker.net
- group: docs
  title: ''
  type: Documentation
  url: https://anytalker.net/mcp-server
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint requires OAuth 2.1 authentication and API keys; no public base URL is available.
  evidence:
  - status: 401
    url: https://anytalker.net/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: AnyTalker.net offers an AI-powered video podcast generator that creates dialogues between two or three AI hosts on camera. Users can input topics, web pages, or PDFs, and the service produces video with captions or exports audio MP3s. It provides a remote MCP server for integration via OAuth 2.1 and API keys.
image: https://anytalker.net/og.jpg
layout: provider
modified: '2026-12-13'
name: AnyTalker.net
nav: Providers
network: true
overview: 'AnyTalker.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Podcasts, Generator, and Any Talker.


  AnyTalker.net''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: AnyTalker.net Plans Pricing
  plan_count: 10
  slug: anytalker-net-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AnyTalker.net Domain Security
  slug: anytalker-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anytalker-net
tags:
- Artificial Intelligence
- Video
- Podcasts
- Generator
- Any Talker
website: https://anytalker.net
---
