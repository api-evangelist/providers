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
    dynamic_client_registration: documented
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
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vokko Agentic Access
  operation_count: 15
  slug: vokko-eu-agentic-access
  summary_line: 15 operations · 3 acting
api_count: 1
apis:
- description: The Api Keys API from Vokko, for api keys.
  name: Vokko Api Keys API
  slug: vokko-eu-api-keys-api
- description: The Hosts API from Vokko, for hosts.
  name: Vokko Hosts API
  slug: vokko-eu-hosts-api
- description: x402 USDC on Base (eip155:8453). Full refresh $0.02. One protocol $0.005. Batch $0.01 + $0.002 × N.
  name: Vokko Paid API
  slug: vokko-eu-paid-api
- description: The .well Known API from Vokko, for .well known.
  name: Vokko .well Known API
  slug: vokko-eu-well-known-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/vokko-eu/capabilities/vokko-eu-capability-edges.yml
  title: Vokko Business Capability Map
  type: CapabilityMap
  url: capabilities/vokko-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vokko-eu/agentic-access/vokko-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vokko-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vokko-eu/rules/vokko-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/vokko-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/vokko-eu/vocabulary/vokko-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vokko-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vokko-eu/errors/vokko-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vokko-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vokko-eu/conformance/vokko-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vokko-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vokko-eu/llms/vokko-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vokko-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/vokko-eu/a2a/vokko-eu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vokko-eu-a2a.yml
- group: other
  href: https://artifacts.apis.io/vokko-eu/hosts/vokko-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vokko-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/vokko-eu/vendors/vokko-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vokko-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vokko-eu/security/vokko-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vokko-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vokko.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://vokko.eu/api/v1/hosts/{domain}
- group: commercial
  title: ''
  type: Pricing
  url: https://vokko.eu/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vokko.eu/terms
created: '2026-11-28'
description: Vokko provides a multi‑protocol index for agent‑driven commerce and tooling. It surfaces capabilities across UCP, ACP, AP2, TAP, MCP, A2A, x402, MPP and llms.txt, offering a searchable matrix of what machines can do at any URL. The site also hosts an OpenAPI spec describing its API endpoints and includes pricing, documentation and a developer portal.
layout: provider
modified: '2026-11-28'
name: Vokko
nav: Providers
network: true
overview: 'Vokko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Api Keys API, Hosts API, Paid API, and 1 more. Tagged areas include Company, Agents, Commerce, Multi-Protocol, and Index.


  The Vokko catalog on APIs.io includes 1 Spectral governance ruleset.


  Vokko''s developer surface includes API reference, pricing, and 13 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Vokko API Rules
  rule_count: 36
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 2
  slug: vokko-eu-rules
score:
  band: emerging
  composite: 22.7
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
    base: 24.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 45.0
    developer_ergonomics: 3.5
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
  name: Vokko Domain Security
  slug: vokko-eu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vokko-eu
tags:
- Company
- Agents
- Commerce
- Multi-Protocol
- Index
website: https://vokko.eu/
---
