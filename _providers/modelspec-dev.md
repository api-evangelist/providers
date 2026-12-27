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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: modelspec-dev Agentic Access
  operation_count: 23
  slug: modelspec-dev-agentic-access
  summary_line: 23 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Auth Check API from modelspec-dev — 1 operation(s) for auth check.
  name: modelspec-dev Auth Check API
  slug: modelspec-dev-auth-check-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Billing API from modelspec-dev — 4 operation(s) for billing.
  name: modelspec-dev Billing API
  slug: modelspec-dev-billing-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Compare API from modelspec-dev — 1 operation(s) for compare.
  name: modelspec-dev Compare API
  slug: modelspec-dev-compare-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Compare Models API from modelspec-dev — 1 operation(s) for compare models.
  name: modelspec-dev Compare Models API
  slug: modelspec-dev-compare-models-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Credits API from modelspec-dev — 1 operation(s) for credits.
  name: modelspec-dev Credits API
  slug: modelspec-dev-credits-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Decide API from modelspec-dev — 1 operation(s) for decide.
  name: modelspec-dev Decide API
  slug: modelspec-dev-decide-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Feedback API from modelspec-dev — 1 operation(s) for feedback.
  name: modelspec-dev Feedback API
  slug: modelspec-dev-feedback-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Hardware Fit API from modelspec-dev — 1 operation(s) for hardware fit.
  name: modelspec-dev Hardware Fit API
  slug: modelspec-dev-hardware-fit-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Health API from modelspec-dev — 1 operation(s) for health.
  name: modelspec-dev Health API
  slug: modelspec-dev-health-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Human Status API from modelspec-dev — 1 operation(s) for human status.
  name: modelspec-dev Human Status API
  slug: modelspec-dev-human-status-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Policy Check API from modelspec-dev — 1 operation(s) for policy check.
  name: modelspec-dev Policy Check API
  slug: modelspec-dev-policy-check-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Rank API from modelspec-dev — 1 operation(s) for rank.
  name: modelspec-dev Rank API
  slug: modelspec-dev-rank-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Signals API from modelspec-dev — 4 operation(s) for signals.
  name: modelspec-dev Signals API
  slug: modelspec-dev-signals-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Visit Token API from modelspec-dev — 1 operation(s) for visit token.
  name: modelspec-dev Visit Token API
  slug: modelspec-dev-visit-token-api
- baseURL: https://api.modelspec.dev
  baseurl_source: declared
  description: The Vocabulary API from modelspec-dev — 1 operation(s) for vocabulary.
  name: modelspec-dev Vocabulary API
  slug: modelspec-dev-vocabulary-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/modelspec-dev/capabilities/modelspec-dev-capability-edges.yml
  title: modelspec-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/modelspec-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/modelspec-dev/agentic-access/modelspec-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modelspec-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/modelspec-dev/plans/modelspec-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modelspec-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/modelspec-dev/rules/modelspec-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/modelspec-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/modelspec-dev/json-ld/modelspec-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modelspec-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/modelspec-dev/vocabulary/modelspec-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modelspec-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/modelspec-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modelspec-dev/data-model/modelspec-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modelspec-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/modelspec-dev/errors/modelspec-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modelspec-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modelspec-dev/conformance/modelspec-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modelspec-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modelspec-dev/llms/modelspec-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelspec-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/modelspec-dev/well-known/modelspec-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modelspec-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/modelspec-dev/hosts/modelspec-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modelspec-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/modelspec-dev/vendors/modelspec-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modelspec-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/modelspec-dev/packages/modelspec-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/modelspec-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/modelspec-dev/packages/modelspec-dev-packages.yml
  title: ''
  type: Packages
  url: packages/modelspec-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modelspec.dev/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modelspec.dev/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://modelspec.dev/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://modelspec.dev/guides/
- group: auth
  href: https://artifacts.apis.io/modelspec-dev/authentication/modelspec-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modelspec-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modelspec-dev/security/modelspec-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelspec-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modelspec.dev/
created: '2026-11-19'
description: 'modelspec-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://modelspec.dev/og-card-landing.png
json_schemas:
- name: DecisionBoundedDecision
  property_count: 33
  slug: modelspec-dev-decision-bounded-decision
- name: DecisionResponse
  property_count: 34
  slug: modelspec-dev-decision-response
- name: PolicyCheckRequest
  property_count: 7
  slug: modelspec-dev-policy-check-request
- name: PolicyCheckResponse
  property_count: 11
  slug: modelspec-dev-policy-check-response
- name: RankRequest
  property_count: 4
  slug: modelspec-dev-rank-request
- name: RankResponse
  property_count: 17
  slug: modelspec-dev-rank-response
jsonld:
- class_count: 120
  name: Modelspec Dev Context
  property_count: 325
  slug: modelspec-dev-context
layout: provider
modified: '2026-11-19'
name: modelspec-dev
nav: Providers
network: true
overview: 'modelspec-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Auth Check API, Billing API, Compare API, and 12 more. Tagged areas include AI Model Selection and Cost Analysis.


  The modelspec-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  modelspec-dev''s developer surface includes pricing, documentation, authentication, and 20 more developer resources.'
plans:
- name: modelspec-dev Plans Pricing
  plan_count: 3
  slug: modelspec-dev-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: modelspec-dev API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 8
  slug: modelspec-dev-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: modelspec-dev Authentication
  slug: modelspec-dev-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: modelspec-dev Domain Security
  slug: modelspec-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: modelspec-dev-decide-model-fit
  slug: modelspec-dev-decide-model-fit
  url: https://artifacts.apis.io/modelspec-dev/skills/modelspec-dev-decide-model-fit.md
- name: modelspec-dev-modelspec
  slug: modelspec-dev-modelspec
  url: https://artifacts.apis.io/modelspec-dev/skills/modelspec-dev-modelspec.md
slug: modelspec-dev
tags:
- AI Model Selection
- Cost Analysis
website: https://modelspec.dev/
---
