---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Symantec Agentic Access
  operation_count: 9
  slug: symantec-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: The Symantec Endpoint Security (SES) REST API provides access to cloud-based endpoint security management including device inventory, threat events, incident management, and behavioral analytics. Requ
  name: Symantec Endpoint Security API
  slug: ses-api
- description: 'The Symantec EDR REST API enables programmatic access to endpoint detection and response capabilities including incident management, threat hunting, forensics, and entity queries. Uses OAuth 2.0 with '
  name: Symantec Endpoint Detection and Response API
  slug: symantec-edr-api
- description: 'The Symantec DLP REST API enables integration with the DLP Enforce platform for incident management, policy management, and data discovery. Supports retrieving incidents, updating remediation status, '
  name: Symantec Data Loss Prevention API
  slug: symantec-dlp-api
- baseURL: https://{sepm-host}:8446/sepm/api/v1
  baseurl_source: declared
  description: SEPM administrator account management
  name: Symantec Administrators API
  slug: symantec-administrators-api
- baseURL: https://{sepm-host}:8446/sepm/api/v1
  baseurl_source: declared
  description: API version information
  name: Symantec API Version API
  slug: symantec-api-version-api
- baseURL: https://{sepm-host}:8446/sepm/api/v1
  baseurl_source: declared
  description: OAuth 2.0 authentication endpoints
  name: Symantec Authentication API
  slug: symantec-authentication-api
- baseURL: https://{sepm-host}:8446/sepm/api/v1
  baseurl_source: declared
  description: Endpoint computer management and querying
  name: Symantec Computers API
  slug: symantec-computers-api
- baseURL: https://{sepm-host}:8446/sepm/api/v1
  baseurl_source: declared
  description: SEPM group management
  name: Symantec Groups API
  slug: symantec-groups-api
artifact_total: 35
collections:
- collection_type: open
  name: Symantec Endpoint Protection Manager Administrators API
  slug: open-symantec-administrators-api
- collection_type: open
  name: Symantec Endpoint Protection Manager Administrators API Version API
  slug: open-symantec-api-version-api
- collection_type: open
  name: Symantec Endpoint Protection Manager Administrators Authentication API
  slug: open-symantec-authentication-api
- collection_type: open
  name: Symantec Endpoint Protection Manager Administrators Computers API
  slug: open-symantec-computers-api
- collection_type: open
  name: Symantec Endpoint Protection Manager Administrators Groups API
  slug: open-symantec-groups-api
- collection_type: open
  name: Symantec Endpoint Protection Manager API
  slug: open-symantec-sepm-api
common:
- group: auth
  title: ''
  type: Security
  url: https://www.broadcom.com/products/mainframe/security
- group: other
  title: ''
  type: Leadership
  url: https://www.broadcom.com/products/cybersecurity/endpoint/management/it-management-suite
- group: design
  href: https://artifacts.apis.io/symantec/rules/symantec-rules.yml
  title: ''
  type: Spectral
  url: rules/symantec-rules.yml
- group: design
  href: https://artifacts.apis.io/symantec/rules/symantec-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/symantec-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/symantec/json-ld/symantec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/symantec-context.jsonld
- group: design
  href: https://artifacts.apis.io/symantec/vocabulary/symantec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/symantec-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/symantec/data-model/symantec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/symantec-data-model.yml
- group: design
  href: https://artifacts.apis.io/symantec/errors/symantec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/symantec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/symantec/conformance/symantec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/symantec-conformance.yml
- group: agent
  href: https://artifacts.apis.io/symantec/llms/symantec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/symantec-llms.txt
- group: other
  href: https://artifacts.apis.io/symantec/hosts/symantec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/symantec-hosts.yml
- group: other
  href: https://artifacts.apis.io/symantec/vendors/symantec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/symantec-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.broadcom.com/
- group: commercial
  href: https://artifacts.apis.io/symantec/plans/symantec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/symantec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/symantec/rate-limits/symantec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/symantec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/symantec/finops/symantec-finops.yml
  title: ''
  type: FinOps
  url: finops/symantec-finops.yml
- group: other
  title: Broadcom
  type: ParentCompany
  url: https://apis.io/providers/broadcom/
- group: agent
  href: https://artifacts.apis.io/symantec/agentic-access/symantec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/symantec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/symantec/security/symantec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symantec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/symantec/authentication/symantec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/symantec-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/symantec
- group: company
  title: ''
  type: Website
  url: https://www.broadcom.com/products/cybersecurity/endpoint
- group: docs
  title: ''
  type: APIDocumentation
  url: https://apidocs.securitycloud.symantec.com/
- group: docs
  title: ''
  type: APIDocumentation
  url: https://apidocs.symantec.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/us/en/symantec-security-software
- group: operate
  title: ''
  type: Support
  url: https://support.broadcom.com
- group: operate
  title: ''
  type: Community
  url: https://community.broadcom.com/symantecenterprise
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Symantec
- group: start
  title: ''
  type: Login
  url: https://sep.securitycloud.symantec.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.broadcom.com/services/symantec-endpoint-security-enterprise/
- group: docs
  title: ''
  type: TechDocs
  url: https://techdocs.broadcom.com
- group: agent
  title: ''
  type: LlmsText
  url: https://apidocs.securitycloud.symantec.com/llms.txt
- group: other
  title: Bluecoat (Symantec)
  type: Subsidiary
  url: https://apis.io/providers/bluecoat-symantec/
- group: other
  title: Brightmail
  type: Subsidiary
  url: https://apis.io/providers/brightmail/
- group: other
  title: Fireglass
  type: Subsidiary
  url: https://apis.io/providers/fireglass/
created: '2026-05-03'
description: Symantec (now part of Broadcom) is a leading enterprise cybersecurity company providing endpoint security, threat detection, data loss prevention, identity security, and network protection products. Symantec offers REST APIs for Endpoint Protection Manager (SEPM), Endpoint Security Cloud (SES), Endpoint Detection and Response (EDR), Data Loss Prevention (DLP), and the Integrated Cyber Defense Manager (ICDm) platform.
examples:
- key_count: 4
  name: Symantec Authenticate Example
  slug: symantec-authenticate-example
- key_count: 4
  name: Symantec List Computers Example
  slug: symantec-list-computers-example
finops:
- has_sources: true
  method: generated
  name: Symantec Finops
  primary_unit: ''
  service_category: Cybersecurity / Endpoint Security
  slug: symantec-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/symantec.png
json_schemas:
- name: AdminListResponse
  property_count: 1
  slug: symantec-admin-list-response
- name: ApiVersion
  property_count: 2
  slug: symantec-api-version
- name: AuthRequest
  property_count: 3
  slug: symantec-auth-request
- name: AuthResponse
  property_count: 3
  slug: symantec-auth-response
- name: ComputerListResponse
  property_count: 6
  slug: symantec-computer-list-response
- name: Symantec SEPM Computer
  property_count: 13
  slug: symantec-computer
- name: CreateGroupRequest
  property_count: 2
  slug: symantec-create-group-request
- name: GroupListResponse
  property_count: 1
  slug: symantec-group-list-response
- name: Group
  property_count: 6
  slug: symantec-group
json_structures:
- name: Symantec Computer Structure
  property_count: 0
  slug: symantec-computer-structure
jsonld:
- class_count: 15
  name: Symantec Context
  property_count: 1
  slug: symantec-context
layout: provider
modified: '2026-08-21'
name: Symantec
nav: Providers
network: true
overview: 'Symantec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Administrators API, API Version API, Authentication API, and 5 more. Tagged areas include Broadcom, Cybersecurity, DLP, Endpoint Detection and Response, and Endpoint Security.


  The Symantec catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Symantec''s developer surface includes authentication, documentation, support, GitHub presence, and 33 more developer resources.'
plans:
- name: Symantec Plans Pricing
  plan_count: 1
  slug: symantec-plans-pricing
press:
- date: ''
  title: Broadcom Completes Acquisition of Symantec Enterprise ...
  url: https://www.prnewswire.com/news-releases/broadcom-completes-acquisition-of-symantec-enterprise-security-business-300950721.html
- date: ''
  title: Press Releases | Gen Digital
  url: https://newsroom.gendigital.com/Symantec-Targeted-Attack-Analytics-Enables-Customers-to-Uncover-the-Most-Sophisticated-and-Dangerous-Cyber-Attacks
- date: ''
  title: Broadcom Introduces Industry's First Incident Prediction ...
  url: https://cybersecurityasia.net/broadcom-first-incident-predict-capability/
- date: ''
  title: Symantec Unveils AI-Powered ICS Cybersecurity Platform
  url: https://www.govconwire.com/articles/symantec-unveils-ai-powered-ics-cybersecurity-platform
- date: ''
  title: Cyber Security - Symantec Enterprise Cloud
  url: https://jp.broadcom.com/products/cybersecurity?ver=1.11.4
random_paper: 28
rate_limits:
- limit_count: 11
  name: Symantec Rate Limits
  slug: symantec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Symantec — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: symantec-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Symantec API Rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 1
    info: 0
    warn: 6
  slug: symantec-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 57.1
  previous_composite: 49.2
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/symantec/symantec-2026-06-20T194819.png
security:
- kind: authentication
  name: Symantec Authentication
  slug: symantec-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Symantec Domain Security
  slug: symantec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: symantec
tags:
- Broadcom
- Cybersecurity
- DLP
- Endpoint Detection and Response
- Endpoint Security
- Security
- Symantec
- Fortune 500
website: https://www.broadcom.com/products/cybersecurity/endpoint
---
