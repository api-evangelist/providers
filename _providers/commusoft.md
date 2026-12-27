---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Commusoft Agentic Access
  operation_count: 27
  slug: commusoft-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- description: REST API for programmatic access to Commusoft's field service management platform, enabling management of jobs, customers, engineers, quotes, invoices, parts, and service histories for trades business
  name: Commusoft API
  slug: commusoft-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Obtain API access tokens
  name: Commusoft Authentication API
  slug: commusoft-authentication-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Manage contacts linked to customers or suppliers
  name: Commusoft Contacts API
  slug: commusoft-contacts-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Manage customer records including addresses, contacts, and property details
  name: Commusoft Customers API
  slug: commusoft-customers-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Manage calendar and scheduling diary events
  name: Commusoft Diary Events API
  slug: commusoft-diary-events-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Manage location/site records
  name: Commusoft Locations API
  slug: commusoft-locations-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Manage supplier records and contact details
  name: Commusoft Suppliers API
  slug: commusoft-suppliers-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Manage title settings (Mr, Mrs, Dr, etc.)
  name: Commusoft Titles API
  slug: commusoft-titles-api
- baseURL: https://api.commusoft.com
  baseurl_source: declared
  description: Retrieve user records
  name: Commusoft Users API
  slug: commusoft-users-api
artifact_total: 34
collections:
- collection_type: open
  name: Commusoft Authentication API
  slug: open-commusoft-authentication-api
- collection_type: open
  name: Commusoft Authentication Contacts API
  slug: open-commusoft-contacts-api
- collection_type: open
  name: Commusoft Authentication Customers API
  slug: open-commusoft-customers-api
- collection_type: open
  name: Commusoft Authentication Diary Events API
  slug: open-commusoft-diary-events-api
- collection_type: open
  name: Commusoft Authentication Locations API
  slug: open-commusoft-locations-api
- collection_type: open
  name: Commusoft Authentication Suppliers API
  slug: open-commusoft-suppliers-api
- collection_type: open
  name: Commusoft Authentication Titles API
  slug: open-commusoft-titles-api
- collection_type: open
  name: Commusoft Authentication Users API
  slug: open-commusoft-users-api
common:
- group: other
  href: https://artifacts.apis.io/commusoft/capabilities/commusoft-capability-edges.yml
  title: Commusoft Business Capability Map
  type: CapabilityMap
  url: capabilities/commusoft-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/commusoft/agentic-access/commusoft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commusoft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/commusoft/security/commusoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commusoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commusoft/authentication/commusoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commusoft-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.commusoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://commusoft.docs.apiary.io/
- group: company
  title: ''
  type: Blog
  url: https://www.commusoft.com/en-us/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.commusoft.com/en-us/plans/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commusoft.com/public-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commusoft
- group: other
  title: ''
  type: X
  url: https://x.com/commusoft
- group: commercial
  href: https://artifacts.apis.io/commusoft/plans/commusoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commusoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commusoft/rate-limits/commusoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commusoft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commusoft/finops/commusoft-finops.yml
  title: ''
  type: FinOps
  url: finops/commusoft-finops.yml
created: '2026-06-13'
description: Commusoft is a cloud-based field service management software platform founded in 2006, purpose-built for trades businesses including HVAC, plumbing, electrical, and building maintenance contractors. The platform provides a comprehensive REST API that enables developers and integration partners to manage jobs, customers, engineers, quotes, invoices, parts, and service histories programmatically. Commusoft's API powers integrations with accounting tools such as QuickBooks, Xero, and Sage, as well as payment processors like Stripe and GoCardless, and workflow automation platforms like Zapier. The API is documented on Apiary and supports OAuth-based authentication, enabling secure third-party access to job management workflows and customer data. With over 10,000 active users completing 2.1 million jobs annually, Commusoft sits at the intersection of field operations and digital integration for service businesses.
examples:
- key_count: 15
  name: Customer Example
  slug: customer-example
- key_count: 12
  name: Diary Event Example
  slug: diary-event-example
- key_count: 10
  name: Supplier Example
  slug: supplier-example
finops:
- has_sources: false
  method: generated
  name: Commusoft Finops
  primary_unit: ''
  service_category: ''
  slug: commusoft-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commusoft.png
json_schemas:
- name: AccountingSettings
  property_count: 3
  slug: accounting-settings
- name: Address
  property_count: 6
  slug: address
- name: Customer
  property_count: 15
  slug: customer
- name: DiaryEvent
  property_count: 12
  slug: diary-event
- name: PropertyDetails
  property_count: 5
  slug: property-details
- name: Supplier
  property_count: 10
  slug: supplier
jsonld:
- class_count: 44
  name: Commusoft Context
  property_count: 5
  slug: commusoft-context
layout: provider
modified: '2026-06-13'
name: Commusoft
nav: Providers
network: true
overview: 'Commusoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Contacts API, Customers API, and 6 more. Tagged areas include Field Service Management, Job Management, HVAC, Plumbing, and Trade.


  The Commusoft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Commusoft''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Commusoft Plans Pricing
  plan_count: 0
  slug: commusoft-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Commusoft Rate Limits
  slug: commusoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Commusoft — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: commusoft-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.5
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
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 59.5
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 28.5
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commusoft/commusoft-2026-06-20T174826.png
security:
- kind: authentication
  name: Commusoft Authentication
  slug: commusoft-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Commusoft Domain Security
  slug: commusoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commusoft
tags:
- Field Service Management
- Job Management
- HVAC
- Plumbing
- Trade
- Scheduling
- Invoicing
- Engineers
- Customers
- Service History
website: https://www.commusoft.com/
---
