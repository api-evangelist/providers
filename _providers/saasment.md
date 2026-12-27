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
    pagination_ratio: false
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Saasment Agentic Access
  operation_count: 13
  slug: saasment-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.saasment.com/v1
  baseurl_source: spec
  description: Security alert and notification management
  name: Saasment Alerts API
  slug: saasment-alerts-api
- baseURL: https://api.saasment.com/v1
  baseurl_source: spec
  description: Compliance assessment and reporting
  name: Saasment Compliance API
  slug: saasment-compliance-api
- baseURL: https://api.saasment.com/v1
  baseurl_source: spec
  description: Cloud cost analysis and optimization recommendations
  name: Saasment Cost Optimization API
  slug: saasment-cost-optimization-api
- baseURL: https://api.saasment.com/v1
  baseurl_source: spec
  description: SaaS application integration management
  name: Saasment Integrations API
  slug: saasment-integrations-api
- baseURL: https://api.saasment.com/v1
  baseurl_source: spec
  description: Misconfiguration detection and remediation
  name: Saasment Misconfigurations API
  slug: saasment-misconfigurations-api
- baseURL: https://api.saasment.com/v1
  baseurl_source: spec
  description: SaaS security posture assessment and monitoring
  name: Saasment Security Posture API
  slug: saasment-security-posture-api
artifact_total: 29
collections:
- collection_type: open
  name: Saasment Alerts API
  slug: open-saasment-alerts-api
- collection_type: open
  name: Saasment Alerts Compliance API
  slug: open-saasment-compliance-api
- collection_type: open
  name: Saasment Alerts Cost Optimization API
  slug: open-saasment-cost-optimization-api
- collection_type: open
  name: Saasment Alerts Integrations API
  slug: open-saasment-integrations-api
- collection_type: open
  name: Saasment Alerts Misconfigurations API
  slug: open-saasment-misconfigurations-api
- collection_type: open
  name: Saasment Alerts Security Posture API
  slug: open-saasment-security-posture-api
- collection_type: open
  name: Saasment API
  slug: open-saasment
common:
- group: commercial
  href: https://artifacts.apis.io/saasment/plans/saasment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saasment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saasment/rate-limits/saasment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saasment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saasment/finops/saasment-finops.yml
  title: ''
  type: FinOps
  url: finops/saasment-finops.yml
- group: other
  href: https://artifacts.apis.io/saasment/capabilities/saasment-capability-edges.yml
  title: Saasment Business Capability Map
  type: CapabilityMap
  url: capabilities/saasment-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saasment/agentic-access/saasment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saasment-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/saasment/security/saasment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saasment-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/saasment/authentication/saasment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saasment-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saasment-sspm
- group: company
  title: ''
  type: Website
  url: https://www.saasment.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.saasment.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.saasment.com/blog
- group: docs
  href: https://artifacts.apis.io/saasment/openapi/_original/saasment-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/saasment-openapi.yml
- group: design
  href: https://artifacts.apis.io/saasment/rules/saasment-rules.yml
  title: ''
  type: SpectralRules
  url: rules/saasment-rules.yml
- group: docs
  href: https://artifacts.apis.io/saasment/json-schema/saasment-misconfiguration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/saasment-misconfiguration-schema.json
- group: docs
  href: https://artifacts.apis.io/saasment/json-schema/saasment-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/saasment-application-schema.json
- group: design
  href: https://artifacts.apis.io/saasment/json-structure/saasment-misconfiguration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/saasment-misconfiguration-structure.json
- group: design
  href: https://artifacts.apis.io/saasment/json-structure/saasment-application-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/saasment-application-structure.json
- group: design
  href: https://artifacts.apis.io/saasment/json-ld/saasment-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/saasment-context.jsonld
- group: design
  href: https://artifacts.apis.io/saasment/vocabulary/saasment-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saasment-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://www.saasment.com/llms.txt
created: '2026-03-27'
description: Saasment is an AI-powered SaaS security posture management (SSPM) and cloud cost optimization platform that detects misconfigurations, compliance gaps, and cost inefficiencies across cloud applications. It provides continuous monitoring, automated breach and attack simulation, privileged access management, and seamless integrations with identity management systems and other security tools.
examples:
- key_count: 2
  name: Saasment Get Posture Score Example
  slug: saasment-get-posture-score-example
- key_count: 2
  name: Saasment List Cost Recommendations Example
  slug: saasment-list-cost-recommendations-example
- key_count: 2
  name: Saasment List Misconfigurations Example
  slug: saasment-list-misconfigurations-example
finops:
- has_sources: false
  method: generated
  name: Saasment Finops
  primary_unit: request
  service_category: API
  slug: saasment-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saasment.png
json_schemas:
- name: Saasment Monitored Application
  property_count: 8
  slug: saasment-application
- name: Saasment Misconfiguration
  property_count: 11
  slug: saasment-misconfiguration
json_structures:
- name: Saasment Application Structure
  property_count: 0
  slug: saasment-application-structure
- name: Saasment Misconfiguration Structure
  property_count: 0
  slug: saasment-misconfiguration-structure
jsonld:
- class_count: 26
  name: Saasment Context
  property_count: 0
  slug: saasment-context
layout: provider
modified: '2026-05-19'
name: Saasment
nav: Providers
network: true
overview: 'Saasment publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alerts API, Compliance API, Cost Optimization API, and 3 more. Tagged areas include SaaS Security, SSPM, Cloud Security, Cost Optimization, and Compliance.


  The Saasment catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Saasment''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Saasment Plans Pricing
  plan_count: 3
  slug: saasment-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Saasment Rate Limits
  slug: saasment-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Saasment — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: saasment-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Saasment API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 5
  slug: saasment-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 58.6
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saasment/saasment-2026-06-20T193313.png
security:
- kind: authentication
  name: Saasment Authentication
  slug: saasment-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Saasment Domain Security
  slug: saasment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saasment
tags:
- SaaS Security
- SSPM
- Cloud Security
- Cost Optimization
- Compliance
- Misconfigurations
website: https://www.saasment.com
---
