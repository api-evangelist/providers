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
- description: Public API reference page discovered at https://www.tyndallai.com/api
  name: Tyndall AI API
  slug: tyndall-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tyndallai-com/plans/tyndallai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tyndallai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tyndallai-com/llms/tyndallai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tyndallai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tyndallai-com/hosts/tyndallai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tyndallai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tyndallai-com/vendors/tyndallai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tyndallai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tyndallai.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tyndallai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tyndallai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tyndallai.com/blog
- group: auth
  href: https://artifacts.apis.io/tyndallai-com/security/tyndallai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyndallai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tyndallai.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or docs pages.
  evidence:
  - status: 0
    url: https://api.tyndallai.com/openapi.json
  - status: 404
    url: https://www.tyndallai.com/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Tyndall AI provides an AI‑native creative toolkit that lets users generate, edit, and upscale images, videos, and audio using a suite of specialized models. The platform offers tools such as Image GPT, Nano Banana, Flux, Seedream, Ideogram, and Grok Imagine, as well as video background removal, audio extraction, and vocal enhancement. It targets creators, marketers, and developers looking to integrate generative AI capabilities into their workflows.
layout: provider
modified: '2026-11-27'
name: Tyndall AI
nav: Providers
network: true
overview: 'Tyndall AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative Toolkit, Image Generation, Video Editing, and Audio Processing.


  Tyndall AI''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Tyndall AI Plans Pricing
  plan_count: 6
  slug: tyndallai-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 16.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: Tyndall AI Domain Security
  slug: tyndallai-com-domain-security
  summary_line: TLSv1.3
slug: tyndallai-com
tags:
- Artificial Intelligence
- Creative Toolkit
- Image Generation
- Video Editing
- Audio Processing
website: https://www.tyndallai.com/
---
