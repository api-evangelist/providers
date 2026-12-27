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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/doravideo-com/plans/doravideo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doravideo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/doravideo-com/llms/doravideo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doravideo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/doravideo-com/well-known/doravideo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doravideo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/doravideo-com/hosts/doravideo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doravideo-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doravideo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://doravideo.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doravideo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://doravideo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://doravideo.com/login
- group: company
  title: ''
  type: Blog
  url: https://doravideo.com/blog
- group: auth
  href: https://artifacts.apis.io/doravideo-com/security/doravideo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doravideo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doravideo.com/
coverage:
  checked: '2026-11-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.doravideo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Saga Labs offers Dora, an AI video generation platform that turns text, images, or motion inputs into shareable videos. The service runs on the web, iOS, and integrates with AI assistants like Claude, ChatGPT, and Google Antigravity. It provides multiple AI models for video, image, and audio creation, with subscription plans detailed on its pricing page.
layout: provider
modified: '2026-11-05'
name: Saga Labs
nav: Providers
network: true
overview: 'Saga Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Generation, Platform, and Software-as-a-Service.


  Saga Labs'' developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Saga Labs Plans Pricing
  plan_count: 1
  slug: doravideo-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saga Labs Domain Security
  slug: doravideo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doravideo-com
tags:
- Artificial Intelligence
- Video
- Generation
- Platform
- Software-as-a-Service
website: https://doravideo.com/
---
