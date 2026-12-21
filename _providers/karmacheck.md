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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: KarmaCheck Agentic Access
  operation_count: 69
  slug: karmacheck-agentic-access
  summary_line: 69 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Authentication API from KarmaCheck, covering authentication operations on api.karmacheck.io.
  name: KarmaCheck Authentication API
  slug: karmacheck-authentication-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Candidate onboarding API from KarmaCheck, covering candidate onboarding operations on api.karmacheck.io.
  name: KarmaCheck Candidate onboarding API
  slug: karmacheck-candidate-onboarding-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Case API from KarmaCheck, covering case operations on api.karmacheck.io.
  name: KarmaCheck Case API
  slug: karmacheck-case-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Cases API from KarmaCheck, covering cases operations on api.karmacheck.io.
  name: KarmaCheck Cases API
  slug: karmacheck-cases-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Packages API from KarmaCheck, covering packages operations on api.karmacheck.io.
  name: KarmaCheck Packages API
  slug: karmacheck-packages-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Secure documents API from KarmaCheck, covering secure documents operations on api.karmacheck.io.
  name: KarmaCheck Secure documents API
  slug: karmacheck-secure-documents-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The KarmaCheck Services API lists the services available to an account and serves the professional license and certification (CPLC) catalog used for professional licensing verification — the supported
  name: KarmaCheck Services API
  slug: karmacheck-services-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Users API from KarmaCheck, covering users operations on api.karmacheck.io.
  name: KarmaCheck Users API
  slug: karmacheck-users-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Verification Book API from KarmaCheck, covering verification book operations on api.karmacheck.io.
  name: KarmaCheck Verification Book API
  slug: karmacheck-verification-book-api
artifact_total: 47
asyncapis:
- description: ''
  name: Karmacheck Webhooks
  slug: karmacheck-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/karmacheck/agentic-access/karmacheck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/karmacheck-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/karmacheck/finops/karmacheck-finops.yml
  title: ''
  type: FinOps
  url: finops/karmacheck-finops.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/rules/karmacheck-rules.yml
  title: ''
  type: Spectral
  url: rules/karmacheck-rules.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/json-ld/karmacheck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/karmacheck-context.jsonld
- group: design
  href: https://artifacts.apis.io/karmacheck/vocabulary/karmacheck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/karmacheck-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/karmacheck/hosts/karmacheck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karmacheck-hosts.yml
- group: other
  href: https://artifacts.apis.io/karmacheck/vendors/karmacheck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karmacheck-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.karmacheck.com/media
- group: other
  href: https://artifacts.apis.io/karmacheck/capabilities/karmacheck-capability-edges.yml
  title: KarmaCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/karmacheck-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/karmacheck/overlays/karmacheck-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/karmacheck-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.karmacheck.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.karmacheck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.karmacheck.com/background-check-api/overview/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.karmacheck.com/api-reference/authentication/authenticate-api-client
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.karmacheck.com/background-check-api/guides/candidate-provided-pii-flow
- group: operate
  title: ''
  type: Support
  url: https://www.karmacheck.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.karmacheck.com/blogs
- group: start
  title: ''
  type: Login
  url: https://app.karmacheck.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.karmacheck.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.karmacheck.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/karmacheck/changelog/karmacheck-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/karmacheck-changelog.yml
- group: agent
  href: https://artifacts.apis.io/karmacheck/llms/karmacheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karmacheck-llms.txt
- group: agent
  href: https://artifacts.apis.io/karmacheck/mcp/karmacheck-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/karmacheck-mcp.yml
- group: build
  href: https://artifacts.apis.io/karmacheck/mcp/karmacheck-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/karmacheck-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/asyncapi/karmacheck-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/karmacheck-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/karmacheck/authentication/karmacheck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karmacheck-authentication.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/conventions/karmacheck-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karmacheck-conventions.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/errors/karmacheck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/karmacheck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/data-model/karmacheck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karmacheck-data-model.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/lifecycle/karmacheck-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/karmacheck-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/karmacheck/sandbox/karmacheck-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/karmacheck-sandbox.yml
- group: design
  href: https://artifacts.apis.io/karmacheck/conformance/karmacheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karmacheck-conformance.yml
- group: auth
  href: https://artifacts.apis.io/karmacheck/conformance/karmacheck-conformance.yml
  title: ''
  type: Compliance
  url: conformance/karmacheck-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/karmacheck/plans/karmacheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karmacheck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/karmacheck/rate-limits/karmacheck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/karmacheck-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/karmacheck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/karmacheck/security/karmacheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karmacheck-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/karmacheck/well-known/karmacheck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karmacheck-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/karmacheck/terms/karmacheck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karmacheck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karmacheck/privacy/karmacheck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karmacheck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karmacheck/eligibility/karmacheck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karmacheck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/karmacheck/ai-preferences/karmacheck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/karmacheck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/karmacheck/data-license/karmacheck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karmacheck-data-license.yml
created: '2026-08-23'
description: 'KarmaCheck Inc. is a San Francisco based, API-first background check and credential verification company serving staffing, healthcare, gig-economy, call-center and IT/tech hiring workflows. The KarmaCheck API is a REST contract on api.karmacheck.io covering the full screening lifecycle: creating and placing cases, candidate onboarding with FCRA, e-signature, Canada, international and location-specific disclosure acknowledgement, criminal, identity, motor vehicle record, education, employment, professional-licence and occupational-health screenings, secure document upload and retrieval, package and service catalogs, jurisdiction lookup, verification-book search, adjudication and pre-adverse-action documents. Results are pushed asynchronously through Svix-delivered, HMAC-SHA256 signed webhooks (case.statuschange and casedata.statuschange). KarmaCheck also operates a remote MCP server so agents can order and track screenings from natural language, and integrates with Bullhorn,
  Workday and symplr CTM. The company holds a SOC 2 Type 2 report and operates as an FCRA consumer reporting agency.'
finops:
- has_sources: true
  method: derived
  name: KarmaCheck Finops
  primary_unit: ''
  service_category: ''
  slug: karmacheck-finops
  template: true
image: https://cdn.prod.website-files.com/673634b37e2e1340c1ee5f3d/6736aa68f0e954a84817b9c0_Favicon-Icon.png
json_schemas:
- name: Authentication
  property_count: 4
  slug: karmacheck-authentication
- name: CaseData
  property_count: 24
  slug: karmacheck-case-data
- name: CaseOrderData
  property_count: 3
  slug: karmacheck-case-order-data
- name: CaseSummary
  property_count: 49
  slug: karmacheck-case-summary
- name: CPLC
  property_count: 6
  slug: karmacheck-cplc
- name: CPLCDefinition
  property_count: 7
  slug: karmacheck-cplcdefinition
- name: CreateCase
  property_count: 18
  slug: karmacheck-create-case
- name: DocumentCreateRecords
  property_count: 2
  slug: karmacheck-document-create-records
- name: DocumentFiles
  property_count: 1
  slug: karmacheck-document-files
- name: DocumentList
  property_count: 0
  slug: karmacheck-document-list
- name: DocumentRecords
  property_count: 1
  slug: karmacheck-document-records
- name: DocumentType
  property_count: 0
  slug: karmacheck-document-type
- name: LegalAcknowledgmentDisclosures
  property_count: 2
  slug: karmacheck-legal-acknowledgment-disclosures
- name: ListMetadata
  property_count: 2
  slug: karmacheck-list-metadata
- name: OrderConfig
  property_count: 6
  slug: karmacheck-order-config
- name: PublicVerificationBookItem
  property_count: 4
  slug: karmacheck-public-verification-book-item
- name: searchDetails
  property_count: 2
  slug: karmacheck-search-details
- name: ServiceGroupServicesCase
  property_count: 1
  slug: karmacheck-service-group-services-case
- name: ServiceGroupServices
  property_count: 1
  slug: karmacheck-service-group-services
- name: TestimonyAddress
  property_count: 9
  slug: karmacheck-testimony-address
- name: TestimonyDriversLicense
  property_count: 8
  slug: karmacheck-testimony-drivers-license
- name: TestimonyEducation
  property_count: 17
  slug: karmacheck-testimony-education
- name: TestimonyEmployment
  property_count: 19
  slug: karmacheck-testimony-employment
- name: Testimony
  property_count: 4
  slug: karmacheck-testimony
- name: User (Internal)
  property_count: 6
  slug: karmacheck-user-get-user-by-group-internal
- name: User
  property_count: 4
  slug: karmacheck-user-get-user-by-group
jsonld:
- class_count: 120
  name: Karmacheck Context
  property_count: 278
  slug: karmacheck-context
layout: provider
mcp_servers:
- description: KarmaCheck operates a first-party remote MCP server that lets an agent order and track background checks, ID verifications and motor vehicle record checks from natural language. The company markets it
  name: KarmaCheck MCP Server
  slug: karmacheck-mcp-server
modified: '2026-08-23'
name: KarmaCheck
nav: Providers
network: true
overview: 'KarmaCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Candidate onboarding API, Case API, and 6 more. Tagged areas include Background Checks, Employment Screening, Identity Verification, Credential Verification, and Motor Vehicle Records.


  The KarmaCheck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  KarmaCheck''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 36 more developer resources.'
plans:
- name: KarmaCheck Plans Pricing
  plan_count: 0
  slug: karmacheck-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: KarmaCheck Rate Limits
  slug: karmacheck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: KarmaCheck API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 10
  slug: karmacheck-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 12.1
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.33
  coverage:
    artifact_dirs: 45
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 82.5
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 21.4
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/karmacheck/karmacheck-2026-09-02T150133.png
security:
- kind: authentication
  name: KarmaCheck Authentication
  slug: karmacheck-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: KarmaCheck Domain Security
  slug: karmacheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: karmacheck-order-background-check
  slug: karmacheck-order-background-check
- name: karmacheck-track-and-adjudicate-case
  slug: karmacheck-track-and-adjudicate-case
slug: karmacheck
tags:
- Background Checks
- Employment Screening
- Identity Verification
- Credential Verification
- Motor Vehicle Records
- Occupational Health Screening
- Drug Screening
- Human Resources
- Staffing
- Healthcare
- Compliance
- FCRA
- Adjudication
- Webhook
- MCP Server
- Agent-Native
website: https://www.karmacheck.com/
---
