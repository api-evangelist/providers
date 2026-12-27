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
- group: commercial
  href: https://artifacts.apis.io/perfectmemory-ai/plans/perfectmemory-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perfectmemory-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/perfectmemory-ai/hosts/perfectmemory-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perfectmemory-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/perfectmemory-ai/vendors/perfectmemory-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perfectmemory-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.perfectmemory.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.perfectmemory.ai/support/ai-assistant/chatgpt-setup
- group: auth
  href: https://artifacts.apis.io/perfectmemory-ai/security/perfectmemory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfectmemory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perfectmemory.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.perfectmemory.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perfectmemory.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perfectmemory.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://www.perfectmemory.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.perfectmemory.ai/support
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found on the provider's API hosts.
  evidence:
  - status: 404
    url: https://api.perfectmemory.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Perfect Memory AI provides AI‑powered screen and meeting capture, searchable archives, and intelligent assistants for Mac and PC. It runs locally, storing data securely on the device, and lets users search what they have seen or heard using Claude, ChatGPT or built‑in AI. Features include OCR‑based screen capture, meeting transcription, summarization, and a customizable MCP for integrations.
image: https://www.perfectmemory.ai/opengraph-image.png?39849083c37a5d31
layout: provider
modified: '2026-11-20'
name: Perfect Memory AI
nav: Providers
network: true
overview: 'Perfect Memory AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Screen Search, AI Assistant, Mac, and Windows.


  Perfect Memory AI''s developer surface includes getting-started guide, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Perfect Memory AI Plans Pricing
  plan_count: 3
  slug: perfectmemory-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perfect Memory AI Domain Security
  slug: perfectmemory-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: perfectmemory-ai
tags:
- Screen Search
- AI Assistant
- Mac
- Windows
website: https://www.perfectmemory.ai/
---
