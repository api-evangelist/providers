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
- description: AI-powered interior redesign service allowing users to upload a room photo and generate design variations.
  name: RoomRedesign AI
  slug: roomredesign-ai
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/roomredesign-ai/plans/roomredesign-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roomredesign-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/roomredesign-ai/llms/roomredesign-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roomredesign-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/roomredesign-ai/well-known/roomredesign-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roomredesign-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/roomredesign-ai/hosts/roomredesign-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roomredesign-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/roomredesign-ai/vendors/roomredesign-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/roomredesign-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roomredesign-ai/security/roomredesign-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomredesign-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roomredesign.ai
- group: docs
  title: ''
  type: Documentation
  url: https://roomredesign.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://roomredesign.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://roomredesign.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roomredesign.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roomredesign.ai/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://roomredesign.ai/ai-room-design
- group: docs
  title: ''
  type: APIReference
  url: https://roomredesign.ai/mcp-server
coverage:
  checked: '2026-12-23'
  detail: Documentation is available via llms.txt but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://roomredesign.ai/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: RoomRedesign.ai offers an AI-powered interior redesign service that lets homeowners and renters upload a photo of their existing room, select the furniture pieces they wish to keep, and choose from 18 design styles. The platform then generates a redesigned version of the room, preserving walls, windows, and doors, and provides a detailed palette and materials list. Users can iteratively adjust one element at a time, such as wall colour, flooring, lighting, or decor, with each change building on the previous design. The service includes credit‑based pricing, free initial credits, and refunds for re‑renders when structural elements shift. It supports various file formats and offers 3‑D floor‑plan visualisation, all powered by advanced AI models while remaining independent of major AI providers.
image: https://roomredesign.ai/og.jpg
layout: provider
modified: '2026-12-23'
name: roomredesign.ai
nav: Providers
network: true
overview: 'roomredesign.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Interior Design, Photo-Upload, Credit Pricing, and Room-Redesign.


  roomredesign.ai''s developer surface includes documentation, pricing, support, getting-started guide, API reference, and 9 more developer resources.'
plans:
- name: roomredesign.ai Plans Pricing
  plan_count: 6
  slug: roomredesign-ai-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: roomredesign.ai Domain Security
  slug: roomredesign-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roomredesign-ai
tags:
- Artificial Intelligence
- Interior Design
- Photo-Upload
- Credit Pricing
- Room-Redesign
website: https://roomredesign.ai
---
