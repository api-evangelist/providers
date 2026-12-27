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
- description: Provides AI voice changing capabilities via a browser‑based interface. Documentation is available in llms.txt. No public machine‑readable contract was found.
  name: AI Voice Changer API
  slug: ai-voice-changer-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/aivoicechanger-net/plans/aivoicechanger-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aivoicechanger-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aivoicechanger-net/llms/aivoicechanger-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivoicechanger-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/aivoicechanger-net/mcp/aivoicechanger-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aivoicechanger-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aivoicechanger-net/well-known/aivoicechanger-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivoicechanger-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/aivoicechanger-net/hosts/aivoicechanger-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aivoicechanger-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivoicechanger-net/vendors/aivoicechanger-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aivoicechanger-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivoicechanger.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aivoicechanger.net/support
- group: start
  title: ''
  type: SignUp
  url: https://aivoicechanger.net/sign-up?callbackUrl=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivoicechanger.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aivoicechanger.net/pricing
- group: auth
  href: https://artifacts.apis.io/aivoicechanger-net/security/aivoicechanger-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivoicechanger-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivoicechanger.net
- group: docs
  title: ''
  type: Documentation
  url: https://aivoicechanger.net/llms.txt
coverage:
  checked: '2026-12-23'
  detail: Documentation is provided as llms.txt markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is available.
  evidence:
  - status: 200
    url: https://aivoicechanger.net/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: AIVoiceChanger.net offers a free, browser‑based AI voice changer that lets users upload recordings or videos and transform them with any of 24 stock voices while preserving timing and emotion. The service requires no sign‑in, provides real‑time voice effects, and supports multiple languages, making it suitable for creators, podcasters, and developers looking for quick voice alterations without complex software.
image: https://aivoicechanger.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aivoicechanger.net requiring OAuth.
  name: aivoicechanger.net MCP Server
  slug: aivoicechanger-net-mcp-yml
modified: '2026-12-23'
name: aivoicechanger.net
nav: Providers
network: true
overview: 'aivoicechanger.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Audio, and Free.


  aivoicechanger.net''s developer surface includes support, signup flow, pricing, documentation, and 10 more developer resources.'
plans:
- name: aivoicechanger.net Plans Pricing
  plan_count: 3
  slug: aivoicechanger-net-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: aivoicechanger.net Domain Security
  slug: aivoicechanger-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aivoicechanger-net
tags:
- Company
- Artificial Intelligence
- Voice
- Audio
- Free
- No Sign in
website: https://aivoicechanger.net
---
