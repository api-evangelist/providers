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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-native pay-per-call data on Base (USDC via x402).
  name: Grey Ridge Signals API
  slug: grey-ridge-signals-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/greyridgesignals-ai/conformance/greyridgesignals-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greyridgesignals-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/greyridgesignals-ai/llms/greyridgesignals-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greyridgesignals-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/greyridgesignals-ai/a2a/greyridgesignals-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/greyridgesignals-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/greyridgesignals-ai/well-known/greyridgesignals-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greyridgesignals-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/greyridgesignals-ai/well-known/greyridgesignals-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greyridgesignals-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/greyridgesignals-ai/hosts/greyridgesignals-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greyridgesignals-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/greyridgesignals-ai/vendors/greyridgesignals-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greyridgesignals-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/greyridgesignals-ai/security/greyridgesignals-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greyridgesignals-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greyridgesignals.ai/
created: '2026-11-10'
description: Grey Ridge Signals Group is an AI systems architecture and security firm that designs, reviews, and red‑teams AI applications and agentic systems. They offer services such as AI systems architecture reviews, AI red‑team assessments, agentic system security reviews, prompt‑injection defense design, cloud security architecture, and detection‑automation strategy. Their approach combines autonomous offensive research with practical security engineering to ensure AI deployments are robust, trustworthy, and compliant.
image: https://greyridgesignals.ai/og-default.png
layout: provider
modified: '2026-11-10'
name: Grey Ridge Signals Group
nav: Providers
network: true
overview: Grey Ridge Signals Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Architecture, Consulting, and Services.
random_paper: 2
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greyridgesignals-ai/greyridgesignals-ai-2026-12-08T213307.png
security:
- kind: domain-security
  name: Grey Ridge Signals Group Domain Security
  slug: greyridgesignals-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greyridgesignals-ai
tags:
- Artificial Intelligence
- Security
- Architecture
- Consulting
- Services
website: https://greyridgesignals.ai/
---
