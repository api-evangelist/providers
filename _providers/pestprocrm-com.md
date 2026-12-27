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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: PestPro Smart CRM Agentic Access
  operation_count: 43
  slug: pestprocrm-com-agentic-access
  summary_line: 43 operations · 22 acting
api_count: 1
apis:
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Appointment scheduling operations
  name: PestPro Smart CRM Appointments API
  slug: pestprocrm-com-appointments-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Customer management operations
  name: PestPro Smart CRM Customers API
  slug: pestprocrm-com-customers-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: The Documentation API from PestPro Smart CRM — 1 operation(s) for documentation.
  name: PestPro Smart CRM Documentation API
  slug: pestprocrm-com-documentation-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Equipment tracking and maintenance
  name: PestPro Smart CRM Equipment API
  slug: pestprocrm-com-equipment-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: The Export API from PestPro Smart CRM — 3 operation(s) for export.
  name: PestPro Smart CRM Export API
  slug: pestprocrm-com-export-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: The Invoices API from PestPro Smart CRM — 1 operation(s) for invoices.
  name: PestPro Smart CRM Invoices API
  slug: pestprocrm-com-invoices-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Chemical/product usage logging for regulatory compliance
  name: PestPro Smart CRM Product Log API
  slug: pestprocrm-com-product-log-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Property management for customer locations
  name: PestPro Smart CRM Properties API
  slug: pestprocrm-com-properties-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: The Quotes API from PestPro Smart CRM — 4 operation(s) for quotes.
  name: PestPro Smart CRM Quotes API
  slug: pestprocrm-com-quotes-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Business analytics and reports
  name: PestPro Smart CRM Reports API
  slug: pestprocrm-com-reports-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Service record documentation for completed services
  name: PestPro Smart CRM Service Records API
  slug: pestprocrm-com-service-records-api
- baseURL: https://www.pestprocrm.com/api/v1
  baseurl_source: declared
  description: Webhook subscription management
  name: PestPro Smart CRM Webhooks API
  slug: pestprocrm-com-webhooks-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/pestprocrm-com/capabilities/pestprocrm-com-capability-edges.yml
  title: PestPro Smart CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/pestprocrm-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pestprocrm-com/agentic-access/pestprocrm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pestprocrm-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pestprocrm-com/plans/pestprocrm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pestprocrm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pestprocrm-com/rules/pestprocrm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pestprocrm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pestprocrm-com/json-ld/pestprocrm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pestprocrm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pestprocrm-com/vocabulary/pestprocrm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pestprocrm-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pestprocrm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pestprocrm-com/data-model/pestprocrm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pestprocrm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pestprocrm-com/errors/pestprocrm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pestprocrm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pestprocrm-com/conformance/pestprocrm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pestprocrm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pestprocrm-com/llms/pestprocrm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pestprocrm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pestprocrm-com/well-known/pestprocrm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pestprocrm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pestprocrm-com/hosts/pestprocrm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pestprocrm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pestprocrm-com/vendors/pestprocrm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pestprocrm-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pestprocrm.com/blog/your-first-week-in-pestpro-crm-a-day-by-day-setup-checklist
- group: auth
  href: https://artifacts.apis.io/pestprocrm-com/authentication/pestprocrm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pestprocrm-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pestprocrm-com/security/pestprocrm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pestprocrm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pestprocrm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pestprocrm.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.pestprocrm.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://www.pestprocrm.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pestprocrm.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.pestprocrm.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pestprocrm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pestprocrm.com/privacy
created: '2026-11-20'
description: PestPro Smart CRM provides free pest control software for small businesses, offering scheduling, invoicing, CRM, and reporting tools. The platform is AI‑powered, enabling quick customer communication, route planning, and payment processing. It targets pest control operators with features like text reminders, automated invoices, and real‑time job tracking, aiming to streamline daily workflows and improve service efficiency.
image: https://www.pestprocrm.com/opengraph-image
json_schemas:
- name: AppointmentCreate
  property_count: 5
  slug: pestprocrm-com-appointment-create
- name: Appointment
  property_count: 16
  slug: pestprocrm-com-appointment
- name: Customer
  property_count: 30
  slug: pestprocrm-com-customer
- name: Equipment
  property_count: 16
  slug: pestprocrm-com-equipment
- name: ExportJob
  property_count: 0
  slug: pestprocrm-com-export-job
- name: Meta
  property_count: 3
  slug: pestprocrm-com-meta
- name: ProductLogCreate
  property_count: 19
  slug: pestprocrm-com-product-log-create
- name: ProductLog
  property_count: 22
  slug: pestprocrm-com-product-log
- name: PropertyCreate
  property_count: 11
  slug: pestprocrm-com-property-create
- name: Property
  property_count: 16
  slug: pestprocrm-com-property
- name: ServiceRecordCreate
  property_count: 18
  slug: pestprocrm-com-service-record-create
- name: ServiceRecord
  property_count: 22
  slug: pestprocrm-com-service-record
- name: WebhookCreate
  property_count: 2
  slug: pestprocrm-com-webhook-create
- name: Webhook
  property_count: 6
  slug: pestprocrm-com-webhook
jsonld:
- class_count: 31
  name: Pestprocrm Com Context
  property_count: 134
  slug: pestprocrm-com-context
layout: provider
modified: '2026-11-20'
name: PestPro Smart CRM
nav: Providers
network: true
overview: 'PestPro Smart CRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Appointments API, Customers API, Documentation API, and 9 more. Tagged areas include Pest Control, CRM, Software-as-a-Service, Artificial Intelligence, and Small Business.


  The PestPro Smart CRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PestPro Smart CRM''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: PestPro Smart CRM Plans Pricing
  plan_count: 4
  slug: pestprocrm-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: PestPro Smart CRM API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 8
  slug: pestprocrm-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PestPro Smart CRM Authentication
  slug: pestprocrm-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PestPro Smart CRM Domain Security
  slug: pestprocrm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pestprocrm-com
tags:
- Pest Control
- CRM
- Software-as-a-Service
- Artificial Intelligence
- Small Business
website: https://pestprocrm.com/
---
