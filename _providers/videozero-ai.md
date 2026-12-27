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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/videozero-ai/hosts/videozero-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videozero-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/videozero-ai/vendors/videozero-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videozero-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videozero.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://videozero.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videozero.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://videozero.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://videozero.ai/blog
- group: auth
  href: https://artifacts.apis.io/videozero-ai/security/videozero-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videozero-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videozero.ai/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were discoverable on the provider's hosts.
  evidence:
  - status: URLError
    url: https://api.videozero.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: VideoZero provides an AI-powered platform that creates and edits videos automatically. Users can generate educational lessons, product demos, marketing clips, or custom footage edits by describing the desired content. The service integrates with major AI models like Claude and ChatGPT, offering style templates, toolsets, and a playground for real‑time collaboration. VideoZero aims to simplify video production for creators, educators, and enterprises, reducing the time and cost of traditional video editing workflows.
image: https://videozero.ai/og-image.png
layout: provider
modified: '2026-11-28'
name: VideoZero
nav: Providers
network: true
overview: 'VideoZero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Automation, Education, and Enterprise.


  VideoZero''s developer surface includes sandbox, pricing, engineering blog, and 6 more developer resources.'
plans:
- name: VideoZero Plans Pricing
  plan_count: 0
  slug: videozero-ai-plans-pricing
random_paper: 30
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VideoZero Domain Security
  slug: videozero-ai-domain-security
  summary_line: TLSv1.3
slug: videozero-ai
tags:
- Artificial Intelligence
- Video
- Automation
- Education
- Enterprise
website: https://videozero.ai/
---
