---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: MIDAX402 Agentic Access
  operation_count: 38
  slug: midax402-com-agentic-access
  summary_line: 38 operations · 16 acting
api_count: 1
apis:
- baseURL: https://midax402.com
  baseurl_source: declared
  description: The Badge API from MIDAX402 — 1 operation(s) for badge.
  name: MIDAX402 Badge API
  slug: midax402-com-badge-api
- baseURL: https://midax402.com
  baseurl_source: declared
  description: The Midas Ops API from MIDAX402 — 21 operation(s) for midas ops.
  name: MIDAX402 Midas Ops API
  slug: midax402-com-midas-ops-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/midax402-com/agentic-access/midax402-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/midax402-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/midax402-com/rules/midax402-com-rules.yml
  title: ''
  type: Spectral
  url: rules/midax402-com-rules.yml
- group: design
  href: https://artifacts.apis.io/midax402-com/json-ld/midax402-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/midax402-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/midax402-com/vocabulary/midax402-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/midax402-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/midax402-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/midax402-com/data-model/midax402-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/midax402-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/midax402-com/errors/midax402-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/midax402-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/midax402-com/conformance/midax402-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/midax402-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/midax402-com/llms/midax402-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/midax402-com-llms.txt
- group: other
  href: https://artifacts.apis.io/midax402-com/a2a/midax402-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/midax402-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/midax402-com/hosts/midax402-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/midax402-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/midax402-com/vendors/midax402-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/midax402-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://midax402.com/docs
- group: auth
  href: https://artifacts.apis.io/midax402-com/authentication/midax402-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/midax402-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/midax402-com/security/midax402-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midax402-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midax402.com/
- group: docs
  title: ''
  type: APIReference
  url: https://midax402.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://midax402.com/midas-ops/basic
created: '2026-11-18'
description: MIDAX402 provides independent verification for x402 services, probing endpoints against the x402 specification and delivering signed, verifiable verdicts without requiring user interaction. It offers pay‑per‑query intelligence across Base, Algorand, and Solana mainnets, with tiered pricing for basic checks, market briefs, and premium attestations. The service emphasizes non‑personalized analysis and does not constitute financial advice.
json_schemas:
- name: AnchorResponse
  property_count: 8
  slug: midax402-com-anchor-response
- name: ContactMapResponse
  property_count: 9
  slug: midax402-com-contact-map-response
- name: DiscoveryResponse
  property_count: 8
  slug: midax402-com-discovery-response
- name: MetricsResponse
  property_count: 11
  slug: midax402-com-metrics-response
- name: TierQuery
  property_count: 1
  slug: midax402-com-tier-query
jsonld:
- class_count: 7
  name: Midax402 Com Context
  property_count: 39
  slug: midax402-com-context
layout: provider
modified: '2026-11-18'
name: MIDAX402
nav: Providers
network: true
overview: 'MIDAX402 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Badge API and Midas Ops API. Tagged areas include Verification, x402, and Data Intelligence.


  The MIDAX402 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MIDAX402''s developer surface includes documentation, authentication, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: MIDAX402 API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 6
  slug: midax402-com-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 35.5
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MIDAX402 Authentication
  slug: midax402-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MIDAX402 Domain Security
  slug: midax402-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: midax402-com-basic-analysis
  slug: midax402-com-basic-analysis
  url: https://artifacts.apis.io/midax402-com/skills/midax402-com-basic-analysis.md
slug: midax402-com
tags:
- Verification
- x402
- Data Intelligence
website: https://midax402.com/
---
