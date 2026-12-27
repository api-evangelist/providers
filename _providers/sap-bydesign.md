---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SAP Business ByDesign Agentic Access
  operation_count: 26
  slug: sap-bydesign-agentic-access
  summary_line: 26 operations · 7 acting
api_count: 1
apis:
- description: OData v2 REST API for UI-driven access to SAP Business ByDesign business objects. Supports querying, reading, creating, updating, deleting, and performing actions on business objects and documents acr
  name: SAP Business ByDesign OData Business Objects API
  slug: odata-business-objects
- description: OData API for accessing pre-processed and formatted analytical data from SAP Business ByDesign reports, KPIs, and data sources. Supports extraction of financial analytics, supply chain KPIs, sales rep
  name: SAP Business ByDesign OData Analytics API
  slug: odata-analytics
- description: SOAP-based web services API for system-to-system integration with SAP Business ByDesign. Provides access to business processes including financials, procurement, supply chain, CRM, and HR through stan
  name: SAP Business ByDesign SOAP Web Services
  slug: soap-web-services
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Access pre-processed analytical data, reports, and KPIs from Business ByDesign data sources.
  name: SAP Business ByDesign Analytics API
  slug: sap-bydesign-analytics-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Manage leads, opportunities, and customer relationship data.
  name: SAP Business ByDesign CRM API
  slug: sap-bydesign-crm-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Access payments, bank statements, house bank accounts, and financial documents.
  name: SAP Business ByDesign Financials API
  slug: sap-bydesign-financials-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Access and manage organizational structures, materials, service products, customers, suppliers, employees, and other master data objects.
  name: SAP Business ByDesign Master Data API
  slug: sap-bydesign-master-data-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Access purchase orders, supplier invoices, and procurement-related business objects.
  name: SAP Business ByDesign Procurement API
  slug: sap-bydesign-procurement-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Read and manage project data.
  name: SAP Business ByDesign Projects API
  slug: sap-bydesign-projects-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Manage sales quotes, sales orders, customer invoices, customer returns, and related sales processes.
  name: SAP Business ByDesign Sales API
  slug: sap-bydesign-sales-api
- baseURL: https://{tenant}.bydesign.cloud.sap/sap/byd/odata/v1
  baseurl_source: declared
  description: Manage inbound and outbound deliveries, goods receipts, goods issues, and production orders.
  name: SAP Business ByDesign Supply Chain API
  slug: sap-bydesign-supply-chain-api
artifact_total: 47
collections:
- collection_type: open
  name: SAP Business ByDesign OData Analytics API
  slug: open-sap-bydesign-analytics-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics CRM API
  slug: open-sap-bydesign-crm-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics Financials API
  slug: open-sap-bydesign-financials-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics Master Data API
  slug: open-sap-bydesign-master-data-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics Procurement API
  slug: open-sap-bydesign-procurement-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics Projects API
  slug: open-sap-bydesign-projects-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics Sales API
  slug: open-sap-bydesign-sales-api
- collection_type: open
  name: SAP Business ByDesign OData Analytics Supply Chain API
  slug: open-sap-bydesign-supply-chain-api
common:
- group: design
  href: https://artifacts.apis.io/sap-bydesign/rules/sap-bydesign-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-bydesign-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-bydesign/json-ld/sap-bydesign-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-bydesign-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-bydesign/vocabulary/sap-bydesign-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-bydesign-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-bydesign/data-model/sap-bydesign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-bydesign-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/security/sap-bydesign-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-bydesign-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-bydesign/errors/sap-bydesign-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-bydesign-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-bydesign/conformance/sap-bydesign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-bydesign-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-bydesign/llms/sap-bydesign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-bydesign-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-bydesign/a2a/sap-bydesign-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-bydesign-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bydesign-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bydesign-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bydesign-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bydesign-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bydesign-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bydesign-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-bydesign/well-known/sap-bydesign-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-bydesign-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-bydesign/hosts/sap-bydesign-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-bydesign-hosts.yml
- group: build
  href: https://artifacts.apis.io/sap-bydesign/integrations/sap-bydesign-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sap-bydesign-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sap-bydesign/vendors/sap-bydesign-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-bydesign-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_BUSINESS_BYDESIGN/2754875d2d2a403f95e58a41a9c7d6de/9aedf29086611014a195a2585ec2eed9.html
- group: other
  href: https://artifacts.apis.io/sap-bydesign/capabilities/sap-bydesign-capability-edges.yml
  title: SAP Business ByDesign Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-bydesign-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-bydesign/agentic-access/sap-bydesign-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-bydesign-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/security/sap-bydesign-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-bydesign-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/security/sap-bydesign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-bydesign-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/authentication/sap-bydesign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-bydesign-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-bydesign/scopes/sap-bydesign-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-bydesign-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/erp/business-bydesign.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_BUSINESS_BYDESIGN
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SAP-samples/byd-api-samples
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/sap-business-bydesign/
- group: company
  title: ''
  type: Blog
  url: https://community.sap.com/t5/c-khhcw49343/SAP+Business+ByDesign/pd-p/01200615320800000691
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: other
  title: ''
  type: X
  url: https://x.com/SAP
- group: commercial
  href: https://artifacts.apis.io/sap-bydesign/plans/sap-bydesign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-bydesign-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/sap-bydesign/finops/sap-bydesign-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-bydesign-finops.yml
created: '2026-06-13'
description: SAP Business ByDesign is a cloud ERP solution for midmarket companies providing OData REST and SOAP web service APIs for managing financials, CRM, procurement, supply chain, project management, and analytics. APIs support full CRUD operations on business objects, analytical data extraction, KPI access, and end-to-end business process automation across lead-to-quote, order-to-cash, and procure-to-pay workflows.
finops:
- has_sources: false
  method: generated
  name: SAP Business ByDesign Finops
  primary_unit: ''
  service_category: ''
  slug: sap-bydesign-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-bydesign.png
json_schemas:
- name: CustomerInvoice
  property_count: 8
  slug: sap-bydesign-customer-invoice
- name: CustomerQuoteCreate
  property_count: 3
  slug: sap-bydesign-customer-quote-create
- name: CustomerQuote
  property_count: 8
  slug: sap-bydesign-customer-quote
- name: HouseBankAccount
  property_count: 5
  slug: sap-bydesign-house-bank-account
- name: InboundDeliveryCreate
  property_count: 2
  slug: sap-bydesign-inbound-delivery-create
- name: InboundDelivery
  property_count: 5
  slug: sap-bydesign-inbound-delivery
- name: Lead
  property_count: 6
  slug: sap-bydesign-lead
- name: MaterialCreate
  property_count: 4
  slug: sap-bydesign-material-create
- name: Material
  property_count: 9
  slug: sap-bydesign-material
- name: ODataServiceDocument
  property_count: 1
  slug: sap-bydesign-odata-service-document
- name: Opportunity
  property_count: 8
  slug: sap-bydesign-opportunity
- name: OutboundDelivery
  property_count: 5
  slug: sap-bydesign-outbound-delivery
- name: Payment
  property_count: 6
  slug: sap-bydesign-payment
- name: Project
  property_count: 7
  slug: sap-bydesign-project
- name: PurchaseOrder
  property_count: 7
  slug: sap-bydesign-purchase-order
- name: SalesOrder
  property_count: 9
  slug: sap-bydesign-sales-order
- name: SupplierInvoice
  property_count: 7
  slug: sap-bydesign-supplier-invoice
jsonld:
- class_count: 18
  name: Sap Bydesign Context
  property_count: 43
  slug: sap-bydesign-context
- class_count: 0
  name: Sap Bydesign Context
  property_count: 0
  slug: sap-bydesign
layout: provider
modified: '2026-08-21'
name: SAP Business ByDesign
nav: Providers
network: true
overview: 'SAP Business ByDesign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analytics API, CRM API, Financials API, and 8 more. Tagged areas include ERP, Cloud, Mid-Market, Finance, and CRM.


  The SAP Business ByDesign catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  SAP Business ByDesign''s developer surface includes getting-started guide, authentication, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: SAP Business ByDesign Plans Pricing
  plan_count: 0
  slug: sap-bydesign-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: SAP Business ByDesign Rate Limits
  slug: sap-bydesign-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: SAP Business ByDesign API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 6
  slug: sap-bydesign-rules
scopes:
- name: SAP Business ByDesign Scopes
  scope_count: 1
  slug: sap-bydesign-scopes
  summary_line: 1 scope · clientCredentials/saml2Bearer
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.2
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-bydesign/sap-bydesign-2026-06-20T193421.png
security:
- kind: authentication
  name: SAP Business ByDesign Authentication
  slug: sap-bydesign-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SAP Business ByDesign Domain Security
  slug: sap-bydesign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP Business ByDesign Vulnerability Disclosure
  slug: sap-bydesign-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-bydesign
tags:
- ERP
- Cloud
- Mid-Market
- Finance
- CRM
- Procurement
- Supply Chain
- Project Management
- OData
- SOAP
- SAP
website: https://www.sap.com/products/erp/business-bydesign.html
---
