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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Integrate AI video, image, audio and avatar generation with Popcraft API. Explore enterprise access, pricing and asynchronous generation.
  name: Popcraft API
  slug: popcraft-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/popcraft-ai/plans/popcraft-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popcraft-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/popcraft-ai/security/popcraft-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/popcraft-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/popcraft-ai/llms/popcraft-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popcraft-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/popcraft-ai/well-known/popcraft-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popcraft-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/popcraft-ai/well-known/popcraft-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/popcraft-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/popcraft-ai/hosts/popcraft-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/popcraft-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popcraft.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popcraft.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://popcraft.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://popcraft.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://popcraft.ai/blog
- group: auth
  href: https://artifacts.apis.io/popcraft-ai/security/popcraft-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/popcraft-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/popcraft-ai/security/popcraft-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popcraft-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popcraft.ai/
coverage:
  checked: '2026-11-21'
  detail: OpenAPI spec endpoint https://api.popcraft.ai/openapi.json returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.popcraft.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-21'
description: Popcraft is an AI-powered content creation platform that enables users to generate videos, images, audio, and avatars using leading AI models. The service offers text‑to‑video, text‑to‑image, AI‑generated avatars, and other creative tools, with a free tier to start. It positions itself as an all‑in‑one studio for creators looking to produce high‑quality multimedia quickly and affordably.
image: https://popcraft.ai/og-image.png
layout: provider
modified: '2026-11-21'
name: Popcraft
nav: Providers
network: true
overview: 'Popcraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content Creation, Video, Image, and Audio.


  Popcraft''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Popcraft Plans Pricing
  plan_count: 6
  slug: popcraft-ai-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Popcraft Domain Security
  slug: popcraft-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Popcraft Vulnerability Disclosure
  slug: popcraft-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: popcraft-ai
tags:
- Artificial Intelligence
- Content Creation
- Video
- Image
- Audio
- Platform
- Company
website: https://popcraft.ai/
---
