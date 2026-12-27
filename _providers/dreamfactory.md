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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: DreamFactory Agentic Access
  operation_count: 51
  slug: dreamfactory-agentic-access
  summary_line: 51 operations · 27 acting · 1 human-in-the-loop
api_count: 16
apis:
- description: The DreamFactory System API provides administrative management capabilities for DreamFactory instances. It allows managing services, apps, roles, users, CORS configurations, email templates, environme
  name: DreamFactory System API
  slug: system-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: System administrator management
  name: DreamFactory Admin API
  slug: dreamfactory-admin-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Application and API key management
  name: DreamFactory App API
  slug: dreamfactory-app-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Cross-Origin Resource Sharing configuration
  name: DreamFactory CORS API
  slug: dreamfactory-cors-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Custom settings management
  name: DreamFactory Custom API
  slug: dreamfactory-custom-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Environment information
  name: DreamFactory Environment API
  slug: dreamfactory-environment-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Event management
  name: DreamFactory Event API
  slug: dreamfactory-event-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: API rate limiting management
  name: DreamFactory Limit API
  slug: dreamfactory-limit-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Lookup key management
  name: DreamFactory Lookup API
  slug: dreamfactory-lookup-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Package import and export
  name: DreamFactory Package API
  slug: dreamfactory-package-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Role-based access control management
  name: DreamFactory Role API
  slug: dreamfactory-role-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Script type discovery
  name: DreamFactory ScriptType API
  slug: dreamfactory-scripttype-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Service type discovery
  name: DreamFactory ServiceType API
  slug: dreamfactory-servicetype-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: User management
  name: DreamFactory User API
  slug: dreamfactory-user-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Application group management
  name: DreamFactory App Group API
  slug: dreamfactory-app-group-api
- baseURL: https://{instance}/api/v2/system
  baseurl_source: declared
  description: Email template management
  name: DreamFactory Email Template API
  slug: dreamfactory-email-template-api
artifact_total: 108
asyncapis:
- description: Asynchronous event model for the DreamFactory System API. DreamFactory provides a comprehensive event scripting system that fires events before and after every API call, allowing server-side scripts (
  name: DreamFactory System API Events
  slug: dreamfactory-system-api-asyncapi
collections:
- collection_type: open
  name: DreamFactory System Admin API
  slug: open-dreamfactory-admin-api
- collection_type: open
  name: DreamFactory System Admin App API
  slug: open-dreamfactory-app-api
- collection_type: open
  name: DreamFactory System Admin AppGroup API
  slug: open-dreamfactory-appgroup-api
- collection_type: open
  name: DreamFactory System Admin CORS API
  slug: open-dreamfactory-cors-api
- collection_type: open
  name: DreamFactory System Admin Custom API
  slug: open-dreamfactory-custom-api
- collection_type: open
  name: DreamFactory System Admin EmailTemplate API
  slug: open-dreamfactory-emailtemplate-api
- collection_type: open
  name: DreamFactory System Admin Environment API
  slug: open-dreamfactory-environment-api
- collection_type: open
  name: DreamFactory System Admin Event API
  slug: open-dreamfactory-event-api
- collection_type: open
  name: DreamFactory System Admin Limit API
  slug: open-dreamfactory-limit-api
- collection_type: open
  name: DreamFactory System Admin Lookup API
  slug: open-dreamfactory-lookup-api
- collection_type: open
  name: DreamFactory System Admin Package API
  slug: open-dreamfactory-package-api
- collection_type: open
  name: DreamFactory System Admin Role API
  slug: open-dreamfactory-role-api
- collection_type: open
  name: DreamFactory System Admin ScriptType API
  slug: open-dreamfactory-scripttype-api
- collection_type: open
  name: DreamFactory System Admin ServiceType API
  slug: open-dreamfactory-servicetype-api
- collection_type: open
  name: DreamFactory Admin System API
  slug: open-dreamfactory-system-api
- collection_type: open
  name: DreamFactory System Admin User API
  slug: open-dreamfactory-user-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dreamfactory/overview
- group: commercial
  href: https://artifacts.apis.io/dreamfactory/plans/dreamfactory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreamfactory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dreamfactory/rate-limits/dreamfactory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dreamfactory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dreamfactory/finops/dreamfactory-finops.yml
  title: ''
  type: FinOps
  url: finops/dreamfactory-finops.yml
- group: other
  href: https://artifacts.apis.io/dreamfactory/capabilities/dreamfactory-capability-edges.yml
  title: DreamFactory Business Capability Map
  type: CapabilityMap
  url: capabilities/dreamfactory-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dreamfactory/agentic-access/dreamfactory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dreamfactory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dreamfactory/security/dreamfactory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamfactory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dreamfactory/authentication/dreamfactory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dreamfactory-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dreamfactory-software
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/dreamfactorysoftware
- group: company
  title: DreamFactory | Code Automation for Generating REST APIs
  type: Website
  url: https://www.dreamfactory.com/
- group: docs
  title: DreamFactory Docs | DreamFactory Docs
  type: Documentation
  url: https://docs.dreamfactory.com/
- group: other
  title: Customer Use Cases | DreamFactory
  type: CaseStudies
  url: https://www.dreamfactory.com/stories
- group: other
  title: Whitepapers | DreamFactory
  type: WhitePapers
  url: https://www.dreamfactory.com/resources/whitepapers
- group: company
  title: Blog
  type: Blog
  url: https://blog.dreamfactory.com/
- group: docs
  title: Getting Started With DreamFactory | DreamFactory
  type: Guide
  url: https://guide.dreamfactory.com/docs/
- group: company
  title: Partners | DreamFactory
  type: Partners
  url: https://www.dreamfactory.com/partners
- group: operate
  title: Support Center | DreamFactory
  type: Support
  url: https://www.dreamfactory.com/support
- group: commercial
  title: Terms of Use | DreamFactory
  type: TermsOfService
  url: https://www.dreamfactory.com/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.dreamfactory.com/privacy-policy
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.dreamfactory.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/dreamfactory/terms/dreamfactory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dreamfactory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dreamfactory/privacy/dreamfactory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dreamfactory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dreamfactory/eligibility/dreamfactory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dreamfactory-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dreamfactory/data-license/dreamfactory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dreamfactory-data-license.yml
created: '2025-06-05'
description: Automate the building, securing, and documenting of REST APIs for data products with built-in enterprise security on bare-metal, VMs, or containers.
features:
- name: Customer Hosted
- name: Application Migration
- name: API Publishing
- name: Admin Console
- name: Database API Generation
- name: Network API Generation
- name: Expert SQL Support
- name: Unlimited API Creation
- name: Unlimited API Volume
- name: Live API Docs
- name: Security
- name: Logging
- name: Reporting
- name: Role-Based Access Control (Rbac)
- name: API Key Management
- name: Service Side Scripting
- name: SOAP to REST
finops:
- has_sources: false
  method: generated
  name: DreamFactory Finops
  primary_unit: request
  service_category: API
  slug: dreamfactory-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dreamfactory.png
integrations:
- name: Alloydb
- name: Apache Hive
- name: AWS S3
- name: Azure Documentdb
- name: Azure Table Storage
- name: Azureblob
- name: Cassandra
- name: Cosmosdb
- name: Couchdb
- name: Databricks
- name: Dremio
- name: Dynamodb
- name: Firebird
- name: Ftp/Sftp
- name: Gridfs
- name: IBM DB2
- name: IBM Informix
- name: Local Storage
- name: Mariadb
- name: Mongodb
- name: Mysql
- name: Oracle
- name: Postgresql
- name: Rackspace Cloud Files
- name: Redshift
- name: Salesforce
- name: Sap SQL Anywhere
- name: Singlestore
- name: Snowflake
- name: SQL Server
- name: Sqlite
json_schemas:
- name: DreamFactory Admin
  property_count: 8
  slug: dreamfactory-admin
- name: DreamFactory App
  property_count: 9
  slug: dreamfactory-app
- name: DreamFactory Role
  property_count: 7
  slug: dreamfactory-role
- name: DreamFactory Service
  property_count: 9
  slug: dreamfactory-service
- name: DreamFactory User
  property_count: 9
  slug: dreamfactory-user
jsonld:
- class_count: 0
  name: Dreamfactory Context
  property_count: 5
  slug: dreamfactory-context
layout: provider
modified: '2026-05-19'
name: DreamFactory
nav: Providers
network: true
overview: 'DreamFactory is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including System API, Admin API, App API, and 13 more. Tagged areas include Automation, Deployment, Documentation, Generation, and Security.


  The DreamFactory catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  DreamFactory''s developer surface includes authentication, documentation, engineering blog, support, and 21 more developer resources.'
plans:
- name: DreamFactory Plans Pricing
  plan_count: 3
  slug: dreamfactory-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: DreamFactory Rate Limits
  slug: dreamfactory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: DreamFactory — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 3
  slug: dreamfactory-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DreamFactory — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dreamfactory-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.66
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 77.2
    developer_ergonomics: 29.1
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dreamfactory/dreamfactory-2026-06-20T180322.png
security:
- kind: authentication
  name: DreamFactory Authentication
  slug: dreamfactory-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DreamFactory Domain Security
  slug: dreamfactory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreamfactory
tags:
- Automation
- Deployment
- Documentation
- Generation
- Security
use_cases:
- name: API Generation
- name: API Management
- name: Api-First Development and Microservices
- name: Data Centralization
- name: Data Ingestion
- name: Data Integration and Migration
- name: Data Security
- name: Iot and Device Management
- name: Legacy System Modernization
- name: Microservices Architecture
- name: Mobile and Web App Development
- name: Restful API Access
- name: Secure Data Exchange
website: https://www.dreamfactory.com/
---
