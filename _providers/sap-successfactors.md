---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SAP SuccessFactors Agentic Access
  operation_count: 9
  slug: sap-successfactors-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: OData V4 REST API for HXM Suite providing CRUD access to Employee Central, talent management, learning, and platform entities. Authentication uses OAuth 2.0 SAML bearer assertion or HTTP Basic.
  name: SAP SuccessFactors OData V4 API
  slug: odata-v4-api
- description: OData V2 REST API for HXM Suite covering Employee Central, Recruiting, Onboarding, Compensation, Learning, and platform foundation objects. Authentication uses OAuth 2.0 or HTTP Basic.
  name: SAP SuccessFactors OData V2 API
  slug: odata-v2-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The EmpEmployment API from SAP SuccessFactors — 1 operation(s) for empemployment.
  name: SAP SuccessFactors EmpEmployment API
  phrasing_intents:
  - id: listEmpEmployment
    intent: List employee employment records
    question: What job and employment records exist for an employee?
  - id: createEmpEmployment
    intent: Create an employment record
    question: How do I add a new job or employment record for an employee?
  phrasing_ops: 2
  slug: sap-successfactors-empemployment-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The EmpJob API from SAP SuccessFactors — 1 operation(s) for empjob.
  name: SAP SuccessFactors EmpJob API
  phrasing_intents:
  - id: listEmpJob
    intent: List employee job records
    question: Which job records exist for employees in my company?
  phrasing_ops: 1
  slug: sap-successfactors-empjob-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The FOCompany API from SAP SuccessFactors — 1 operation(s) for focompany.
  name: SAP SuccessFactors FOCompany API
  phrasing_intents:
  - id: listFOCompany
    intent: List foundation company objects
    question: Which company foundation objects exist in the tenant?
  phrasing_ops: 1
  slug: sap-successfactors-focompany-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The PerPerson API from SAP SuccessFactors — 1 operation(s) for perperson.
  name: SAP SuccessFactors PerPerson API
  phrasing_intents:
  - id: listPerPerson
    intent: List Employee Central persons
    question: Which employees are in our Employee Central system?
  phrasing_ops: 1
  slug: sap-successfactors-perperson-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The Upsert API from SAP SuccessFactors — 1 operation(s) for upsert.
  name: SAP SuccessFactors Upsert API
  phrasing_intents:
  - id: upsertEntities
    intent: Create or update Employee Central entities in one request
    question: How do I create or update several Employee Central records in a single request?
  phrasing_ops: 1
  slug: sap-successfactors-upsert-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The User API from SAP SuccessFactors — 1 operation(s) for user.
  name: SAP SuccessFactors User API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: How do I get a list of users in SuccessFactors?
  phrasing_ops: 1
  slug: sap-successfactors-user-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The User('{userId}') API from SAP SuccessFactors — 1 operation(s) for user('{userid}').
  name: SAP SuccessFactors User('{userId}') API
  phrasing_intents:
  - id: getUser
    intent: Get a user by user ID
    question: How do I look up a user's profile by their user ID?
  phrasing_ops: 1
  slug: sap-successfactors-user-userid-api
- baseURL: https://api.successfactors.com/odata/v4
  baseurl_source: declared
  description: The Oauth API from SAP SuccessFactors — 1 operation(s) for oauth.
  name: SAP SuccessFactors OAUTH API
  phrasing_intents:
  - id: getOAuthToken
    intent: Exchange a SAML assertion for an access token
    question: How do I get an OAuth access token from a SAML assertion?
  phrasing_ops: 1
  slug: sap-successfactors-oauth-api
- description: The SAP SuccessFactors HXM Suite OData API set (OData v2 and v4) provides programmatic access to Employee Central, Recruiting, Onboarding, Performance & Goals, Compensation, Learning, and other HXM en
  name: SAP SuccessFactors HXM Suite OData API
  slug: sap-successfactors-hxm-suite-odata-api
- description: The SFAPI is a SOAP Web Service for importing and exporting data to and from an SAP SuccessFactors instance, with generic create, read, update and delete operations on SFObjects plus metadata operatio
  name: SAP SuccessFactors SFAPI (SOAP)
  slug: sfapi
artifact_total: 30
collections:
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment API
  slug: open-sap-successfactors-empemployment-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment EmpJob API
  slug: open-sap-successfactors-empjob-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment FOCompany API
  slug: open-sap-successfactors-focompany-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment Oauth API
  slug: open-sap-successfactors-oauth-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment PerPerson API
  slug: open-sap-successfactors-perperson-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment Upsert API
  slug: open-sap-successfactors-upsert-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment User API
  slug: open-sap-successfactors-user-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData EmpEmployment User('{userId}') API
  slug: open-sap-successfactors-user-userid-api
- collection_type: open
  name: SAP SuccessFactors HXM Suite OData API
  slug: open-sap-successfactors
common:
- group: operate
  href: https://artifacts.apis.io/sap-successfactors/rate-limits/sap-successfactors-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-successfactors-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sap-successfactors/rules/sap-successfactors-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-successfactors-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-successfactors/json-ld/sap-successfactors-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-successfactors-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-successfactors/vocabulary/sap-successfactors-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-successfactors-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-successfactors/data-model/sap-successfactors-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-successfactors-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sap-successfactors/changelog/sap-successfactors-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sap-successfactors-changelog.yml
- group: design
  href: https://artifacts.apis.io/sap-successfactors/conventions/sap-successfactors-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sap-successfactors-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sap-successfactors/security/sap-successfactors-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-successfactors-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/sap-successfactors/lifecycle/sap-successfactors-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sap-successfactors-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sap-successfactors/lifecycle/sap-successfactors-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sap-successfactors-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sap-successfactors/conformance/sap-successfactors-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-successfactors-conformance.yml
- group: other
  href: https://artifacts.apis.io/sap-successfactors/overlays/sap-successfactors-empemployment-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sap-successfactors-empemployment-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sap-successfactors/well-known/sap-successfactors-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-successfactors-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-successfactors/well-known/sap-successfactors-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-successfactors-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-successfactors/well-known/sap-successfactors-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-successfactors-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-successfactors/hosts/sap-successfactors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-successfactors-hosts.yml
- group: build
  href: https://artifacts.apis.io/sap-successfactors/integrations/sap-successfactors-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sap-successfactors-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sap-successfactors/vendors/sap-successfactors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-successfactors-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/successfactors-platform/extensibility-in-successfactors-using-btp-extensibility-wizard/creating-extensions-in-sap-onboarding?locale=en-US&state=PRODUCTION&version=2611
- group: other
  href: https://artifacts.apis.io/sap-successfactors/capabilities/sap-successfactors-capability-edges.yml
  title: SAP SuccessFactors Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-successfactors-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-successfactors/agentic-access/sap-successfactors-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-successfactors-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-successfactors/security/sap-successfactors-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-successfactors-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-successfactors/security/sap-successfactors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-successfactors-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-successfactors/authentication/sap-successfactors-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-successfactors-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sapsuccessfactors
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/hcm.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_SUCCESSFACTORS_PLATFORM
- group: start
  title: ''
  type: SAP Help Portal
  url: https://help.sap.com/docs/SAP_SUCCESSFACTORS_PLATFORM
- group: other
  title: ''
  type: SAP API Hub
  url: https://api.sap.com/package/SAPSuccessFactors
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sap.com/products/SAPSuccessFactors/overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.sap.com/products/SAPSuccessFactors/apis/REST
- group: docs
  title: ''
  type: APIReference
  url: https://help.sap.com/docs/successfactors-platform/sap-successfactors-api-reference-guide-odata-v2/about-sap-successfactors-apis
- group: operate
  title: ''
  type: RateLimits
  url: https://help.sap.com/docs/successfactors-platform/sap-successfactors-api-reference-guide-odata-v2/rate-limits
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.sap.com/docs/successfactors-platform/sap-successfactors-api-reference-guide-odata-v2/change-history
created: '2026-05-11'
description: SAP SuccessFactors is a cloud-based human capital management (HCM) suite that covers core HR, payroll, talent management, learning, recruiting, performance, and workforce analytics for enterprises. The SuccessFactors HXM Suite OData APIs (v2 and v4) provide CRUD access to Employee Central, Recruiting, Onboarding, Learning, and other HCM modules using OAuth 2.0 or HTTP Basic authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-successfactors.png
json_schemas:
- name: ODataCollection
  property_count: 3
  slug: sap-successfactors-odata-collection
jsonld:
- class_count: 1
  name: Sap Successfactors Context
  property_count: 2
  slug: sap-successfactors-context
layout: provider
modified: '2026-11-25'
name: SAP SuccessFactors
nav: Providers
network: true
overview: 'SAP SuccessFactors publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including EmpEmployment API, EmpJob API, FOCompany API, and 9 more. Tagged areas include HCM, Human Resources, Talent Management, Payroll, and Enterprise.


  The SAP SuccessFactors catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SAP SuccessFactors'' developer surface includes changelog, getting-started guide, authentication, documentation, API reference, and 31 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 10
  name: SAP SuccessFactors Rate Limits
  slug: sap-successfactors-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SAP SuccessFactors API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: sap-successfactors-rules
scopes:
- name: SAP SuccessFactors Scopes
  scope_count: 0
  slug: sap-successfactors-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 18.8
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.93
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 37.9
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
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sap-successfactors/sap-successfactors-2026-06-20T193430.png
security:
- kind: authentication
  name: SAP SuccessFactors Authentication
  slug: sap-successfactors-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SAP SuccessFactors Domain Security
  slug: sap-successfactors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP SuccessFactors Vulnerability Disclosure
  slug: sap-successfactors-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-successfactors
tags:
- HCM
- Human Resources
- Talent Management
- Payroll
- Enterprise
- SAP
website: https://www.sap.com/products/hcm.html
---
