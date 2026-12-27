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
    agent_card: flavored
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Nulucre Agentic Access
  operation_count: 4
  slug: nulucre-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: The Reputation API from Nulucre — 3 operation(s) for reputation.
  name: Nulucre Reputation API
  slug: nulucre-com-reputation-api
- description: The Verify API from Nulucre — 1 operation(s) for verify.
  name: Nulucre Verify API
  slug: nulucre-com-verify-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/nulucre-com/agentic-access/nulucre-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nulucre-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nulucre-com/rules/nulucre-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nulucre-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nulucre-com/errors/nulucre-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nulucre-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nulucre-com/conformance/nulucre-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nulucre-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/nulucre-com/a2a/nulucre-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nulucre-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/nulucre-com/hosts/nulucre-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nulucre-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nulucre.com/tos.html
- group: auth
  href: https://artifacts.apis.io/nulucre-com/security/nulucre-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nulucre-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nulucre.com/
created: '2026-11-20'
description: Nulucre provides a reputation oracle and fact verification platform that leverages on‑chain data, DeFi analytics, and AI to verify financial claims. It offers APIs for reputation scoring, claim verification, and data retrieval across blockchain networks, aiming to bring trust to decentralized finance and broader digital interactions. The service includes free health checks, paid verification endpoints, and integrates with Stellar, EVM, and other protocols.
layout: provider
modified: '2026-11-20'
name: Nulucre
nav: Providers
network: true
overview: 'Nulucre publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Reputation API and Verify API. Tagged areas include Reputation, Oracle, Fact-Verification, Blockchain, and DeFi.


  The Nulucre catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Nulucre API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: nulucre-com-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 44.6
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Nulucre Domain Security
  slug: nulucre-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nulucre-com
tags:
- Reputation
- Oracle
- Fact-Verification
- Blockchain
- DeFi
website: https://nulucre.com/
---
