---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: HOVER Agentic Access
  operation_count: 76
  slug: hover-agentic-access
  summary_line: 76 operations · 31 acting
api_count: 5
apis:
- description: REST API for creating and managing property capture jobs, retrieving 3D models and measurement deliverables, inspections, estimates, instant-design leads, and webhooks. OAuth 2.0 authenticated. Versio
  name: HOVER API
  slug: hover-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Agreements API from HOVER — 1 operation(s) for agreements.
  name: HOVER Agreements API
  phrasing_intents:
  - id: get_api-v1-agreements-project-management-proposal-document-id-1
    intent: Get a project management proposal agreement
    question: What does a project management proposal agreement contain?
  phrasing_ops: 1
  slug: hover-agreements-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Blueprints API from HOVER — 1 operation(s) for blueprints.
  name: HOVER Blueprints API
  phrasing_intents:
  - id: blueprint-upload-build-all
    intent: Build all elevations of a blueprint
    question: How do I generate every elevation view of a blueprint in one workflow?
  phrasing_ops: 1
  slug: hover-blueprints-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Blueprints (COPY) API from HOVER — 1 operation(s) for blueprints (copy).
  name: HOVER Blueprints (COPY) API
  phrasing_intents:
  - id: blueprint-upload-specify-details
    intent: Create a blueprint submission
    question: How do I start a blueprint submission by specifying its details?
  phrasing_ops: 1
  slug: hover-blueprints-copy-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Capture Requests API from HOVER — 6 operation(s) for capture requests.
  name: HOVER Capture Requests API
  phrasing_intents:
  - id: list-capture-requests
    intent: List capture requests
    question: Which capture requests have been sent to my team?
  - id: create-capture-request
    intent: Send a capture request
    question: How do I send a capture request to a user for a domain capture?
  - id: check-for-existing-capture-request
    intent: Check if a capture request exists
    question: Has a capture request already been sent to a given email?
  - id: get-capture-request-link
    intent: Get a capture request link
    question: Where is the link a user needs to open to complete a capture request?
  - id: delete-capture-request
    intent: Delete a capture request
    question: How do I cancel a capture request that was sent by mistake?
  - id: resend-capture-request-notifications
    intent: Resend capture request notifications
    question: How do I resend capture request notifications to the user?
  - id: get_api-v2-capture-requests-id-details
    intent: Get capture request details
    question: What are the details of a capture request, like its status and recipient?
  phrasing_ops: 7
  slug: hover-capture-requests-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Deliverables API from HOVER — 1 operation(s) for deliverables.
  name: HOVER Deliverables API
  phrasing_intents:
  - id: list-available-deliverables
    intent: List deliverables available for a wallet
    question: Which deliverables can I order for a given wallet?
  phrasing_ops: 1
  slug: hover-deliverables-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Estimates API from HOVER — 3 operation(s) for estimates.
  name: HOVER Estimates API
  phrasing_intents:
  - id: get_api-v1-estimates-project-management-production-list-id
    intent: Get an estimate's details
    question: What line items and totals are on a specific estimate?
  - id: post_api-v1-estimates-project-management-production-list-id-order-documents
    intent: Create an order document from an estimate
    question: How do I turn an estimate into a PDF or CSV order document?
  - id: get_api-v1-estimates-project-management-production-list-id-order-documents-id
    intent: Download an order document
    question: Where do I download the order document once it's ready?
  phrasing_ops: 3
  slug: hover-estimates-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: 'The Https: API from HOVER — 2 operation(s) for https:.'
  name: 'HOVER Https: API'
  phrasing_intents:
  - id: update-job-share-link
    intent: Edit a job share link
    question: Can I change the recipient email on a job share link?
  - id: get-fml-export
    intent: Download a model's FML CAD export
    question: How do I download the FML CAD file for a model?
  phrasing_ops: 2
  slug: hover-https-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Inspection Workflows API from HOVER — 2 operation(s) for inspection workflows.
  name: HOVER Inspection Workflows API
  phrasing_intents:
  - id: get-inspection-workflow-details
    intent: Get an inspection workflow
    question: What does a specific inspection workflow contain?
  - id: share-inspection-workflow
    intent: Share an inspection workflow with an org
    question: How do I share an inspection workflow with another organization?
  phrasing_ops: 2
  slug: hover-inspection-workflows-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Inspections API from HOVER — 4 operation(s) for inspections.
  name: HOVER Inspections API
  phrasing_intents:
  - id: get-inspection-pdf-1
    intent: Download an inspection report as PDF
    question: Can I download a completed inspection as a PDF?
  - id: getInspectionDetails
    intent: Get details of an inspection
    question: What were the findings and notes on a specific inspection?
  - id: getInspectionPhotos
    intent: List photos from an inspection
    question: Which photos were taken during an inspection?
  - id: listInspections
    intent: List inspections on a job
    question: Which inspections have been done on a roofing job?
  phrasing_ops: 4
  slug: hover-inspections-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Instant Design API from HOVER — 4 operation(s) for instant design.
  name: HOVER Instant Design API
  phrasing_intents:
  - id: list-instant-design-images
    intent: List Instant Design images
    question: Which Instant Design images were generated for a lead?
  - id: show-instant-design-image
    intent: Get an Instant Design image
    question: How do I fetch one Instant Design image?
  - id: list-instant-design-leads
    intent: List Instant Design leads
    question: What leads came in through the Instant Design form?
  - id: show-instant-design-lead
    intent: Get an Instant Design lead
    question: How do I see the details of one Instant Design lead?
  phrasing_ops: 4
  slug: hover-instant-design-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Job Shares API from HOVER — 2 operation(s) for job shares.
  name: HOVER Job Shares API
  phrasing_intents:
  - id: list-job-share-links
    intent: List job share links
    question: Which job share links have I created?
  - id: show-job-share-link
    intent: Get a job share link
    question: How do I view one job share link?
  - id: delete-job-share-link
    intent: Delete a job share link
    question: How do I revoke a job share link?
  phrasing_ops: 3
  slug: hover-job-shares-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Jobs API from HOVER — 10 operation(s) for jobs.
  name: HOVER Jobs API
  phrasing_intents:
  - id: update-a-job
    intent: Update a job's metadata
    question: Can I change the metadata on an existing job?
  - id: get_api-v1-jobs-job-id-estimate-production-lists
    intent: List estimates on a job
    question: Which estimates are attached to a job?
  - id: re-assign-requesting-user
    intent: Re-assign a job's requesting user
    question: How do I change who requested a job?
  - id: update-job-test-state-single-structure
    intent: Set a single-structure test job to a state
    question: Can I set a single-structure test job to complete or failed?
  - id: list-jobs
    intent: List jobs
    question: Which jobs are in my organization?
  - id: multi-structure-test-jobs
    intent: Create a multi-structure test job
    question: Can I create a multi-structure test job with failed models?
  - id: show-job-details
    intent: Get all details of a job
    question: What are all the details of a job, including measurements and images?
  - id: create-job-share-link-with-password
    intent: Create a password-protected share link for a job
    question: How do I share a job with a password-protected link?
  phrasing_ops: 10
  slug: hover-jobs-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Models API from HOVER — 10 operation(s) for models.
  name: HOVER Models API
  phrasing_intents:
  - id: get-skp-export
    intent: Download a SketchUp SKP file for a model
    question: How do I download the SketchUp file for a model?
  - id: get-xml-3d-export
    intent: Download a model's XML 3D export
    question: Can I export a model's 3D geometry as XML?
  - id: get-esx-export
    intent: Download a model's ESX export
    question: How do I export a model's ESX file?
  - id: get-json-measurements
    intent: Download a model's measurements as JSON
    question: Can I get a model's measurements as JSON?
  - id: get-measurements-pdf
    intent: Download a model's measurements as a PDF
    question: Can I print a model's measurements as a PDF?
  - id: get-xlsx-measurements
    intent: Download a model's measurements as an Excel file
    question: Can I export a model's measurements to Excel?
  - id: get_api-v3-models-model-id-artifacts-wireframe-name-1
    intent: Download a model's wireframe image
    question: Can I get a wireframe image of a model?
  - id: list-deliverable-change-requests
    intent: List change requests on a model
    question: What change requests have been made on a model?
  phrasing_ops: 11
  slug: hover-models-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Notes API from HOVER — 1 operation(s) for notes.
  name: HOVER Notes API
  phrasing_intents:
  - id: update-note
    intent: Update a note
    question: How do I edit the text of a note?
  - id: delete-note
    intent: Delete a note
    question: How do I remove a note from a domain?
  phrasing_ops: 2
  slug: hover-notes-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Notes.json API from HOVER — 1 operation(s) for notes.json.
  name: HOVER Notes.json API
  phrasing_intents:
  - id: list-notes
    intent: List notes on a job
    question: What notes have been left on a domain job?
  - id: create-note
    intent: Add a note to a property
    question: How do I attach a note to a domain in Hover?
  phrasing_ops: 2
  slug: hover-notes-json-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Oauth API from HOVER — 3 operation(s) for oauth.
  name: HOVER OAuth API
  phrasing_intents:
  - id: get-authorization-code
    intent: Get an OAuth authorization code
    question: How do I start the OAuth flow to get an access token?
  - id: generate-access-token
    intent: Exchange an authorization code for a token
    question: How do I turn an OAuth authorization code into an access token?
  - id: refresh-access-token
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expired?
  phrasing_ops: 3
  slug: hover-oauth-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Orgs API from HOVER — 6 operation(s) for orgs.
  name: HOVER Orgs API
  phrasing_intents:
  - id: show-organization-details
    intent: Get my organization's details
    question: What are the details of the organization I'm signed in to?
  - id: update-organization
    intent: Update my organization's details
    question: How do I change my organization's name or settings?
  - id: invite-user
    intent: Invite a user to my organization
    question: How do I add a new person to my organization?
  - id: remove-user-from-org
    intent: Remove a user from my organization
    question: How do I take a user off my organization?
  - id: send-invitation-email
    intent: Resend an invitation email
    question: How do I resend the invitation email to someone?
  - id: list-organization-tree
    intent: List organizations I administer
    question: Which organizations do I administer?
  phrasing_ops: 6
  slug: hover-orgs-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Payments API from HOVER — 4 operation(s) for payments.
  name: HOVER Payments API
  phrasing_intents:
  - id: get-payment-receipt-html
    intent: Get a payment receipt as HTML
    question: Can I get a payment receipt as HTML for a job payment?
  - id: get-payment-receipt-pdf
    intent: Get a payment receipt as PDF
    question: Can I get a payment receipt as a PDF?
  - id: get-jobs-payment-details
    intent: Get a job's payment details and payment ID
    question: How do I find the payment ID for a particular job in Hover?
  - id: list-payments
    intent: List payments
    question: Which payments were made on a specific job?
  phrasing_ops: 4
  slug: hover-payments-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Users API from HOVER — 2 operation(s) for users.
  name: HOVER Users API
  phrasing_intents:
  - id: list-users
    intent: List users in an organization
    question: How do I find the users in my organization?
  - id: show-user-profile
    intent: Get a user's profile
    question: How do I see the profile of a specific user?
  phrasing_ops: 2
  slug: hover-users-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Wallets API from HOVER — 1 operation(s) for wallets.
  name: HOVER Wallets API
  phrasing_intents:
  - id: list-wallets
    intent: List wallets
    question: Which wallets exist in my Hover organization?
  phrasing_ops: 1
  slug: hover-wallets-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Waste Factor API from HOVER — 1 operation(s) for waste factor.
  name: HOVER Waste Factor API
  phrasing_intents:
  - id: get-roof-rwf
    intent: Calculate a roof's waste factor
    question: What waste factor should I use for a roof with a given area?
  phrasing_ops: 1
  slug: hover-waste-factor-api
- baseURL: https://hover.to/api
  baseurl_source: declared
  description: The Webhooks API from HOVER — 4 operation(s) for webhooks.
  name: HOVER Webhooks API
  phrasing_intents:
  - id: list-webhooks
    intent: List registered webhooks
    question: Which webhooks have I registered for my domain?
  - id: register-webhook
    intent: Register a webhook
    question: How do I register a webhook URL for my domain?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: resend-webhook-verification-code
    intent: Resend a webhook verification code
    question: My webhook verification email never arrived, can I resend it?
  - id: verify-webhook
    intent: Verify a webhook
    question: How do I confirm my webhook URL is reachable?
  phrasing_ops: 5
  slug: hover-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Hover Webhooks
  slug: hover-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/hover/plans/hover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hover-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hover/capabilities/hover-capability-edges.yml
  title: HOVER Business Capability Map
  type: CapabilityMap
  url: capabilities/hover-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hover/agentic-access/hover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hover-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hover/rules/hover-rules.yml
  title: ''
  type: Spectral
  url: rules/hover-rules.yml
- group: design
  href: https://artifacts.apis.io/hover/vocabulary/hover-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hover-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/hover/hosts/hover-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hover-hosts.yml
- group: build
  href: https://artifacts.apis.io/hover/integrations/hover-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hover-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hover/vendors/hover-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hover-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hover.to/press/
- group: auth
  href: https://artifacts.apis.io/hover/scopes/hover-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hover-scopes.yml
- group: operate
  href: https://artifacts.apis.io/hover/rate-limits/hover-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hover-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/hover/security/hover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hover.to
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hover.to
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hover.to/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.hover.to/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.hover.to/docs/creating-and-managing-integrations
- group: operate
  title: ''
  type: Support
  url: https://help.hover.to
- group: company
  title: ''
  type: Blog
  url: https://hover.to/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hoverinc
- group: commercial
  title: ''
  type: Pricing
  url: https://hover.to/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hover.to/onboarding/start
- group: start
  title: ''
  type: Login
  url: https://hover.to/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hover.to/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hover.to/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hover.to
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.hover.to/docs/release-notes
- group: build
  title: ''
  type: Integrations
  url: https://hover.to/integrations
- group: agent
  href: https://artifacts.apis.io/hover/mcp/hover-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hover-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hover/llms/hover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hover-llms.txt
- group: operate
  href: https://artifacts.apis.io/hover/changelog/hover-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hover-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hover/well-known/hover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hover-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/hover/terms/hover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hover/privacy/hover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hover-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hover/compliance/hover-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hover-compliance.yml
- group: other
  href: https://artifacts.apis.io/hover/eligibility/hover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hover-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hover/ai-preferences/hover-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hover-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hover/data-license/hover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hover-data-license.yml
created: '2026-07-17'
description: HOVER turns smartphone photos of a property into an accurate, interactive 3D model with complete exterior and interior measurements for the construction, roofing, insurance, and home-services industries. The HOVER API lets partners programmatically create and manage jobs, send capture requests that invite a homeowner or field technician to photograph a structure, receive real-time status updates via webhooks, and retrieve 3D models and measurement deliverables in JSON, PDF, XLSX, SKP, ESX, FML, and XML formats. Additional endpoints cover inspections, estimates and material lists, instant-design images and leads, blueprint reconstruction, job sharing, notes, users, wallets and payments. Authentication is OAuth 2.0 (authorization code + refresh), and a hosted MCP server exposes the same surface to AI agents. HOVER is backed by GV and Menlo Ventures.
finops:
- has_sources: true
  method: derived
  name: HOVER Finops
  primary_unit: project
  service_category: ''
  slug: hover-finops
  template: false
image: https://hover.to/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at developers.hover.to over HTTP.
  name: HOVER MCP Server
  slug: hoverapi
modified: '2026-07-19'
name: HOVER
nav: Providers
network: true
overview: 'HOVER publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Agreements API, Blueprints API, Blueprints (COPY) API, and 20 more. Tagged areas include Company, Enterprise, Construction, Roofing, and Insurance.


  The HOVER catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HOVER''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: HOVER Plans Pricing
  plan_count: 4
  slug: hover-plans-pricing
- name: HOVER Price Estimates
  plan_count: 0
  slug: hover-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: HOVER Rate Limits
  slug: hover-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: HOVER API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 3
  slug: hover-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 16.6
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.5
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 56.7
    developer_ergonomics: 54.7
    discoverability: 81.7
    operational_transparency: 45.2
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hover/hover-2026-07-25T221536.png
security:
- kind: authentication
  name: HOVER Authentication
  slug: hover-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HOVER Domain Security
  slug: hover-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hover
tags:
- Company
- Enterprise
- Construction
- Roofing
- Insurance
- 3D Modeling
- Property Data
- Measurements
- Home Services
- Geospatial
website: https://hover.to
---
