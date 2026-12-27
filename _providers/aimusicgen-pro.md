---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an assistant list engine prices, fit a tempo to an edit's cut times, start one or a batch of scores on the signed-in account's credits,
  name: AIMusicGen.pro MCP Server
  slug: aimusicgen-pro-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aimusicgen-pro/plans/aimusicgen-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimusicgen-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aimusicgen-pro/conventions/aimusicgen-pro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimusicgen-pro-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aimusicgen-pro/authentication/aimusicgen-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimusicgen-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aimusicgen-pro/scopes/aimusicgen-pro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimusicgen-pro-scopes.yml
- group: agent
  href: https://artifacts.apis.io/aimusicgen-pro/llms/aimusicgen-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimusicgen-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimusicgen-pro/well-known/aimusicgen-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimusicgen-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimusicgen-pro/hosts/aimusicgen-pro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimusicgen-pro-hosts.yml
- group: build
  href: https://artifacts.apis.io/aimusicgen-pro/integrations/aimusicgen-pro-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aimusicgen-pro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aimusicgen-pro/vendors/aimusicgen-pro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimusicgen-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aimusicgen-pro/security/aimusicgen-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimusicgen-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimusicgen.pro
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicgen.pro/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://aimusicgen.pro/create
- group: commercial
  title: ''
  type: Pricing
  url: https://aimusicgen.pro/pricing
- group: operate
  title: ''
  type: Support
  url: https://aimusicgen.pro/support
- group: start
  title: ''
  type: Login
  url: https://aimusicgen.pro/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimusicgen.pro/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimusicgen.pro/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aimusicgen.pro/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aimusicgen.pro/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimusicgen.pro/mcp
  - status: 200
    url: https://aimusicgen.pro
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AIMusicGen.pro is an AI music generator that scores video edits: cuts and sound peaks found in the browser become hit points, a tempo is fitted so bar lines land on them, and instrumental takes written by ACE-Step 1.5 or ElevenLabs Music are aligned to the hits. The video never leaves the device. Agents reach it through a remote MCP server (OAuth, no API keys) that fits tempos and makes scores on the user''s own credits.'
image: https://aimusicgen.pro/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aimusicgen.pro over streamable HTTP requiring OAuth; 7 tools listed.
  name: AIMusicGen.pro MCP server
  slug: aimusicgen-pro-mcp-server
modified: '2026-12-24'
name: AIMusicGen.pro
nav: Providers
network: true
overview: 'AIMusicGen.pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Audio, and Video.


  AIMusicGen.pro''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 15 more developer resources.'
plans:
- name: AIMusicGen.pro Plans Pricing
  plan_count: 10
  slug: aimusicgen-pro-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: AIMusicGen.pro Rate Limits
  slug: aimusicgen-pro-rate-limits
scopes:
- name: AIMusicGen.pro Scopes
  scope_count: 4
  slug: aimusicgen-pro-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIMusicGen.pro Authentication
  slug: aimusicgen-pro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AIMusicGen.pro Domain Security
  slug: aimusicgen-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimusicgen-pro
tags:
- Company
- Artificial Intelligence
- Music
- Audio
- Video
- Generative AI
- MCP
website: https://aimusicgen.pro
---
