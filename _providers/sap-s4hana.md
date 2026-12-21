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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SAP S/4HANA Agentic Access
  operation_count: 15
  slug: sap-s4hana-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: spec
  description: Operations on header and item partner functions
  name: SAP S/4HANA Partners API
  slug: sap-s4hana-partners-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: spec
  description: Operations on header and item pricing elements
  name: SAP S/4HANA Pricing Elements API
  slug: sap-s4hana-pricing-elements-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: spec
  description: Operations on sales order line items
  name: SAP S/4HANA Sales Order Items API
  slug: sap-s4hana-sales-order-items-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: spec
  description: Operations on sales order header records
  name: SAP S/4HANA Sales Orders API
  slug: sap-s4hana-sales-orders-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: spec
  description: Operations on item schedule lines for delivery scheduling
  name: SAP S/4HANA Schedule Lines API
  slug: sap-s4hana-schedule-lines-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: spec
  description: Operations on header and item text records
  name: SAP S/4HANA Text API
  slug: sap-s4hana-text-api
artifact_total: 97
collections:
- collection_type: open
  name: SAP S/4HANA Sales Order Partners API
  slug: open-sap-s4hana-partners-api
- collection_type: open
  name: SAP S/4HANA Sales Order Partners Pricing Elements API
  slug: open-sap-s4hana-pricing-elements-api
- collection_type: open
  name: SAP S/4HANA Sales Order Partners Sales Order Items API
  slug: open-sap-s4hana-sales-order-items-api
- collection_type: open
  name: SAP S/4HANA Sales Order API
  slug: open-sap-s4hana-sales-order
- collection_type: open
  name: SAP S/4HANA Sales Order Partners Sales Orders API
  slug: open-sap-s4hana-sales-orders-api
- collection_type: open
  name: SAP S/4HANA Sales Order Partners Schedule Lines API
  slug: open-sap-s4hana-schedule-lines-api
- collection_type: open
  name: SAP S/4HANA Sales Order Partners Text API
  slug: open-sap-s4hana-text-api
common:
- group: agent
  href: https://artifacts.apis.io/sap-s4hana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/rules/sap-s4hana-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-s4hana-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/rules/sap-s4hana-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-s4hana-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/rules/sap-s4hana-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-s4hana-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/json-ld/sap-s4hana-sales-order-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-s4hana-sales-order-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-s4hana/vocabulary/sap-s4hana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-s4hana-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/data-model/sap-s4hana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-s4hana-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/security/sap-s4hana-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-s4hana-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/errors/sap-s4hana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-s4hana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-s4hana/conformance/sap-s4hana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-s4hana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-s4hana/llms/sap-s4hana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-s4hana-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-s4hana/a2a/sap-s4hana-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-s4hana-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-sap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-sap-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-s4hana-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-s4hana/well-known/sap-s4hana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-s4hana-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-s4hana/hosts/sap-s4hana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-s4hana-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-s4hana/vendors/sap-s4hana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-s4hana-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sap.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-s4hana/overview
- group: commercial
  href: https://artifacts.apis.io/sap-s4hana/plans/sap-s4hana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-s4hana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-s4hana/rate-limits/sap-s4hana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-s4hana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-s4hana/finops/sap-s4hana-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-s4hana-finops.yml
- group: company
  title: ''
  type: Website
  url: https://sap.com
- group: other
  href: https://artifacts.apis.io/sap-s4hana/capabilities/sap-s4hana-capability-edges.yml
  title: SAP S/4HANA Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-s4hana-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sap-s4hana/agentic-access/sap-s4hana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-s4hana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/security/sap-s4hana-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-s4hana-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/security/sap-s4hana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-s4hana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/authentication/sap-s4hana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-s4hana-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-s4hana/scopes/sap-s4hana-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-s4hana-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/sap-s-4hana
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/0f69f8fb28ac4bf48d2b57b9637e81fa/1e45cfd73e814aa6b1a1118e2c1d3cec.html
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/0f69f8fb28ac4bf48d2b57b9637e81fa/26f2b5aa3f3a4019b7d08978095b9e6a.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.sap.com/releasenotes
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/trust-center/agreements/cloud/cloud-services.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: other
  title: ''
  type: API Catalog
  url: https://api.sap.com/products/SAPS4HANACloud/apis/all
- group: build
  title: ''
  type: API Packages
  url: https://api.sap.com/products/SAPS4HANACloud/apis/packages
- group: other
  title: ''
  type: OData V4 APIs
  url: https://api.sap.com/products/SAPS4HANACloud/apis/ODATAV4
- group: other
  title: ''
  type: REST APIs
  url: https://api.sap.com/products/SAPS4HANACloud/apis/REST
- group: other
  title: ''
  type: On-Premise API Catalog
  url: https://api.sap.com/products/SAPS4HANA/apis/all
- group: build
  title: ''
  type: On-Premise API Packages
  url: https://api.sap.com/products/SAPS4HANA/apis/packages
- group: other
  title: ''
  type: Private Edition APIs
  url: https://api.sap.com/products/SAPS4HANACloudPrivateEdition/apis/packages
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-apis-and-where-to-find-them/ba-p/13723939
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/cloud-trust-center/cloud-service-status.html
- group: other
  href: https://artifacts.apis.io/sap-s4hana/privacy/sap-s4hana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-s4hana-privacy-policy.yml
created: '2024-01-15'
description: Collection of SAP S/4HANA Cloud and On-Premise APIs for enterprise resource planning.
examples:
- key_count: 1
  name: SAP S/4HANA Sales Order O Data Error Example
  slug: sap-s4hana-sales-order-o-data-error-example
- key_count: 20
  name: SAP S/4HANA Sales Order Sales Order Create Example
  slug: sap-s4hana-sales-order-sales-order-create-example
- key_count: 59
  name: SAP S/4HANA Sales Order Sales Order Example
  slug: sap-s4hana-sales-order-sales-order-example
- key_count: 6
  name: SAP S/4HANA Sales Order Sales Order Header Partner Example
  slug: sap-s4hana-sales-order-sales-order-header-partner-example
- key_count: 29
  name: SAP S/4HANA Sales Order Sales Order Header Prcg Elmnt Example
  slug: sap-s4hana-sales-order-sales-order-header-prcg-elmnt-example
- key_count: 20
  name: SAP S/4HANA Sales Order Sales Order Item Create Example
  slug: sap-s4hana-sales-order-sales-order-item-create-example
- key_count: 55
  name: SAP S/4HANA Sales Order Sales Order Item Example
  slug: sap-s4hana-sales-order-sales-order-item-example
- key_count: 5
  name: SAP S/4HANA Sales Order Sales Order Item Partner Example
  slug: sap-s4hana-sales-order-sales-order-item-partner-example
- key_count: 19
  name: SAP S/4HANA Sales Order Sales Order Item Prcg Elmnt Example
  slug: sap-s4hana-sales-order-sales-order-item-prcg-elmnt-example
- key_count: 5
  name: SAP S/4HANA Sales Order Sales Order Item Text Example
  slug: sap-s4hana-sales-order-sales-order-item-text-example
- key_count: 11
  name: SAP S/4HANA Sales Order Sales Order Item Update Example
  slug: sap-s4hana-sales-order-sales-order-item-update-example
- key_count: 13
  name: SAP S/4HANA Sales Order Sales Order Schedule Line Example
  slug: sap-s4hana-sales-order-sales-order-schedule-line-example
- key_count: 4
  name: SAP S/4HANA Sales Order Sales Order Text Example
  slug: sap-s4hana-sales-order-sales-order-text-example
- key_count: 11
  name: SAP S/4HANA Sales Order Sales Order Update Example
  slug: sap-s4hana-sales-order-sales-order-update-example
features:
- description: RESTful APIs following OData protocol for standardized CRUD operations and query capabilities.
  name: OData V2 and V4 APIs
- description: Create complex documents with header and dependent entities in a single API request.
  name: Deep Insert
- description: ETag-based concurrency control to prevent conflicting updates to business documents.
  name: Optimistic Concurrency
- description: Synchronous API access to live ERP data for real-time business process integration.
  name: Real-Time Integration
- description: APIs spanning finance, sales, procurement, logistics, manufacturing, and HR modules.
  name: Multi-Module Coverage
finops:
- has_sources: true
  method: generated
  name: SAP S/4HANA Finops
  primary_unit: ''
  service_category: ERP
  slug: sap-s4hana-finops
  template: false
integrations:
- description: Native integration with SAP BTP for extensions, analytics, and AI/ML capabilities.
  name: SAP Business Technology Platform
- description: Pre-built integration flows for connecting S/4HANA with third-party applications.
  name: SAP Integration Suite
- description: Integration with Excel and Outlook for business data analysis and communication workflows.
  name: Microsoft Office
json_schemas:
- name: ODataError
  property_count: 1
  slug: sap-s4hana-odataerror
- name: ODataError
  property_count: 1
  slug: sap-s4hana-sales-order-o-data-error
- name: SalesOrderCreate
  property_count: 20
  slug: sap-s4hana-sales-order-sales-order-create
- name: SalesOrderHeaderPartner
  property_count: 6
  slug: sap-s4hana-sales-order-sales-order-header-partner
- name: SalesOrderHeaderPrcgElmnt
  property_count: 29
  slug: sap-s4hana-sales-order-sales-order-header-prcg-elmnt
- name: SalesOrderItemCreate
  property_count: 20
  slug: sap-s4hana-sales-order-sales-order-item-create
- name: SalesOrderItemPartner
  property_count: 5
  slug: sap-s4hana-sales-order-sales-order-item-partner
- name: SalesOrderItemPrcgElmnt
  property_count: 19
  slug: sap-s4hana-sales-order-sales-order-item-prcg-elmnt
- name: SalesOrderItem
  property_count: 55
  slug: sap-s4hana-sales-order-sales-order-item
- name: SalesOrderItemText
  property_count: 5
  slug: sap-s4hana-sales-order-sales-order-item-text
- name: SalesOrderItemUpdate
  property_count: 11
  slug: sap-s4hana-sales-order-sales-order-item-update
- name: SalesOrderScheduleLine
  property_count: 13
  slug: sap-s4hana-sales-order-sales-order-schedule-line
- name: SalesOrder
  property_count: 59
  slug: sap-s4hana-sales-order-sales-order
- name: SalesOrderText
  property_count: 4
  slug: sap-s4hana-sales-order-sales-order-text
- name: SalesOrderUpdate
  property_count: 11
  slug: sap-s4hana-sales-order-sales-order-update
- name: SAP S/4HANA Sales Order
  property_count: 1
  slug: sap-s4hana-sales-order
- name: SalesOrder
  property_count: 59
  slug: sap-s4hana-salesorder
- name: SalesOrderCreate
  property_count: 20
  slug: sap-s4hana-salesordercreate
- name: SalesOrderHeaderPartner
  property_count: 6
  slug: sap-s4hana-salesorderheaderpartner
- name: SalesOrderHeaderPrcgElmnt
  property_count: 29
  slug: sap-s4hana-salesorderheaderprcgelmnt
- name: SalesOrderItem
  property_count: 55
  slug: sap-s4hana-salesorderitem
- name: SalesOrderItemCreate
  property_count: 20
  slug: sap-s4hana-salesorderitemcreate
- name: SalesOrderItemPartner
  property_count: 5
  slug: sap-s4hana-salesorderitempartner
- name: SalesOrderItemPrcgElmnt
  property_count: 19
  slug: sap-s4hana-salesorderitemprcgelmnt
- name: SalesOrderItemText
  property_count: 5
  slug: sap-s4hana-salesorderitemtext
- name: SalesOrderItemUpdate
  property_count: 11
  slug: sap-s4hana-salesorderitemupdate
- name: SalesOrderScheduleLine
  property_count: 13
  slug: sap-s4hana-salesorderscheduleline
- name: SalesOrderText
  property_count: 4
  slug: sap-s4hana-salesordertext
- name: SalesOrderUpdate
  property_count: 11
  slug: sap-s4hana-salesorderupdate
json_structures:
- name: SAP S/4HANA Sales Order O Data Error Structure
  property_count: 1
  slug: sap-s4hana-sales-order-o-data-error-structure
- name: SAP S/4HANA Sales Order Sales Order Create Structure
  property_count: 20
  slug: sap-s4hana-sales-order-sales-order-create-structure
- name: SAP S/4HANA Sales Order Sales Order Header Partner Structure
  property_count: 6
  slug: sap-s4hana-sales-order-sales-order-header-partner-structure
- name: SAP S/4HANA Sales Order Sales Order Header Prcg Elmnt Structure
  property_count: 29
  slug: sap-s4hana-sales-order-sales-order-header-prcg-elmnt-structure
- name: SAP S/4HANA Sales Order Sales Order Item Create Structure
  property_count: 20
  slug: sap-s4hana-sales-order-sales-order-item-create-structure
- name: SAP S/4HANA Sales Order Sales Order Item Partner Structure
  property_count: 5
  slug: sap-s4hana-sales-order-sales-order-item-partner-structure
- name: SAP S/4HANA Sales Order Sales Order Item Prcg Elmnt Structure
  property_count: 19
  slug: sap-s4hana-sales-order-sales-order-item-prcg-elmnt-structure
- name: SAP S/4HANA Sales Order Sales Order Item Structure
  property_count: 55
  slug: sap-s4hana-sales-order-sales-order-item-structure
- name: SAP S/4HANA Sales Order Sales Order Item Text Structure
  property_count: 5
  slug: sap-s4hana-sales-order-sales-order-item-text-structure
- name: SAP S/4HANA Sales Order Sales Order Item Update Structure
  property_count: 11
  slug: sap-s4hana-sales-order-sales-order-item-update-structure
- name: SAP S/4HANA Sales Order Sales Order Schedule Line Structure
  property_count: 13
  slug: sap-s4hana-sales-order-sales-order-schedule-line-structure
- name: SAP S/4HANA Sales Order Sales Order Structure
  property_count: 59
  slug: sap-s4hana-sales-order-sales-order-structure
- name: SAP S/4HANA Sales Order Sales Order Text Structure
  property_count: 4
  slug: sap-s4hana-sales-order-sales-order-text-structure
- name: SAP S/4HANA Sales Order Sales Order Update Structure
  property_count: 11
  slug: sap-s4hana-sales-order-sales-order-update-structure
- name: SAP S/4HANA Structure
  property_count: 0
  slug: sap-s4hana-structure
jsonld:
- class_count: 10
  name: Sap S4Hana Context
  property_count: 14
  slug: sap-s4hana-context
- class_count: 0
  name: Sap S4Hana Sales Order Context
  property_count: 0
  slug: sap-s4hana-sales-order-context
layout: provider
modified: '2026-09-16'
name: SAP S/4HANA
nav: Providers
network: true
overview: 'SAP S/4HANA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Partners API, Pricing Elements API, Sales Order Items API, and 3 more. Tagged areas include Business Applications, Cloud, ERP, Finance, and Human Resources.


  The SAP S/4HANA catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  SAP S/4HANA''s developer surface includes documentation, authentication, developer portal, getting-started guide, changelog, support, and 48 more developer resources.'
plans:
- name: SAP S/4HANA Plans Pricing
  plan_count: 1
  slug: sap-s4hana-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: SAP S/4HANA Rate Limits
  slug: sap-s4hana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SAP S/4HANA — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: sap-s4hana-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SAP S/4HANA API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: sap-s4hana-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: SAP S/4HANA API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 9
  slug: sap-s4hana-spectral-rules
scopes:
- name: SAP S/4HANA Scopes
  scope_count: 1
  slug: sap-s4hana-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 18.8
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.51
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 76.1
    developer_ergonomics: 16.9
    discoverability: 53.6
    operational_transparency: 33.3
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-s4hana/sap-s4hana-2026-06-20T193430.png
security:
- kind: authentication
  name: SAP S/4HANA Authentication
  slug: sap-s4hana-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SAP S/4HANA Domain Security
  slug: sap-s4hana-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SAP S/4HANA Vulnerability Disclosure
  slug: sap-s4hana-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sap-s4hana-create-sales-order
  slug: sap-s4hana-create-sales-order
slug: sap-s4hana
tags:
- Business Applications
- Cloud
- ERP
- Finance
- Human Resources
- Inventory
- Logistics
- Manufacturing
- Plant Maintenance
- Procurement
- S/4HANA
- Sales
- SAP
use_cases:
- description: Automate the sales process from sales order creation through delivery and billing.
  name: Order-to-Cash
- description: Streamline procurement from purchase requisition through purchase order, receipt, and invoice.
  name: Procure-to-Pay
- description: Automate journal entries, cost center reporting, and GL account management for period close.
  name: Financial Close
- description: Track inbound and outbound deliveries, inventory movements, and material documents in real time.
  name: Supply Chain Visibility
website: https://sap.com
---
