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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nanotoll Agentic Access
  operation_count: 7
  slug: nanotoll-dev-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.nanotoll.dev
  baseurl_source: declared
  description: The account API from Nanotoll — 5 operation(s) for account.
  name: Nanotoll Account API
  slug: nanotoll-dev-account-api
- baseURL: https://api.nanotoll.dev
  baseurl_source: declared
  description: The operational API from Nanotoll — 2 operation(s) for operational.
  name: Nanotoll Operational API
  slug: nanotoll-dev-operational-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/nanotoll-dev/overlays/nanotoll-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nanotoll-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nanotoll-dev/agentic-access/nanotoll-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nanotoll-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nanotoll-dev/plans/nanotoll-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nanotoll-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nanotoll-dev/rules/nanotoll-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/nanotoll-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/nanotoll-dev/json-ld/nanotoll-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nanotoll-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/nanotoll-dev/vocabulary/nanotoll-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nanotoll-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nanotoll-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nanotoll-dev/data-model/nanotoll-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nanotoll-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nanotoll-dev/authentication/nanotoll-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nanotoll-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/nanotoll-dev/errors/nanotoll-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nanotoll-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nanotoll-dev/conformance/nanotoll-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanotoll-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nanotoll-dev/llms/nanotoll-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanotoll-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/nanotoll-dev/a2a/nanotoll-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nanotoll-dev-a2a.yml
- group: other
  href: https://artifacts.apis.io/nanotoll-dev/hosts/nanotoll-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanotoll-dev-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nanotoll.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://nanotoll.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/nanotoll-dev/security/nanotoll-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanotoll-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanotoll.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://nanotoll.dev/docs/
- group: company
  title: ''
  type: Blog
  url: https://nanotoll.dev/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanotoll.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanotoll.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nanotoll.dev/docs/getting-started/billing/
created: '2026-11-19'
description: Nanotoll provides per-call context compression for LLM agents, billed per call. It offers three squeeze modes—deterministic, extractive, and verified—each returning a signed receipt with input/output hashes and compression metrics. Users prepay USDC on Base, with fixed pricing per mode, and can obtain trial credits without signup. The service emphasizes no subscriptions, no token metering, and transparent pricing, targeting developers needing efficient LLM prompt handling.
json_schemas:
- name: AccountResponse
  property_count: 12
  slug: nanotoll-dev-account-response
- name: BalanceResponse
  property_count: 4
  slug: nanotoll-dev-balance-response
- name: FreeKeyResponse
  property_count: 7
  slug: nanotoll-dev-free-key-response
- name: PaymentsResponse
  property_count: 2
  slug: nanotoll-dev-payments-response
- name: ReadinessResponse
  property_count: 1
  slug: nanotoll-dev-readiness-response
- name: RegisterResponse
  property_count: 8
  slug: nanotoll-dev-register-response
jsonld:
- class_count: 9
  name: Nanotoll Dev Context
  property_count: 25
  slug: nanotoll-dev-context
layout: provider
modified: '2026-11-19'
name: Nanotoll
nav: Providers
network: true
overview: 'Nanotoll publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Operational API. Tagged areas include LLM, Compression, USDC, and Base.


  The Nanotoll catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nanotoll''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Nanotoll Plans Pricing
  plan_count: 2
  slug: nanotoll-dev-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Nanotoll API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: nanotoll-dev-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 41.2
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nanotoll Authentication
  slug: nanotoll-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nanotoll Domain Security
  slug: nanotoll-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanotoll-dev
tags:
- LLM
- Compression
- USDC
- Base
website: https://nanotoll.dev/
---
