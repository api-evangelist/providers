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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant list engine prices, make station segments from a fader mix of mood chips with weights, BPM and key, check a segment and
  name: Lyriai.net MCP Server
  slug: lyriai-net-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/lyriai-net/rate-limits/lyriai-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lyriai-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lyriai-net/plans/lyriai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyriai-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lyriai-net/conventions/lyriai-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lyriai-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lyriai-net/authentication/lyriai-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lyriai-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lyriai-net/scopes/lyriai-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lyriai-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/lyriai-net/conformance/lyriai-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lyriai-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lyriai-net/llms/lyriai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyriai-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/lyriai-net/well-known/lyriai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyriai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyriai-net/hosts/lyriai-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lyriai-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/lyriai-net/integrations/lyriai-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lyriai-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lyriai-net/vendors/lyriai-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lyriai-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lyriai-net/security/lyriai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyriai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyriai.net
- group: docs
  title: ''
  type: Documentation
  url: https://lyriai.net/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://lyriai.net/station
- group: commercial
  title: ''
  type: Pricing
  url: https://lyriai.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://lyriai.net/support
- group: start
  title: ''
  type: Login
  url: https://lyriai.net/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lyriai.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyriai.net/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lyriai.net/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://lyriai.net/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://lyriai.net/mcp
  - status: 200
    url: https://lyriai.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Lyriai.net is an independent AI background music generator run like a radio station: users pick up to four mood chips, set each on a fader with drift, tempo and key, and go live while the station renders each 60-second instrumental segment one ahead and crossfades it in on the beat, with a session timeline and WAV or MP3 export. Segments are made with ACE-Step, Stable Audio 2.5 and ElevenLabs Music on a credit system. Lyriai.net also runs a remote, OAuth-protected MCP server so Claude, ChatGPT, Cursor and other assistants can make station segments and read back audio links. It is not affiliated with Google or Lyria.'
image: https://lyriai.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at lyriai.net over streamable HTTP requiring OAuth; 5 tools listed.
  name: Lyriai.net MCP server
  slug: lyriai-net-mcp-server
modified: '2026-12-24'
name: Lyriai.net
nav: Providers
network: true
overview: 'Lyriai.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Music, Music Generation, Generative AI, and Audio.


  Lyriai.net''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: Lyriai.net Plans Pricing
  plan_count: 10
  slug: lyriai-net-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Lyriai.net Rate Limits
  slug: lyriai-net-rate-limits
scopes:
- name: Lyriai.net Scopes
  scope_count: 4
  slug: lyriai-net-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 17.9
      score: 32.9
      weight: 0.15
    base: 33.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lyriai.net Authentication
  slug: lyriai-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lyriai.net Domain Security
  slug: lyriai-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lyriai-net
tags:
- Company
- AI Music
- Music Generation
- Generative AI
- Audio
- MCP
- Background Music
website: https://lyriai.net
---
