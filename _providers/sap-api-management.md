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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: SAP API Management Agentic Access
  operation_count: 18
  slug: sap-api-management-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 1
apis:
- description: The SAP API Management API provides programmatic access to manage APIs, API products, developer portal settings, and access control through the SAP API Management platform on SAP Business Technology P
  name: SAP API Management API
  slug: sap-api-management
- description: The SAP API Business Hub Enterprise (also called API Management Developer Portal) API enables programmatic management of the self-service developer portal. It supports managing API catalog content, de
  name: SAP API Business Hub Enterprise API
  slug: sap-api-business-hub-enterprise
- description: The SAP API Management Analytics API provides access to API usage metrics, performance statistics, error rates, and traffic analytics for APIs managed on the SAP API Management platform. It supports b
  name: SAP API Management Analytics API
  slug: sap-api-management-analytics
- baseURL_template: https://{tenantUrl}/apiportal/api/1.0/Management.svc
  baseurl_source: spec_template
  description: Collections of APIs bundled as products for developer consumption
  name: SAP API Management API Products API
  slug: sap-api-management-api-products-api
- baseURL_template: https://{tenantUrl}/apiportal/api/1.0/Management.svc
  baseurl_source: spec_template
  description: Backend systems that provide APIs for SAP API Management
  name: SAP API Management API Providers API
  slug: sap-api-management-api-providers-api
- baseURL_template: https://{tenantUrl}/apiportal/api/1.0/Management.svc
  baseurl_source: spec_template
  description: Managed API proxies fronting backend services
  name: SAP API Management API Proxies API
  slug: sap-api-management-api-proxies-api
- baseURL_template: https://{tenantUrl}/apiportal/api/1.0/Management.svc
  baseurl_source: spec_template
  description: Developer applications consuming API products
  name: SAP API Management Applications API
  slug: sap-api-management-applications-api
- baseURL_template: https://{tenantUrl}/apiportal/api/1.0/Management.svc
  baseurl_source: spec_template
  description: Configuration key-value stores for policy runtime use
  name: SAP API Management Key Value Maps API
  slug: sap-api-management-key-value-maps-api
artifact_total: 35
collections:
- collection_type: postman
  name: SAP API Management API Portal API Products API
  slug: postman-sap-api-management-api-products-api
- collection_type: postman
  name: SAP API Management API Portal API Products API Providers API
  slug: postman-sap-api-management-api-providers-api
- collection_type: postman
  name: SAP API Management API Portal API Products API Proxies API
  slug: postman-sap-api-management-api-proxies-api
- collection_type: postman
  name: SAP API Management API Portal API Products Applications API
  slug: postman-sap-api-management-applications-api
- collection_type: postman
  name: SAP API Management API Portal API Products Key Value Maps API
  slug: postman-sap-api-management-key-value-maps-api
- collection_type: open
  name: SAP API Management API Portal API Products API
  slug: open-sap-api-management-api-products-api
- collection_type: open
  name: SAP API Management API Portal API Products API Providers API
  slug: open-sap-api-management-api-providers-api
- collection_type: open
  name: SAP API Management API Portal API Products API Proxies API
  slug: open-sap-api-management-api-proxies-api
- collection_type: open
  name: SAP API Management API Portal API Products Applications API
  slug: open-sap-api-management-applications-api
- collection_type: open
  name: SAP API Management API Portal API Products Key Value Maps API
  slug: open-sap-api-management-key-value-maps-api
- collection_type: open
  name: SAP API Management API Portal API
  slug: open-sap-api-management-portal
common:
- group: design
  href: https://artifacts.apis.io/sap-api-management/rules/sap-api-management-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-api-management-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-api-management/rules/sap-api-management-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-api-management-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-api-management/data-model/sap-api-management-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-api-management-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-api-management/security/sap-api-management-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-api-management-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-api-management/conformance/sap-api-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-api-management-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-api-management/llms/sap-api-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-api-management-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-api-management/a2a/sap-api-management-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-api-management-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-api-management-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-api-management/well-known/sap-api-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-api-management-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-api-management/hosts/sap-api-management-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-api-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-api-management/vendors/sap-api-management-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-api-management-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/sap-api-management/plans/sap-api-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-api-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-api-management/rate-limits/sap-api-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-api-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-api-management/finops/sap-api-management-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-api-management-finops.yml
- group: other
  href: https://artifacts.apis.io/sap-api-management/capabilities/sap-api-management-capability-edges.yml
  title: SAP API Management Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-api-management-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-api-management/overview
- group: agent
  href: https://artifacts.apis.io/sap-api-management/agentic-access/sap-api-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-api-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-api-management/security/sap-api-management-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-api-management-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-api-management/security/sap-api-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-api-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-api-management/authentication/sap-api-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-api-management-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-api-management/scopes/sap-api-management-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-api-management-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/sap-api-management
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/technology-platform/api-management.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/sap-api-management/sap-api-management/what-is-api-management
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/sap-api-management/sap-api-management/user-authentication
- group: company
  title: ''
  type: Blog
  url: https://blogs.sap.com/tags/73554900100700002381/
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com/topics/api-management
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP-samples
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/SAP/apibusinesshub-api-recipes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/agreements/policies/cloud-platform.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/sap-api-management
- group: design
  href: https://artifacts.apis.io/sap-api-management/vocabulary/sap-api-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-api-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-api-management/rules/sap-api-management-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sap-api-management-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-api-management/json-ld/sap-api-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-api-management-context.jsonld
- group: other
  href: https://artifacts.apis.io/sap-api-management/privacy/sap-api-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-api-management-privacy-policy.yml
coverage:
  checked: '2026-11-25'
  detail: The Business Accelerator Hub (api.sap.com) that publishes the APIMgmt contracts serves only a 793-byte JavaScript shell to every path, including its spec download, so no provider-hosted contract could be fetched beyond the tenant-templated specs already in the repo.
  evidence:
  - status: 200
    url: https://api.sap.com/api/APIMgmt/overview
  - status: 200
    url: https://help.sap.com/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-16'
description: SAP API Management is an API platform that enables organizations to design, import, publish, secure, and monitor APIs. It provides a self-service developer portal (API Business Hub Enterprise), OpenAPI-based API design tools, policy management, and access to the SAP Business Accelerator Hub for discovering and consuming SAP and partner APIs.
examples:
- key_count: 2
  name: SAP API Management Create Api Product Example
  slug: sap-api-management-create-api-product-example
- key_count: 2
  name: SAP API Management List Api Proxies Example
  slug: sap-api-management-list-api-proxies-example
finops:
- has_sources: true
  method: generated
  name: SAP API Management Finops
  primary_unit: ''
  service_category: API Management
  slug: sap-api-management-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-api-management.png
json_schemas:
- name: SAP API Management API Product
  property_count: 7
  slug: sap-api-management-api-product
- name: SAP API Management API Proxy
  property_count: 9
  slug: sap-api-management-api-proxy
json_structures:
- name: SAP API Management Api Proxy Structure
  property_count: 0
  slug: sap-api-management-api-proxy-structure
jsonld:
- class_count: 0
  name: Sap Api Management Context
  property_count: 12
  slug: sap-api-management-context
layout: provider
modified: '2026-08-21'
name: SAP API Management
nav: Providers
network: true
overview: 'SAP API Management publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Products API, API Providers API, API Proxies API, and 5 more. Tagged areas include API Management, Developer Portal, Developer Tools, Enterprise, and SAP.


  The SAP API Management catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SAP API Management''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, Stack Overflow tag, and 39 more developer resources.'
plans:
- name: SAP API Management Plans Pricing
  plan_count: 1
  slug: sap-api-management-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: SAP API Management Rate Limits
  slug: sap-api-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SAP API Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sap-api-management-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: SAP API Management API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: sap-api-management-rules
scopes:
- name: SAP API Management Scopes
  scope_count: 1
  slug: sap-api-management-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.38
  coverage:
    artifact_dirs: 37
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 61.3
    developer_ergonomics: 24.4
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-api-management/sap-api-management-2026-06-20T193414.png
security:
- kind: authentication
  name: SAP API Management Authentication
  slug: sap-api-management-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SAP API Management Domain Security
  slug: sap-api-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP API Management Vulnerability Disclosure
  slug: sap-api-management-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-api-management
tags:
- API Management
- Developer Portal
- Developer Tools
- Enterprise
- SAP
website: https://www.sap.com/products/technology-platform/api-management.html
---
