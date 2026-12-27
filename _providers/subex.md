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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Subex Agentic Access
  operation_count: 8
  slug: subex-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.subex.example.com/roc/v1
  baseurl_source: spec
  description: Risk analytics and reporting
  name: Subex Analytics API
  slug: subex-analytics-api
- baseURL: https://api.subex.example.com/roc/v1
  baseurl_source: spec
  description: Fraud detection and case management
  name: Subex Fraud Management API
  slug: subex-fraud-management-api
- baseURL: https://api.subex.example.com/roc/v1
  baseurl_source: spec
  description: CDR and billing data reconciliation
  name: Subex Reconciliation API
  slug: subex-reconciliation-api
- baseURL: https://api.subex.example.com/roc/v1
  baseurl_source: spec
  description: Revenue leakage detection and reconciliation
  name: Subex Revenue Assurance API
  slug: subex-revenue-assurance-api
artifact_total: 22
collections:
- collection_type: open
  name: Subex Revenue Assurance & Fraud Management Analytics API
  slug: open-subex-analytics-api
- collection_type: open
  name: Subex Revenue Assurance & Analytics Fraud Management API
  slug: open-subex-fraud-management-api
- collection_type: open
  name: Subex Revenue Assurance & Fraud Management Analytics Reconciliation API
  slug: open-subex-reconciliation-api
- collection_type: open
  name: Subex & Fraud Management Analytics Revenue Assurance API
  slug: open-subex-revenue-assurance-api
- collection_type: open
  name: Subex Revenue Assurance & Fraud Management API
  slug: open-subex-revenue-assurance
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/subex/overview
- group: commercial
  href: https://artifacts.apis.io/subex/plans/subex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/subex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/subex/rate-limits/subex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/subex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/subex/finops/subex-finops.yml
  title: ''
  type: FinOps
  url: finops/subex-finops.yml
- group: other
  href: https://artifacts.apis.io/subex/capabilities/subex-capability-edges.yml
  title: Subex Business Capability Map
  type: CapabilityMap
  url: capabilities/subex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/subex/agentic-access/subex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/subex/security/subex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/subex/authentication/subex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subex-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/subex
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/subex-ltd
- group: company
  title: ''
  type: Website
  url: https://www.subex.com
- group: start
  title: ''
  type: Portal
  url: https://www.subex.com/roc/
- group: company
  title: ''
  type: Blog
  url: https://www.subex.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.subex.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.subex.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.subex.com/newsroom/
- group: design
  href: https://artifacts.apis.io/subex/rules/subex-rules.yml
  title: ''
  type: SpectralRules
  url: rules/subex-rules.yml
- group: design
  href: https://artifacts.apis.io/subex/vocabulary/subex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/subex-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/subex/json-schema/subex-fraud-case-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/subex-fraud-case-schema.json
- group: design
  href: https://artifacts.apis.io/subex/json-structure/subex-leakage-alert-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/subex-leakage-alert-structure.json
- group: design
  href: https://artifacts.apis.io/subex/json-ld/subex-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/subex-context.jsonld
- group: build
  href: https://artifacts.apis.io/subex/examples/subex-list-fraud-cases-example.json
  title: ''
  type: Examples
  url: examples/subex-list-fraud-cases-example.json
- group: build
  href: https://artifacts.apis.io/subex/examples/subex-get-subscriber-risk-score-example.json
  title: ''
  type: Examples
  url: examples/subex-get-subscriber-risk-score-example.json
- group: other
  href: https://artifacts.apis.io/subex/privacy/subex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/subex-privacy-policy.yml
created: '2026-03-18'
description: Subex is a telecom analytics company providing revenue assurance, fraud management, and network analytics solutions through its ROC (Revenue Operations Center) platform. Subex helps telecom operators detect and prevent revenue leakage, manage telecom fraud (SIM swap, IRSF, bypass fraud, roaming fraud), reconcile CDR data, and gain analytics insights across their business support systems.
examples:
- key_count: 2
  name: Subex Get Subscriber Risk Score Example
  slug: subex-get-subscriber-risk-score-example
- key_count: 2
  name: Subex List Fraud Cases Example
  slug: subex-list-fraud-cases-example
finops:
- has_sources: false
  method: generated
  name: Subex Finops
  primary_unit: request
  service_category: API
  slug: subex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/subex.png
json_schemas:
- name: Subex Fraud Case
  property_count: 15
  slug: subex-fraud-case
json_structures:
- name: Subex Leakage Alert Structure
  property_count: 12
  slug: subex-leakage-alert-structure
jsonld:
- class_count: 30
  name: Subex Context
  property_count: 3
  slug: subex-context
layout: provider
modified: '2026-05-19'
name: Subex
nav: Providers
network: true
overview: 'Subex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Fraud Management API, Reconciliation API, and 1 more. Tagged areas include Telecommunications, Revenue Assurance, Fraud Prevention, Analytics, and BSS/OSS.


  The Subex catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Subex''s developer surface includes authentication, developer portal, engineering blog, support, changelog, code examples, and 18 more developer resources.'
plans:
- name: Subex Plans Pricing
  plan_count: 3
  slug: subex-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Subex Rate Limits
  slug: subex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Subex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: subex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Subex API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 2
    info: 0
    warn: 4
  slug: subex-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 20.4
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 27.3
    contract_quality: 62.4
    developer_ergonomics: 38.4
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/subex/subex-2026-06-20T194634.png
security:
- kind: authentication
  name: Subex Authentication
  slug: subex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Subex Domain Security
  slug: subex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: subex
tags:
- Telecommunications
- Revenue Assurance
- Fraud Prevention
- Analytics
- BSS/OSS
website: https://www.subex.com
---
