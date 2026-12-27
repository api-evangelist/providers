---
access_model:
  confidence: medium
  label: Credentials are issued by a Freddie Mac representative to counterparties; the API catalog and every OpenAPI are public and anonymous
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - getting-started-with-apis
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 31.7
  scored_at: '2026-12-26'
api_count: 21
apis:
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Affordable Check is an easy way to compare borrower income against applicable AMI values to identify candidates for recommended affordable products.
  name: Freddie Mac Affordable Check API
  phrasing_intents:
  - id: requestEligibility
    intent: Check a borrower's eligibility for affordable programs
    question: Is this borrower eligible for a Freddie Mac affordable program?
  phrasing_ops: 1
  slug: freddie-mac-affordable-check-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Execute fixed rate or adjustable rate (ARM) cash contracts.
  name: Freddie Mac Cash Committing API
  phrasing_intents:
  - id: price
    intent: Price a cash commitment
    question: How do I price a cash commitment before committing?
  - id: price-decision
    intent: Make a cash commitment price decision
    question: How do I decide on a cash commitment price?
  - id: extension
    intent: Extend a cash commitment
    question: How do I extend an existing cash commitment?
  - id: extension-decision
    intent: Make a cash commitment extension decision
    question: How do I decide on extending a cash commitment?
  - id: pairoff
    intent: Close out a cash commitment
    question: How do I close out a cash commitment?
  - id: pairoff-decision
    intent: Make a cash commitment pairoff decision
    question: How do I decide on closing out a cash commitment?
  phrasing_ops: 6
  slug: freddie-mac-cash-committing-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Obtain contract-level (asset price), loan-level (all-in price), or cash fees (Single-Family Seller/Servicer Guide Exhibit 19 and negotiated) pricing.
  name: Freddie Mac Cash Pricing API
  phrasing_intents:
  - id: price
    intent: Get cash pricing for a loan
    question: What is the cash price for a loan I am pricing?
  phrasing_ops: 1
  slug: freddie-mac-cash-pricing-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Get fast, easy access to key loan data to help validate loan information obtained from the borrower or other sources (e.g., credit report) when processing refinances or loans with REO properties
  name: Freddie Mac Current Mortgage Snapshot API
  phrasing_intents:
  - id: requestMortgageData
    intent: Get a loan's current and original data
    question: Can I pull current and original loan data for a property to verify a borrower's refinancing info?
  phrasing_ops: 1
  slug: freddie-mac-current-mortgage-snapshot-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: 'Get fast easy access to key data, documents and loan-level assessment results for loans submitted to several Freddie Mac tools, including Loan Product Advisor®, Loan Quality Advisor®, Loan Collateral '
  name: Freddie Mac Data Share API
  phrasing_intents:
  - id: getDocumentsUsingPOST
    intent: Get XML and PDF feedback for a deal
    question: How do I get the request XML and feedback PDF for a Loan Product Advisor deal?
  - id: getSummaryReultsUsingPOST
    intent: Get summary results for a batch of loans
    question: What key assessment results did Loan Product Advisor return for my loans?
  - id: getLQAdocumentsPOST
    intent: Get ULDD XML and feedback for Loan Quality Advisor
    question: How do I get the ULDD XML and feedback PDF for a Loan Quality Advisor request?
  - id: getLCLAdocumentsPOST
    intent: Get Loan Closing Advisor documents
    question: Can I pull the closing disclosure PDFs and feedback for a loan?
  - id: getLCAdocumentsPOST
    intent: Get Loan Collateral Advisor appraisal documents
    question: Can I download appraisal XMLs and feedback from Loan Collateral Advisor?
  phrasing_ops: 5
  slug: freddie-mac-data-share-api-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Aggregators can have greater confidence when pricing and valuing correspondent loans with fast easy access to key loan data and loan-level summary assessment results from Loan Product Advisor®, Loan Q
  name: Freddie Mac Data Share Bid Tape API
  phrasing_intents:
  - id: getbidsummaryPOST
    intent: Get a loan bid summary
    question: How do I get a bid summary for a loan using its identifiers?
  phrasing_ops: 1
  slug: freddie-mac-data-share-bid-tape-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Execute or modify Single Issue or MultiLender guarantor contracts.
  name: Freddie Mac Guarantor Committing API
  phrasing_intents:
  - id: guarantor-price
    intent: Price a guarantor commitment
    question: What is the price of a guarantor commitment?
  - id: guarantor-price-decision
    intent: Price a guarantor commitment with decisions
    question: Can I price a guarantor commitment and include decisions?
  - id: guarantor-modify
    intent: Modify a guarantor commitment
    question: How do I change an existing guarantor commitment?
  - id: guarantor-modify-decision
    intent: Modify a guarantor commitment with decisions
    question: Can I modify a commitment and include decisions?
  - id: guarantor-pairoff
    intent: Pair off guarantor commitments
    question: How do I pair off guarantor commitments?
  - id: guarantor-pairoff-decision
    intent: Pair off guarantor commitments with decisions
    question: Can I pair off commitments and include decisions?
  phrasing_ops: 6
  slug: freddie-mac-guarantor-committing-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Obtain Single Issue or MultiLender buyup/buydown ratios and all applicable credit fees.
  name: Freddie Mac Guarantor Pricing API
  phrasing_intents:
  - id: price
    intent: Get guarantor buyup and buydown pricing
    question: What buyup and buydown ratios apply to a guarantor loan?
  phrasing_ops: 1
  slug: freddie-mac-guarantor-pricing-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Simplify your process of determining whether a borrower can qualify for a Freddie Mac Home Possible® mortgage with easy access to qualifying income limits based on property location.
  name: Freddie Mac Income Limits API
  phrasing_intents:
  - id: incomeLimitsData
    intent: Get area median income for a property
    question: What is the area median income for a property in a given zip code?
  phrasing_ops: 1
  slug: freddie-mac-income-limits-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The intent of this Web service is for the Seller/Vendor system to submit a single loan Uniform Closing Dataset (UCD) file to Loan Closing Advisor for assessment.
  name: Freddie Mac LCLA Submission Request API
  phrasing_intents:
  - id: submitLoan
    intent: Submit a loan for closing assessment
    question: How do I send a loan's Uniform Closing Dataset to Loan Closing Advisor for evaluation?
  phrasing_ops: 1
  slug: freddie-mac-lcla-submission-request-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The Loan Import API API from Freddie Mac — 2 operation(s) for loan import api.
  name: Freddie Mac Loan Import API
  phrasing_intents:
  - id: importLoanS2S
    intent: Import a loan file for processing
    question: How do I submit a loan file to Freddie Mac for processing?
  - id: importLoanS2SStatus
    intent: Check the status of a loan import
    question: Has my loan import file been processed yet?
  phrasing_ops: 2
  slug: freddie-mac-loan-import-api-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: This service allows you to look up whether there is an existing Freddie Mac mortgage for a specific subject property. Submit request data to initiate a search of Freddie Mac’s datastore for matching r
  name: Freddie Mac Loan Look Up API
  phrasing_intents:
  - id: LoanLookup
    intent: Look up a Freddie Mac mortgage for a property
    question: Is there an existing Freddie Mac mortgage on a particular property?
  phrasing_ops: 1
  slug: freddie-mac-loan-look-up-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The Metadata API from Freddie Mac — 3 operation(s) for metadata.
  name: Freddie Mac Metadata API
  phrasing_intents:
  - id: getMetaDataList
    intent: List image metadata for a property
    question: What image metadata has already been submitted for a property?
  - id: postPropertyDataImage
    intent: Submit image metadata for a property
    question: How do I submit image metadata for a property?
  - id: updateMetadata
    intent: Update an image's metadata on a property
    question: How do I update the description and geolocation of an image taken on a property inspection?
  phrasing_ops: 3
  slug: freddie-mac-metadata-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The Property Data API from Freddie Mac — 2 operation(s) for property data.
  name: Freddie Mac Property Data API
  phrasing_intents:
  - id: postPropertyData
    intent: Submit property data for a loan
    question: How do I submit property data collected for a loan?
  - id: getPropertyData
    intent: Get submitted property data
    question: Can I retrieve property data I already submitted?
  phrasing_ops: 2
  slug: freddie-mac-property-data-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The Property Data Images API from Freddie Mac — 1 operation(s) for property data images.
  name: Freddie Mac Property Data Images API
  phrasing_intents:
  - id: getPropertyImage
    intent: Get a property image
    question: Can I download a property image by its image ID?
  - id: updatePropertyImage
    intent: Replace an existing property image
    question: How do I replace a property image that already exists?
  - id: insertDaImage
    intent: Upload a custom comparable image
    question: Can I upload a custom image for a comparable property?
  phrasing_ops: 3
  slug: freddie-mac-property-data-images-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The Property Data PDF API from Freddie Mac — 1 operation(s) for property data pdf.
  name: Freddie Mac Property Data PDF API
  phrasing_intents:
  - id: getPDF
    intent: Download a submitted PDF
    question: How do I download the PDF that was submitted for a property?
  - id: savePDF
    intent: Submit a PDF for a property
    question: How do I submit an appraisal PDF for a property?
  phrasing_ops: 2
  slug: freddie-mac-property-data-pdf-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Get access to Freddie Mac property data to help identify and overcome pain points.
  name: Freddie Mac Property Insights API
  phrasing_intents:
  - id: requestPropertyData
    intent: Request property and appraisal data
    question: Can I get an appraisal and standardized address for a property?
  phrasing_ops: 1
  slug: freddie-mac-property-insights-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The purchase-advice-guarantor-controller API from Freddie Mac — 1 operation(s) for purchase-advice-guarantor-controller.
  name: Freddie Mac Purchase Advice Guarantor Controller API
  phrasing_intents:
  - id: getPurchaseStatement
    intent: Get a guarantor contract purchase statement
    question: What does Freddie Mac's guarantor contract look like for a purchase loan?
  phrasing_ops: 1
  slug: freddie-mac-purchase-advice-guarantor-controller-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Resolve Liquidation API is a quicker, more efficient solution to submit short sale requests to Freddie Mac for decisioning and settlement. The API returns a real-time response that include eligibility
  name: Freddie Mac Resolve Liquidation API
  phrasing_intents:
  - id: requestWorkoutUsingPOST
    intent: Submit a short sale request for a workout
    question: How do I get a real-time eligibility decision on a short sale?
  phrasing_ops: 1
  slug: freddie-mac-resolve-liquidation-api-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Get clear and actionable responses for retention workouts such as eligibility, trial approval, settlement and supporting data.
  name: Freddie Mac Resolve Retention API
  phrasing_intents:
  - id: requestWorkoutV3UsingPOST
    intent: Request a workout eligibility decision
    question: Is a borrower eligible for a payment deferral or forbearance?
  phrasing_ops: 1
  slug: freddie-mac-resolve-retention-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: When you connect through the Resolve Valuation & Pricing API, you’ll receive minimum net proceed values for short sales. The API is a new and faster way of receiving an MNP as well as ordering a value
  name: Freddie Mac Resolve Valuation & Pricing API
  phrasing_intents:
  - id: ShortSaleMNPUsingPOST
    intent: Get real-time short sale net proceeds
    question: Can I get a real-time minimum net proceed value for a short sale?
  phrasing_ops: 1
  slug: freddie-mac-resolve-valuation-pricing-api-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: Get a quick view of borrower eligibility for multiple workout options, rationale and workout terms before moving to approval and settlement.
  name: Freddie Mac Resolve Workout Options API
  phrasing_intents:
  - id: evaluateWorkoutUsingPOST
    intent: Check eligibility for workout options
    question: Is a borrower eligible for a loan modification, short sale or deed-in-lieu?
  phrasing_ops: 1
  slug: freddie-mac-resolve-workout-options-api
- baseURL: https://api-test.freddiemac.com/single-family/affordable-check-api/v2
  baseurl_source: declared
  description: The Submission Status API from Freddie Mac — 1 operation(s) for submission status.
  name: Freddie Mac Submission Status API
  phrasing_intents:
  - id: getPropertyDataStatus
    intent: Check the status of submitted property data
    question: Has Freddie Mac processed the property data I submitted?
  phrasing_ops: 1
  slug: freddie-mac-submission-status-api
artifact_total: 36
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://sf.freddiemac.com/tools-learning/apis/getting-started-with-apis
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-affordable-check-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-affordable-check-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-beyond-ace-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-beyond-ace-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-cash-committing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-cash-committing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-cash-pricing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-cash-pricing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-cash-settlement-purchase-statement-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-cash-settlement-purchase-statement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-current-mortgage-snapshot-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-current-mortgage-snapshot-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-data-share-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-data-share-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-data-share-bid-tape-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-data-share-bid-tape-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-guarantor-committing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-guarantor-committing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-guarantor-pricing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-guarantor-pricing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-guarantor-settlement-purchase-statement-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-guarantor-settlement-purchase-statement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-income-limits-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-income-limits-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-loan-closing-advisor-loan-submission-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-loan-closing-advisor-loan-submission-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-loan-import-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-loan-import-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-loan-look-up-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-loan-look-up-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-property-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-property-insights-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-resolve-liquidation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-resolve-liquidation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-resolve-retention-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-resolve-retention-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-resolve-valuation-pricing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-resolve-valuation-pricing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/freddie-mac/overlays/freddie-mac-resolve-workout-options-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/freddie-mac-resolve-workout-options-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.freddiemac.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.freddiemac.com/public/
- group: docs
  title: ''
  type: Documentation
  url: https://sf.freddiemac.com/tools-learning/apis/our-api-solutions
- group: docs
  title: ''
  type: APIReference
  url: https://developer.freddiemac.com/public/#/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://sf.freddiemac.com/tools-learning/apis/getting-started-with-apis
- group: start
  title: ''
  type: SignUp
  url: https://developer.freddiemac.com/public/#/contact-us
- group: operate
  title: ''
  type: Support
  url: https://developer.freddiemac.com/public/#/contact-us
- group: company
  title: ''
  type: Blog
  url: https://sf.freddiemac.com/news-insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freddiemac.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freddiemac.com/terms/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freddie-mac
- group: operate
  title: ''
  type: StatusPage
  url: https://sf.freddiemac.com/tools-learning/system-status
- group: operate
  title: ''
  type: ChangeLog
  url: https://sf.freddiemac.com/tools-learning/technology-tools/releases
- group: operate
  title: ''
  type: Roadmap
  url: https://developer.freddiemac.com/public/#/text/68ff8f5955b3873d79a0ff2b/6901115355b3873d79a10296
- group: auth
  title: ''
  type: Security
  url: https://api.freddiemac.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/freddie-mac/well-known/freddie-mac-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freddie-mac-api-security.txt
- group: agent
  href: https://artifacts.apis.io/freddie-mac/well-known/freddie-mac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freddie-mac-well-known.yml
- group: auth
  href: https://artifacts.apis.io/freddie-mac/security/freddie-mac-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freddie-mac-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freddie-mac/security/freddie-mac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freddie-mac-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freddie-mac/authentication/freddie-mac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freddie-mac-authentication.yml
- group: design
  href: https://artifacts.apis.io/freddie-mac/conventions/freddie-mac-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freddie-mac-conventions.yml
- group: design
  href: https://artifacts.apis.io/freddie-mac/errors/freddie-mac-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freddie-mac-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freddie-mac/lifecycle/freddie-mac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freddie-mac-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/freddie-mac/lifecycle/freddie-mac-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/freddie-mac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/freddie-mac/conformance/freddie-mac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freddie-mac-conformance.yml
- group: design
  href: https://artifacts.apis.io/freddie-mac/data-model/freddie-mac-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freddie-mac-data-model.yml
- group: build
  href: https://artifacts.apis.io/freddie-mac/examples/freddie-mac-examples.yml
  title: ''
  type: Examples
  url: examples/freddie-mac-examples.yml
- group: start
  href: https://artifacts.apis.io/freddie-mac/sandbox/freddie-mac-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/freddie-mac-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/freddie-mac/changelog/freddie-mac-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freddie-mac-changelog.yml
- group: build
  href: https://artifacts.apis.io/freddie-mac/packages/freddie-mac-packages.yml
  title: ''
  type: Packages
  url: packages/freddie-mac-packages.yml
- group: agent
  href: https://artifacts.apis.io/freddie-mac/mcp/freddie-mac-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freddie-mac-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freddie-mac/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/freddie-mac/llms/freddie-mac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freddie-mac-llms.txt
- group: operate
  href: https://artifacts.apis.io/freddie-mac/rate-limits/freddie-mac-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freddie-mac-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freddie-mac/plans/freddie-mac-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freddie-mac-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/freddie-mac/finops/freddie-mac-finops.yml
  title: ''
  type: FinOps
  url: finops/freddie-mac-finops.yml
- group: design
  href: https://artifacts.apis.io/freddie-mac/rules/freddie-mac-rules.yml
  title: ''
  type: Rules
  url: rules/freddie-mac-rules.yml
- group: commercial
  href: https://artifacts.apis.io/freddie-mac/terms/freddie-mac-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freddie-mac-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freddie-mac/privacy/freddie-mac-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freddie-mac-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freddie-mac/eligibility/freddie-mac-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freddie-mac-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freddie-mac/ai-preferences/freddie-mac-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freddie-mac-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freddie-mac/data-license/freddie-mac-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freddie-mac-data-license.yml
created: '2024-12-03'
description: 'Freddie Mac (Federal Home Loan Mortgage Corporation) is the government-sponsored enterprise that provides liquidity, stability and affordability to the U.S. housing market by purchasing and securitizing single-family and multifamily mortgages. Its Single-Family API programme is published through the Freddie Mac Developer Portal and spans the whole mortgage lifecycle: origination (Affordable Check, Income Limits, Loan Look Up, Property Insights, Current Mortgage Snapshot, Beyond ACE), closing (Loan Closing Advisor Loan Submission), selling and delivery (Cash and Guarantor Pricing, Committing and Settlement Purchase Statement, Loan Import into Loan Selling Advisor), post-close data retrieval (Loan Advisor Data Share, Data Share Bid Tape) and default servicing (the Resolve workout, liquidation and valuation/pricing decisioning services). The public catalog publishes 20 OpenAPI 3.0 contracts covering 45 operations; the request and response payloads are modelled on the MISMO reference
  model and the GSE Uniform Mortgage Data Program datasets (UAD, ULAD, ULDD, UCD).'
finops:
- has_sources: true
  method: derived
  name: Freddie Mac Finops
  primary_unit: ''
  service_category: ''
  slug: freddie-mac-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freddie-mac.png
layout: provider
mcp_servers:
- description: ''
  name: Freddie Mac MCP Server
  slug: freddie-mac-mcp-yml
modified: '2026-09-10'
name: Freddie Mac
nav: Providers
network: true
overview: 'Freddie Mac publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Affordable Check API, Cash Committing API, Cash Pricing API, and 20 more. Tagged areas include Freddie Mac, Housing, Mortgage, Lending, and Servicing.


  The Freddie Mac catalog on APIs.io includes 1 Spectral governance ruleset.


  Freddie Mac''s developer surface includes pricing, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 56 more developer resources.'
plans:
- name: Freddie Mac Plans Pricing
  plan_count: 1
  slug: freddie-mac-plans-pricing
press:
- date: ''
  title: When does the use of AI and/or ML need ...
  url: https://guide.freddiemac.com/app/guide/faq/FA1448
- date: ''
  title: Guide Bulletin 2025-16
  url: https://guide.freddiemac.com/app/guide/bulletin/2025-16
- date: ''
  title: Using Machine Learning, Freddie Mac Announces Automated ...
  url: https://freddiemac.gcs-web.com/news-releases/news-release-details/using-machine-learning-freddie-mac-announces-automated
- date: ''
  title: Freddie Mac issues guidelines for AI use by mortgage ...
  url: https://bankingjournal.aba.com/2025/12/freddie-mac-issues-guidelines-for-ai-use-by-mortgage-companies/
- date: ''
  title: Freddie Mac's Evolved AI/ML Guidance for Mortgage ...
  url: https://richeymay.com/resource/articles/navigating-the-new-frontier-freddie-macs-evolved-ai-ml-guidance-for-mortgage-companies/
random_paper: 33
rate_limits:
- limit_count: 2
  name: Freddie Mac Rate Limits
  slug: freddie-mac-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Freddie Mac API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: freddie-mac-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.61
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    conformance: first-party
    contracts:
      callable: 91.3
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freddie-mac/freddie-mac-2026-06-20T181516.png
security:
- kind: authentication
  name: Freddie Mac Authentication
  slug: freddie-mac-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Freddie Mac Domain Security
  slug: freddie-mac-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Freddie Mac Vulnerability Disclosure
  slug: freddie-mac-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 5
skills:
- name: freddie-mac-deliver-and-commit-a-loan
  slug: freddie-mac-deliver-and-commit-a-loan
  url: https://artifacts.apis.io/freddie-mac/skills/freddie-mac-deliver-and-commit-a-loan.md
- name: freddie-mac-evaluate-default-workout
  slug: freddie-mac-evaluate-default-workout
  url: https://artifacts.apis.io/freddie-mac/skills/freddie-mac-evaluate-default-workout.md
- name: freddie-mac-prequalify-affordable
  slug: freddie-mac-prequalify-affordable
  url: https://artifacts.apis.io/freddie-mac/skills/freddie-mac-prequalify-affordable.md
- name: freddie-mac-retrieve-loan-documents
  slug: freddie-mac-retrieve-loan-documents
  url: https://artifacts.apis.io/freddie-mac/skills/freddie-mac-retrieve-loan-documents.md
- name: freddie-mac-submit-closing-dataset
  slug: freddie-mac-submit-closing-dataset
  url: https://artifacts.apis.io/freddie-mac/skills/freddie-mac-submit-closing-dataset.md
slug: freddie-mac
tags:
- Freddie Mac
- Housing
- Mortgage
- Lending
- Servicing
- Origination
- Secondary Market
- MISMO
- Fortune 100
- Government-Sponsored Enterprise
website: https://www.freddiemac.com/
---
