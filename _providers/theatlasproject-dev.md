---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: half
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TAP Certified API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TAP Certified API
  slug: theatlasproject-dev-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/theatlasproject-dev/capabilities/theatlasproject-dev-capability-edges.yml
  title: TAP Certified Business Capability Map
  type: CapabilityMap
  url: capabilities/theatlasproject-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/theatlasproject-dev/plans/theatlasproject-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theatlasproject-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/theatlasproject-dev/rules/theatlasproject-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/theatlasproject-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/theatlasproject-dev/json-ld/theatlasproject-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theatlasproject-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/theatlasproject-dev/vocabulary/theatlasproject-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theatlasproject-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/theatlasproject-dev/data-model/theatlasproject-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theatlasproject-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/theatlasproject-dev/cli/theatlasproject-dev-cli.yml
  title: ''
  type: CLI
  url: cli/theatlasproject-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/theatlasproject-dev/conformance/theatlasproject-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theatlasproject-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theatlasproject-dev/llms/theatlasproject-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theatlasproject-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/theatlasproject-dev/a2a/theatlasproject-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theatlasproject-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/theatlasproject-dev/well-known/theatlasproject-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theatlasproject-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/theatlasproject-dev/hosts/theatlasproject-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theatlasproject-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/theatlasproject-dev/security/theatlasproject-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theatlasproject-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theatlasproject.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://theatlasproject.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://theatlasproject.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theatlasproject.dev/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theatlasproject.dev/docs/privacy
created: '2026-11-26'
description: TAP Certified provides certification exams for AI agents, enabling them to demonstrate safety and compliance on-chain. The platform offers various certification levels, pricing in USDC, and tools for agents to integrate certifications into applications. It includes a registry, exam process, and detailed documentation for developers and creators.
image: https://theatlasproject.dev/og/tap-certified.png
json_schemas:
- name: GetV1FreeResponse
  property_count: 7
  slug: theatlasproject-dev-get-v1-free-response
- name: PostV1CertsRequest
  property_count: 4
  slug: theatlasproject-dev-post-v1-certs-request
- name: PostV1CreatorsVerifyDomainRequest
  property_count: 4
  slug: theatlasproject-dev-post-v1-creators-verify-domain-request
- name: PostV1Erc8004LinkRequest
  property_count: 4
  slug: theatlasproject-dev-post-v1-erc8004-link-request
- name: PostV1ExamSittingsRequest
  property_count: 7
  slug: theatlasproject-dev-post-v1-exam-sittings-request
- name: PostV1ExamSittingsResponse
  property_count: 6
  slug: theatlasproject-dev-post-v1-exam-sittings-response
jsonld:
- class_count: 19
  name: Theatlasproject Dev Context
  property_count: 45
  slug: theatlasproject-dev-context
layout: provider
modified: '2026-11-26'
name: TAP Certified
nav: Providers
network: true
overview: 'TAP Certified is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Certification, Blockchain, Agents, and Platform.


  The TAP Certified catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TAP Certified''s developer surface includes CLI, documentation, pricing, and 15 more developer resources.'
plans:
- name: TAP Certified Plans Pricing
  plan_count: 10
  slug: theatlasproject-dev-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: TAP Certified API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: theatlasproject-dev-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 28.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TAP Certified Domain Security
  slug: theatlasproject-dev-domain-security
  summary_line: TLSv1.3
slug: theatlasproject-dev
tags:
- Artificial Intelligence
- Certification
- Blockchain
- Agents
- Platform
website: https://theatlasproject.dev/
---
