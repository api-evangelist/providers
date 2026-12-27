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
api_count: 1
apis:
- description: API for Star Singer platform, providing endpoints for music generation and streaming. Documentation is listed on the pricing page.
  name: Star Singer API
  slug: star-singer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/starsinger-ai/plans/starsinger-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starsinger-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/starsinger-ai/llms/starsinger-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starsinger-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/starsinger-ai/hosts/starsinger-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starsinger-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/starsinger-ai/vendors/starsinger-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/starsinger-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://starsinger.ai/news
- group: auth
  href: https://artifacts.apis.io/starsinger-ai/security/starsinger-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starsinger-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starsinger.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://starsinger.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://starsinger.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://starsinger.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starsinger.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starsinger.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://starsinger.ai/contact
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.starsinger.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Star Singer is an AI-powered music platform that lets users generate songs and music videos from text prompts, clone their own voice, and stream a catalog of AI-generated tracks for free. The service offers a creation studio, a listening feed, and an open MCP server for AI agents to discover and recommend music.
image: https://starsinger.ai/og-image.png
layout: provider
modified: '2026-11-25'
name: Star Singer
nav: Providers
network: true
overview: 'Star Singer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artificial Intelligence, Generation, Streaming, and Platform.


  Star Singer''s developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Star Singer Plans Pricing
  plan_count: 2
  slug: starsinger-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Star Singer Domain Security
  slug: starsinger-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starsinger-ai
tags:
- Music
- Artificial Intelligence
- Generation
- Streaming
- Platform
website: https://starsinger.ai/
---
