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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: gridzen-ai Agentic Access
  operation_count: 3
  slug: gridzen-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://gridzen.ai/developers/api/
  baseurl_source: declared
  description: The health API from gridzen-ai — 1 operation(s) for health.
  name: gridzen-ai Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the GridZen service up and responding?
  phrasing_ops: 1
  slug: gridzen-ai-health-api
- baseURL: https://gridzen.ai/developers/api/
  baseurl_source: declared
  description: The trust-decisions API from gridzen-ai — 2 operation(s) for trust-decisions.
  name: gridzen-ai Trust Decisions API
  phrasing_intents:
  - id: decide_api_v1_decisions__event__post
    intent: Evaluate onboarding, payout or account-change risk
    question: How do I decide whether a new account or payout is high risk?
  - id: get_trace_api_v1_decisions_traces__trace_id__get
    intent: Read a development decision trace
    question: Can I read a decision trace to debug a risk evaluation?
  phrasing_ops: 2
  slug: gridzen-ai-trust-decisions-api
artifact_total: 13
asyncapis:
- description: ''
  name: Gridzen Ai Webhooks
  slug: gridzen-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/gridzen-ai/agentic-access/gridzen-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gridzen-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gridzen-ai/plans/gridzen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridzen-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gridzen-ai/rules/gridzen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gridzen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gridzen-ai/json-ld/gridzen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gridzen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gridzen-ai/vocabulary/gridzen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gridzen-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gridzen-ai/asyncapi/gridzen-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gridzen-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gridzen-ai/data-model/gridzen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gridzen-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/gridzen-ai/cli/gridzen-ai-cli.yml
  title: ''
  type: CLI
  url: cli/gridzen-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/gridzen-ai/authentication/gridzen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridzen-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/gridzen-ai/errors/gridzen-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gridzen-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gridzen-ai/conformance/gridzen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridzen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gridzen-ai/llms/gridzen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridzen-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gridzen-ai/well-known/gridzen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gridzen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gridzen-ai/hosts/gridzen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridzen-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://gridzen.ai/security/
- group: start
  title: ''
  type: Sandbox
  url: https://gridzen.ai/console/?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridzen.ai/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://gridzen.ai/developers/quickstart.html
- group: docs
  title: ''
  type: APIReference
  url: https://gridzen.ai/developers/?lang=en
- group: auth
  href: https://artifacts.apis.io/gridzen-ai/security/gridzen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridzen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridzen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://gridzen.ai/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://gridzen.ai/pricing/
- group: other
  href: https://artifacts.apis.io/gridzen-ai/privacy/gridzen-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridzen-ai-privacy-policy.yml
created: '2026-10-30'
description: GridZen AI is an emerging artificial intelligence platform focused on providing advanced grid optimization solutions for renewable energy management. The company leverages machine learning to predict energy demand, balance supply across distributed resources, and enhance grid stability for utilities and large-scale energy producers. Their services include real-time analytics, forecasting tools, and integration APIs that enable seamless data exchange between grid operators and AI-driven optimization engines. GridZen AI aims to accelerate the transition to sustainable energy by improving efficiency and reducing operational costs.
finops:
- has_sources: true
  method: derived
  name: gridzen-ai Finops
  primary_unit: ''
  service_category: ''
  slug: gridzen-ai-finops
  template: true
image: https://gridzen.ai/assets/og/og-default.png
json_schemas:
- name: DecisionRequest
  property_count: 4
  slug: gridzen-ai-decision-request
- name: DecisionResponse
  property_count: 9
  slug: gridzen-ai-decision-response
- name: DecisionTrace
  property_count: 9
  slug: gridzen-ai-decision-trace
jsonld:
- class_count: 10
  name: Gridzen Ai Context
  property_count: 36
  slug: gridzen-ai-context
layout: provider
modified: '2026-10-30'
name: gridzen-ai
nav: Providers
network: true
overview: 'gridzen-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and Trust Decisions API. Tagged areas include Company, Artificial Intelligence, Energy, Grid, and Optimization.


  The gridzen-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  gridzen-ai''s developer surface includes CLI, authentication, sandbox, getting-started guide, API reference, documentation, pricing, and 17 more developer resources.'
plans:
- name: gridzen-ai Plans Pricing
  plan_count: 8
  slug: gridzen-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: gridzen-ai API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: gridzen-ai-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 13.2
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.93
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gridzen-ai/gridzen-ai-2026-11-03T133056.png
security:
- kind: authentication
  name: gridzen-ai Authentication
  slug: gridzen-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: gridzen-ai Domain Security
  slug: gridzen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridzen-ai
tags:
- Company
- Artificial Intelligence
- Energy
- Grid
- Optimization
website: https://gridzen.ai/
---
