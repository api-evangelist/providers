---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 36.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real‑estate analytics and property data API providing valuation, condition scoring, comparable sales, and market intelligence.
  name: Homesage API
  slug: homesage-api
- baseURL: https://api.homesage.ai
  baseurl_source: declared
  description: Property data, valuation, AI-powered analysis, skip tracing, and market intelligence — exposed as REST operations grouped into seven categories. See docs at https://homesage.ai/docs. **Address lookups
  name: Homesage.ai API API
  slug: homesage-ai-api-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/homesage-ai/plans/homesage-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homesage-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/homesage-ai/rules/homesage-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/homesage-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/homesage-ai/json-ld/homesage-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homesage-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/homesage-ai/vocabulary/homesage-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homesage-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/homesage-ai/data-model/homesage-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homesage-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/homesage-ai/conventions/homesage-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/homesage-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/homesage-ai/security/homesage-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/homesage-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/homesage-ai/errors/homesage-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/homesage-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/homesage-ai/conformance/homesage-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homesage-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homesage-ai/llms/homesage-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homesage-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/homesage-ai/well-known/homesage-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homesage-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/homesage-ai/well-known/homesage-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homesage-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/homesage-ai/hosts/homesage-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homesage-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/homesage-ai/vendors/homesage-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homesage-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://homesage.ai/trust/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://homesage.ai/resources/blog/category/developers/
- group: company
  title: ''
  type: Blog
  url: https://homesage.ai/resources/blog/
- group: auth
  href: https://artifacts.apis.io/homesage-ai/security/homesage-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homesage-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homesage-ai/security/homesage-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homesage-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homesage.ai
- group: docs
  title: ''
  type: Documentation
  url: https://app.homesage.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.homesage.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://homesage.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homesage.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homesage.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://homesage.ai/contact
created: '2026-12-09'
description: Homesage.ai provides AI‑powered real‑estate analytics and property data APIs. The platform offers valuation, condition scoring, comparable sales, renovation cost, investment potential and flip return insights via a suite of REST endpoints. It serves investors, realtors, lenders, proptech firms and AI builders, enabling them to embed property intelligence into their products. The service includes a self‑serve developer portal, API key authentication, and a marketplace for AI agents to purchase data access.
image: https://homesage.ai/wp-content/uploads/2023/10/Hero-Image-Blue-Purple-New.webp
json_schemas:
- name: AutoCompleteResponse
  property_count: 4
  slug: homesage-ai-auto-complete-response
- name: CreditBalanceResponse
  property_count: 8
  slug: homesage-ai-credit-balance-response
- name: PropertyConditionCustomPhotosMultipartRequest
  property_count: 3
  slug: homesage-ai-property-condition-custom-photos-multipart-request
- name: PropertyInfoResponse
  property_count: 23
  slug: homesage-ai-property-info-response
- name: SkipTracePersonDetailsResponse
  property_count: 7
  slug: homesage-ai-skip-trace-person-details-response
- name: SoldPropertyItem
  property_count: 21
  slug: homesage-ai-sold-property-item
jsonld:
- class_count: 16
  name: Homesage Ai Context
  property_count: 105
  slug: homesage-ai-context
layout: provider
modified: '2026-12-09'
name: Homesage.ai
nav: Providers
network: true
overview: 'Homesage.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Real Estate, Artificial Intelligence, Analytics, and Property Data.


  The Homesage.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Homesage.ai''s developer surface includes engineering blog, documentation, API reference, pricing, support, and 21 more developer resources.'
plans:
- name: Homesage.ai Plans Pricing
  plan_count: 9
  slug: homesage-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Homesage.ai API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: homesage-ai-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.48
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 47.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Homesage.ai Domain Security
  slug: homesage-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Homesage.ai Vulnerability Disclosure
  slug: homesage-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: homesage-ai
tags:
- Company
- Real Estate
- Artificial Intelligence
- Analytics
- Property Data
website: https://homesage.ai
---
