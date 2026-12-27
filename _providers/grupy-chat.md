---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: API for Grupy.chat summarization service
  name: Grupy.chat API
  slug: grupy-chat-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/grupy-chat/security/grupy-chat-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/grupy-chat-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/grupy-chat/llms/grupy-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grupy-chat-llms.txt
- group: auth
  href: https://artifacts.apis.io/grupy-chat/well-known/grupy-chat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grupy-chat-security.txt
- group: agent
  href: https://artifacts.apis.io/grupy-chat/well-known/grupy-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grupy-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/grupy-chat/hosts/grupy-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grupy-chat-hosts.yml
- group: auth
  href: https://artifacts.apis.io/grupy-chat/security/grupy-chat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grupy-chat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grupy-chat/security/grupy-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grupy-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grupy.chat/
- group: docs
  title: ''
  type: Documentation
  url: https://grupy.chat/dokumentasi
- group: commercial
  title: ''
  type: Pricing
  url: https://grupy.chat/harga
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grupy.chat/privasi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grupy.chat/syarat
- group: start
  title: ''
  type: SignUp
  url: https://grupy.chat/daftar
- group: start
  title: ''
  type: Login
  url: https://grupy.chat/masuk
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite a documented API reference page.
  evidence:
  - status: 404
    url: https://grupy.chat/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Grupy.chat provides an AI-powered summarization service for WhatsApp group chats, automatically generating concise bullet‑point summaries each morning and exporting member lists to CSV. Users can connect the service to AI assistants like Claude, ChatGPT, or Hermes via a simple MCP endpoint, with a free tier for up to three groups. The platform emphasizes privacy, no password required, and integrates with Google login.
image: https://grupy.chat/og/og-home.png
layout: provider
modified: '2026-11-10'
name: Grupy.chat
nav: Providers
network: true
overview: 'Grupy.chat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, WhatsApp, Summarization, Automation, and Privacy.


  Grupy.chat''s developer surface includes documentation, pricing, signup flow, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grupy-chat/grupy-chat-2026-12-08T213454.png
security:
- kind: domain-security
  name: Grupy.chat Domain Security
  slug: grupy-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grupy.chat Vulnerability Disclosure
  slug: grupy-chat-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: grupy-chat
tags:
- Artificial Intelligence
- WhatsApp
- Summarization
- Automation
- Privacy
website: https://grupy.chat/
---
