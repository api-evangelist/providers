---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: VoiceCapture provides API for voice and video response capabilities, as described on the pricing page.
  name: VoiceCapture API
  slug: voicecapture-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/voicecapture-ai/plans/voicecapture-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicecapture-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/voicecapture-ai/llms/voicecapture-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicecapture-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/voicecapture-ai/well-known/voicecapture-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicecapture-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicecapture-ai/hosts/voicecapture-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voicecapture-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicecapture-ai/vendors/voicecapture-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voicecapture-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voicecapture.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voicecapture.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voicecapture.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.voicecapture.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.voicecapture.ai/blog
- group: auth
  href: https://artifacts.apis.io/voicecapture-ai/security/voicecapture-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicecapture-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicecapture.ai/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after probing known hosts.
  evidence:
  - status: 403
    url: https://api.voicecapture.ai/openapi.json
  - status: 403
    url: https://api.voicecapture.ai/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Voice Capture provides a platform that adds voice and video response capabilities to existing survey tools, offering real‑time transcription and secure storage of text data while discarding raw audio. It supports integrations with popular survey services, provides a free credit tier, and includes configurable privacy and compliance settings for enterprise users.
image: https://www.voicecapture.ai/og-image.png
layout: provider
modified: '2026-11-28'
name: Voice Capture
nav: Providers
network: true
overview: 'Voice Capture is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Surveys, Voice, Video, Transcription, and Integration.


  Voice Capture''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Voice Capture Plans Pricing
  plan_count: 3
  slug: voicecapture-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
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
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Voice Capture Domain Security
  slug: voicecapture-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voicecapture-ai
tags:
- Surveys
- Voice
- Video
- Transcription
- Integration
website: https://voicecapture.ai/
---
