---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Openbenchmarks Agentic Access
  operation_count: 2
  slug: openbenchmarks-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://openbenchmarks.com
  baseurl_source: declared
  description: Read-only endpoints exposing benchmark data. Identical to what the website renders.
  name: Openbenchmarks Benchmarks API
  slug: openbenchmarks-benchmarks-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/openbenchmarks/llms/openbenchmarks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openbenchmarks-llms.txt
- group: agent
  href: https://artifacts.apis.io/openbenchmarks/agentic-access/openbenchmarks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openbenchmarks-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openbenchmarks/plans/openbenchmarks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openbenchmarks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openbenchmarks/rules/openbenchmarks-rules.yml
  title: ''
  type: Spectral
  url: rules/openbenchmarks-rules.yml
- group: design
  href: https://artifacts.apis.io/openbenchmarks/json-ld/openbenchmarks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openbenchmarks-context.jsonld
- group: design
  href: https://artifacts.apis.io/openbenchmarks/vocabulary/openbenchmarks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openbenchmarks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openbenchmarks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openbenchmarks/data-model/openbenchmarks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openbenchmarks-data-model.yml
- group: design
  href: https://artifacts.apis.io/openbenchmarks/conventions/openbenchmarks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openbenchmarks-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://openbenchmarks.com/legal/terms
- group: design
  href: https://artifacts.apis.io/openbenchmarks/errors/openbenchmarks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openbenchmarks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openbenchmarks/conformance/openbenchmarks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openbenchmarks-conformance.yml
- group: other
  href: https://artifacts.apis.io/openbenchmarks/a2a/openbenchmarks-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openbenchmarks-a2a.yml
- group: auth
  href: https://artifacts.apis.io/openbenchmarks/well-known/openbenchmarks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openbenchmarks-security.txt
- group: agent
  href: https://artifacts.apis.io/openbenchmarks/well-known/openbenchmarks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openbenchmarks-well-known.yml
- group: other
  href: https://artifacts.apis.io/openbenchmarks/hosts/openbenchmarks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openbenchmarks-hosts.yml
- group: other
  href: https://artifacts.apis.io/openbenchmarks/vendors/openbenchmarks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openbenchmarks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openbenchmarks/security/openbenchmarks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openbenchmarks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openbenchmarks/security/openbenchmarks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbenchmarks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openbenchmarks.com
- group: docs
  title: ''
  type: Documentation
  url: https://openbenchmarks.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://openbenchmarks.com/pricing.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openbenchmarks-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openbenchmarks.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openbenchmarks.com/legal/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://openbenchmarks.com/openapi.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://openbenchmarks.com/legal/privacy
created: '2026-12-23'
description: Openbenchmarks is an independent, open benchmark hub backed by Y Combinator that measures AI agent tooling providers (company lookalike and enrichment APIs, web search, inference, document processing, voice agent latency, text-to-speech and speech-to-text) against curated ground-truth datasets, publishing accuracy, answer rate and cost per correct result with public methodology. It serves the same data its website renders through a free, unauthenticated, read-only JSON API licensed CC-BY-4.0.
image: https://openbenchmarks.com/icon.png
json_schemas:
- name: BenchmarkIndex
  property_count: 4
  slug: openbenchmarks-benchmark-index
- name: Benchmark
  property_count: 11
  slug: openbenchmarks-benchmark
jsonld:
- class_count: 8
  name: Openbenchmarks Context
  property_count: 49
  slug: openbenchmarks-context
layout: provider
modified: '2026-12-23'
name: Openbenchmarks
nav: Providers
network: true
overview: 'Openbenchmarks publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Benchmarks API. Tagged areas include Company, Benchmarks, AI Agents, Open Data, and Developer Tools.


  The Openbenchmarks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Openbenchmarks'' developer surface includes documentation, pricing, API reference, and 24 more developer resources.'
plans:
- name: Openbenchmarks Plans Pricing
  plan_count: 1
  slug: openbenchmarks-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Openbenchmarks Rate Limits
  slug: openbenchmarks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Openbenchmarks API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: openbenchmarks-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 13.3
      score: 30.2
      weight: 0.15
    base: 44.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 18.0
    discoverability: 83.9
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Openbenchmarks Domain Security
  slug: openbenchmarks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Openbenchmarks Vulnerability Disclosure
  slug: openbenchmarks-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-benchmark
  slug: openbenchmarks-get-benchmark
  url: https://artifacts.apis.io/openbenchmarks/skills/openbenchmarks-get-benchmark.md
- name: list-benchmarks
  slug: openbenchmarks-list-benchmarks
  url: https://artifacts.apis.io/openbenchmarks/skills/openbenchmarks-list-benchmarks.md
slug: openbenchmarks
tags:
- Company
- Benchmarks
- AI Agents
- Open Data
- Developer Tools
- Evaluation
- Search
website: https://openbenchmarks.com
---
