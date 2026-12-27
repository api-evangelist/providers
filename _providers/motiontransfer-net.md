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
- description: Remote Streamable HTTP MCP server that lets an AI assistant, after OAuth sign-in, list prices, uploads, jobs and credit balance and make Look maker images from a photo the user uploaded in the studio.
  name: MotionTransfer.net MCP Server
  slug: motiontransfer-net-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/motiontransfer-net/rate-limits/motiontransfer-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motiontransfer-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/motiontransfer-net/plans/motiontransfer-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motiontransfer-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/motiontransfer-net/conventions/motiontransfer-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/motiontransfer-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/motiontransfer-net/authentication/motiontransfer-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motiontransfer-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/motiontransfer-net/scopes/motiontransfer-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/motiontransfer-net-scopes.yml
- group: agent
  href: https://artifacts.apis.io/motiontransfer-net/llms/motiontransfer-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motiontransfer-net-llms.txt
- group: build
  href: https://artifacts.apis.io/motiontransfer-net/mcp/motiontransfer-net-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/motiontransfer-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/motiontransfer-net/well-known/motiontransfer-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motiontransfer-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/motiontransfer-net/hosts/motiontransfer-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/motiontransfer-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/motiontransfer-net/integrations/motiontransfer-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/motiontransfer-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/motiontransfer-net/vendors/motiontransfer-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/motiontransfer-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/motiontransfer-net/security/motiontransfer-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motiontransfer-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motiontransfer.net/
- group: docs
  title: ''
  type: Documentation
  url: https://motiontransfer.net/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://motiontransfer.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://motiontransfer.net/support
- group: operate
  title: ''
  type: FAQ
  url: https://motiontransfer.net/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motiontransfer.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motiontransfer.net/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://motiontransfer.net/acceptable-use
- group: other
  title: ''
  type: RefundPolicy
  url: https://motiontransfer.net/refund-policy
- group: other
  title: ''
  type: Email
  url: mailto:support@motiontransfer.net
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://motiontransfer.net/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://motiontransfer.net/faq
- group: other
  title: ''
  type: NoticeAndAction
  url: https://motiontransfer.net/terms-of-service
- group: other
  title: ''
  type: AgeAssurance
  url: https://motiontransfer.net/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://motiontransfer.net/mcp
  - status: 200
    url: https://motiontransfer.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'MotionTransfer.net is an AI motion transfer service: a user films a short clip of themselves and the service makes a photo of them, a restyled look, or a character they own perform the same moves, with an identity lock that checks the clip and look show the same adult before each take is charged. Takes are rendered on third-party video models and priced in credits per second. Its developer surface is a remote MCP server (OAuth only, no API keys) that lets AI assistants restyle an uploaded photo into a new look and read prices, uploads, jobs and credit balance.'
image: https://motiontransfer.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at motiontransfer.net over streamable HTTP requiring OAuth; 6 tools listed.
  name: MotionTransfer.net MCP server
  slug: motiontransfer-net-mcp-server
modified: '2026-12-24'
name: MotionTransfer.net
nav: Providers
network: true
overview: 'MotionTransfer.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Generation, Motion Transfer, and Image Generation.


  MotionTransfer.net''s developer surface includes authentication, documentation, pricing, support, FAQ, and 21 more developer resources.'
plans:
- name: MotionTransfer.net Plans Pricing
  plan_count: 10
  slug: motiontransfer-net-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: MotionTransfer.net Rate Limits
  slug: motiontransfer-net-rate-limits
scopes:
- name: MotionTransfer.net Scopes
  scope_count: 4
  slug: motiontransfer-net-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 17.9
      score: 36.6
      weight: 0.15
    base: 25.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MotionTransfer.net Authentication
  slug: motiontransfer-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MotionTransfer.net Domain Security
  slug: motiontransfer-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: motiontransfer-net
tags:
- Company
- Artificial Intelligence
- Video Generation
- Motion Transfer
- Image Generation
- MCP
- Generative AI
website: https://motiontransfer.net/
---
