---
access_model:
  confidence: high
  label: Paid · Commercial onboarding required · Public documentation
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - documentation
  - authentication
  trial: true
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
    error_semantics: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Landmark Information Group Agentic Access
  operation_count: 51
  slug: landmark-information-agentic-access
  summary_line: 51 operations · 32 acting · 1 human-in-the-loop
api_count: 5
apis:
- description: RESTful planning-application data API combining Barbour ABI project information with Landmark geospatial data, covering UK and Republic of Ireland planning applications from 1 January 2017 (with histo
  name: Landmark Planning API (powered by Barbour ABI)
  slug: landmark-planning-api
- description: On-demand raster mapping tile service delivered against the Open Geospatial Consortium Web Map Tile Service (OGC WMTS) standard, with 20 zoom levels spanning Ordnance Survey MasterMap through national
  name: Landmark Geodata Web Map Tile Service (WMTS)
  slug: landmark-geodata-web-map-tile-service
- baseURL: https://api.landmarkcloudservices.com
  baseurl_source: contract
  description: Read a vault's audit history.
  name: Landmark Information Group Activities API
  phrasing_intents:
  - id: document-vault-activities-list
    intent: List a vault's audit activities
    question: What audit events have happened on a document vault?
  phrasing_ops: 1
  slug: landmark-information-activities-api
- baseURL: https://api.landmarkcloudservices.com/conveyances
  baseurl_source: contract
  description: 'Once you instruct a quote it becomes a case. If you''re the conveyancer, these are the cases assigned to you: you work them through to completion and post updates as you go. If you''re the introducer, t'
  name: Landmark Information Group Cases API
  phrasing_intents:
  - id: conveyances-experience-case-list
    intent: List my conveyancing cases
    question: Which conveyancing cases have been assigned to me?
  - id: conveyances-experience-case-read
    intent: Get a conveyancing case's details
    question: What is the current status and activity history of a conveyancing case?
  - id: conveyances-experience-case-accept
    intent: Accept a conveyancing case
    question: How do I accept a conveyancing case that has been instructed to me?
  - id: conveyances-experience-case-reject
    intent: Reject a conveyancing case
    question: How do I turn down a conveyancing case that has been instructed to me?
  - id: conveyances-experience-case-status-update
    intent: Change a conveyancing case's status
    question: How do I put a conveyancing case on hold or cancel it?
  - id: conveyances-experience-case-handler-add
    intent: Assign a conveyancer to a case
    question: How do I assign a specific conveyancer to a conveyancing case?
  - id: conveyances-experience-case-activity-list
    intent: List a conveyancing case's activity history
    question: What milestones, notes and task updates have happened on a conveyancing case?
  - id: conveyances-experience-case-task-list
    intent: List a conveyancing case's tasks
    question: What tasks make up the conveyancing workflow for a case?
  phrasing_ops: 19
  slug: landmark-information-cases-api
- baseURL: https://api.landmarkcloudservices.com
  baseurl_source: contract
  description: Create a vault and manage its details and recipients.
  name: Landmark Information Group Document Vaults API
  phrasing_intents:
  - id: document-vault-vaults-create
    intent: Create a document vault
    question: How do I create a secure vault to hold documents for a property sale?
  - id: document-vault-vaults-read
    intent: Get a document vault's details
    question: What documents are in a given vault and what status are they in?
  - id: document-vault-reference-update
    intent: Update a vault's reference
    question: Can I change the reference I use for a vault?
  - id: document-vault-property-update
    intent: Update a vault's property details
    question: Can I change the address or tenure on a vault?
  - id: document-vault-recipient-organisation-update
    intent: Update a vault's recipient organisation
    question: Can I change the name or reference of the organisation receiving the vault?
  - id: document-vault-recipients-create
    intent: Add a recipient to a vault
    question: How do I add a conveyancer or team to a vault?
  - id: document-vault-recipients-delete
    intent: Remove a recipient from a vault
    question: Can I take a conveyancer off a vault?
  phrasing_ops: 7
  slug: landmark-information-document-vaults-api
- baseURL: https://api.landmarkcloudservices.com
  baseurl_source: contract
  description: Add and remove the files held in a vault.
  name: Landmark Information Group Documents API
  phrasing_intents:
  - id: document-vault-documents-create
    intent: Add a document to a document vault
    question: How do I upload a PDF into a document vault?
  - id: document-vault-documents-delete
    intent: Delete a document from a vault
    question: Can I permanently remove a document from a vault?
  - id: getCompletedDocuments
    intent: List completed documents for a case
    question: Which completed documents exist for a case in Intelliworks?
  - id: downloadDocument
    intent: Download a document by ID
    question: How do I download a completed document by its ID?
  phrasing_ops: 4
  slug: landmark-information-documents-api
- baseURL: https://api.landmarkcloudservices.com/valuation-spn/milestones/callbacks
  baseurl_source: contract
  description: Operations to manage callback configurations for transaction milestone notifications
  name: Landmark Information Group Milestones API
  phrasing_intents:
  - id: spn-milestone-register-callback
    intent: Register a callback for milestone notifications
    question: How do I get milestone notifications sent to a URL?
  - id: spn-milestone-update-callback
    intent: Update a milestone callback
    question: Can I change the URL a milestone callback posts to?
  - id: spn-milestone-delete-callback
    intent: Delete a milestone callback
    question: How do I stop milestone notifications from being sent to a URL?
  phrasing_ops: 3
  slug: landmark-information-milestones-api
- baseURL: https://api.landmarkcloudservices.com/connect
  baseurl_source: declared
  description: Operations to create and receive order results.
  name: Landmark Information Group Order Experience API
  phrasing_intents:
  - id: order-experience-create-order
    intent: Create an order for a transaction
    question: How do I create an order for a product transaction?
  - id: order-experience-get-order
    intent: Get an order
    question: What are the details of a specific order?
  - id: order-experience-get-order-status
    intent: Get an order's status
    question: Has my order been completed yet?
  - id: order-experience-download-order-documents
    intent: Download an order result document
    question: How do I download the results of an order?
  - id: order-experience-override-order-result-aml-section
    intent: Override an AML result section
    question: Can I change an AML result from Refer to Pass?
  phrasing_ops: 5
  slug: landmark-information-order-experience-api-api
- baseURL: https://api.landmarkcloudservices.com/conveyances
  baseurl_source: contract
  description: Quotes are where a job begins. You build a quote for your client's transaction, get back the panel conveyancers available to you with their pricing, and instruct one of them to turn the quote into a l
  name: Landmark Information Group Quotes API
  phrasing_intents:
  - id: conveyances-experience-quote-create
    intent: Request conveyancing quotes for a property
    question: How do I get conveyancing quotes for a property I'm buying?
  - id: conveyances-experience-quote-list
    intent: List my conveyancing quotes
    question: Which conveyancing quotes have I created?
  - id: conveyances-experience-quote-read
    intent: Get the details of a conveyancing quote
    question: What conveyancers are available for a quote and what do they charge?
  - id: conveyances-experience-quote-pdf-download
    intent: Download a conveyancing quote as a PDF
    question: Can I download a quote as a PDF to share with my client?
  - id: conveyances-experience-quote-instruct
    intent: Instruct a conveyancing quote into a case
    question: How do I turn a conveyancing quote into a live case?
  - id: conveyances-experience-quote-address-update
    intent: Update a conveyancing quote's property address
    question: Can I correct the property address on a conveyancing quote?
  - id: conveyances-experience-quote-product-details-update
    intent: Update a conveyancing quote's product details
    question: Can I change the product details on a conveyancing quote?
  - id: conveyances-experience-quote-person-create
    intent: Add an applicant to a conveyancing quote
    question: How do I add a buyer to a conveyancing quote?
  phrasing_ops: 10
  slug: landmark-information-quotes-api
- baseURL: https://api.landmarkcloudservices.com
  baseurl_source: contract
  description: APIs for tracking asynchronous request status
  name: Landmark Information Group Transaction Requests API
  phrasing_intents:
  - id: getTransactionRequestStatus
    intent: Check the status of an Experience API request
    question: Has my create-case request finished processing?
  phrasing_ops: 1
  slug: landmark-information-transaction-requests-api
arazzos:
- description: Create a Document Vault, add a document, set the recipient organisation and a recipient, and read back the vault and its activity trail.
  name: Assemble a Contract Pack Vault
  slug: landmark-information-assemble-contract-pack
- description: Place a compliance product order, poll it to completion, read the result and download the result document.
  name: Order a Landmark compliance check and collect the result
  slug: landmark-information-order-compliance-check
- description: Create a conveyancing quote, complete it with a person, property address and product details, produce the quote PDF and instruct a panel conveyancer.
  name: Quote to conveyancing instruction
  slug: landmark-information-quote-to-instruction
- description: Register a callback endpoint for Secure Panel Network valuation milestones, update its configuration, then remove it.
  name: Subscribe to valuation milestone notifications
  slug: landmark-information-subscribe-valuation-milestones
artifact_total: 31
asyncapis:
- description: ''
  name: Landmark Information Webhooks
  slug: landmark-information-webhooks
collections:
- collection_type: open
  name: Landmark Conveyancing Experience API
  slug: open-landmark-information-conveyancing-experience-api
- collection_type: open
  name: Document Vault API
  slug: open-landmark-information-document-vault-api
- collection_type: open
  name: Intelliworks APIs
  slug: open-landmark-information-intelliworks-api
- collection_type: open
  name: Milestone Notification Service API
  slug: open-landmark-information-milestone-notification-service-api
- collection_type: open
  name: Order Experience API
  slug: open-landmark-information-order-experience-api
common:
- group: other
  href: https://artifacts.apis.io/landmark-information/capabilities/landmark-information-capability-edges.yml
  title: Landmark Information Group Business Capability Map
  type: CapabilityMap
  url: capabilities/landmark-information-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/landmark-information/overlays/landmark-information-order-experience-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landmark-information-order-experience-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landmark-information/skills/landmark-information-order-compliance-check.md
  title: ''
  type: AgentSkill
  url: skills/landmark-information-order-compliance-check.md
- group: other
  href: https://artifacts.apis.io/landmark-information/overlays/landmark-information-conveyancing-experience-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landmark-information-conveyancing-experience-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landmark-information/skills/landmark-information-quote-and-instruct-conveyancing.md
  title: ''
  type: AgentSkill
  url: skills/landmark-information-quote-and-instruct-conveyancing.md
- group: other
  href: https://artifacts.apis.io/landmark-information/overlays/landmark-information-intelliworks-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landmark-information-intelliworks-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landmark-information/skills/landmark-information-create-intelliworks-case.md
  title: ''
  type: AgentSkill
  url: skills/landmark-information-create-intelliworks-case.md
- group: other
  href: https://artifacts.apis.io/landmark-information/overlays/landmark-information-document-vault-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landmark-information-document-vault-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landmark-information/skills/landmark-information-build-contract-pack-vault.md
  title: ''
  type: AgentSkill
  url: skills/landmark-information-build-contract-pack-vault.md
- group: other
  href: https://artifacts.apis.io/landmark-information/overlays/landmark-information-milestone-notification-service-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landmark-information-milestone-notification-service-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landmark-information/skills/landmark-information-subscribe-valuation-milestones.md
  title: ''
  type: AgentSkill
  url: skills/landmark-information-subscribe-valuation-milestones.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.landmarkcloudservices.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.landmarkcloudservices.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.landmarkcloudservices.com/conveyances-experience-api.html#section/Getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.landmark.co.uk/our-group/contact/
- group: design
  href: https://artifacts.apis.io/landmark-information/conventions/landmark-information-conventions.yml
  title: ''
  type: Conventions
  url: conventions/landmark-information-conventions.yml
- group: design
  href: https://artifacts.apis.io/landmark-information/errors/landmark-information-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/landmark-information-problem-types.yml
- group: design
  href: https://artifacts.apis.io/landmark-information/lifecycle/landmark-information-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/landmark-information-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/landmark-information/changelog/landmark-information-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/landmark-information-changelog.yml
- group: start
  href: https://artifacts.apis.io/landmark-information/sandbox/landmark-information-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/landmark-information-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/landmark-information/rate-limits/landmark-information-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/landmark-information-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/landmark-information/conformance/landmark-information-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landmark-information-conformance.yml
- group: design
  href: https://artifacts.apis.io/landmark-information/data-model/landmark-information-data-model.yml
  title: ''
  type: DataModel
  url: data-model/landmark-information-data-model.yml
- group: agent
  href: https://artifacts.apis.io/landmark-information/well-known/landmark-information-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landmark-information-well-known.yml
- group: design
  href: https://artifacts.apis.io/landmark-information/asyncapi/landmark-information-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/landmark-information-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/landmark-information/mcp/landmark-information-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/landmark-information-mcp.yml
- group: agent
  href: https://artifacts.apis.io/landmark-information/llms/landmark-information-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landmark-information-llms.txt
- group: agent
  href: https://artifacts.apis.io/landmark-information/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/landmark-information/agentic-access/landmark-information-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/landmark-information-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/landmark-information/arazzo/_index.yml
  title: ''
  type: Arazzo
  url: arazzo/_index.yml
- group: auth
  href: https://artifacts.apis.io/landmark-information/security/landmark-information-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landmark-information-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/landmark-information/scopes/landmark-information-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/landmark-information-scopes.yml
- group: auth
  href: https://artifacts.apis.io/landmark-information/authentication/landmark-information-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landmark-information-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.landmark.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.landmarkcloudservices.com/
- group: auth
  href: https://artifacts.apis.io/landmark-information/authentication/landmark-information-openid-configuration.json
  title: ''
  type: Authentication
  url: authentication/landmark-information-openid-configuration.json
- group: start
  title: ''
  type: SignUp
  url: https://www.landmark.co.uk/our-group/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.landmark.co.uk/news-insights/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.landmark.co.uk/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landmark.co.uk/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landmark.co.uk/terms-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Landmark-Information-Group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/landmark-information-group
- group: company
  title: ''
  type: Careers
  url: https://www.landmark.co.uk/careers/
- group: company
  title: ''
  type: Partners
  url: https://www.landmark.co.uk/partners-suppliers/
- group: commercial
  href: https://artifacts.apis.io/landmark-information/terms/landmark-information-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/landmark-information-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/landmark-information/privacy/landmark-information-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/landmark-information-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/landmark-information/eligibility/landmark-information-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/landmark-information-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/landmark-information/data-license/landmark-information-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/landmark-information-data-license.yml
created: '2026-07-26'
description: 'Landmark Information Group is a United Kingdom property and land data business, part of Daily Mail and General Trust (DMGT), that sits in the middle of the UK residential and commercial property transaction rather than at the listing end of it. Founded in 1995 and headquartered in Exeter, it aggregates 700+ datasets from nearly 400 suppliers — Ordnance Survey mapping and AddressBase/UPRN addressing, environmental and flood and mining risk, historical maps, planning applications, and Barbour ABI project data — and sells them as conveyancing search reports (SearchFlow, Envirocheck, RiskView, SiteSolutions), estate agency compliance and material information products (LandmarkAgent, Metropix floor plans), case management software for property lawyers (Optimus, Intelliworks, Ochresoft, Vantage), and lender/surveyor valuation infrastructure (Secure Panel Network SPN and SPN+, Q-Guard). The UK has no MLS and no RESO equivalent — residential listings are controlled by the Rightmove/Zoopla
  duopoly and reached through agency CRMs — so Landmark is not a listings company; it is the transaction-data and workflow layer beneath conveyancers, lenders, surveyors, and agents. Its API posture is unusually honest for this sector: Landmark runs a genuinely public, un-gated API documentation portal at landmarkcloudservices.com that publishes full OpenAPI 3.x contracts for its Compliance/Order, Conveyancing, Intelliworks, Document Vault, and Milestone Notification APIs, plus a public HTML technical pack for the Barbour ABI-powered Planning API. Reading the contracts is open to anyone; calling them is not. Every API is OAuth 2.0 client-credentials against Landmark''s Auth0 tenant with a client ID and secret issued only after a commercial account is onboarded ("your Landmark contact will confirm what''s available to you"), and the Planning API requires a paid subscription or pay-as-you-go agreement plus an API key issued by Landmark. There is no RESO Web API certification, no RESO Data
  Dictionary posture, no OData $metadata document and no Universal Property Identifier anywhere in Landmark''s surface — RESO is a North American MLS construct and is simply absent from the UK market. Landmark publishes no open data of its own; the open UK property layer belongs to HM Land Registry and Ordnance Survey, both of which are Landmark suppliers rather than Landmark products.'
image: https://www.landmarkcloudservices.com/assets/favicon.png
layout: provider
modified: '2026-07-26'
name: Landmark Information Group
nav: Providers
network: true
overview: 'Landmark Information Group publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activities API, Cases API, Document Vaults API, and 7 more. Tagged areas include Real Estate, United Kingdom, PropTech, Property Data, and Conveyancing.


  The Landmark Information Group catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Landmark Information Group''s developer surface includes API reference, getting-started guide, support, changelog, sandbox, authentication, documentation, and 42 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 2
  name: Landmark Information Group Rate Limits
  slug: landmark-information-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Landmark Information Group API Rules
  rule_count: 66
  severity_counts:
    error: 46
    hint: 0
    info: 8
    warn: 12
  slug: landmark-information-rules
scopes:
- name: Landmark Information Group Scopes
  scope_count: 0
  slug: landmark-information-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.14
  coverage:
    artifact_dirs: 37
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 61.6
    developer_ergonomics: 64.5
    discoverability: 62.5
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/landmark-information/landmark-information-2026-08-07T171441.png
security:
- kind: authentication
  name: Landmark Information Group Authentication
  slug: landmark-information-authentication
  summary_line: http/oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Landmark Information Group Domain Security
  slug: landmark-information-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Build and share a Contract Pack Vault
  slug: landmark-information-build-contract-pack-vault
  url: https://artifacts.apis.io/landmark-information/skills/landmark-information-build-contract-pack-vault.md
- name: Create and progress an Intelliworks case from another system
  slug: landmark-information-create-intelliworks-case
  url: https://artifacts.apis.io/landmark-information/skills/landmark-information-create-intelliworks-case.md
- name: Order a Landmark compliance check and collect the result
  slug: landmark-information-order-compliance-check
  url: https://artifacts.apis.io/landmark-information/skills/landmark-information-order-compliance-check.md
- name: Quote and instruct panel conveyancing
  slug: landmark-information-quote-and-instruct-conveyancing
  url: https://artifacts.apis.io/landmark-information/skills/landmark-information-quote-and-instruct-conveyancing.md
- name: Subscribe to Landmark valuation milestone notifications
  slug: landmark-information-subscribe-valuation-milestones
  url: https://artifacts.apis.io/landmark-information/skills/landmark-information-subscribe-valuation-milestones.md
slug: landmark-information
tags:
- Real Estate
- United Kingdom
- PropTech
- Property Data
- Conveyancing
- Land Registry
- Geospatial
- Valuation
- AML
- Planning Data
- Mortgage
website: https://www.landmark.co.uk/
---
