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
- description: NoteMCP provides an API documented at the developer portal. No machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC contract was found despite probing the API host and documentation pages.
  name: NoteMCP API
  slug: notemcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/notemcp-com/llms/notemcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notemcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/notemcp-com/well-known/notemcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notemcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/notemcp-com/hosts/notemcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notemcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/notemcp-com/vendors/notemcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notemcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/notemcp-com/security/notemcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notemcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notemcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://notemcp.com/docs
- group: operate
  title: ''
  type: Support
  url: https://notemcp.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notemcp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notemcp.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://notemcp.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://notemcp.com/mcp
  - status: 200
    url: https://notemcp.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: NoteMCP provides portable AI memory that lets users capture notes, links, screenshots, and voice recordings in seconds. The service stores data as plain Markdown and makes it searchable across multiple AI assistants like Claude, ChatGPT, and Cursor via the open Model Context Protocol (MCP). Free and paid plans offer unlimited storage, transcription, and cross‑language search, with a focus on privacy and user‑controlled data. The platform emphasizes easy onboarding, no‑code integration, and seamless AI connectivity.
image: https://notemcp.com/images/og.png
layout: provider
modified: '2026-11-19'
name: NoteMCP
nav: Providers
network: true
overview: 'NoteMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Notes, and MCP.


  NoteMCP''s developer surface includes documentation, support, pricing, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NoteMCP Domain Security
  slug: notemcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notemcp-com
tags:
- Company
- Artificial Intelligence
- Memory
- Notes
- MCP
- Productivity
website: https://notemcp.com/
---
