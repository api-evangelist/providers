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
    mcp_server: documented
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Headshot AI provides an AI-powered headshot generation service with an API documented in its llms.txt file.
  name: Headshot AI API
  slug: headshot-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/headshotai-net/plans/headshotai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/headshotai-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/headshotai-net/llms/headshotai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/headshotai-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/headshotai-net/mcp/headshotai-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/headshotai-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/headshotai-net/well-known/headshotai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/headshotai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/headshotai-net/hosts/headshotai-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/headshotai-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/headshotai-net/vendors/headshotai-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/headshotai-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://headshotai.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://headshotai.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://headshotai.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://headshotai.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://headshotai.net/blog
- group: auth
  href: https://artifacts.apis.io/headshotai-net/security/headshotai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headshotai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://headshotai.net
- group: docs
  title: ''
  type: Documentation
  url: https://headshotai.net/llms.txt
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or docs.
  evidence:
  - status: 0
    url: https://api.headshotai.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Headshot AI provides an AI-powered headshot generation service that lets individuals and teams create professional-quality portrait images from a few selfies. Users can upload 3‑6 photos, select a desired look, and generate matching headshots for team members, which can be shared via a link and exported in bulk. The platform targets businesses needing consistent visual branding for profiles, marketing, or internal directories, offering a simple web interface and API access for integration.
image: https://headshotai.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at headshotai.net.
  name: Headshot AI MCP Server
  slug: headshotai-net-mcp-yml
modified: '2026-12-13'
name: Headshot AI
nav: Providers
network: true
overview: 'Headshot AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Headshots, Software-as-a-Service, and Photography.


  Headshot AI''s developer surface includes support, pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Headshot AI Plans Pricing
  plan_count: 14
  slug: headshotai-net-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 17.9
      score: 14.7
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.67
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Headshot AI Domain Security
  slug: headshotai-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: headshotai-net
tags:
- Artificial Intelligence
- Image Generation
- Headshots
- Software-as-a-Service
- Photography
website: https://headshotai.net
---
