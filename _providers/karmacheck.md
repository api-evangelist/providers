---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: post-auth-api
    intent: Authenticate an API client
    question: How do I get a token for my API client to access KarmaCheck?
  phrasing_ops: 1
  slug: karmacheck-authentication-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Candidate onboarding API from KarmaCheck, covering candidate onboarding operations on api.karmacheck.io.
  name: KarmaCheck Candidate onboarding API
  phrasing_intents:
  - id: post-case-id-caseId-canadadisclosure-language
    intent: Acknowledge the Canada disclosure
    question: How do I record a candidate's acknowledgment of the Canada disclosure?
  - id: get-case-id-caseId-canadadisclosure-language
    intent: Get the Canada disclosure for a candidate
    question: Can I show a candidate the Canada disclosure before they acknowledge it?
  - id: post-case-id-caseId-customdisclosure-language
    intent: Acknowledge a custom disclosure
    question: How do I record a candidate's acknowledgment of a custom disclosure?
  - id: get-case-id-caseId-customdisclosure-language
    intent: Get a custom disclosure for a candidate
    question: Can I show a candidate a custom disclosure before they acknowledge it?
  - id: post-case-id-caseId-esig-language
    intent: Acknowledge the e-signature consent form
    question: How do I record a candidate's acknowledgment of the e-signature form?
  - id: get-case-id-caseId-esig-language
    intent: Get the e-signature consent form
    question: Can I show a candidate the e-signature consent form before they sign it?
  - id: post-case-id-caseId-fcra-language
    intent: Acknowledge the FCRA consent form
    question: How do I record a candidate's acknowledgment of the FCRA form?
  - id: get-case-id-caseId-fcra-language
    intent: Get the FCRA consent form
    question: Can I show a candidate the FCRA consent form before they acknowledge it?
  phrasing_ops: 26
  slug: karmacheck-candidate-onboarding-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Case API from KarmaCheck, covering case operations on api.karmacheck.io.
  name: KarmaCheck Case API
  phrasing_intents:
  - id: post-case-id-caseId-cancel
    intent: Cancel a case
    question: How do I cancel a case I opened?
  - id: post-case-id-caseId-service-cancel
    intent: Cancel a service on a case
    question: How do I cancel a service that was added to a case?
  phrasing_ops: 2
  slug: karmacheck-case-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Cases API from KarmaCheck, covering cases operations on api.karmacheck.io.
  name: KarmaCheck Cases API
  phrasing_intents:
  - id: post-case-id-caseId-add-services
    intent: Add screening services to an existing case
    question: How do I add more screenings to a case that already exists?
  - id: post-case-archive-caseId
    intent: Archive a case
    question: How do I archive a case so it stops showing in the dashboard?
  - id: put-case-id-caseId-action-beginprocessing
    intent: Begin processing a case's screenings
    question: When should I call begin processing on a case?
  - id: post-case-data-id-caseDataId-search-id-searchId-cancel
    intent: Cancel an education or employment search
    question: How do I cancel an education search that is still running?
  - id: post-case-create
    intent: Order a background check and open a case
    question: How do I order a background check for a candidate and open a case?
  - id: get-case-id-caseId-data-serviceId-pdf-download
    intent: Download a legal authorization document as a PDF
    question: How do I download the FCRA or e-signature document for a case?
  - id: get-case-id-caseId-preadverse-type-pdf-download
    intent: Download a pre-adverse action notice or report
    question: How do I download the pre-adverse action notice for a case?
  - id: post-jurisdiction-find-all
    intent: Find relevant jurisdictions for a background check
    question: Which counties and federal districts should I order screenings in for a candidate?
  phrasing_ops: 23
  slug: karmacheck-cases-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Packages API from KarmaCheck, covering packages operations on api.karmacheck.io.
  name: KarmaCheck Packages API
  phrasing_intents:
  - id: get-package-id-packageId-services
    intent: List enabled services in a package
    question: Which identity verification and legal checks are included in a package?
  - id: get-package-min-list
    intent: List packages available to order
    question: Which packages can I order reports or cases for?
  - id: get-package-min-id-packageid
    intent: Get a package's name and ID
    question: What is the name of a package given its ID?
  - id: get-package-id-packageId-services-serviceType
    intent: List one service type in a package
    question: Which identity verification services does a package include?
  phrasing_ops: 4
  slug: karmacheck-packages-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Secure documents API from KarmaCheck, covering secure documents operations on api.karmacheck.io.
  name: KarmaCheck Secure documents API
  phrasing_intents:
  - id: post-document-secure-create
    intent: Associate uploaded documents with a case
    question: How do I link uploaded documents to a case so they can be used?
  - id: post-document-secure-upload
    intent: Generate upload URLs for secure documents
    question: How do I upload documents to KarmaCheck before associating them with a case?
  - id: get-document-secure-id-secureDocumentId-download-url
    intent: Get a download link for a secure document
    question: How do I download a secure document that is already in KarmaCheck?
  - id: get-document-secure-list-case-id-caseId
    intent: List secure documents for a case
    question: Which documents are attached to a given case?
  - id: get-document-secure-mimetypes
    intent: List allowed MIME types for secure documents
    question: Which file types are allowed for secure documents?
  - id: get-document-secure-type-list
    intent: List secure document types
    question: What document types can I choose when uploading documents?
  phrasing_ops: 6
  slug: karmacheck-secure-documents-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The KarmaCheck Services API lists the services available to an account and serves the professional license and certification (CPLC) catalog used for professional licensing verification — the supported
  name: KarmaCheck Services API
  phrasing_intents:
  - id: get-service-cplc-list-filter
    intent: List all professional licenses and certifications
    question: Which professional licenses and certifications exist, including disabled ones?
  - id: get-service-cplc-id-cplcId
    intent: Get a professional license or certification definition
    question: What does a specific professional license or certification cover?
  - id: get-service-cplc-case-id-caseId
    intent: Get CPLC definitions used in a case
    question: Which professional licenses were used as testimony in a case?
  - id: get-service-cplc-list
    intent: List professional licenses enabled for verification
    question: Which professional licenses are currently enabled for verification?
  - id: get-shipment-mask-list
    intent: List masks for new shipments
    question: What masks can I order for a new shipment?
  phrasing_ops: 5
  slug: karmacheck-services-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Users API from KarmaCheck, covering users operations on api.karmacheck.io.
  name: KarmaCheck Users API
  phrasing_intents:
  - id: get-company-user-list
    intent: List users in company groups
    question: Which users belong to the groups my company has?
  phrasing_ops: 1
  slug: karmacheck-users-api
- baseURL: https://api.karmacheck.io
  baseurl_source: declared
  description: The Verification Book API from KarmaCheck, covering verification book operations on api.karmacheck.io.
  name: KarmaCheck Verification Book API
  phrasing_intents:
  - id: post-vbook-search
    intent: Search Verification Book entries
    question: Can I find a book item by its name or alias?
  phrasing_ops: 1
  slug: karmacheck-verification-book-api
artifact_total: 47
asyncapis:
- description: ''
  name: Karmacheck Webhooks
  slug: karmacheck-webhooks
common:
- group: build
  href: https://artifacts.apis.io/karmacheck/integrations/karmacheck-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/karmacheck-integration-edges.yml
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
  type: X-Hosts
  url: hosts/karmacheck-hosts.yml
- group: other
  href: https://artifacts.apis.io/karmacheck/vendors/karmacheck-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/karmacheck-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.karmacheck.com/media
- group: other
  href: https://artifacts.apis.io/karmacheck/capabilities/karmacheck-capability-edges.yml
  title: KarmaCheck Business Capability Map
  type: X-CapabilityMap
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
- group: operate
  title: ''
  type: FAQ
  url: https://www.karmacheck.com/faq
- group: company
  title: ''
  type: About
  url: https://www.karmacheck.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.karmacheck.com/careers
- group: build
  title: ''
  type: Integrations
  url: https://www.karmacheck.com/integrations-api
- group: company
  title: ''
  type: Partners
  url: https://www.karmacheck.com/partners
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
  type: X-ToolCrosswalk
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
modified: '2026-12-24'
name: KarmaCheck
nav: Providers
network: true
overview: 'KarmaCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Candidate onboarding API, Case API, and 6 more. Tagged areas include Background Checks, Employment Screening, Identity Verification, Credential Verification, and Motor Vehicle Records.


  The KarmaCheck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  KarmaCheck''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, FAQ, changelog, and 40 more developer resources.'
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
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: KarmaCheck API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 4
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
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/karmacheck/skills/karmacheck-order-background-check.md
- name: karmacheck-track-and-adjudicate-case
  slug: karmacheck-track-and-adjudicate-case
  url: https://artifacts.apis.io/karmacheck/skills/karmacheck-track-and-adjudicate-case.md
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
