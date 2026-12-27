---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: RoRo Quantum Agentic Access
  operation_count: 10
  slug: roroquantum-com-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.roroquantum.com
  baseurl_source: declared
  description: The fleet available to your account, and what each machine can do.
  name: RoRo Quantum Machines API
  slug: roroquantum-com-machines-api
- baseURL: https://api.roroquantum.com
  baseurl_source: declared
  description: Submit, price, watch, cancel and refund circuit runs.
  name: RoRo Quantum Runs API
  slug: roroquantum-com-runs-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/roroquantum-com/agentic-access/roroquantum-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roroquantum-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roroquantum-com/plans/roroquantum-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roroquantum-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roroquantum-com/rules/roroquantum-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roroquantum-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roroquantum-com/json-ld/roroquantum-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roroquantum-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roroquantum-com/vocabulary/roroquantum-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roroquantum-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roroquantum-com/data-model/roroquantum-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roroquantum-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/roroquantum-com/security/roroquantum-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/roroquantum-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roroquantum-com/authentication/roroquantum-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roroquantum-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/roroquantum-com/errors/roroquantum-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roroquantum-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roroquantum-com/conformance/roroquantum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roroquantum-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roroquantum-com/llms/roroquantum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roroquantum-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/roroquantum-com/well-known/roroquantum-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roroquantum-com-security.txt
- group: agent
  href: https://artifacts.apis.io/roroquantum-com/well-known/roroquantum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roroquantum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/roroquantum-com/hosts/roroquantum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roroquantum-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://roroquantum.com/docs/lab/getting-started
- group: auth
  href: https://artifacts.apis.io/roroquantum-com/security/roroquantum-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roroquantum-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roroquantum-com/security/roroquantum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roroquantum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roroquantum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roroquantum.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://roroquantum.com/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://roroquantum.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roroquantum.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roroquantum.com/legal/privacy/
created: '2026-11-23'
description: RoRo Quantum provides a platform for learning and running quantum computing experiments. It offers an online academy with lessons, labs, and exams, as well as a REST API and Python client for programmatic access to quantum simulators and real hardware. The service targets individual learners, universities, and enterprises, offering on‑premise quantum computers, per‑shot pricing, and support for building quantum circuits in the browser or code. RoRo Quantum aims to democratize quantum computing education and enable practical quantum workloads for research and development.
image: https://roroquantum.com/og.png
json_schemas:
- name: BatchRunResponse
  property_count: 4
  slug: roroquantum-com-batch-run-response
- name: MachineProperties
  property_count: 24
  slug: roroquantum-com-machine-properties
- name: Machine
  property_count: 25
  slug: roroquantum-com-machine
- name: Quote
  property_count: 21
  slug: roroquantum-com-quote
- name: RunRequest
  property_count: 6
  slug: roroquantum-com-run-request
- name: Run
  property_count: 23
  slug: roroquantum-com-run
jsonld:
- class_count: 20
  name: Roroquantum Com Context
  property_count: 124
  slug: roroquantum-com-context
layout: provider
modified: '2026-11-23'
name: RoRo Quantum
nav: Providers
network: true
overview: 'RoRo Quantum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Machines API and Runs API. Tagged areas include Quantum Computing, Universities, Developers, on‑prem hardware, and Labs.


  The RoRo Quantum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RoRo Quantum''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: RoRo Quantum Plans Pricing
  plan_count: 4
  slug: roroquantum-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: RoRo Quantum API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 3
  slug: roroquantum-com-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.4
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RoRo Quantum Authentication
  slug: roroquantum-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RoRo Quantum Domain Security
  slug: roroquantum-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RoRo Quantum Vulnerability Disclosure
  slug: roroquantum-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roroquantum-com
tags:
- Quantum Computing
- Universities
- Developers
- on‑prem hardware
- Labs
website: https://roroquantum.com/
---
