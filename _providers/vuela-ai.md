---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 20.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Vuela Agentic Access
  operation_count: 1
  slug: vuela-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: API for Vuela AI content generation platform
  name: Vuela API
  slug: vuela-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/vuela-ai/agentic-access/vuela-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vuela-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vuela-ai/plans/vuela-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vuela-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vuela-ai/rules/vuela-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vuela-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vuela-ai/vocabulary/vuela-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vuela-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vuela-ai/conformance/vuela-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vuela-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vuela-ai/llms/vuela-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vuela-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vuela-ai/well-known/vuela-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vuela-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vuela-ai/hosts/vuela-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vuela-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vuela-ai/vendors/vuela-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vuela-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://vuela.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://vuela.ai/business/media
- group: docs
  title: ''
  type: Documentation
  url: https://vuela.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://vuela.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://vuela.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/vuela-ai/authentication/vuela-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vuela-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vuela-ai/security/vuela-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vuela-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vuela.ai/
created: '2026-11-28'
description: Vuela AI provides an AI-powered content generation platform that creates videos, images, text, and audio for marketing and social media. It offers tools for video, image, text, and audio generation, integrates with platforms like TikTok, YouTube, and Instagram, and serves agencies, e‑commerce, real‑estate, and other businesses. The service includes a free tier, pricing plans, and a developer portal (MCP) for API access.
image: https://vuela.ai/og-image.png
layout: provider
modified: '2026-11-28'
name: Vuela
nav: Providers
network: true
overview: 'Vuela is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Content Generation, Video, and Image.


  The Vuela catalog on APIs.io includes 1 Spectral governance ruleset.


  Vuela''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 12 more developer resources.'
plans:
- name: Vuela Plans Pricing
  plan_count: 2
  slug: vuela-ai-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Vuela API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: vuela-ai-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vuela Authentication
  slug: vuela-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vuela Domain Security
  slug: vuela-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vuela-ai
tags:
- Artificial Intelligence
- Marketing
- Content Generation
- Video
- Image
- Audio
website: https://vuela.ai/
---
