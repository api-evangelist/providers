---
access_model:
  confidence: high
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
  - rate-limits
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DescriptorAPI Agentic Access
  operation_count: 5
  slug: descriptorapi-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.descriptorapi.com
  baseurl_source: declared
  description: Merchants, categories and your usage.
  name: DescriptorAPI Reference API
  slug: descriptorapi-com-reference-api
- baseURL: https://api.descriptorapi.com
  baseurl_source: declared
  description: Turn descriptors into merchant data.
  name: DescriptorAPI Enrichment API
  slug: descriptorapi-com-enrichment-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/descriptorapi-com/agentic-access/descriptorapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/descriptorapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/descriptorapi-com/rate-limits/descriptorapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/descriptorapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/descriptorapi-com/plans/descriptorapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/descriptorapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/descriptorapi-com/rules/descriptorapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/descriptorapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/descriptorapi-com/json-ld/descriptorapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/descriptorapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/descriptorapi-com/vocabulary/descriptorapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/descriptorapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/descriptorapi-com/data-model/descriptorapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/descriptorapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/descriptorapi-com/authentication/descriptorapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/descriptorapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/descriptorapi-com/errors/descriptorapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/descriptorapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/descriptorapi-com/conformance/descriptorapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/descriptorapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/descriptorapi-com/llms/descriptorapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/descriptorapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/descriptorapi-com/hosts/descriptorapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/descriptorapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/descriptorapi-com/vendors/descriptorapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/descriptorapi-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://descriptorapi.com/playground
- group: start
  title: ''
  type: Login
  url: https://descriptorapi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://descriptorapi.com/docs/api/enrich
- group: auth
  href: https://artifacts.apis.io/descriptorapi-com/security/descriptorapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/descriptorapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://descriptorapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://descriptorapi.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://descriptorapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://descriptorapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://descriptorapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://descriptorapi.com/privacy
created: '2026-11-24'
description: DescriptorAPI provides a merchant enrichment API that transforms raw card transaction descriptors from any country into structured merchant data. The service returns merchant name, category, website, location, payment processor and a confidence score, supporting multiple languages and scripts including Arabic. Users can try the API for free with 500 free enrichments per month without a credit card, and the platform offers documentation, pricing, a playground, and support resources.
image: https://descriptorapi.com/static/afdbca18/img/og.png
json_schemas:
- name: EnrichRequest
  property_count: 5
  slug: descriptorapi-com-enrich-request
- name: EnrichResult
  property_count: 11
  slug: descriptorapi-com-enrich-result
- name: ItemError
  property_count: 1
  slug: descriptorapi-com-item-error
- name: RequestID
  property_count: 0
  slug: descriptorapi-com-request-id
jsonld:
- class_count: 6
  name: Descriptorapi Com Context
  property_count: 23
  slug: descriptorapi-com-context
layout: provider
modified: '2026-11-24'
name: DescriptorAPI
nav: Providers
network: true
overview: 'DescriptorAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Reference API and Enrichment API. Tagged areas include Company, Merchant Enrichment, Payments, Data Enrichment, and Financial Services.


  The DescriptorAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DescriptorAPI''s developer surface includes authentication, sandbox, API reference, documentation, pricing, and 18 more developer resources.'
plans:
- name: DescriptorAPI Plans Pricing
  plan_count: 4
  slug: descriptorapi-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: DescriptorAPI Rate Limits
  slug: descriptorapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: DescriptorAPI API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: descriptorapi-com-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DescriptorAPI Authentication
  slug: descriptorapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DescriptorAPI Domain Security
  slug: descriptorapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: descriptorapi-com
tags:
- Company
- Merchant Enrichment
- Payments
- Data Enrichment
- Financial Services
website: https://descriptorapi.com
---
