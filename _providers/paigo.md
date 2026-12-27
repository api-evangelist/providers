---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    auth_clarity: negotiable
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Paigo Agentic Access
  operation_count: 48
  slug: paigo-agentic-access
  summary_line: 48 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: Manage customers in Paigo.
  name: Paigo Customers API
  slug: paigo-customers-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: Manage dimensions in Paigo.
  name: Paigo Dimensions API
  slug: paigo-dimensions-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: Manage invoices in Paigo.
  name: Paigo Invoices API
  slug: paigo-invoices-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: Manage measurements in Paigo. <br><br> See <a href="https://docs.paigo.tech/measure-usage-and-collect-data/measure-and-collect-usage-data-at-production-scale">Measure and Collect Usage Data at Product
  name: Paigo Measurements API
  slug: paigo-measurements-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: Manage offerings in Paigo.
  name: Paigo Offerings API
  slug: paigo-offerings-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: The Settings API from Paigo — 2 operation(s) for settings.
  name: Paigo Settings API
  slug: paigo-settings-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: Measure and collect usage data.
  name: Paigo Usage API
  slug: paigo-usage-api
- baseURL: https://api.prod.paigo.tech
  baseurl_source: declared
  description: The Webhooks API from Paigo — 7 operation(s) for webhooks.
  name: Paigo Webhooks API
  slug: paigo-webhooks-api
artifact_total: 40
collections:
- collection_type: open
  name: Paigo Customers API
  slug: open-paigo-customers-api
- collection_type: open
  name: Paigo Customers Dimensions API
  slug: open-paigo-dimensions-api
- collection_type: open
  name: Paigo Customers Invoices API
  slug: open-paigo-invoices-api
- collection_type: open
  name: Paigo Customers Measurements API
  slug: open-paigo-measurements-api
- collection_type: open
  name: Paigo Customers Offerings API
  slug: open-paigo-offerings-api
- collection_type: open
  name: Paigo Customers Settings API
  slug: open-paigo-settings-api
- collection_type: open
  name: Paigo Customers Usage API
  slug: open-paigo-usage-api
- collection_type: open
  name: Paigo Customers Webhooks API
  slug: open-paigo-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/paigo/capabilities/paigo-capability-edges.yml
  title: Paigo Business Capability Map
  type: CapabilityMap
  url: capabilities/paigo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paigo/agentic-access/paigo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paigo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paigo/security/paigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paigo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paigo/authentication/paigo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paigo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paigo/scopes/paigo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paigo-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.paigo.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paigo.tech/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/paigo-tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paigo-tech
- group: company
  title: ''
  type: Blog
  url: https://blog.paigo.tech/
- group: commercial
  title: ''
  type: Pricing
  url: https://paigo.tech/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/PaigoTech
- group: commercial
  href: https://artifacts.apis.io/paigo/plans/paigo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paigo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paigo/rate-limits/paigo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paigo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paigo/finops/paigo-finops.yml
  title: ''
  type: FinOps
  url: finops/paigo-finops.yml
created: '2026-06-13'
description: Paigo is a usage-based billing infrastructure platform with a REST API for metering API calls, tracking consumption, managing pricing tiers, and automating invoice generation for developer products. It supports pay-as-you-go, subscription tier, seat-based, custom unit, and top-up pricing models with zero transaction fees.
examples:
- key_count: 4
  name: Paigo Auth Token Example
  slug: paigo-auth-token-example
- key_count: 5
  name: Paigo Customer Create Example
  slug: paigo-customer-create-example
- key_count: 4
  name: Paigo Invoice Create Example
  slug: paigo-invoice-create-example
- key_count: 4
  name: Paigo Offering Create Example
  slug: paigo-offering-create-example
- key_count: 5
  name: Paigo Usage Create Example
  slug: paigo-usage-create-example
finops:
- has_sources: false
  method: generated
  name: Paigo Finops
  primary_unit: ''
  service_category: ''
  slug: paigo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paigo.png
json_schemas:
- name: AggregatedUsageResponse
  property_count: 3
  slug: paigo-aggregated-usage
- name: CreateCustomerDto
  property_count: 13
  slug: paigo-create-customer
- name: CreateDimensionDto
  property_count: 15
  slug: paigo-create-dimension
- name: CreateInvoicesDto
  property_count: 6
  slug: paigo-create-invoices
- name: CreateOfferingDTO
  property_count: 14
  slug: paigo-create-offering
- name: CreateUsageDto
  property_count: 5
  slug: paigo-create-usage
- name: CreateWebhookDto
  property_count: 5
  slug: paigo-create-webhook
- name: ReadCustomerResponseData
  property_count: 22
  slug: paigo-read-customer
- name: ReadInvoicesDto
  property_count: 15
  slug: paigo-read-invoices
- name: UpdateCustomerEnrollmentDto
  property_count: 5
  slug: paigo-update-customer-enrollment
jsonld:
- class_count: 12
  name: Paigo Context
  property_count: 30
  slug: paigo-context
layout: provider
modified: '2026-06-13'
name: Paigo
nav: Providers
network: true
overview: 'Paigo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Customers API, Dimensions API, Invoices API, and 5 more. Tagged areas include Billing, Usage-Based Billing, Metering, Invoicing, and Pricing.


  The Paigo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paigo''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Paigo Plans Pricing
  plan_count: 1
  slug: paigo-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Paigo Rate Limits
  slug: paigo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Paigo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: paigo-jsonschema-spectral-rules
scopes:
- name: Paigo Scopes
  scope_count: 0
  slug: paigo-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 58.5
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paigo/paigo-2026-06-20T191330.png
security:
- kind: authentication
  name: Paigo Authentication
  slug: paigo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Paigo Domain Security
  slug: paigo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paigo
tags:
- Billing
- Usage-Based Billing
- Metering
- Invoicing
- Pricing
- Software-as-a-Service
- Subscription
- Developer Tools
- FinOps
website: https://www.paigo.tech/
---
