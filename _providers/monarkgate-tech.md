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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: MONARK Agentic Access
  operation_count: 4
  slug: monarkgate-tech-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.monarkgate.tech
  baseurl_source: declared
  description: The Attest API from MONARK — 1 operation(s) for attest.
  name: MONARK Attest API
  slug: monarkgate-tech-attest-api
- baseURL: https://api.monarkgate.tech
  baseurl_source: declared
  description: The Calibrate API from MONARK — 1 operation(s) for calibrate.
  name: MONARK Calibrate API
  slug: monarkgate-tech-calibrate-api
- baseURL: https://api.monarkgate.tech
  baseurl_source: declared
  description: The Cascade API from MONARK — 1 operation(s) for cascade.
  name: MONARK Cascade API
  slug: monarkgate-tech-cascade-api
- baseURL: https://api.monarkgate.tech
  baseurl_source: declared
  description: The Gate API from MONARK — 1 operation(s) for gate.
  name: MONARK Gate API
  slug: monarkgate-tech-gate-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/monarkgate-tech/agentic-access/monarkgate-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monarkgate-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/monarkgate-tech/rules/monarkgate-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/monarkgate-tech-rules.yml
- group: agent
  href: https://artifacts.apis.io/monarkgate-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monarkgate-tech/errors/monarkgate-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monarkgate-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monarkgate-tech/conformance/monarkgate-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monarkgate-tech-conformance.yml
- group: other
  href: https://artifacts.apis.io/monarkgate-tech/hosts/monarkgate-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monarkgate-tech-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://monarkgate.tech/console
- group: operate
  title: ''
  type: Roadmap
  url: https://monarkgate.tech/roadmap
- group: docs
  title: ''
  type: Documentation
  url: https://monarkgate.tech/docs
- group: auth
  href: https://artifacts.apis.io/monarkgate-tech/security/monarkgate-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monarkgate-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monarkgate.tech/
created: '2026-11-19'
description: 'MONARK — two sides, one engine. AI side: a coverage-controlled gate that emits commit, defer, or abstain over a depletable budget. DeFi side: the on-chain applications it powers, MONARK Bell first. This platform provides a unified interface for developers to integrate AI-driven decision gating and decentralized finance functionalities, offering extensive documentation, SDKs, and community support.'
layout: provider
modified: '2026-11-19'
name: MONARK
nav: Providers
network: true
overview: 'MONARK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Attest API, Calibrate API, Cascade API, and 1 more. Tagged areas include Artificial Intelligence, DeFi, Gatekeeping, Platform, and Company.


  The MONARK catalog on APIs.io includes 1 Spectral governance ruleset.


  MONARK''s developer surface includes sandbox, documentation, and 9 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: MONARK API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: monarkgate-tech-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.93
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 22.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: MONARK Domain Security
  slug: monarkgate-tech-domain-security
  summary_line: TLSv1.3
slug: monarkgate-tech
tags:
- Artificial Intelligence
- DeFi
- Gatekeeping
- Platform
- Company
website: https://monarkgate.tech/
---
