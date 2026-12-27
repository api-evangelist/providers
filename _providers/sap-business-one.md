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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SAP Business One Agentic Access
  operation_count: 15
  slug: sap-business-one-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- description: RESTful OData v4 API for SAP Business One on HANA exposing nearly all business objects (business partners, items, orders, invoices, journal entries, inventory, production) for POST/GET/PATCH/DELETE op
  name: SAP Business One Service Layer API
  slug: service-layer
- description: COM-based Data Interface API for the SQL Server edition of SAP Business One providing programmatic access to business objects, master data, and transactional documents. The companion DI Server exposes
  name: SAP Business One DI API
  slug: di-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The BusinessPartners('{CardCode}') API from SAP Business One — 1 operation(s) for businesspartners('{cardcode}').
  name: SAP Business One BusinessPartners('{CardCode}') API
  phrasing_intents:
  - id: getBusinessPartner
    intent: Get a business partner
    question: How do I look up a vendor or customer by CardCode?
  - id: updateBusinessPartner
    intent: Update a business partner
    question: How do I change a customer's address or credit limit?
  - id: deleteBusinessPartner
    intent: Delete a business partner
    question: Can I delete a customer or vendor from the company database?
  phrasing_ops: 3
  slug: sap-business-one-businesspartners-cardcode-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The CompanyService GetCompanyInfo API from SAP Business One — 1 operation(s) for companyservice getcompanyinfo.
  name: SAP Business One CompanyService GetCompanyInfo API
  phrasing_intents:
  - id: getCompanyInfo
    intent: Get the current company configuration
    question: What company configuration is my session connected to?
  phrasing_ops: 1
  slug: sap-business-one-companyservice-getcompanyinfo-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Invoices API from SAP Business One — 1 operation(s) for invoices.
  name: SAP Business One Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List accounts receivable invoices
    question: Which customer invoices are outstanding?
  - id: createInvoice
    intent: Create an accounts receivable invoice
    question: How do I invoice a customer for a sale?
  phrasing_ops: 2
  slug: sap-business-one-invoices-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Items API from SAP Business One — 1 operation(s) for items.
  name: SAP Business One Items API
  phrasing_intents:
  - id: listItems
    intent: List products and items
    question: What products are in my SAP Business One company?
  - id: createItem
    intent: Create a product item
    question: How do I add a new product to the item catalog?
  phrasing_ops: 2
  slug: sap-business-one-items-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Login API from SAP Business One — 1 operation(s) for login.
  name: SAP Business One Login API
  phrasing_intents:
  - id: login
    intent: Log in to the Service Layer and get a session
    question: How do I get a B1SESSION cookie to call the Service Layer?
  phrasing_ops: 1
  slug: sap-business-one-login-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Logout API from SAP Business One — 1 operation(s) for logout.
  name: SAP Business One Logout API
  phrasing_intents:
  - id: logout
    intent: End the current Service Layer session
    question: How do I log out of the Service Layer so my session cookie is cleared?
  phrasing_ops: 1
  slug: sap-business-one-logout-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Orders API from SAP Business One — 1 operation(s) for orders.
  name: SAP Business One Orders API
  phrasing_intents:
  - id: listOrders
    intent: List sales orders
    question: Which sales orders have been created in my company?
  - id: createOrder
    intent: Create a sales order
    question: How do I create a new sales order?
  phrasing_ops: 2
  slug: sap-business-one-orders-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Orders({DocEntry}) API from SAP Business One — 1 operation(s) for orders({docentry}).
  name: SAP Business One Orders({DocEntry}) API
  phrasing_intents:
  - id: getOrder
    intent: Get a sales order
    question: How do I look up a sales order by its document entry?
  phrasing_ops: 1
  slug: sap-business-one-orders-docentry-api
- baseURL: https://<load-balancer>:50000/b1s/v2
  baseurl_source: declared
  description: The Business Partners API from SAP Business One — 1 operation(s) for business partners.
  name: SAP Business One Business Partners API
  phrasing_intents:
  - id: listBusinessPartners
    intent: List business partners
    question: Which customers and vendors are in my company?
  - id: createBusinessPartner
    intent: Create a business partner
    question: How do I add a new customer or vendor?
  phrasing_ops: 2
  slug: sap-business-one-business-partners-api
artifact_total: 32
collections:
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners API
  slug: open-sap-business-one-businesspartners-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners BusinessPartners('{CardCode}') API
  slug: open-sap-business-one-businesspartners-cardcode-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners CompanyService GetCompanyInfo API
  slug: open-sap-business-one-companyservice-getcompanyinfo-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners Invoices API
  slug: open-sap-business-one-invoices-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners Items API
  slug: open-sap-business-one-items-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners Login API
  slug: open-sap-business-one-login-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners Logout API
  slug: open-sap-business-one-logout-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners Orders API
  slug: open-sap-business-one-orders-api
- collection_type: open
  name: SAP Business One Service Layer BusinessPartners Orders({DocEntry}) API
  slug: open-sap-business-one-orders-docentry-api
- collection_type: open
  name: SAP Business One Service Layer API
  slug: open-sap-business-one
common:
- group: other
  href: https://artifacts.apis.io/sap-business-one/a2a/sap-business-one-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-business-one-a2a.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sap.com/?original_fqdn=developer.sap.com
- group: design
  href: https://artifacts.apis.io/sap-business-one/rules/sap-business-one-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-business-one-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-business-one/json-ld/sap-business-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-business-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-business-one/vocabulary/sap-business-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-business-one-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sap-business-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sap-business-one/data-model/sap-business-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-business-one-data-model.yml
- group: design
  href: https://artifacts.apis.io/sap-business-one/conventions/sap-business-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sap-business-one-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sap-business-one/security/sap-business-one-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-business-one-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-business-one/lifecycle/sap-business-one-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sap-business-one-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sap-business-one/errors/sap-business-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-business-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-business-one/conformance/sap-business-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-business-one-conformance.yml
- group: other
  href: https://artifacts.apis.io/sap-business-one/overlays/sap-business-one-business-partners-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sap-business-one-business-partners-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sap-business-one/llms/sap-business-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-business-one-llms.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-news-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-news-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-me-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-learning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-learning-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-jobs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-jobs-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-business-one-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-business-one/well-known/sap-business-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-business-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-business-one/hosts/sap-business-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-business-one-hosts.yml
- group: build
  href: https://artifacts.apis.io/sap-business-one/integrations/sap-business-one-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sap-business-one-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sap-business-one/vendors/sap-business-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-business-one-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/JOULE_WORK/621104a90a01407fbb2d1613db39a54d/7dfe699ddd70472890a6ac80bee0e3ec.html?locale=en-US&state=PRODUCTION&version=CLOUD
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: other
  href: https://artifacts.apis.io/sap-business-one/capabilities/sap-business-one-capability-edges.yml
  title: SAP Business One Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-business-one-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-business-one/agentic-access/sap-business-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-business-one-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-business-one/security/sap-business-one-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-business-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-business-one/security/sap-business-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-business-one-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-business-one/authentication/sap-business-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-business-one-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/sap-business-one
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/erp/business-one.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_BUSINESS_ONE
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sap.com/products/erp/business-one.html
- group: start
  title: ''
  type: Signup
  url: https://www.sap.com/products/erp/business-one/contact.html
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com
- group: other
  title: ''
  type: Developer Resources
  url: https://api.sap.com
- group: build
  title: ''
  type: GitHub Samples
  url: https://github.com/SAP-samples
- group: company
  title: ''
  type: Blog
  url: https://news.sap.com/feed/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/ui-api-extension-for-sap-business-one-web-client
created: '2026-05-11'
description: SAP Business One is an affordable, on-premise or cloud ERP solution designed for small and midsize businesses, covering finance and accounting, purchasing, inventory, sales, CRM, production, and analytics in a single integrated application. It exposes programmatic access through the Service Layer, a modern REST/OData v4 API for the SAP HANA edition, alongside the legacy DI API and DI Server for SQL Server deployments. Authentication uses session-based login that returns a B1SESSION cookie used for subsequent OData calls against company databases.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-business-one.png
json_schemas:
- name: ODataCollection
  property_count: 3
  slug: sap-business-one-odata-collection
jsonld:
- class_count: 1
  name: Sap Business One Context
  property_count: 1
  slug: sap-business-one-context
layout: provider
modified: '2026-11-25'
name: SAP Business One
nav: Providers
network: true
overview: 'SAP Business One publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including BusinessPartners(''{CardCode}'') API, CompanyService GetCompanyInfo API, Invoices API, and 8 more. Tagged areas include ERP, Accounting, Inventory, CRM, and Small Business.


  The SAP Business One catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SAP Business One''s developer surface includes getting-started guide, authentication, documentation, pricing, signup flow, support, engineering blog, and 39 more developer resources.'
plans:
- name: SAP Business One Plans Pricing
  plan_count: 0
  slug: sap-business-one-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: SAP Business One Rate Limits
  slug: sap-business-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: SAP Business One API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: sap-business-one-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.83
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-business-one/sap-business-one-2026-06-20T193419.png
security:
- kind: authentication
  name: SAP Business One Authentication
  slug: sap-business-one-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SAP Business One Domain Security
  slug: sap-business-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP Business One Vulnerability Disclosure
  slug: sap-business-one-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: create-sales-order
  slug: sap-business-one-create-sales-order
  url: https://artifacts.apis.io/sap-business-one/skills/sap-business-one-create-sales-order.md
- name: invoice-customer
  slug: sap-business-one-invoice-customer
  url: https://artifacts.apis.io/sap-business-one/skills/sap-business-one-invoice-customer.md
slug: sap-business-one
tags:
- ERP
- Accounting
- Inventory
- CRM
- Small Business
- Midsize Business
- SAP
website: https://www.sap.com/products/erp/business-one.html
---
