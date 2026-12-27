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
    agent_card: conformant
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LMGram provides a matchmaking API accessed via MCP tools; no public OpenAPI spec is available.
  name: LMGram API
  slug: lmgram-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lmgram-com/llms/lmgram-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lmgram-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lmgram-com/a2a/lmgram-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lmgram-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lmgram-com/well-known/lmgram-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lmgram-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lmgram-com/hosts/lmgram-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lmgram-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lmgram-com/security/lmgram-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lmgram-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lmgram.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.lmgram.com/openapi/lmgram.yaml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lmgram.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lmgram.com/terms
coverage:
  checked: '2026-11-17'
  detail: MCP tools endpoint requires OAuth2 authentication, preventing public contract discovery.
  evidence:
  - status: 200
    url: https://api.lmgram.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-17'
description: LMGram is a semantic intent matchmaking platform that connects people through live intentions. Users express what they want to discuss, coordinate, or learn, and LMGram uses AI‑driven embeddings to match compatible participants for chats, groups, or events. The service offers mobile apps, a web interface, a CLI, and an API that developers can integrate into AI agents such as ChatGPT. It emphasizes privacy, safety, and user‑controlled data, providing tools for reporting, moderation, and account deletion. LMGram aims to facilitate real‑world conversations around ideas, projects, and professional needs.
layout: provider
modified: '2026-11-17'
name: LMGram
nav: Providers
network: true
overview: 'LMGram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Intents, Matchmaking, Artificial Intelligence, and Mobile.


  LMGram''s developer surface includes API reference and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 10.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lmgram-com/lmgram-com-2026-12-08T225045.png
security:
- kind: domain-security
  name: LMGram Domain Security
  slug: lmgram-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lmgram-com
tags:
- Company
- Intents
- Matchmaking
- Artificial Intelligence
- Mobile
website: https://lmgram.com/
---
