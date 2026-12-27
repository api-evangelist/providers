---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 1
apis:
- description: API reference for LEOR platform
  name: LEOR API
  slug: leor-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/leor-cn/plans/leor-cn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leor-cn-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/leor-cn/llms/leor-cn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leor-cn-llms.txt
- group: other
  href: https://artifacts.apis.io/leor-cn/hosts/leor-cn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leor-cn-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leor.cn/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leor.cn/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://leor.cn/pricing
- group: company
  title: ''
  type: Blog
  url: https://leor.cn/blog
- group: auth
  href: https://artifacts.apis.io/leor-cn/security/leor-cn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leor-cn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leor.cn/
coverage:
  checked: '2026-11-15'
  detail: API reference page https://leor.cn/api returns 403 and no OpenAPI spec is available
  evidence:
  - status: 403
    url: https://leor.cn/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LEOR is an AI-powered exhibition booth design platform targeting design teams. It offers AI-generated booth renderings, multi-angle visualizations, material boards, brand posters, and video creation. Users can set booth parameters, converse with an AI assistant, generate and modify designs, and compile clear proposal packages for clients. The service streamlines the exhibition design workflow, providing reference images, design variations, and collaborative tools in a unified workspace.
image: https://leor.cn/leor-ai-booth-design-cover.jpg
layout: provider
modified: '2026-11-15'
name: LEOR
nav: Providers
network: true
overview: 'LEOR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Design, Exhibition, Booth, and Platform.


  LEOR''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: LEOR Plans Pricing
  plan_count: 5
  slug: leor-cn-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.2
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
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
screenshot: https://apis.io/screenshots/leor-cn/leor-cn-2026-12-08T224423.png
security:
- kind: domain-security
  name: LEOR Domain Security
  slug: leor-cn-domain-security
  summary_line: TLSv1.3 · HSTS
slug: leor-cn
tags:
- Artificial Intelligence
- Design
- Exhibition
- Booth
- Platform
website: https://leor.cn/
---
