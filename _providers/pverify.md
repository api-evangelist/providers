---
access_model:
  confidence: high
  label: Tiered subscription · Sales-led onboarding · API is an Enterprise-tier entitlement
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - pricing-page
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: pVerify Agentic Access
  operation_count: 39
  slug: pverify-agentic-access
  summary_line: 39 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: OAuth2 client-credentials token endpoint. POST /Token exchanges Client_Id + Client_Secret for a bearer access_token used on every other pVerify call, alongside the case-sensitive Client-API-Id header.
  name: pVerify Authentication API
  phrasing_intents:
  - id: createToken
    intent: Get an API token for authentication
    question: How do I get a bearer token to call the pVerify API?
  phrasing_ops: 1
  slug: pverify-authentication-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Real-time X12 270/271 insurance eligibility verification. Submit an EligibilitySummary inquiry, poll the pending queue, retrieve the parsed benefit summary or the raw 271, pull a PDF report, and cance
  name: pVerify Eligibility API
  phrasing_intents:
  - id: eligibilitySummary
    intent: Check patient insurance eligibility
    question: Does this patient have coverage for a procedure on a given date?
  - id: getEligibility271
    intent: Get the raw 271 response for an inquiry
    question: Where can I see the full EDI 271 response for an eligibility inquiry?
  - id: easyEligibilitySummary
    intent: Get an eligibility summary in one step
    question: Can I get an eligibility summary with just the patient's name and DOB?
  - id: getPendingInquiries
    intent: List pending eligibility inquiries
    question: Which back-office eligibility inquiries are still pending?
  - id: cancelTransaction
    intent: Cancel a pending eligibility transaction
    question: Can I cancel an eligibility transaction that can't be completed in time?
  - id: getEligibilityPdfReport
    intent: Download an eligibility PDF report
    question: Can I download an eligibility report as a PDF?
  - id: getEligibilityDetailsUrl
    intent: Get a link to eligibility details
    question: Can I get a link to view eligibility details for a request?
  phrasing_ops: 7
  slug: pverify-eligibility-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Dental insurance eligibility and benefit verification, including the only version-prefixed path in the pVerify surface (/api/v2/DentalEligibilitySummary) alongside the unversioned v1 endpoints.
  name: pVerify Dental Eligibility API
  phrasing_intents:
  - id: getEligibilitySummary
    intent: Check a dental eligibility inquiry result
    question: How do I get the result of a dental eligibility inquiry I started earlier?
  - id: dentalEligibilitySummary
    intent: Check a patient's dental benefits
    question: Can I check a patient's dental benefits before billing them?
  - id: dentalEligibilityBenefitSummary
    intent: Summarize dental benefits for a patient
    question: Can I get a benefit summary for a patient's dental plan?
  - id: dentalEligibilitySummaryV2
    intent: Check dental benefits (v2)
    question: Is there a v2 endpoint for checking dental benefits?
  - id: getDentalEligibilitySummary
    intent: Get a dental eligibility summary
    question: Did my patient's dental benefits cover a procedure I submitted?
  phrasing_ops: 5
  slug: pverify-dental-eligibility-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Find unknown or unreported active insurance coverage for a patient presenting as self-pay, returning candidate payers and member IDs plus a hosted details URL and PDF report.
  name: pVerify Insurance Discovery API
  phrasing_intents:
  - id: insuranceDiscovery
    intent: Find a patient's insurance coverage
    question: How do I find out which insurance a patient is covered under?
  - id: getInsuranceDiscoverySummaryResponse
    intent: Get an insurance discovery summary
    question: What did the insurance discovery return for a request?
  - id: getInsuranceDiscoveryDetailsUrl
    intent: Get a link to insurance discovery details
    question: Where can I see the full details of an insurance discovery?
  - id: getInsuranceDiscoveryReport
    intent: Download an insurance discovery PDF report
    question: Can I download a PDF report of an insurance discovery?
  phrasing_ops: 4
  slug: pverify-insurance-discovery-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Look up a Medicare Beneficiary Identifier for a patient from demographic data, for providers who need the MBI before they can run Medicare eligibility.
  name: pVerify MBI Lookup API
  phrasing_intents:
  - id: mbiInquiry
    intent: Look up a Medicare beneficiary's MBI
    question: How do I get a Medicare Beneficiary Identifier for a patient?
  - id: getMBIResponse
    intent: Get an MBI lookup result
    question: Did my MBI lookup come back with a Medicare number?
  phrasing_ops: 2
  slug: pverify-mbi-lookup-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Validate and complete patient demographic data (pDV) — name, date of birth, gender and address — so that downstream eligibility and discovery inquiries match on identity.
  name: pVerify Patient Demographic Validator API
  phrasing_intents:
  - id: patientFinderInquiry
    intent: Find a patient by demographics
    question: How do I find a patient's record from their name, DOB and SSN?
  - id: patientFinderInquiryResults
    intent: List all matching patients for verification
    question: Which patients match a name and DOB when several could be the same person?
  - id: getPatientFinderResponse
    intent: Get a patient demographic lookup result
    question: How do I retrieve the full patient demographic verification result from a transaction ID?
  phrasing_ops: 3
  slug: pverify-patient-demographic-validator-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: X12 276/277 claim status inquiry. Ask a payer what happened to a submitted claim and retrieve the 277 response by RequestID. Not every payer supports 276/277 electronically.
  name: pVerify Claim Status API
  phrasing_intents:
  - id: claimStatusInquiry
    intent: Inquire about a claim's status
    question: How do I check whether an insurance claim has been paid?
  - id: getClaimStatusResponse
    intent: Get a claim status inquiry result
    question: How do I retrieve the result of a claim status inquiry?
  phrasing_ops: 2
  slug: pverify-claim-status-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Estimate patient financial responsibility for a planned service from the payer benefit data, for point-of-service collection.
  name: pVerify Patient Cost Estimator API
  phrasing_intents:
  - id: estimateCalculation
    intent: Estimate a patient's cost for CPT codes
    question: How much will a patient owe for a set of CPT codes under Medicare?
  phrasing_ops: 1
  slug: pverify-estimation-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'The payer network surface: the full supported-payer catalog, live per-payer up/down status (the only pVerify operation requiring no authentication), and recent per-payer rejection statistics.'
  name: pVerify Payers API
  phrasing_intents:
  - id: getAllPayers
    intent: List all payers
    question: Which payer codes and names does pVerify know about?
  - id: getPayerStatus
    intent: Get the status of all payers
    question: Which payers are currently down?
  - id: getPayerStatusStatistics
    intent: List payers that are down
    question: Which payers are temporarily down?
  phrasing_ops: 3
  slug: pverify-payers-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Provision and drive the embeddable eligibility-and-estimates widget. Setup runs against the premium portal host; CGXInquiry returns a combined estimate plus eligibility result for the widget to render
  name: pVerify CGX Widget API
  phrasing_intents:
  - id: createWidgetSetup
    intent: Generate a widget setup ID
    question: How do I get a setup ID to embed the CGX widget in an iframe?
  - id: cgxInquiry
    intent: Estimate insurance and check eligibility
    question: Can I get a patient's insurance eligibility and cost estimate in one request?
  phrasing_ops: 2
  slug: pverify-cgx-widget-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Medicare same-or-similar DME history check. pVerify labels this product "(Discontinued)" in its own documentation while continuing to document it in full; every operation is marked deprecated in the s
  name: pVerify Same or Similar API (discontinued)
  phrasing_intents:
  - id: sameOrSimilarInquiry
    intent: Submit a same-or-similar service inquiry
    question: Did the patient's insurance cover this CPT code on a date they had a visit?
  - id: getSameOrSimilarResponse
    intent: Get the same or similar coverage result
    question: Did the same or similar inquiry come back with a result?
  - id: getSameOrSimilarReport
    intent: Download a PDF same or similar report
    question: Can I download a PDF report of a same or similar request?
  - id: getSameOrSimilarDetailsUrl
    intent: Get a link to view same or similar details
    question: Is there a web link to view the same or similar details?
  phrasing_ops: 4
  slug: pverify-same-or-similar-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Certificate of Medical Necessity lookup. Labelled "(Discontinued)" by pVerify; every operation is marked deprecated in the spec.
  name: pVerify CMN API (discontinued)
  phrasing_intents:
  - id: cmnInquiry
    intent: Submit a Same/Similar eligibility inquiry
    question: How do I check a patient's insurance coverage for a procedure?
  - id: getCMNResponse
    intent: Get a Same/Similar inquiry result
    question: Did the Same/Similar inquiry I submitted return a result yet?
  - id: getCmnReport
    intent: Download a Same/Similar PDF report
    question: Can I download a PDF report of a Same/Similar inquiry?
  phrasing_ops: 3
  slug: pverify-cmn-api
- baseURL: https://api.pverify.com
  baseurl_source: declared
  description: Skilled Nursing Facility stay verification. Labelled "(Discontinued)" by pVerify; every operation is marked deprecated in the spec.
  name: pVerify SNF API (discontinued)
  phrasing_intents:
  - id: snfInquiry
    intent: Check SNF coverage for a patient
    question: Can I check whether a patient qualifies for skilled nursing facility coverage?
  - id: getSNFResponse
    intent: Get an SNF inquiry result
    question: Did the SNF inquiry finish?
  phrasing_ops: 2
  slug: pverify-snf-api
artifact_total: 35
asyncapis:
- description: ''
  name: Pverify Callbacks
  slug: pverify-callbacks
collections:
- collection_type: open
  name: pVerify Authentication API
  slug: open-pverify-authentication-api
- collection_type: open
  name: pVerify Authentication Batch API
  slug: open-pverify-batch-api
- collection_type: open
  name: pVerify Authentication Claim Status API
  slug: open-pverify-claim-status-api
- collection_type: open
  name: pVerify Authentication Eligibility API
  slug: open-pverify-eligibility-api
- collection_type: open
  name: pVerify Authentication Estimation API
  slug: open-pverify-estimation-api
- collection_type: open
  name: pVerify Authentication Payers API
  slug: open-pverify-payers-api
- collection_type: open
  name: pVerify API
  slug: open-pverify
common:
- group: other
  href: https://artifacts.apis.io/pverify/capabilities/pverify-capability-edges.yml
  title: pVerify Business Capability Map
  type: CapabilityMap
  url: capabilities/pverify-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.pverify.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pverify.com/api-developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pverify.io/
- group: docs
  title: ''
  type: APIReference
  url: https://postman.pverify.com/
- group: build
  title: ''
  type: Postman
  url: https://postman.pverify.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://pverify.com/templates/
- group: operate
  title: ''
  type: Support
  url: https://pverify.com/contact-support/
- group: company
  title: ''
  type: Blog
  url: https://pverify.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pVerify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pverify
- group: start
  title: ''
  type: Login
  url: https://apimgmt.pverify.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pverify.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pverify.com/pverify-legal-documentation/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pverify.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dosespot.com/posts/dashboard
- group: auth
  href: https://artifacts.apis.io/pverify/security/pverify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pverify-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dosespot.com/
- group: operate
  title: ''
  type: SLA
  url: https://pverify.com/wp-content/uploads/2025/04/Exhibit-B-SLA.docx
- group: auth
  href: https://artifacts.apis.io/pverify/authentication/pverify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pverify-authentication.yml
- group: design
  href: https://artifacts.apis.io/pverify/conventions/pverify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pverify-conventions.yml
- group: design
  href: https://artifacts.apis.io/pverify/errors/pverify-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pverify-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pverify/lifecycle/pverify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pverify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pverify/conformance/pverify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pverify-conformance.yml
- group: design
  href: https://artifacts.apis.io/pverify/data-model/pverify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pverify-data-model.yml
- group: design
  href: https://artifacts.apis.io/pverify/vocabulary/pverify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pverify-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/pverify/sandbox/pverify-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pverify-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pverify/components/pverify-components.yml
  title: ''
  type: Components
  url: components/pverify-components.yml
- group: build
  href: https://artifacts.apis.io/pverify/packages/pverify-packages.yml
  title: ''
  type: Packages
  url: packages/pverify-packages.yml
- group: build
  href: https://artifacts.apis.io/pverify/packages/pverify-packages.yml
  title: ''
  type: SDKs
  url: packages/pverify-packages.yml
- group: agent
  href: https://artifacts.apis.io/pverify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pverify/llms/pverify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pverify-llms.txt
- group: agent
  href: https://artifacts.apis.io/pverify/agentic-access/pverify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pverify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pverify/security/pverify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pverify-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pverify/plans/pverify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pverify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pverify/rate-limits/pverify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pverify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pverify/finops/pverify-finops.yml
  title: ''
  type: FinOps
  url: finops/pverify-finops.yml
- group: build
  href: https://artifacts.apis.io/pverify/collections/pverify-published-postman-collection.json
  title: ''
  type: PostmanCollection
  url: collections/pverify-published-postman-collection.json
- group: other
  href: https://artifacts.apis.io/pverify/privacy/pverify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pverify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pverify/compliance/pverify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pverify-compliance.yml
created: '2026-06-21'
description: pVerify is a US healthcare insurance eligibility and revenue-cycle API company, part of DoseSpot (now Interra Health). Its REST API at https://api.pverify.com exchanges X12 270/271 eligibility transactions and returns parsed, practice-type-specific benefit summaries; runs 276/277 claim status inquiries; discovers unknown active coverage for self-pay patients; looks up Medicare Beneficiary Identifiers; validates patient demographics; publishes a supported-payer catalog with live per-payer up/down status; and estimates patient financial responsibility at the point of service. Authentication is an OAuth2 client-credentials bearer token plus a case-sensitive Client-API-Id header. pVerify publishes no OpenAPI — its machine-readable contract is a public Postman Collection v2.0.0 at https://postman.pverify.com/, from which the OpenAPI documents in this repository were derived operation-for-operation.
finops:
- has_sources: true
  method: derived
  name: pVerify Finops
  primary_unit: transactions
  service_category: ''
  slug: pverify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pverify.png
layout: provider
modified: '2026-08-15'
name: pVerify
nav: Providers
network: true
overview: 'pVerify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authentication API, Eligibility API, Dental Eligibility API, and 10 more. Tagged areas include Healthcare, Insurance, Eligibility, Claims, and EDI.


  The pVerify catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  pVerify''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 33 more developer resources.'
plans:
- name: pVerify Plans Pricing
  plan_count: 10
  slug: pverify-plans-pricing
- name: pVerify Price Estimates
  plan_count: 0
  slug: pverify-price-estimates
random_paper: 13
rate_limits:
- limit_count: 4
  name: pVerify Rate Limits
  slug: pverify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: pVerify API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 5
  slug: pverify-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 16.6
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.46
  coverage:
    artifact_dirs: 39
    catalog_earned: 73.5
    catalog_earned_first_party: 29.0
    catalog_gap: 41.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 47.0
    contract_quality: 56.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pverify/pverify-2026-08-17T080414.png
security:
- kind: authentication
  name: pVerify Authentication
  slug: pverify-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: pVerify Domain Security
  slug: pverify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: pVerify Trust Center
  slug: pverify-trust-center
  summary_line: SOC 2 Type II, HIPAA
skill_count: 5
skills:
- name: Check claim status with pVerify
  slug: pverify-check-claim-status
  url: https://artifacts.apis.io/pverify/skills/pverify-check-claim-status.md
- name: Discover unknown insurance coverage with pVerify
  slug: pverify-discover-coverage
  url: https://artifacts.apis.io/pverify/skills/pverify-discover-coverage.md
- name: Estimate patient financial responsibility with pVerify
  slug: pverify-estimate-patient-responsibility
  url: https://artifacts.apis.io/pverify/skills/pverify-estimate-patient-responsibility.md
- name: Monitor payer health before spending pVerify transactions
  slug: pverify-monitor-payer-health
  url: https://artifacts.apis.io/pverify/skills/pverify-monitor-payer-health.md
- name: Verify patient insurance eligibility with pVerify
  slug: pverify-verify-eligibility
  url: https://artifacts.apis.io/pverify/skills/pverify-verify-eligibility.md
slug: pverify
tags:
- Healthcare
- Insurance
- Eligibility
- Claims
- EDI
- 270/271
- 276/277
- Revenue Cycle
- Medicare
- Payers
- Insurance Discovery
- Patient Estimation
- HIPAA
- Dental
- Health Insurance
website: https://www.pverify.com
---
