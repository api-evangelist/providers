---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Grain Agentic Access
  operation_count: 2
  slug: trygrain-com-agentic-access
  summary_line: 2 operations
api_count: 3
apis:
- baseURL: https://velex.grain.credit/v1/
  baseurl_source: declared
  description: The Resources API from Grain, for resources.
  name: Grain Resources API
  slug: trygrain-com-resources-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/trygrain-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/trygrain-com/llms/trygrain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trygrain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trygrain-com/agentic-access/trygrain-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trygrain-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trygrain-com/rules/trygrain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trygrain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trygrain-com/json-ld/trygrain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trygrain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trygrain-com/vocabulary/trygrain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trygrain-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trygrain-com/data-model/trygrain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trygrain-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trygrain-com/conventions/trygrain-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trygrain-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/trygrain-com/sandbox/trygrain-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trygrain-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/trygrain-com/errors/trygrain-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trygrain-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trygrain-com/conformance/trygrain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trygrain-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trygrain-com/well-known/trygrain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trygrain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trygrain-com/hosts/trygrain-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trygrain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trygrain-com/vendors/trygrain-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trygrain-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trygrain-com/authentication/trygrain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trygrain-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.grain.credit/
- group: auth
  href: https://artifacts.apis.io/trygrain-com/security/trygrain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trygrain-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.velexscore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.velexscore.com/reference/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.velexscore.com/reference/appcontroller_getscore
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grain.credit/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.grain.credit/privacy-policy
created: '2026-12-24'
description: 'Grain (Grain Technology, Oakland, California; Y Combinator Winter 2020) builds financial technologies for lenders. Founded in 2017, it ran a consumer cash-flow-based line of credit app and in 2023 moved to two business products: Velex, an automated cash-flow credit scoring solution that returns consumer default-risk scores from transaction data through an API-key-protected REST API, and Atlas, a cloud portfolio management platform to originate, manage and service loans, lines of credit and credit cards. The original trygrain.com site now returns a Heroku ''No such app'' page; the company operates at grain.credit.'
image: https://cdn.prod.website-files.com/66d5e9e7c82a4566b99e1a5e/66d7474da730d1c0c3342994_favicon-256x256.png
json_schemas:
- name: ModelResponse
  property_count: 3
  slug: trygrain-com-model-response
- name: ScoreBody
  property_count: 3
  slug: trygrain-com-score-body
- name: ScoreResponse
  property_count: 5
  slug: trygrain-com-score-response
jsonld:
- class_count: 9
  name: Trygrain Com Context
  property_count: 15
  slug: trygrain-com-context
layout: provider
modified: '2026-12-24'
name: Grain
nav: Providers
network: true
overview: 'Grain publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Resources API. Tagged areas include Company, Fintech, Credit Scoring, Cash Flow Underwriting, and Lending.


  The Grain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grain''s developer surface includes sandbox, authentication, documentation, API reference, and 18 more developer resources.'
plans:
- name: Grain Plans Pricing
  plan_count: 0
  slug: trygrain-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Grain Rate Limits
  slug: trygrain-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Grain API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: trygrain-com-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 16.6
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 45.9
    discoverability: 89.3
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Grain Authentication
  slug: trygrain-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Grain Domain Security
  slug: trygrain-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: score-consumer-cash-flow
  slug: trygrain-com-score-consumer-cash-flow
  url: https://artifacts.apis.io/trygrain-com/skills/trygrain-com-score-consumer-cash-flow.md
slug: trygrain-com
tags:
- Company
- Fintech
- Credit Scoring
- Cash Flow Underwriting
- Lending
- Loan Management
- Consumer Credit
website: https://www.grain.credit/
---
