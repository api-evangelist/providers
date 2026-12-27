---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 3
  name: Snappt Agentic Access
  operation_count: 48
  slug: snappt-agentic-access
  summary_line: 48 operations · 22 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The Account API from Snappt — 1 operation(s) for account.
  name: Snappt Account API
  phrasing_intents:
  - id: getAccount
    intent: Get the account behind my API key
    question: Which account is my API key authenticated against?
  phrasing_ops: 1
  slug: snappt-account-api
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The Applicant Sessions API from Snappt — 8 operation(s) for applicant sessions.
  name: Snappt Applicant Sessions API
  phrasing_intents:
  - id: postSessionPublic
    intent: Start an applicant session with a property
    question: How do I start a new rental applicant session for a property?
  - id: getSessionProperty
    intent: Get the property the applicant is applying to
    question: What address and unit is the applicant applying for?
  - id: getSessionApplication
    intent: Get the applicant's application data
    question: What applicant information has been collected so far?
  - id: putSessionApplication
    intent: Update the applicant's application data
    question: How do I add the applicant's phone number to the application?
  - id: getSessionDocuments
    intent: List uploaded application documents
    question: Which documents has the applicant uploaded so far?
  - id: postSessionDocuments
    intent: Upload an application document
    question: How do I upload a pay stub as a PDF?
  - id: putSessionDocumentsById
    intent: Change an application document's type
    question: Can I relabel an uploaded document as a different type?
  - id: getSessionDocumentsById
    intent: Get one application document
    question: Can I fetch a single uploaded document by its ID?
  phrasing_ops: 12
  slug: snappt-applicant-sessions-api
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The Applicants API from Snappt — 7 operation(s) for applicants.
  name: Snappt Applicants API
  phrasing_intents:
  - id: getApplicants
    intent: List applicants
    question: Which applicants have been submitted to Snappt?
  - id: getApplicantsByApplicantIdDocumentByDocumentIdPdf
    intent: Download a document PDF from an applicant's report
    question: How do I download one document from an applicant's report as a PDF?
  - id: getApplicantsByApplicantIdDocumentByDocumentProofIdThumbnail
    intent: Get a document thumbnail from an applicant's report
    question: Can I get a thumbnail of a document proof in an applicant's report?
  - id: getApplicantsByApplicantIdReport
    intent: Get an applicant's full report
    question: How do I get the full report for one applicant?
  - id: getApplicantsByApplicantIdReferenceCheck
    intent: Download an applicant's reference check form
    question: How do I download the reference check form for an applicant?
  - id: getApplicantsByApplicantIdDocumentsZip
    intent: Download an applicant's documents as a zip
    question: Can I download all of an applicant's documents as a zip file?
  - id: getApplicantsByApplicantId
    intent: Get one applicant's profile
    question: What are the details of a single applicant?
  - id: putApplicantsByApplicantId
    intent: Update an applicant's information
    question: How do I update an applicant's name, email or phone?
  phrasing_ops: 8
  slug: snappt-applicants-api
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The ID Verification API from Snappt — 8 operation(s) for id verification.
  name: Snappt ID Verification API
  phrasing_intents:
  - id: postIdVerificationPublicByPropertyShortId
    intent: Redirect to the ID verification provider
    question: How do I start an ID verification session that redirects to the provider?
  - id: getIdVerificationPublicByPropertyShortId
    intent: Get a static ID verification link
    question: How do I get a static identity verification link for a property?
  - id: postIdVerificationSendIdentityUploadEmail
    intent: Email an applicant an identity upload link
    question: How do I email an applicant a link to upload their ID?
  - id: postIdVerificationGenerateIdentityUploadLink
    intent: Generate an identity upload link
    question: How do I generate a shareable link for an applicant to upload their ID?
  - id: getIdVerificationByPropertyShortIdLink
    intent: Get a static ID link for a property
    question: Can I get a static URL for applicants to verify ID at a property?
  - id: getIdVerificationByPropertyShortIdQrCode
    intent: Get a QR code for ID verification
    question: How do I get a QR code for an applicant to verify their ID at a property?
  - id: getIdVerificationApplicants
    intent: List ID verification records
    question: Which applicants have started ID verification at my properties?
  - id: getIdVerificationApplicantsByIdVerificationId
    intent: Get an ID verification record
    question: What are the details of one ID verification session?
  phrasing_ops: 9
  slug: snappt-id-verification-api
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The Internal IDV API from Snappt — 1 operation(s) for internal idv.
  name: Snappt Internal IDV API
  phrasing_intents:
  - id: getIdentityApplicantsClearImagesByClearIdByImageType
    intent: Get a Clear ID verification image
    question: Can I fetch a face or document image from a Clear identity verification?
  phrasing_ops: 1
  slug: snappt-internal-idv-api
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The Properties API from Snappt — 8 operation(s) for properties.
  name: Snappt Properties API
  phrasing_intents:
  - id: getProperties
    intent: List my properties
    question: Which properties have I added to my Snappt account?
  - id: postProperties
    intent: Add a property to my account
    question: How do I add a new property to my Snappt account?
  - id: getPropertiesByPropertyId
    intent: Retrieve a property
    question: What are the details of one property in my account?
  - id: putPropertiesByPropertyId
    intent: Update a property
    question: Can I change the address or phone of a property I already added?
  - id: postPropertiesByPropertyIdSendDocumentUploadEmail
    intent: Email an applicant a document upload link
    question: How do I email an applicant a link to upload their documents?
  - id: postPropertiesByPropertyIdGenerateApplicantLink
    intent: Generate an applicant document upload link
    question: How do I generate a link so an applicant can upload documents?
  - id: postPropertiesByPropertyIdIdentityVerification
    intent: Turn identity verification on or off
    question: How do I enable or disable identity verification for a property?
  - id: postPropertiesByPropertyIdIncomeVerification
    intent: Turn income verification on or off
    question: How do I enable or disable income verification for a property?
  phrasing_ops: 11
  slug: snappt-properties-api
- baseURL: https://enterprise-api.snappt.com
  baseurl_source: declared
  description: The Webhooks API from Snappt — 3 operation(s) for webhooks.
  name: Snappt Webhooks API
  phrasing_intents:
  - id: postWebhooks
    intent: Create a webhook
    question: How do I send a webhook when a report is ready?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my Snappt account?
  - id: getWebhooksById
    intent: Retrieve a webhook
    question: What URL and events does a specific webhook use?
  - id: putWebhooksById
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: getWebhooksByIdSigningSecret
    intent: Get a webhook signing secret
    question: Where do I find the signing secret for a webhook?
  phrasing_ops: 6
  slug: snappt-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Snappt Enterprise Api Webhooks
  slug: snappt-enterprise-api-webhooks
collections:
- collection_type: open
  name: Snappt Account API
  slug: open-snappt-account-api
- collection_type: open
  name: Snappt Applicant Sessions API
  slug: open-snappt-applicant-sessions-api
- collection_type: open
  name: Snappt Applicants API
  slug: open-snappt-applicants-api
- collection_type: open
  name: Snappt ID Verification API
  slug: open-snappt-id-verification-api
- collection_type: open
  name: Snappt Internal IDV API
  slug: open-snappt-internal-idv-api
- collection_type: open
  name: Snappt Properties API
  slug: open-snappt-properties-api
- collection_type: open
  name: Snappt Webhooks API
  slug: open-snappt-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/snappt/plans/snappt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snappt-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://snappt.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/snappt/capabilities/snappt-capability-edges.yml
  title: Snappt Business Capability Map
  type: CapabilityMap
  url: capabilities/snappt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snappt/mcp/snappt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/snappt-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://snappt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://snappt-enterprise-api.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://snappt-enterprise-api.readme.io/docs/getting-started-fraud-detection
- group: docs
  title: ''
  type: APIReference
  url: https://snappt-enterprise-api.readme.io/reference/get_account
- group: start
  title: ''
  type: GettingStarted
  url: https://snappt-enterprise-api.readme.io/docs/getting-started-fraud-detection
- group: operate
  title: ''
  type: Support
  url: https://snappt.com/contact-support/
- group: company
  title: ''
  type: Blog
  url: https://snappt.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Snappt
- group: commercial
  title: ''
  type: Pricing
  url: https://snappt.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://client.snappt.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snappt.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snappt.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.snappt.com/
- group: auth
  href: https://artifacts.apis.io/snappt/security/snappt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snappt-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://snappt.com/security/
- group: operate
  href: https://artifacts.apis.io/snappt/lifecycle/snappt-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/snappt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/snappt/lifecycle/snappt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/snappt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/snappt/changelog/snappt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/snappt-changelog.yml
- group: auth
  href: https://artifacts.apis.io/snappt/authentication/snappt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snappt-authentication.yml
- group: design
  href: https://artifacts.apis.io/snappt/conventions/snappt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snappt-conventions.yml
- group: design
  href: https://artifacts.apis.io/snappt/conformance/snappt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snappt-conformance.yml
- group: design
  href: https://artifacts.apis.io/snappt/errors/snappt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snappt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snappt/data-model/snappt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snappt-data-model.yml
- group: build
  href: https://artifacts.apis.io/snappt/packages/snappt-packages.yml
  title: ''
  type: Packages
  url: packages/snappt-packages.yml
- group: build
  href: https://artifacts.apis.io/snappt/packages/snappt-packages.yml
  title: ''
  type: SDKs
  url: packages/snappt-packages.yml
- group: design
  href: https://artifacts.apis.io/snappt/components/snappt-components.yml
  title: ''
  type: Components
  url: components/snappt-components.yml
- group: start
  href: https://artifacts.apis.io/snappt/sandbox/snappt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/snappt-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/snappt/security/snappt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snappt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/snappt/agentic-access/snappt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snappt-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/snappt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/snappt/llms/snappt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snappt-llms.txt
- group: design
  href: https://artifacts.apis.io/snappt/asyncapi/snappt-enterprise-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/snappt-enterprise-api-webhooks.yml
- group: other
  href: https://artifacts.apis.io/snappt/overlays/snappt-enterprise-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/snappt-enterprise-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/snappt/terms/snappt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snappt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snappt/privacy/snappt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snappt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snappt/compliance/snappt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/snappt-compliance.yml
- group: other
  href: https://artifacts.apis.io/snappt/eligibility/snappt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snappt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snappt/ai-preferences/snappt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snappt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snappt/data-license/snappt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snappt-data-license.yml
created: '2026-08-05'
description: Snappt is a Los Angeles-based applicant-screening and document-fraud-detection company serving the multifamily rental and property-management industry. Its Applicant Trust Platform combines proprietary AI document forensics with human review to detect edited pay stubs and bank statements, verify applicant income from traditional and connected payroll sources, verify identity with biometric and document checks, and confirm rental payment history. Snappt exposes this to property-management systems and partners through the Snappt Enterprise API — a partner API-key-authenticated REST API covering properties, applicant sessions, document upload, fraud and income reports, ID-verification sessions and outbound webhooks — plus an embeddable browser SDK that launches the applicant verification flow as a modal inside a partner's own leasing flow.
finops:
- has_sources: true
  method: derived
  name: Snappt Finops
  primary_unit: ''
  service_category: ''
  slug: snappt-finops
  template: true
image: https://snappt.com/wp-content/uploads/2023/05/snappt-sharing-fallback.png
layout: provider
modified: '2026-10-06'
name: Snappt
nav: Providers
network: true
overview: 'Snappt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Applicant Sessions API, Applicants API, and 4 more. Tagged areas include Company, Fraud Prevention, Document Verification, Identity Verification, and Income Verification.


  The Snappt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Snappt''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Snappt Plans Pricing
  plan_count: 3
  slug: snappt-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Snappt API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: snappt-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.45
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snappt/snappt-2026-08-17T081942.png
security:
- kind: authentication
  name: Snappt Authentication
  slug: snappt-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Snappt Domain Security
  slug: snappt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Snappt Trust Center
  slug: snappt-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: Onboard a property and configure Snappt verification features
  slug: snappt-onboard-property
  url: https://artifacts.apis.io/snappt/skills/snappt-onboard-property.md
- name: Receive and verify Snappt webhooks
  slug: snappt-receive-and-verify-webhooks
  url: https://artifacts.apis.io/snappt/skills/snappt-receive-and-verify-webhooks.md
- name: Submit a rental application for Snappt fraud review
  slug: snappt-submit-application-for-fraud-review
  url: https://artifacts.apis.io/snappt/skills/snappt-submit-application-for-fraud-review.md
- name: Run a Snappt identity verification session
  slug: snappt-verify-applicant-identity
  url: https://artifacts.apis.io/snappt/skills/snappt-verify-applicant-identity.md
slug: snappt
tags:
- Company
- Fraud Prevention
- Document Verification
- Identity Verification
- Income Verification
- Property Management
- Multifamily
- Real Estate
- PropTech
- Tenant Screening
- Rental Applications
- Webhook
website: https://snappt.com/
---
