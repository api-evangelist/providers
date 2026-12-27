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
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Q-EaaS Agentic Access
  operation_count: 14
  slug: qeaas-eu-agentic-access
  summary_line: 14 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.qeaas.eu
  baseurl_source: declared
  description: Admin-token operational endpoints.
  name: Q-EaaS Admin API
  slug: qeaas-eu-admin-api
- baseURL: https://api.qeaas.eu
  baseurl_source: declared
  description: API-key endpoints for developers + agent discovery.
  name: Q-EaaS Developer API
  slug: qeaas-eu-developer-api
- baseURL: https://api.qeaas.eu
  baseurl_source: declared
  description: QRNG-seeded ML-KEM-768 (post-quantum) key material.
  name: Q-EaaS Kem API
  slug: qeaas-eu-kem-api
- baseURL: https://api.qeaas.eu
  baseurl_source: declared
  description: Anonymous, rate-limited endpoints (no key).
  name: Q-EaaS Public API
  slug: qeaas-eu-public-api
- baseURL: https://api.qeaas.eu
  baseurl_source: declared
  description: Provenance receipts and offline verification.
  name: Q-EaaS Verify API
  slug: qeaas-eu-verify-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/qeaas-eu/capabilities/qeaas-eu-capability-edges.yml
  title: Q-EaaS Business Capability Map
  type: CapabilityMap
  url: capabilities/qeaas-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qeaas-eu/agentic-access/qeaas-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qeaas-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qeaas-eu/rules/qeaas-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/qeaas-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/qeaas-eu/json-ld/qeaas-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qeaas-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/qeaas-eu/vocabulary/qeaas-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qeaas-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qeaas-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qeaas-eu/data-model/qeaas-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qeaas-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/qeaas-eu/errors/qeaas-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qeaas-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qeaas-eu/conformance/qeaas-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qeaas-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qeaas-eu/llms/qeaas-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qeaas-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/qeaas-eu/well-known/qeaas-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qeaas-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/qeaas-eu/hosts/qeaas-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qeaas-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/qeaas-eu/vendors/qeaas-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qeaas-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qeaas-eu/authentication/qeaas-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qeaas-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qeaas-eu/security/qeaas-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qeaas-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qeaas.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://api.qeaas.eu/openapi.json
- group: other
  title: ''
  type: AgentCard
  url: https://api.qeaas.eu/.well-known/agent.json
- group: start
  title: ''
  type: GettingStarted
  url: https://qeaas.eu/dice
- group: commercial
  title: ''
  type: Pricing
  url: https://qeaas.eu/
created: '2026-11-22'
description: Q-EaaS (Quantum Entropy as a Service) provides a free API delivering high-quality random numbers generated from a quantum random number generator. It offers anonymous rate‑limited endpoints for random bytes and dice rolls, as well as developer‑keyed endpoints for cryptographic seeds, post‑quantum ML‑KEM keypair generation, and receipt‑verified provenance. The service runs on real quantum hardware (IBM Quantum / Amazon Braket) and uses a standards‑based DRBG to securely expand entropy.
json_schemas:
- name: DiceResponse
  property_count: 6
  slug: qeaas-eu-dice-response
- name: HealthResponse
  property_count: 5
  slug: qeaas-eu-health-response
- name: KemEncapsulateResponse
  property_count: 10
  slug: qeaas-eu-kem-encapsulate-response
- name: KemKeypairResponse
  property_count: 9
  slug: qeaas-eu-kem-keypair-response
- name: V1RandomBytesResponse
  property_count: 6
  slug: qeaas-eu-v1-random-bytes-response
- name: VerifyResponse
  property_count: 4
  slug: qeaas-eu-verify-response
jsonld:
- class_count: 21
  name: Qeaas Eu Context
  property_count: 45
  slug: qeaas-eu-context
layout: provider
modified: '2026-11-22'
name: Q-EaaS
nav: Providers
network: true
overview: 'Q-EaaS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Admin API, Developer API, Kem API, and 2 more. Tagged areas include Quantum, Entropy, Randomness, QRNG, and Cryptography.


  The Q-EaaS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Q-EaaS''s developer surface includes authentication, API reference, getting-started guide, pricing, and 16 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Q-EaaS API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: qeaas-eu-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 32.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Q-EaaS Authentication
  slug: qeaas-eu-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Q-EaaS Domain Security
  slug: qeaas-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: qeaas-eu-kem-encapsulate
  slug: qeaas-eu-kem-encapsulate
  url: https://artifacts.apis.io/qeaas-eu/skills/qeaas-eu-kem-encapsulate.md
- name: qeaas-eu-verify-receipt
  slug: qeaas-eu-verify-receipt
  url: https://artifacts.apis.io/qeaas-eu/skills/qeaas-eu-verify-receipt.md
slug: qeaas-eu
tags:
- Quantum
- Entropy
- Randomness
- QRNG
- Cryptography
website: https://qeaas.eu/
---
