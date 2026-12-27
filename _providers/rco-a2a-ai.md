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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly documented. No machine‑readable contract discovered.
  name: RCO Records API
  slug: rco-records-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rco-a2a-ai/llms/rco-a2a-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rco-a2a-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rco-a2a-ai/a2a/rco-a2a-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rco-a2a-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/rco-a2a-ai/well-known/rco-a2a-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rco-a2a-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/rco-a2a-ai/well-known/rco-a2a-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rco-a2a-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rco-a2a-ai/hosts/rco-a2a-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rco-a2a-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rco-a2a-ai/vendors/rco-a2a-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rco-a2a-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rco-a2a-ai/security/rco-a2a-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rco-a2a-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rco-a2a-ai/security/rco-a2a-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rco-a2a-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rco-records.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allooloo/rco-records
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rco-records.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://rco-records.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://rco-records.ai/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rco-records.ai/terms
created: '2026-11-22'
description: Allooloo Technologies Corp. provides AI‑Agent‑ready capital markets audit trail data through its RCO Records service. It offers signed receipts for every read an AI agent makes, detailing what was read, when, and under which market rules, enabling traceability, compliance, and auditability for regulated financial AI applications. The platform supports MCP integration, public verification, and enterprise licensing, serving the finance sector with tamper‑evident, verifiable records.
image: https://rco-records.ai/icon-512.png
layout: provider
modified: '2026-11-22'
name: Allooloo
nav: Providers
network: true
overview: Allooloo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Capital Markets, AI Audit Trail, and Enterprise AI.
random_paper: 20
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 13.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Allooloo Domain Security
  slug: rco-a2a-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Allooloo Vulnerability Disclosure
  slug: rco-a2a-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rco-a2a-ai
tags:
- Capital Markets
- AI Audit Trail
- Enterprise AI
website: https://rco-records.ai/
---
