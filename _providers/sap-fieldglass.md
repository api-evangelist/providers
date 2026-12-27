---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    agent_card: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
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
- acting_count: 3
  human_in_the_loop: 0
  name: SAP Fieldglass Agentic Access
  operation_count: 14
  slug: sap-fieldglass-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 5
apis:
- description: Core REST API for SAP Fieldglass that allows clients to send and receive integrated data directly against the application. Supports upload (POST/PUT) and download (GET) of data in JSON and CSV formats
  name: SAP Fieldglass REST API
  slug: sap-fieldglass-rest-api
- description: SCIM-based identity management API for SAP Fieldglass enabling user provisioning, deprovisioning, and lifecycle management for workers, buyers, and suppliers across the contingent workforce platform.
  name: SAP Fieldglass Identity Management API
  slug: sap-fieldglass-identity-management-api
- description: Retrieves configurable pick list values from SAP Fieldglass for use in integration and data validation, including worker types, cost centers, regions, and other reference data.
  name: SAP Fieldglass Pick List Value Download API
  slug: sap-fieldglass-pick-list-value-download-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Approval API from SAP Fieldglass — 5 operation(s) for approval.
  name: SAP Fieldglass Approval API
  slug: sap-fieldglass-approval-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Audit Trail API from SAP Fieldglass — 1 operation(s) for audit trail.
  name: SAP Fieldglass Audit Trail API
  slug: sap-fieldglass-audit-trail-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Get Data API from SAP Fieldglass — 1 operation(s) for get data.
  name: SAP Fieldglass Get Data API
  slug: sap-fieldglass-get-data-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Get Entities API from SAP Fieldglass — 1 operation(s) for get entities.
  name: SAP Fieldglass Get Entities API
  slug: sap-fieldglass-get-entities-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Get Metadata API from SAP Fieldglass — 1 operation(s) for get metadata.
  name: SAP Fieldglass Get Metadata API
  slug: sap-fieldglass-get-metadata-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Get Providers API from SAP Fieldglass — 1 operation(s) for get providers.
  name: SAP Fieldglass Get Providers API
  slug: sap-fieldglass-get-providers-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Order Confirmation API from SAP Fieldglass — 1 operation(s) for order confirmation.
  name: SAP Fieldglass Order Confirmation API
  slug: sap-fieldglass-order-confirmation-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Reports API from SAP Fieldglass — 2 operation(s) for reports.
  name: SAP Fieldglass Reports API
  slug: sap-fieldglass-reports-api
- baseURL: https://www.fieldglass.net/api
  baseurl_source: declared
  description: The Results API from SAP Fieldglass — 1 operation(s) for results.
  name: SAP Fieldglass Results API
  slug: sap-fieldglass-results-api
artifact_total: 73
collections:
- collection_type: open
  name: Approval API
  slug: open-sap-fieldglass-approval-api
- collection_type: open
  name: Approval Audit Trail API
  slug: open-sap-fieldglass-audit-trail-api
- collection_type: open
  name: Approval Get Data API
  slug: open-sap-fieldglass-get-data-api
- collection_type: open
  name: Approval Get Entities API
  slug: open-sap-fieldglass-get-entities-api
- collection_type: open
  name: Approval Get Metadata API
  slug: open-sap-fieldglass-get-metadata-api
- collection_type: open
  name: Approval Get Providers API
  slug: open-sap-fieldglass-get-providers-api
- collection_type: open
  name: Approval Order Confirmation API
  slug: open-sap-fieldglass-order-confirmation-api
- collection_type: open
  name: Approval Reports API
  slug: open-sap-fieldglass-reports-api
- collection_type: open
  name: Approval Results API
  slug: open-sap-fieldglass-results-api
common:
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/lifecycle/sap-fieldglass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sap-fieldglass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/rules/sap-fieldglass-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-fieldglass-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/rules/sap-fieldglass-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-fieldglass-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/json-ld/sap-fieldglass-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-fieldglass-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/vocabulary/sap-fieldglass-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-fieldglass-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/data-model/sap-fieldglass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-fieldglass-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/security/sap-fieldglass-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-fieldglass-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/errors/sap-fieldglass-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-fieldglass-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-fieldglass/conformance/sap-fieldglass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-fieldglass-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-fieldglass/llms/sap-fieldglass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-fieldglass-llms.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-www-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-pages-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-pages-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-fieldglass-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-fieldglass/well-known/sap-fieldglass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-fieldglass-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-fieldglass/hosts/sap-fieldglass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-fieldglass-hosts.yml
- group: build
  href: https://artifacts.apis.io/sap-fieldglass/integrations/sap-fieldglass-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sap-fieldglass-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sap-fieldglass/vendors/sap-fieldglass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-fieldglass-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_FIELDGLASS_INTEGRATION/c6ead6ab232c43c4b6c2b0b0a29c21b9?locale=en-US&state=PRODUCTION&version=cloud
- group: other
  href: https://artifacts.apis.io/sap-fieldglass/capabilities/sap-fieldglass-capability-edges.yml
  title: SAP Fieldglass Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-fieldglass-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-fieldglass/agentic-access/sap-fieldglass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-fieldglass-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/security/sap-fieldglass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-fieldglass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/security/sap-fieldglass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-fieldglass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/authentication/sap-fieldglass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-fieldglass-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-fieldglass/scopes/sap-fieldglass-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-fieldglass-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/hcm/contingent-workforce-management.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_FIELDGLASS_INTEGRATION
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SAP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sapfieldglass/
- group: company
  title: ''
  type: Blog
  url: https://community.sap.com/t5/spend-management-blog-posts-by-sap/bg-p/spend-management-blog-posts-by-sap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sap.com/products/hcm/contingent-workforce-management/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: other
  title: ''
  type: X
  url: https://x.com/sapfieldglass
- group: commercial
  href: https://artifacts.apis.io/sap-fieldglass/plans/sap-fieldglass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-fieldglass-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-fieldglass/rate-limits/sap-fieldglass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-fieldglass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-fieldglass/finops/sap-fieldglass-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-fieldglass-finops.yml
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/SAP_FIELDGLASS_INTEGRATION
- group: other
  title: ''
  type: Hub
  url: https://api.sap.com/package/FieldglassAPI/overview
- group: other
  title: REST APIs
  type: Hub
  url: https://api.sap.com/package/FieldglassAPI/rest
- group: operate
  title: ''
  type: Community
  url: https://pages.community.sap.com/topics/spend-management/fieldglass
- group: operate
  title: ''
  type: Support
  url: https://help.sap.com/docs/SAP_Fieldglass
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fieldglass.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fieldglass.com/privacy-policy
created: '2026-06-13'
description: SAP Fieldglass is a cloud-based vendor management system (VMS) that enables organizations to manage their contingent workforce, services procurement, and external talent. It provides REST APIs for managing work orders, job postings, statements of work, worker profiles, time sheets, invoices, and external talent across more than 165 countries.
examples:
- key_count: 4
  name: SAP Fieldglass Analytics Examples
  slug: sap-fieldglass-analytics-examples
- key_count: 4
  name: SAP Fieldglass Approval Examples
  slug: sap-fieldglass-approval-examples
- key_count: 4
  name: SAP Fieldglass Audit Examples
  slug: sap-fieldglass-audit-examples
- key_count: 4
  name: SAP Fieldglass Bgcheck Examples
  slug: sap-fieldglass-bgcheck-examples
- key_count: 4
  name: SAP Fieldglass Odata Examples
  slug: sap-fieldglass-odata-examples
features:
- description: End-to-end management of contingent workers including job postings, work orders, time sheets, and invoicing.
  name: Contingent Workforce Management
- description: Manage service engagements and statements of work with suppliers and service providers.
  name: Services Procurement
- description: Source, engage, and manage external talent across gig workers and contractors in 165+ countries.
  name: External Talent Management
- description: Track and manage supplier relationships, rates, and performance for the external workforce.
  name: Vendor Management System
- description: Secure API access using OAuth 2.0 protocol supporting web server, installed, and client-side application scenarios.
  name: OAuth 2.0 Authentication
finops:
- has_sources: true
  method: generated
  name: SAP Fieldglass Finops
  primary_unit: ''
  service_category: Vendor Management / Human Capital Management
  slug: sap-fieldglass-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-fieldglass.png
integrations:
- description: Native integration with SAP ERP for purchase orders, invoices, cost centers, and financial data.
  name: SAP S/4HANA
- description: Total workforce management integration connecting internal and external talent management.
  name: SAP SuccessFactors
- description: Combined services procurement workflow connecting Ariba sourcing with Fieldglass worker management.
  name: SAP Ariba
json_schemas:
- name: SAP Fieldglass Business Analytics API - Error
  property_count: 3
  slug: sap-fieldglass-analytics-error
- name: SAP Fieldglass Business Analytics API - report
  property_count: 10
  slug: sap-fieldglass-analytics-report
- name: SAP Fieldglass Approval API - approvals
  property_count: 2
  slug: sap-fieldglass-approval-approvals
- name: SAP Fieldglass Approval API - Error
  property_count: 0
  slug: sap-fieldglass-approval-error
- name: SAP Fieldglass Approval API - Status
  property_count: 3
  slug: sap-fieldglass-approval-status
- name: approvals
  property_count: 2
  slug: sap-fieldglass-approvals
- name: SAP Fieldglass Audit Trail API - auditTrail
  property_count: 2
  slug: sap-fieldglass-audit-audittrail
- name: SAP Fieldglass Audit Trail API - Error
  property_count: 3
  slug: sap-fieldglass-audit-error
- name: auditTrail
  property_count: 2
  slug: sap-fieldglass-audit-trail
- name: SAP Fieldglass Background Check API - OrderConfirmation
  property_count: 4
  slug: sap-fieldglass-bgcheck-orderconfirmation
- name: SAP Fieldglass Background Check API - ResultConfirmation
  property_count: 2
  slug: sap-fieldglass-bgcheck-resultconfirmation
- name: Data
  property_count: 1
  slug: sap-fieldglass-data
- name: metaData
  property_count: 1
  slug: sap-fieldglass-meta-data
- name: SAP Fieldglass OData-Based Analytic API - Data
  property_count: 1
  slug: sap-fieldglass-odata-data
- name: SAP Fieldglass OData-Based Analytic API - Error
  property_count: 0
  slug: sap-fieldglass-odata-error
- name: SAP Fieldglass OData-Based Analytic API - metaData
  property_count: 1
  slug: sap-fieldglass-odata-metadata
- name: SAP Fieldglass OData-Based Analytic API - Providers
  property_count: 0
  slug: sap-fieldglass-odata-providers
- name: SAP Fieldglass OData-Based Analytic API - ServiceURL
  property_count: 1
  slug: sap-fieldglass-odata-serviceurl
- name: SAP Fieldglass OData-Based Analytic API - Status
  property_count: 3
  slug: sap-fieldglass-odata-status
- name: OrderConfirmation
  property_count: 4
  slug: sap-fieldglass-order-confirmation
- name: Providers
  property_count: 0
  slug: sap-fieldglass-providers
- name: report
  property_count: 10
  slug: sap-fieldglass-report
- name: ResultConfirmation
  property_count: 2
  slug: sap-fieldglass-result-confirmation
- name: ServiceURL
  property_count: 1
  slug: sap-fieldglass-service-url
jsonld:
- class_count: 10
  name: Sap Fieldglass Context
  property_count: 22
  slug: sap-fieldglass-context
layout: provider
modified: '2026-08-21'
name: SAP Fieldglass
nav: Providers
network: true
overview: 'SAP Fieldglass publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Approval API, Audit Trail API, Get Data API, and 9 more. Tagged areas include Contingent Workforce, External Talent, HCM, Services Procurement, and Statements of Work.


  The SAP Fieldglass catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SAP Fieldglass'' developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, support, and 41 more developer resources.'
plans:
- name: SAP Fieldglass Plans Pricing
  plan_count: 1
  slug: sap-fieldglass-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: SAP Fieldglass Rate Limits
  slug: sap-fieldglass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: SAP Fieldglass — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: sap-fieldglass-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SAP Fieldglass API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 5
  slug: sap-fieldglass-rules
scopes:
- name: SAP Fieldglass Scopes
  scope_count: 1
  slug: sap-fieldglass-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 44.3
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
    base: 41.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.31
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 11.6
    discoverability: 89.3
    operational_transparency: 38.1
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 88.9
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-fieldglass/sap-fieldglass-2026-06-20T193426.png
security:
- kind: authentication
  name: SAP Fieldglass Authentication
  slug: sap-fieldglass-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SAP Fieldglass Domain Security
  slug: sap-fieldglass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP Fieldglass Vulnerability Disclosure
  slug: sap-fieldglass-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-fieldglass
tags:
- Contingent Workforce
- External Talent
- HCM
- Services Procurement
- Statements of Work
- Vendor Management
- Workforce Management
use_cases:
- description: Create, manage, and track work orders for contingent workers through the full engagement lifecycle.
  name: Work Order Management
- description: Integrate services procurement statements of work with ERP and financial systems.
  name: Statement of Work Integration
- description: Access analytics and reporting data on external workforce spend, headcount, and performance.
  name: Workforce Analytics
- description: Automate worker onboarding and offboarding with SCIM-based identity management.
  name: Identity Provisioning
website: https://www.sap.com/products/hcm/contingent-workforce-management.html
---
