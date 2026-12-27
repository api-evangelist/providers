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
- description: Remote MCP server API for initializing and using video prompt generation.
  name: Video Prompt API
  slug: video-prompt-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/videoprompt-art/plans/videoprompt-art-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videoprompt-art-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/videoprompt-art/llms/videoprompt-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videoprompt-art-llms.txt
- group: agent
  href: https://artifacts.apis.io/videoprompt-art/well-known/videoprompt-art-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/videoprompt-art-well-known.yml
- group: other
  href: https://artifacts.apis.io/videoprompt-art/hosts/videoprompt-art-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videoprompt-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/videoprompt-art/vendors/videoprompt-art-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videoprompt-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videoprompt.art/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://videoprompt.art/support
- group: start
  title: ''
  type: SignUp
  url: https://videoprompt.art/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videoprompt.art/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://videoprompt.art/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://videoprompt.art/pricing
- group: auth
  href: https://artifacts.apis.io/videoprompt-art/security/videoprompt-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videoprompt-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videoprompt.art
- group: docs
  title: ''
  type: Documentation
  url: https://videoprompt.art/mcp-server
coverage:
  checked: '2026-12-13'
  detail: Documentation page provides only HTML guide; no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://videoprompt.art/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Video Prompt provides a web product that generates detailed video prompts from short clips. Users can upload a clip and receive a ready‑to‑paste prompt describing camera, lens, lighting, pacing and more, tailored for tools such as Veo, Seedance, Kling, Hailuo and Wan. The service runs on a remote MCP server (https://videoprompt.art/mcp) secured with OAuth 2.1 and API keys, with an initialization endpoint that requires authentication. Documentation and setup guide are available at /mcp-server. The platform aims to streamline creative workflows for video creators and AI‑assisted content generation.
image: https://videoprompt.art/og.jpg
layout: provider
modified: '2026-12-13'
name: Video Prompt
nav: Providers
network: true
overview: 'Video Prompt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Prompt, Artificial Intelligence, Content Creation, and Media.


  Video Prompt''s developer surface includes support, signup flow, engineering blog, pricing, documentation, and 9 more developer resources.'
plans:
- name: Video Prompt Plans Pricing
  plan_count: 13
  slug: videoprompt-art-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Video Prompt Domain Security
  slug: videoprompt-art-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: videoprompt-art
tags:
- Video
- Prompt
- Artificial Intelligence
- Content Creation
- Media
website: https://videoprompt.art
---
