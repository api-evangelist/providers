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
- description: Unified API for AI agents providing pay‑per‑call tools.
  name: Superpowers Tools API
  slug: superpowers-tools-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://superpowers.tools/security
- group: agent
  href: https://artifacts.apis.io/superpowers-tools/llms/superpowers-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superpowers-tools-llms.txt
- group: auth
  href: https://artifacts.apis.io/superpowers-tools/well-known/superpowers-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/superpowers-tools-security.txt
- group: agent
  href: https://artifacts.apis.io/superpowers-tools/well-known/superpowers-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superpowers-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/superpowers-tools/hosts/superpowers-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superpowers-tools-hosts.yml
- group: auth
  href: https://artifacts.apis.io/superpowers-tools/security/superpowers-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superpowers-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superpowers-tools/security/superpowers-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superpowers-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superpowers.tools/
coverage:
  checked: '2026-11-26'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec is available.
  evidence:
  - status: 405
    url: https://superpowers.tools/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Superpowers.tools provides a pay‑per‑call toolbox for AI agents, offering a single API key that unlocks access to a wide range of business data, search, scraping, media generation, and AI model endpoints. Agents can vet suppliers, monitor competitors, read app reviews, price vehicles, create images and voice, all through one unified interface that charges only for successful calls. The service is backed by PQG Ventures and aims to simplify integration for developers building autonomous agents.
image: https://superpowers.tools/og.png
layout: provider
modified: '2026-11-26'
name: Superpowers.tools
nav: Providers
network: true
overview: Superpowers.tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, DATA LOOKUP, Compliance, Legal Research, and Finance.
random_paper: 37
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superpowers.tools Domain Security
  slug: superpowers-tools-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Superpowers.tools Vulnerability Disclosure
  slug: superpowers-tools-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: superpowers-tools
tags:
- AI Agents
- DATA LOOKUP
- Compliance
- Legal Research
- Finance
website: https://superpowers.tools/
---
