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
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Towers Watson Agentic Access
  operation_count: 12
  slug: towers-watson-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.wtwco.com/hrportal/v1
  baseurl_source: spec
  description: Benefits summary and enrollment status
  name: Towers Watson Benefits API
  slug: towers-watson-benefits-api
- baseURL: https://api.wtwco.com/hrportal/v1
  baseurl_source: spec
  description: HR service case management
  name: Towers Watson Cases API
  slug: towers-watson-cases-api
- baseURL: https://api.wtwco.com/hrportal/v1
  baseurl_source: spec
  description: HR content and communications management
  name: Towers Watson Content API
  slug: towers-watson-content-api
- baseURL: https://api.wtwco.com/hrportal/v1
  baseurl_source: spec
  description: Employee profile and engagement management
  name: Towers Watson Employees API
  slug: towers-watson-employees-api
- baseURL: https://api.wtwco.com/hrportal/v1
  baseurl_source: spec
  description: Total compensation and rewards statements
  name: Towers Watson Total Rewards API
  slug: towers-watson-total-rewards-api
artifact_total: 24
collections:
- collection_type: open
  name: WTW HR Portal Benefits API
  slug: open-towers-watson-benefits-api
- collection_type: open
  name: WTW HR Portal Benefits Cases API
  slug: open-towers-watson-cases-api
- collection_type: open
  name: WTW HR Portal Benefits Content API
  slug: open-towers-watson-content-api
- collection_type: open
  name: WTW HR Portal Benefits Employees API
  slug: open-towers-watson-employees-api
- collection_type: open
  name: WTW HR Portal Benefits Total Rewards API
  slug: open-towers-watson-total-rewards-api
- collection_type: open
  name: WTW HR Portal
  slug: open-wtw-hr-portal
common:
- group: commercial
  href: https://artifacts.apis.io/towers-watson/plans/towers-watson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/towers-watson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/towers-watson/rate-limits/towers-watson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/towers-watson-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/towers-watson/finops/towers-watson-finops.yml
  title: ''
  type: FinOps
  url: finops/towers-watson-finops.yml
- group: other
  href: https://artifacts.apis.io/towers-watson/capabilities/towers-watson-capability-edges.yml
  title: Towers Watson Business Capability Map
  type: CapabilityMap
  url: capabilities/towers-watson-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/towers-watson/agentic-access/towers-watson-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/towers-watson-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/towers-watson/security/towers-watson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/towers-watson-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/towers-watson/authentication/towers-watson-authentication.yml
  title: ''
  type: Authentication
  url: authentication/towers-watson-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WTW-IM
- group: company
  title: ''
  type: Website
  url: https://www.wtwco.com/
- group: other
  title: ''
  type: Developer
  url: https://www.wtwco.com/en-us/solutions/products
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wtw
- group: design
  href: https://artifacts.apis.io/towers-watson/rules/wtw-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/wtw-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/towers-watson/vocabulary/towers-watson-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/towers-watson-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/towers-watson/json-ld/towers-watson-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/towers-watson-context.jsonld
created: '2026-03-24'
description: Towers Watson was a global professional services company that provided risk management, actuarial, human capital, and investment consulting services before merging with Willis Group to form Willis Towers Watson (now WTW) in 2016. WTW provides data-driven, insight-led solutions in risk, broking, HR consulting, and benefits administration across 140+ countries. WTW's software products include the HR Portal for employee benefits communication, benefits administration systems, compensation management tools, and actuarial modeling platforms.
examples:
- key_count: 2
  name: Wtw Get Employee Total Rewards Example
  slug: wtw-get-employee-total-rewards-example
finops:
- has_sources: false
  method: generated
  name: Towers Watson Finops
  primary_unit: request
  service_category: API
  slug: towers-watson-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/towers-watson.png
json_schemas:
- name: Employee
  property_count: 11
  slug: wtw-employee
json_structures:
- name: Wtw Employee Structure
  property_count: 0
  slug: wtw-employee-structure
jsonld:
- class_count: 40
  name: Towers Watson Context
  property_count: 0
  slug: towers-watson-context
layout: provider
modified: '2026-05-19'
name: Towers Watson
nav: Providers
network: true
overview: 'Towers Watson publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Benefits API, Cases API, Content API, and 2 more. Tagged areas include Human Resources, Risk Management, Benefits, Consulting, and Actuarial.


  The Towers Watson catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Towers Watson''s developer surface includes authentication and 13 more developer resources.'
plans:
- name: Towers Watson Plans Pricing
  plan_count: 3
  slug: towers-watson-plans-pricing
press:
- date: ''
  title: Willis Towers Watson earnings loom as AI questions intensify
  url: https://www.investing.com/news/earnings/willis-towers-watson-earnings-loom-as-ai-questions-intensify-93CH-4646311
- date: ''
  title: Employers set to rapidly expand AI use in health and
  url: https://www.globenewswire.com/news-release/2026/05/19/3297669/0/en/employers-set-to-rapidly-expand-ai-use-in-health-and-benefits-but-execution-gaps-remain-wtw-survey-finds.html
- date: ''
  title: WTW adds AI capabilities to its financial modelling software
  url: https://www.wtwco.com/en-gb/news/2024/12/wtw-adds-game-changing-ai-capabilities-to-its-financial-modelling-and-reporting-software-for-life
- date: ''
  title: 'WTW: Employers aiming to bulk up AI use for health and ...'
  url: https://www.fiercehealthcare.com/payers/wtw-employers-aiming-bulk-ai-use-health-and-benefits
- date: ''
  title: What an unforgettable Innovation Day London | AI Made Real ...
  url: https://www.instagram.com/reel/DYg0Pl2jvUE/
random_paper: 29
rate_limits:
- limit_count: 5
  name: Towers Watson Rate Limits
  slug: towers-watson-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Towers Watson — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: towers-watson-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Towers Watson API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: towers-watson-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: Towers Watson — wtw rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: wtw-spectral-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 16.6
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.08
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 57.5
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/towers-watson/towers-watson-2026-10-11T193549.png
security:
- kind: authentication
  name: Towers Watson Authentication
  slug: towers-watson-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Towers Watson Domain Security
  slug: towers-watson-domain-security
  summary_line: TLSv1.3 · DMARC
slug: towers-watson
tags:
- Human Resources
- Risk Management
- Benefits
- Consulting
- Actuarial
- Insurance Brokerage
- Human Capital
- Employee Benefits
website: https://www.wtwco.com/
---
