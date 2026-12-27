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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Software AG Agentic Access
  operation_count: 19
  slug: software-ag-agentic-access
  summary_line: 19 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The webMethods Developer Portal provides a marketplace for publishing and discovering REST, SOAP, and OData APIs for third-party developers and partners. It enables developer onboarding, API subscript
  name: webMethods Developer Portal
  slug: webmethods-developer-portal
- description: The webMethods Integration Server is a comprehensive integration platform that enables connectivity between enterprise applications, databases, legacy systems, and cloud services. It provides flow ser
  name: webMethods Integration Server
  slug: webmethods-integration-server
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: Application and consumer management
  name: Software AG Applications API
  slug: software-ag-applications-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: Policy and scope management
  name: Software AG Policies API
  slug: software-ag-policies-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: API portal publishing operations
  name: Software AG Publishing API
  slug: software-ag-publishing-api
- baseURL: http://localhost:5555/rest/apigateway
  baseurl_source: spec
  description: API lifecycle management operations
  name: Software AG APIs API
  slug: software-ag-apis-api
artifact_total: 25
collections:
- collection_type: open
  name: webMethods API Gateway Service Management APIs API
  slug: open-software-ag-apis-api
- collection_type: open
  name: webMethods API Gateway Service Management APIs Applications API
  slug: open-software-ag-applications-api
- collection_type: open
  name: webMethods API Gateway Service Management APIs Policies API
  slug: open-software-ag-policies-api
- collection_type: open
  name: webMethods API Gateway Service Management APIs Publishing API
  slug: open-software-ag-publishing-api
- collection_type: open
  name: webMethods API Gateway Service Management API
  slug: open-webmethods-api-gateway
common:
- group: design
  href: https://artifacts.apis.io/software-ag/rules/webmethods-api-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/webmethods-api-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/software-ag/rules/software-ag-rules.yml
  title: ''
  type: Spectral
  url: rules/software-ag-rules.yml
- group: design
  href: https://artifacts.apis.io/software-ag/rules/software-ag-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/software-ag-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/software-ag/json-ld/software-ag-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/software-ag-context.jsonld
- group: design
  href: https://artifacts.apis.io/software-ag/vocabulary/software-ag-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/software-ag-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/software-ag/data-model/software-ag-data-model.yml
  title: ''
  type: DataModel
  url: data-model/software-ag-data-model.yml
- group: design
  href: https://artifacts.apis.io/software-ag/errors/software-ag-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/software-ag-problem-types.yml
- group: design
  href: https://artifacts.apis.io/software-ag/conformance/software-ag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/software-ag-conformance.yml
- group: agent
  href: https://artifacts.apis.io/software-ag/llms/software-ag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/software-ag-llms.txt
- group: auth
  href: https://artifacts.apis.io/software-ag/well-known/software-ag-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/software-ag-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/software-ag/well-known/software-ag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/software-ag-well-known.yml
- group: other
  href: https://artifacts.apis.io/software-ag/hosts/software-ag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/software-ag-hosts.yml
- group: build
  href: https://artifacts.apis.io/software-ag/integrations/software-ag-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/software-ag-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/software-ag/vendors/software-ag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/software-ag-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.softwareag.com/
- group: auth
  title: ''
  type: Security
  url: https://www.softwareag.com/de/blog/security/verschluesselung-entbindet-von-der-meldepflicht-3/
- group: company
  title: ''
  type: Newsroom
  url: https://www.softwareag.com/en/brand-center/media/
- group: commercial
  href: https://artifacts.apis.io/software-ag/plans/software-ag-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/software-ag-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/software-ag/rate-limits/software-ag-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/software-ag-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/software-ag/finops/software-ag-finops.yml
  title: ''
  type: FinOps
  url: finops/software-ag-finops.yml
- group: other
  href: https://artifacts.apis.io/software-ag/capabilities/software-ag-capability-edges.yml
  title: Software AG Business Capability Map
  type: CapabilityMap
  url: capabilities/software-ag-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SoftwareAG/webmethods-developer-portal/issues
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/SoftwareAG/webmethods-developer-portal/blob/main/LICENSE
- group: operate
  title: ''
  type: Support
  url: https://www.softwareag.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.softwareag.com/en/privacy/
- group: start
  title: ''
  type: Signup
  url: https://www.softwareag.com/free-trials/
- group: agent
  href: https://artifacts.apis.io/software-ag/agentic-access/software-ag-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/software-ag-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/software-ag/security/software-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/software-ag-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/software-ag/authentication/software-ag-authentication.yml
  title: ''
  type: Authentication
  url: authentication/software-ag-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.softwareag.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.softwareag.com/en/legal/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.softwareag.com/en/developer/
- group: company
  title: ''
  type: Website
  url: https://www.softwareag.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SoftwareAG
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.softwareag.com/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.softwareag.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/software-ag
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SoftwareAG
- group: other
  title: Web Methods
  type: Subsidiary
  url: https://apis.io/providers/web-methods/
- group: other
  href: https://artifacts.apis.io/software-ag/privacy/software-ag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/software-ag-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/softwareag/softwareag-skills
created: '2026-03-16'
description: Software AG (legal entity Software GmbH) builds mainframe and data-integration software - Adabas & Natural for high-performance applications on IBM Z, Linux or cloud, CONNX for data access, virtualization and movement (including a CONNX MCP Server Community Edition announced in November 2026), and JOPAZ for COBOL workload optimization. Its former webMethods integration and API management business, whose API Gateway REST APIs are catalogued here, was sold to IBM in 2024.
examples:
- key_count: 4
  name: Webmethods Create Api Example
  slug: webmethods-create-api-example
- key_count: 4
  name: Webmethods List Apis Example
  slug: webmethods-list-apis-example
finops:
- has_sources: true
  method: generated
  name: Software AG Finops
  primary_unit: ''
  service_category: Enterprise Integration
  slug: software-ag-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/software-ag.png
json_schemas:
- name: webMethods API
  property_count: 12
  slug: webmethods-api
json_structures:
- name: Webmethods Api Structure
  property_count: 0
  slug: webmethods-api-structure
jsonld:
- class_count: 0
  name: Software Ag Context
  property_count: 18
  slug: software-ag-context
layout: provider
modified: '2026-08-21'
name: Software AG
nav: Providers
network: true
overview: 'Software AG publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Applications API, Policies API, Publishing API, and 3 more. Tagged areas include API Management, Enterprise Integration, iPaaS, webMethods, and Integration Platform.


  The Software AG catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Software AG''s developer surface includes support, signup flow, authentication, developer portal, documentation, engineering blog, and 36 more developer resources.'
plans:
- name: Software AG Plans Pricing
  plan_count: 1
  slug: software-ag-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Software AG Rate Limits
  slug: software-ag-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Software AG — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: software-ag-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Software AG API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: software-ag-rules
- authorship: unmarked
  effective_rule_count: 12
  extends: []
  name: Software AG — webmethods api gateway rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 6
  slug: webmethods-api-gateway-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: base
      contribution: -4.59
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.83
  coverage:
    artifact_dirs: 33
    catalog_earned: 55.2
    catalog_earned_first_party: 0.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 43.5
    discoverability: 76.8
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 0.0
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/software-ag/software-ag-2026-06-20T194136.png
security:
- kind: authentication
  name: Software AG Authentication
  slug: software-ag-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Software AG Domain Security
  slug: software-ag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: software-ag
tags:
- API Management
- Enterprise Integration
- iPaaS
- webMethods
- Integration Platform
- API Gateway
website: https://www.softwareag.com/
---
