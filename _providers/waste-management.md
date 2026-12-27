---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Waste Management Agentic Access
  operation_count: 17
  slug: waste-management-agentic-access
  summary_line: 17 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Retrieve and manage customer service cases.
  name: Waste Management Cases API
  slug: waste-management-cases-api
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Manage billing and service contacts.
  name: Waste Management Contacts API
  slug: waste-management-contacts-api
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Retrieve and manage customer account information.
  name: Waste Management Customers API
  slug: waste-management-customers-api
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Retrieve invoice summaries and details.
  name: Waste Management Invoices API
  slug: waste-management-invoices-api
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Retrieve and update customer preference settings.
  name: Waste Management Preferences API
  slug: waste-management-preferences-api
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Retrieve service details, schedules, materials, and ETAs.
  name: Waste Management Services API
  slug: waste-management-services-api
- baseURL: https://api.wm.com/v1
  baseurl_source: spec
  description: Retrieve disposal tickets and summaries.
  name: Waste Management Tickets API
  slug: waste-management-tickets-api
artifact_total: 31
collections:
- collection_type: open
  name: Waste Management Customer Cases API
  slug: open-waste-management-cases-api
- collection_type: open
  name: Waste Management Customer Cases Contacts API
  slug: open-waste-management-contacts-api
- collection_type: open
  name: Waste Management Customer API
  slug: open-waste-management-customer-api
- collection_type: open
  name: Waste Management Customer Cases Customers API
  slug: open-waste-management-customers-api
- collection_type: open
  name: Waste Management Customer Cases Invoices API
  slug: open-waste-management-invoices-api
- collection_type: open
  name: Waste Management Customer Cases Preferences API
  slug: open-waste-management-preferences-api
- collection_type: open
  name: Waste Management Customer Cases Services API
  slug: open-waste-management-services-api
- collection_type: open
  name: Waste Management Customer Cases Tickets API
  slug: open-waste-management-tickets-api
common:
- group: commercial
  href: https://artifacts.apis.io/waste-management/plans/waste-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waste-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/waste-management/rate-limits/waste-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/waste-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/waste-management/finops/waste-management-finops.yml
  title: ''
  type: FinOps
  url: finops/waste-management-finops.yml
- group: other
  href: https://artifacts.apis.io/waste-management/capabilities/waste-management-capability-edges.yml
  title: Waste Management Business Capability Map
  type: CapabilityMap
  url: capabilities/waste-management-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/waste-management/agentic-access/waste-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/waste-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/waste-management/security/waste-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waste-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/waste-management/authentication/waste-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waste-management-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waste-management
- group: company
  title: ''
  type: Website
  url: https://www.wm.com
- group: start
  title: ''
  type: Portal
  url: https://api.wm.com/
- group: docs
  href: https://artifacts.apis.io/waste-management/openapi/_original/waste-management-customer-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/waste-management-customer-api-openapi.yml
- group: design
  href: https://artifacts.apis.io/waste-management/rules/waste-management-rules.yml
  title: ''
  type: SpectralRules
  url: rules/waste-management-rules.yml
- group: docs
  href: https://artifacts.apis.io/waste-management/json-schema/waste-management-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/waste-management-service-schema.json
- group: docs
  href: https://artifacts.apis.io/waste-management/json-schema/waste-management-invoice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/waste-management-invoice-schema.json
- group: design
  href: https://artifacts.apis.io/waste-management/json-structure/waste-management-service-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/waste-management-service-structure.json
- group: design
  href: https://artifacts.apis.io/waste-management/json-ld/waste-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/waste-management-context.jsonld
- group: design
  href: https://artifacts.apis.io/waste-management/vocabulary/waste-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/waste-management-vocabulary.yml
created: '2026-05-03'
description: Waste Management (WM) is the largest environmental services company in North America, providing waste collection, transfer, disposal, and recycling services to over 20 million residential, commercial, industrial, and municipal customers across the United States. WM provides RESTful APIs for customers and third-party integrators to access account data including balance, services, invoices, pickup schedules, and ETAs via JWT authentication.
examples:
- key_count: 3
  name: Waste Management Getcustomeroverview Example
  slug: waste-management-getCustomerOverview-example
- key_count: 3
  name: Waste Management Getserviceeta Example
  slug: waste-management-getServiceEta-example
- key_count: 3
  name: Waste Management Listinvoices Example
  slug: waste-management-listInvoices-example
- key_count: 3
  name: Waste Management Listservices Example
  slug: waste-management-listServices-example
finops:
- has_sources: true
  method: generated
  name: Waste Management Finops
  primary_unit: ''
  service_category: Environmental / Waste Services
  slug: waste-management-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waste-management.png
json_schemas:
- name: Waste Management Invoice
  property_count: 7
  slug: waste-management-invoice
- name: Waste Management Service
  property_count: 8
  slug: waste-management-service
json_structures:
- name: Waste Management Service Structure
  property_count: 0
  slug: waste-management-service-structure
jsonld:
- class_count: 10
  name: Waste Management Context
  property_count: 21
  slug: waste-management-context
layout: provider
modified: '2026-05-19'
name: Waste Management
nav: Providers
network: true
overview: 'Waste Management publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cases API, Contacts API, Customers API, and 4 more. Tagged areas include Environmental Services, Fortune 500, Recycling, Solid Waste, and Sustainability.


  The Waste Management catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Waste Management''s developer surface includes authentication, developer portal, and 15 more developer resources.'
plans:
- name: Waste Management Plans Pricing
  plan_count: 1
  slug: waste-management-plans-pricing
press:
- date: ''
  title: Veolia and Mistral AI_ join forces to revolutionize resource ...
  url: https://www.veolia.com/en/our-media/press-releases/veolia-and-mistral-ai-join-forces-revolutionize-resource-efficiency
- date: ''
  title: What is AI in Waste Management Market Size?
  url: https://www.insightaceanalytic.com/report/ai-in-waste-management-market/2354
- date: ''
  title: 'Smart waste management: A paradigm shift enabled by ...'
  url: https://www.sciencedirect.com/science/article/pii/S2949750724000385
- date: ''
  title: AI and Machine Learning for Optimizing Waste ...
  url: https://ascelibrary.org/doi/10.1061/JHTRBP.HZENG-1483
- date: ''
  title: WM Announces New, Modernized High-Tech Recycling and ...
  url: https://investors.wm.com/news-releases/news-release-details/wm-announces-new-modernized-high-tech-recycling-and-renewable
random_paper: 6
rate_limits:
- limit_count: 1
  name: Waste Management Rate Limits
  slug: waste-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Waste Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: waste-management-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Waste Management API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 0
    warning: 3
  slug: waste-management-rules
score:
  band: thin
  composite: 32.1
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
    base: 33.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 66.7
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/waste-management/waste-management-2026-06-20T201242.png
security:
- kind: authentication
  name: Waste Management Authentication
  slug: waste-management-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Waste Management Domain Security
  slug: waste-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waste-management
tags:
- Environmental Services
- Fortune 500
- Recycling
- Solid Waste
- Sustainability
- Waste Management
website: https://www.wm.com
---
