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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Provides a machine-readable registry of body‑composition and energy‑expenditure formulas and a calculation endpoint. No authentication required.
  name: WIMSTA Formula Registry & Calculation API
  slug: wimsta-formula-registry-calculation-api
- baseURL: https://wimsta.com
  baseurl_source: declared
  description: A machine-readable registry of published body-composition and energy-expenditure formulas (body fat, BMI, waist-to-height ratio, maximum heart rate, basal metabolic rate). Each record gives the equati
  name: WIMSTA Formula Registry & Calculation API API
  slug: wimsta-formula-registry-calculation-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/wimsta-com/rules/wimsta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wimsta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/json-ld/wimsta-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wimsta-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wimsta-com/vocabulary/wimsta-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wimsta-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/data-model/wimsta-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wimsta-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/errors/wimsta-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wimsta-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/conformance/wimsta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wimsta-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wimsta-com/llms/wimsta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wimsta-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wimsta-com/hosts/wimsta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wimsta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wimsta-com/vendors/wimsta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wimsta-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wimsta-com/security/wimsta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wimsta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wimsta.com
- group: docs
  title: ''
  type: Documentation
  url: https://wimsta.com/tools/
- group: docs
  title: ''
  type: APIReference
  url: https://wimsta.com/tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://wimsta.com/tools/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wimsta.com/terms/
created: '2026-11-26'
description: WIMSTA provides a free food, body, and training tracker that logs meals, workouts, and body measurements, then presents reports and patterns as honest ranges. It offers 21 health calculators that show their formulas, all without ads or subscriptions, enabling users to understand nutrition, fitness, and health metrics transparently.
image: https://wimsta.com/og-home.png
json_schemas:
- name: CalcResponse
  property_count: 10
  slug: wimsta-com-calc-response
- name: Formula
  property_count: 15
  slug: wimsta-com-formula
- name: Registry
  property_count: 7
  slug: wimsta-com-registry
jsonld:
- class_count: 4
  name: Wimsta Com Context
  property_count: 28
  slug: wimsta-com-context
layout: provider
modified: '2026-11-26'
name: WIMSTA Health Calculators API
nav: Providers
network: true
overview: 'WIMSTA Health Calculators API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including WIMSTA Formula Registry & Calculation API API, and 1 more. Tagged areas include Health, Nutrition, Fitness, Calculator, and Free.


  The WIMSTA Health Calculators API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WIMSTA Health Calculators API''s developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: WIMSTA Health Calculators API API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 7
  slug: wimsta-com-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 55.6
    developer_ergonomics: 28.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: WIMSTA Health Calculators API Domain Security
  slug: wimsta-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wimsta-com
tags:
- Health
- Nutrition
- Fitness
- Calculator
- Free
website: https://wimsta.com
---
