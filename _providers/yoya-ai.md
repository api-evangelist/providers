---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/yoya-ai/plans/yoya-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yoya-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/yoya-ai/llms/yoya-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yoya-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/yoya-ai/well-known/yoya-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yoya-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/yoya-ai/hosts/yoya-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yoya-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/yoya-ai/vendors/yoya-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yoya-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://yoya.ai/media/yoya-demo.mp4
- group: start
  title: ''
  type: Login
  url: https://yoya.ai/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/yoya-ai/security/yoya-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoya-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yoya.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://yoya.ai/help
- group: commercial
  title: ''
  type: Pricing
  url: https://yoya.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://yoya.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yoya.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yoya.ai/privacy
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.yoya.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Yoya is an AI scheduling assistant that lets guests book meetings through a conversational interface, providing a brief summary before each call. It supports free, Pro, and Business plans, integrates with Google Calendar, Zoom, and offers voice booking via MCP. The platform targets founders, consultants, agencies, and sales teams, offering templates, pricing, and a public Model Context Protocol API for AI clients.
image: https://yoya.ai/og.png
layout: provider
modified: '2026-11-28'
name: Yoya
nav: Providers
network: true
overview: 'Yoya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Scheduling, Assistant, Meetings, and Productivity.


  Yoya''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Yoya Plans Pricing
  plan_count: 3
  slug: yoya-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.22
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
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
  name: Yoya Domain Security
  slug: yoya-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yoya-ai
tags:
- Artificial Intelligence
- Scheduling
- Assistant
- Meetings
- Productivity
website: https://yoya.ai/
---
