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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer documentation for the OpenWakeWord MCP server and accountless REST API, providing 13 agent tools, pricing, and rate limits.
  name: OpenWakeWord API
  slug: openwakeword-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/openwakeword-com/llms/openwakeword-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openwakeword-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openwakeword-com/mcp/openwakeword-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openwakeword-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/openwakeword-com/hosts/openwakeword-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openwakeword-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openwakeword.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openwakeword.com/privacy
- group: auth
  href: https://artifacts.apis.io/openwakeword-com/security/openwakeword-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwakeword-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwakeword.com/
created: '2026-11-20'
description: OpenWakeWord provides an open-source platform for training custom wake words across 20+ languages, enabling integration with Home Assistant, Hermes Agent, Rhasspy, OpenVoiceOS, and other projects. The solution is lightweight, privacy‑first, and requires no machine‑learning expertise, making it accessible for developers and hobbyists alike. It supports on‑device inference and is designed for easy deployment in home automation and voice assistant ecosystems.
image: https://openwakeword.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at openwakeword.com.
  name: OpenWakeWord MCP Server
  slug: openwakeword-com-mcp-yml
modified: '2026-11-20'
name: OpenWakeWord
nav: Providers
network: true
overview: OpenWakeWord is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Voice AI, Wake Word, and Home Automation.
random_paper: 26
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenWakeWord Domain Security
  slug: openwakeword-com-domain-security
  summary_line: TLSv1.3
slug: openwakeword-com
tags:
- Company
- Open Source
- Voice AI
- Wake Word
- Home Automation
website: https://openwakeword.com/
---
