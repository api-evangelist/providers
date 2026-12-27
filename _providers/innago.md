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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Innago Agentic Access
  operation_count: 21
  slug: innago-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage expenses
  name: Innago Expenses API
  slug: innago-expenses-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Map and manage external reference identifiers
  name: Innago External References API
  slug: innago-external-references-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: API health check
  name: Innago Health API
  slug: innago-health-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage invoices
  name: Innago Invoices API
  slug: innago-invoices-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage lease agreements
  name: Innago Leases API
  slug: innago-leases-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage maintenance tickets
  name: Innago Maintenance API
  slug: innago-maintenance-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage payments
  name: Innago Payments API
  slug: innago-payments-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage properties and units
  name: Innago Properties API
  slug: innago-properties-api
- baseURL: https://api-my.innago.com/openapi/v1
  baseurl_source: declared
  description: Manage tenant information
  name: Innago Tenants API
  slug: innago-tenants-api
artifact_total: 30
collections:
- collection_type: open
  name: Innago Expenses API
  slug: open-innago-expenses-api
- collection_type: open
  name: Innago Expenses External References API
  slug: open-innago-external-references-api
- collection_type: open
  name: Innago Expenses Health API
  slug: open-innago-health-api
- collection_type: open
  name: Innago Expenses Invoices API
  slug: open-innago-invoices-api
- collection_type: open
  name: Innago Expenses Leases API
  slug: open-innago-leases-api
- collection_type: open
  name: Innago Expenses Maintenance API
  slug: open-innago-maintenance-api
- collection_type: open
  name: Innago Expenses Payments API
  slug: open-innago-payments-api
- collection_type: open
  name: Innago Expenses Properties API
  slug: open-innago-properties-api
- collection_type: open
  name: Innago Expenses Tenants API
  slug: open-innago-tenants-api
common:
- group: company
  title: ''
  type: Website
  url: https://innago.com
- group: other
  href: https://artifacts.apis.io/innago/capabilities/innago-capability-edges.yml
  title: Innago Business Capability Map
  type: CapabilityMap
  url: capabilities/innago-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/innago/agentic-access/innago-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/innago-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/innago/security/innago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innago-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/innago/authentication/innago-authentication.yml
  title: ''
  type: Authentication
  url: authentication/innago-authentication.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/innago/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/innago/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/innago/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://innago.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://innago.com/blog/
- group: start
  title: ''
  type: Login
  url: https://auth.innago.com/login
- group: start
  title: ''
  type: Signup
  url: https://innago.com/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auth.innago.com/termsandcondition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auth.innago.com/privacypolicy
- group: build
  title: ''
  type: Integrations
  url: https://innago.com/integrations/
- group: other
  title: ''
  type: Features
  url: https://innago.com/features/
- group: commercial
  href: https://artifacts.apis.io/innago/terms/innago-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/innago-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/innago/privacy/innago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/innago-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/innago/eligibility/innago-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/innago-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/innago/ai-preferences/innago-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/innago-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/innago/data-license/innago-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/innago-data-license.yml
created: '2026-06-13'
description: Innago is a free property management software platform with a REST API for managing leases, tenant applications, rent collection, maintenance requests, invoicing, and landlord-tenant communication. The API uses Bearer token and API key authentication and provides endpoints for properties, units, tenants, leases, invoices, payments, expenses, and maintenance tickets.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/innago.png
json_schemas:
- name: Invoice
  property_count: 6
  slug: invoice
- name: Lease
  property_count: 18
  slug: lease
- name: MaintenanceTicket
  property_count: 13
  slug: maintenance
- name: Property
  property_count: 12
  slug: property
jsonld:
- class_count: 0
  name: Innago Context
  property_count: 0
  slug: innago
layout: provider
modified: '2026-09-16'
name: Innago
nav: Providers
network: true
overview: 'Innago publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Expenses API, External References API, Health API, and 6 more. Tagged areas include Property Management, Real Estate, Leases, Rent Collection, and Maintenance.


  The Innago catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Innago''s developer surface includes authentication, pricing, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 36
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Innago — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: innago-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 63.9
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/innago/innago-2026-06-20T183356.png
security:
- kind: authentication
  name: Innago Authentication
  slug: innago-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Innago Domain Security
  slug: innago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innago
tags:
- Property Management
- Real Estate
- Leases
- Rent Collection
- Maintenance
- Tenants
- Invoicing
- Payments
website: https://innago.com
---
