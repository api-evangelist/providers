---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for generating AI video clips from an assistant using the user''s own MagiVideo.co credits. Tools list model options, start renders of one to four takes from a prompt '
  name: MagiVideo.co MCP Server
  slug: magivideo-co-mcp-server
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/magivideo-co/authentication/magivideo-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magivideo-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/magivideo-co/scopes/magivideo-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/magivideo-co-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/magivideo-co/plans/magivideo-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magivideo-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/magivideo-co/llms/magivideo-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magivideo-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/magivideo-co/well-known/magivideo-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magivideo-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/magivideo-co/hosts/magivideo-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/magivideo-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/magivideo-co/vendors/magivideo-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/magivideo-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magivideo.co/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://magivideo.co/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magivideo.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/magivideo-co/security/magivideo-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magivideo-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magivideo.co
- group: docs
  title: ''
  type: Documentation
  url: https://magivideo.co/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://magivideo.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://magivideo.co/blog
- group: operate
  title: ''
  type: Support
  url: https://magivideo.co/support
- group: docs
  title: ''
  type: Documentation
  url: https://magivideo.co/mcp-server
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://magivideo.co/mcp
  - status: 200
    url: https://magivideo.co
  reason: partner-login
  state: gated
created: '2026-12-13'
description: MagiVideo.co offers AI‑generated video creation using the MAGI‑2 model from Sand AI. Users can produce 1080p clips with sound, choosing lengths from 5 to 30 seconds, and pay per second via monthly or one‑time credit packs. The service provides real‑time pricing, example clips, and a simple web interface without requiring local installation. It also exposes an MCP JSON‑RPC endpoint for tool integration.
image: https://magivideo.co/og.jpg
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server that lets an assistant render AI video clips (MAGI-2, Seedance 2.0 Mini, Grok Imagine, PixVerse V6, Wan 3.0) from a prompt or a linked start image, follow jobs and re
  name: MagiVideo.co MCP server
  slug: magivideo-co-mcp-server
modified: '2026-12-21'
name: MagiVideo.co
nav: Providers
network: true
overview: 'MagiVideo.co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Generation, and Media.


  MagiVideo.co''s developer surface includes authentication, signup flow, documentation, pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: MagiVideo.co Plans Pricing
  plan_count: 10
  slug: magivideo-co-plans-pricing
random_paper: 4
scopes:
- name: MagiVideo.co Scopes
  scope_count: 4
  slug: magivideo-co-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.4
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MagiVideo.co Authentication
  slug: magivideo-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MagiVideo.co Domain Security
  slug: magivideo-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magivideo-co
tags:
- Company
- Artificial Intelligence
- Video
- Generation
- Media
website: https://magivideo.co
---
