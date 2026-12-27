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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: 402 Oracle Agentic Access
  operation_count: 5
  slug: 402oracle-com-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- baseURL: https://402oracle.com
  baseurl_source: declared
  description: The Verify API from 402 Oracle — 5 operation(s) for verify.
  name: 402 Oracle Verify API
  slug: 402oracle-com-verify-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/402oracle-com/capabilities/402oracle-com-capability-edges.yml
  title: 402 Oracle Business Capability Map
  type: CapabilityMap
  url: capabilities/402oracle-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/402oracle-com/agentic-access/402oracle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/402oracle-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/402oracle-com/rules/402oracle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/402oracle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/402oracle-com/json-ld/402oracle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/402oracle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/402oracle-com/vocabulary/402oracle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/402oracle-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/402oracle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/402oracle-com/data-model/402oracle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/402oracle-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/402oracle-com/errors/402oracle-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/402oracle-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/402oracle-com/conformance/402oracle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/402oracle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/402oracle-com/llms/402oracle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/402oracle-com-llms.txt
- group: other
  href: https://artifacts.apis.io/402oracle-com/hosts/402oracle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/402oracle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/402oracle-com/vendors/402oracle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/402oracle-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/402oracle-com/security/402oracle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/402oracle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://402oracle.com/
created: '2026-10-31'
description: 402 Oracle provides independent, cryptographically signed attestations that AI agents can cite before taking actions. It offers verification of business legitimacy, domain authenticity, price accuracy, and URL liveliness, with pay-per-call pricing in USDC on multiple blockchains (Base, Polygon, Arbitrum). The service delivers verifiable trust scores and evidence URLs, supporting bulk verification for vendor screening and fraud prevention, all without requiring accounts or API keys.
json_schemas:
- name: SignedAttestation
  property_count: 2
  slug: 402oracle-com-signed-attestation
jsonld:
- class_count: 3
  name: 402Oracle Com Context
  property_count: 7
  slug: 402oracle-com-context
layout: provider
modified: '2026-10-31'
name: 402 Oracle
nav: Providers
network: true
overview: '402 Oracle publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Verify API. Tagged areas include Verification, Blockchain, Artificial Intelligence, Trust, and Finance.


  The 402 Oracle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: 402 Oracle API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: 402oracle-com-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 6.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/402oracle-com/402oracle-com-2026-12-08T090622.png
security:
- kind: domain-security
  name: 402 Oracle Domain Security
  slug: 402oracle-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 402oracle-com
tags:
- Verification
- Blockchain
- Artificial Intelligence
- Trust
- Finance
website: https://402oracle.com/
---
