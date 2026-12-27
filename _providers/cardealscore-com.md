---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: DealScore Agentic Access
  operation_count: 5
  slug: cardealscore-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://cardealscore.com
  baseurl_source: declared
  description: The Explain API from DealScore — 1 operation(s) for explain.
  name: DealScore Explain API
  slug: cardealscore-com-explain-api
- baseURL: https://cardealscore.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from DealScore — 1 operation(s) for health.
  name: DealScore Health API
  slug: cardealscore-com-health-api
- baseURL: https://cardealscore.com
  baseurl_source: declared
  description: The Quote Check API from DealScore — 1 operation(s) for quote check.
  name: DealScore Quote Check API
  slug: cardealscore-com-quote-check-api
- baseURL: https://cardealscore.com
  baseurl_source: declared
  description: The Score API from DealScore — 1 operation(s) for score.
  name: DealScore Score API
  slug: cardealscore-com-score-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/cardealscore-com/agentic-access/cardealscore-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardealscore-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cardealscore-com/plans/cardealscore-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardealscore-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cardealscore-com/rules/cardealscore-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cardealscore-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cardealscore-com/json-ld/cardealscore-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardealscore-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardealscore-com/vocabulary/cardealscore-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardealscore-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cardealscore-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cardealscore-com/data-model/cardealscore-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardealscore-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cardealscore-com/authentication/cardealscore-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardealscore-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cardealscore-com/errors/cardealscore-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardealscore-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardealscore-com/conformance/cardealscore-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardealscore-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardealscore-com/llms/cardealscore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardealscore-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cardealscore-com/well-known/cardealscore-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardealscore-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardealscore-com/hosts/cardealscore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardealscore-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardealscore-com/vendors/cardealscore-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardealscore-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://cardealscore.com/login
- group: auth
  href: https://artifacts.apis.io/cardealscore-com/security/cardealscore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardealscore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardealscore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cardealscore.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://cardealscore.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://cardealscore.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardealscore.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardealscore.com/privacy
- group: commercial
  href: https://artifacts.apis.io/cardealscore-com/terms/cardealscore-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardealscore-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardealscore-com/privacy/cardealscore-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardealscore-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardealscore-com/eligibility/cardealscore-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardealscore-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardealscore-com/ai-preferences/cardealscore-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardealscore-com-ai-preferences.yml
created: '2026-11-03'
description: DealScore provides a used‑car price checking MCP tool for AI agents. It grades an asking price against live dealer listings, returning a score from 0 to 100 and a price band. The service is operated by DealScore and offers a REST API for scoring deals, with documentation, pricing, and integration guides for popular AI coding assistants.
image: https://cardealscore.com/opengraph-image.jpg?opengraph-image.0-_4hdth94do2.jpg
json_schemas:
- name: QuoteReport
  property_count: 5
  slug: cardealscore-com-quote-report
jsonld:
- class_count: 9
  name: Cardealscore Com Context
  property_count: 13
  slug: cardealscore-com-context
layout: provider
modified: '2026-11-03'
name: DealScore
nav: Providers
network: true
overview: 'DealScore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Explain API, Health API, Quote Check API, and 1 more. Tagged areas include Company, Used Car, Artificial Intelligence, Pricing, and MCP.


  The DealScore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DealScore''s developer surface includes authentication, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: DealScore Plans Pricing
  plan_count: 2
  slug: cardealscore-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DealScore API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 1
  slug: cardealscore-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 13.4
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DealScore Authentication
  slug: cardealscore-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DealScore Domain Security
  slug: cardealscore-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: cardealscore-com-score-and-explain
  slug: cardealscore-com-score-and-explain
  url: https://artifacts.apis.io/cardealscore-com/skills/cardealscore-com-score-and-explain.md
slug: cardealscore-com
tags:
- Company
- Used Car
- Artificial Intelligence
- Pricing
- MCP
website: https://cardealscore.com/
---
