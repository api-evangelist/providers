---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: API for Reelpen platform, described in documentation but no public OpenAPI spec found.
  name: Reelpen API
  slug: reelpen-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reelpen-ai/plans/reelpen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reelpen-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reelpen-ai/well-known/reelpen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reelpen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reelpen-ai/hosts/reelpen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelpen-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://beta.reelpen.ai/help
- group: auth
  href: https://artifacts.apis.io/reelpen-ai/security/reelpen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelpen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelpen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://beta.reelpen.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://beta.reelpen.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beta.reelpen.ai/policies?type=privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beta.reelpen.ai/policies?type=terms
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://beta.reelpen.ai/openapi.json
  - status: 0
    url: https://api.reelpen.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reelpen is a free beta platform that lets users build editable 3D scenes for AI video generation. Users describe a scene, an AI assistant helps create characters, camera moves, and motion references, which can then be exported to external AI video generators. The service runs on AWS, uses Google Firebase for authentication, and stores minimal user data. It aims to simplify the workflow for creators integrating AI video tools.
image: https://beta.reelpen.ai/web/assets/editor-soho-20260913.jpg
layout: provider
modified: '2026-11-22'
name: Reelpen
nav: Providers
network: true
overview: 'Reelpen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, 3D, Video, Platform, and Free.


  Reelpen''s developer surface includes support, documentation, pricing, and 7 more developer resources.'
plans:
- name: Reelpen Plans Pricing
  plan_count: 1
  slug: reelpen-ai-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 16.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reelpen Domain Security
  slug: reelpen-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reelpen-ai
tags:
- Artificial Intelligence
- 3D
- Video
- Platform
- Free
website: https://reelpen.ai/
---
