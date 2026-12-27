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
- description: REST API for SpicyGen AI providing tools for image, video, character generation.
  name: SpicyGen API
  slug: spicygen-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spicygen-ai/well-known/spicygen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spicygen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/spicygen-ai/hosts/spicygen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spicygen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/spicygen-ai/vendors/spicygen-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spicygen-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spicygen-ai/security/spicygen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spicygen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spicygen.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://spicygen.ai/openapi.json
  - status: null
    url: https://www.spicygen.ai/openapi.json
  - status: 401
    url: https://www.spicygen.ai/api/mcp
  - status: null
    url: https://spicygen.ai/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: SpicyGen AI provides an AI-powered adult content generation platform that creates photorealistic images, videos, and movies on demand for consenting fictional adults. Users purchase credit packs to generate characters, images, and videos in various styles such as photorealistic, anime, 3D, and cartoon. The service includes moderation, secure payment processing, and an API for integration with AI agents. It operates under strict age verification and privacy policies, targeting creators and developers seeking NSFW media generation.
layout: provider
modified: '2026-11-25'
name: SpicyGen AI
nav: Providers
network: true
overview: SpicyGen AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Adult Content, Image Generation, and Video Generation.
random_paper: 33
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 17.9
      score: 7.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SpicyGen AI Domain Security
  slug: spicygen-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spicygen-ai
tags:
- Artificial Intelligence
- Adult Content
- Image Generation
- Video Generation
website: https://spicygen.ai/
---
