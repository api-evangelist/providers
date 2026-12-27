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
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trust Boundary Systems Agentic Access
  operation_count: 2
  slug: trustboundarysystems-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Endpoints for integration testing with test tokens and instruments.
  name: Trust Boundary Systems Agent Sandbox API
  slug: trust-boundary-systems-agent-sandbox-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/trustboundarysystems-com/agentic-access/trustboundarysystems-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustboundarysystems-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trustboundarysystems-com/rules/trustboundarysystems-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trustboundarysystems-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/trustboundarysystems-com/security/trustboundarysystems-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trustboundarysystems-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/trustboundarysystems-com/errors/trustboundarysystems-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustboundarysystems-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustboundarysystems-com/conformance/trustboundarysystems-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustboundarysystems-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustboundarysystems-com/llms/trustboundarysystems-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustboundarysystems-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trustboundarysystems-com/a2a/trustboundarysystems-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trustboundarysystems-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/trustboundarysystems-com/well-known/trustboundarysystems-com-trustboundarysystems-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustboundarysystems-com-trustboundarysystems-security.txt
- group: auth
  href: https://artifacts.apis.io/trustboundarysystems-com/well-known/trustboundarysystems-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustboundarysystems-com-security.txt
- group: agent
  href: https://artifacts.apis.io/trustboundarysystems-com/well-known/trustboundarysystems-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustboundarysystems-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustboundarysystems-com/hosts/trustboundarysystems-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustboundarysystems-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustboundarysystems-com/vendors/trustboundarysystems-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustboundarysystems-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trustboundarysystems-com/security/trustboundarysystems-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustboundarysystems-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustboundarysystems-com/security/trustboundarysystems-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustboundarysystems-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustboundarysystems.com/
created: '2026-11-27'
description: Trust Boundary Systems Inc. provides strategic engineering advisory services at the intersection of blockchain, AI, robotics, and security. They architect decentralized intelligent economy solutions, including multi‑party computation (MPC) signing flows, institutional custody for Bitcoin ETFs, and MiCA‑compliant stablecoin issuance. Their expertise spans global stablecoin infrastructure, ISO‑20022 payment rails, and real‑time proof‑of‑reserves for regulated financial products, serving clients such as Cash App, Square, Coinbase, Bitso, Meta, Amazon, and Microsoft.
image: https://www.trustboundarysystems.com/og-image.jpg
layout: provider
modified: '2026-11-27'
name: Trust Boundary Systems
nav: Providers
network: true
overview: 'Trust Boundary Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Artificial Intelligence, Security, Financial Services, and Consulting.


  The Trust Boundary Systems catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Trust Boundary Systems API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: trustboundarysystems-com-rules
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 15.1
      score: 24.0
      weight: 0.15
    base: 11.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 13.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trust Boundary Systems Domain Security
  slug: trustboundarysystems-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trust Boundary Systems Vulnerability Disclosure
  slug: trustboundarysystems-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trustboundarysystems-com
tags:
- Blockchain
- Artificial Intelligence
- Security
- Financial Services
- Consulting
website: https://trustboundarysystems.com/
---
