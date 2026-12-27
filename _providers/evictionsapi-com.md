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
  - rate-limits
  - security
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 7
  name: evictionsapi-com Agentic Access
  operation_count: 105
  slug: evictionsapi-com-agentic-access
  summary_line: 105 operations · 64 acting · 7 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Api Keys API from evictionsapi-com — 2 operation(s) for api keys.
  name: evictionsapi-com Api Keys API
  phrasing_intents:
  - id: getV1ApiKeys
    intent: List my organization's API keys
    question: Which API keys does my organization hold in my credential's mode?
  - id: postV1ApiKeys
    intent: Create an API key
    question: How do I get an API key to call the evictions API?
  - id: deleteV1ApiKeysById
    intent: Revoke an API key
    question: How do I revoke an API key my organization no longer needs?
  phrasing_ops: 3
  slug: evictionsapi-com-api-keys-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Attorney API from evictionsapi-com — 7 operation(s) for attorney.
  name: evictionsapi-com Attorney API
  phrasing_intents:
  - id: getV1AttorneyQueue
    intent: List cases awaiting my review
    question: Which eviction cases are waiting for me to review?
  - id: getV1AttorneyCasesById
    intent: Open a case with its evidence and filings
    question: How do I see the evidence and filings in a case?
  - id: getV1AttorneyCasesByIdDocumentsByDocId
    intent: Download a case document
    question: Can I download a document attached to a case?
  - id: getV1AttorneyCounselAssignments
    intent: List my limited counsel engagements
    question: Which limited counsel engagements have I accepted?
  - id: getV1AttorneyCounselAssignmentsByIdDocumentsByDocId
    intent: Download a document from a counsel engagement
    question: Can I download a document granted by an accepted counsel engagement?
  - id: postV1AttorneyCasesByIdReviews
    intent: Approve, reject or request changes on a case
    question: How do I approve or reject a case after reviewing it?
  - id: postV1AttorneyCasesByIdOutcomes
    intent: Record a court outcome for a case
    question: How do I record the outcome a court gave a case?
  phrasing_ops: 7
  slug: evictionsapi-com-attorney-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Auth API from evictionsapi-com — 8 operation(s) for auth.
  name: evictionsapi-com Auth API
  phrasing_intents:
  - id: postV1AuthSignup
    intent: Sign up for an account
    question: How do I create a new customer organization account with an owner?
  - id: postV1AuthLogin
    intent: Sign in with email and password
    question: How do I log in to my account with my email and password?
  - id: postV1AuthGoogle
    intent: Sign in with Google
    question: How do I sign in with my Google account?
  - id: postV1AuthLogout
    intent: Sign out and revoke my session
    question: How do I sign out of my account?
  - id: postV1AuthPasswordResetRequest
    intent: Request a password reset link
    question: How do I get a link to reset my password?
  - id: postV1AuthPasswordResetConfirm
    intent: Set a new password from a reset link
    question: How do I set a new password after clicking a reset link?
  - id: postV1AuthEmailConfirmRequest
    intent: Resend the email confirmation link
    question: How do I get another confirmation email for my address?
  - id: postV1AuthEmailConfirmConfirm
    intent: Confirm my email address
    question: How do I confirm my email address with the token from the link?
  phrasing_ops: 8
  slug: evictionsapi-com-auth-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Cases API from evictionsapi-com — 20 operation(s) for cases.
  name: evictionsapi-com Cases API
  phrasing_intents:
  - id: postV1Cases
    intent: Create a draft eviction case
    question: How do I start a new eviction case for a property?
  - id: getV1Cases
    intent: List eviction cases
    question: Which eviction cases has my organization filed?
  - id: getV1CasesById
    intent: Get an eviction case
    question: What are the grounds and parties on a specific eviction case?
  - id: patchV1CasesById
    intent: Edit a draft eviction case
    question: Can I change the grounds or parties on an eviction case I'm still drafting?
  - id: getV1CasesByIdManagedFacts
    intent: See what facts a managed case is missing
    question: Which facts are missing before I can file a managed case?
  - id: postV1CasesByIdDocuments
    intent: Upload evidence for a draft case
    question: How do I upload a lease or rent ledger as evidence for a draft case?
  - id: postV1CasesByIdDocumentsFromIntake
    intent: Move an intake inbox file onto a draft case
    question: Can I pull a waiting file from the intake inbox and attach it to a draft case?
  - id: getV1CasesByIdDocumentsByDocId
    intent: Download a document from an eviction case
    question: Can I download a document attached to an eviction case?
  phrasing_ops: 25
  slug: evictionsapi-com-cases-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Charges API from evictionsapi-com — 2 operation(s) for charges.
  name: evictionsapi-com Charges API
  phrasing_intents:
  - id: getV1Charges
    intent: List charges across all cases
    question: Which charges has my organization collected across all cases?
  - id: getV1ChargesByLandlord
    intent: Summarize each landlord's charges
    question: How much has each landlord collected in this mode?
  phrasing_ops: 2
  slug: evictionsapi-com-charges-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Charges.csv API from evictionsapi-com — 1 operation(s) for charges.csv.
  name: evictionsapi-com Charges.csv API
  phrasing_intents:
  - id: getV1ChargesCsv
    intent: Download a CSV of eviction charges
    question: Can I export the latest eviction charges as a CSV?
  phrasing_ops: 1
  slug: evictionsapi-com-charges-csv-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Extract API from evictionsapi-com — 1 operation(s) for extract.
  name: evictionsapi-com Extract API
  phrasing_intents:
  - id: postV1Extract
    intent: Read a lease document
    question: How do I extract text from a lease PDF or image?
  phrasing_ops: 1
  slug: evictionsapi-com-extract-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Geo API from evictionsapi-com — 1 operation(s) for geo.
  name: evictionsapi-com Geo API
  phrasing_intents:
  - id: postV1GeoCounty
    intent: Find the county for a US address
    question: Which county does a US street address fall in?
  phrasing_ops: 1
  slug: evictionsapi-com-geo-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from evictionsapi-com — 1 operation(s) for health.
  name: evictionsapi-com Health API
  phrasing_intents:
  - id: getV1Health
    intent: Check the service is up
    question: Is the evictions API up right now?
  phrasing_ops: 1
  slug: evictionsapi-com-health-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Intake API from evictionsapi-com — 4 operation(s) for intake.
  name: evictionsapi-com Intake API
  phrasing_intents:
  - id: getV1IntakeAddress
    intent: Get the organization's intake email address
    question: What email address should I send intake cases to?
  - id: postV1IntakeAddressRotate
    intent: Rotate the intake email address
    question: How do I rotate the intake inbox email address?
  - id: getV1IntakeFiles
    intent: List files in the intake inbox
    question: Which files are waiting in the intake inbox?
  - id: postV1IntakeFiles
    intent: Hold a file in the intake inbox
    question: How do I hold a PDF in the intake inbox until a case starts?
  - id: getV1IntakeFilesById
    intent: Download an intake inbox file
    question: How do I download a file waiting in the intake inbox?
  - id: deleteV1IntakeFilesById
    intent: Delete an intake inbox file
    question: How do I delete a file from the intake inbox?
  phrasing_ops: 6
  slug: evictionsapi-com-intake-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Integrations API from evictionsapi-com — 5 operation(s) for integrations.
  name: evictionsapi-com Integrations API
  phrasing_intents:
  - id: getV1Integrations
    intent: List property management connections
    question: Which property management systems are connected to my account?
  - id: postV1IntegrationsBySystemConnect
    intent: Connect a property management system
    question: How do I connect my Buildium account to Evictions API?
  - id: deleteV1IntegrationsBySystem
    intent: Disconnect a property management system
    question: How do I unlink a property management system from my account?
  - id: postV1IntegrationsBySystemLeases
    intent: Search leases in a connected system
    question: Can I search leases in my connected property management system by tenant name?
  - id: postV1IntegrationsBySystemPull
    intent: Pull one lease from a connected system
    question: Can I read a single lease from my connected property management system to answer a case?
  phrasing_ops: 5
  slug: evictionsapi-com-integrations-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Invitations API from evictionsapi-com — 2 operation(s) for invitations.
  name: evictionsapi-com Invitations API
  phrasing_intents:
  - id: getV1InvitationsByToken
    intent: Open an invitation link
    question: What organization and role does an invitation link give me?
  - id: postV1InvitationsByTokenAccept
    intent: Accept an invitation and create an account
    question: How do I accept an invitation and create a user account?
  phrasing_ops: 2
  slug: evictionsapi-com-invitations-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Jurisdictions API from evictionsapi-com — 1 operation(s) for jurisdictions.
  name: evictionsapi-com Jurisdictions API
  phrasing_intents:
  - id: getV1JurisdictionsResolve
    intent: Check whether a jurisdiction is served
    question: Is a given state, county and city served by the eviction service?
  phrasing_ops: 1
  slug: evictionsapi-com-jurisdictions-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Landlords API from evictionsapi-com — 6 operation(s) for landlords.
  name: evictionsapi-com Landlords API
  phrasing_intents:
  - id: getV1Landlords
    intent: List landlords the organization acts for
    question: Which landlords has my organization represented?
  - id: postV1Landlords
    intent: Add a landlord the organization acts for
    question: How do I add a new landlord to represent?
  - id: getV1LandlordsById
    intent: Get one landlord and its management agreement
    question: What management agreement does a specific landlord have?
  - id: patchV1LandlordsById
    intent: Update a landlord
    question: How do I change a landlord's contact details?
  - id: postV1LandlordsByIdArchive
    intent: Archive a landlord
    question: How do I archive a landlord so it can't be chosen for new cases?
  - id: postV1LandlordsByIdUnarchive
    intent: Unarchive a landlord
    question: How do I bring an archived landlord back into use?
  - id: postV1LandlordsByIdDocuments
    intent: Upload a landlord's management agreement
    question: How do I upload the management agreement for a landlord?
  - id: getV1LandlordsByIdDocumentsByDocId
    intent: Download a landlord's document
    question: How do I download a management agreement on file for a landlord?
  phrasing_ops: 8
  slug: evictionsapi-com-landlords-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Me API from evictionsapi-com — 9 operation(s) for me.
  name: evictionsapi-com Me API
  phrasing_intents:
  - id: getV1Me
    intent: Get my own profile and organization
    question: Who am I signed in as, and which organization does this session act for?
  - id: patchV1Me
    intent: Change my own name
    question: How do I change the name on my own account?
  - id: postV1MeOrganization
    intent: Act for another organization
    question: How do I switch the organization my session acts for?
  - id: postV1MeOrganizations
    intent: Start a new unverified organization
    question: How do I start a new organization as an owner?
  - id: postV1MeOrganizationsByIdLeave
    intent: Leave an organization
    question: How do I leave an organization I belong to?
  - id: patchV1MeOrganizationsById
    intent: Choose which organization case emails I get
    question: How do I stop getting case emails for an organization?
  - id: postV1MePassword
    intent: Change my password
    question: How do I change my password?
  - id: postV1MeEmail
    intent: Request an email change
    question: How do I change my account email address?
  phrasing_ops: 10
  slug: evictionsapi-com-me-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from evictionsapi-com — 1 operation(s) for openapi.json.
  name: evictionsapi-com Openapi.json API
  phrasing_intents:
  - id: getV1OpenapiJson
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the Evictions API?
  phrasing_ops: 1
  slug: evictionsapi-com-openapi-json-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Organization API from evictionsapi-com — 6 operation(s) for organization.
  name: evictionsapi-com Organization API
  phrasing_intents:
  - id: getV1Organization
    intent: Get my organization and its members
    question: Which members belong to my organization?
  - id: patchV1Organization
    intent: Update my organization's profile
    question: How do I change my organization's name or contact email?
  - id: patchV1OrganizationMembersByUserId
    intent: Change an organization member's role
    question: How do I make a team member an owner or viewer?
  - id: deleteV1OrganizationMembersByUserId
    intent: Remove a member from my organization
    question: How do I remove someone from my organization?
  - id: getV1OrganizationActivity
    intent: Read my organization's activity log
    question: Who invited or removed people in my organization?
  - id: getV1OrganizationInvitations
    intent: List pending organization invitations
    question: Which invitations are still pending for my organization?
  - id: postV1OrganizationInvitations
    intent: Invite someone to my organization
    question: How do I invite a new person to my organization?
  - id: postV1OrganizationInvitationsByIdResend
    intent: Resend a pending organization invitation
    question: How do I send a pending invitation again with a new link?
  phrasing_ops: 9
  slug: evictionsapi-com-organization-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Payment Method API from evictionsapi-com — 4 operation(s) for payment method.
  name: evictionsapi-com Payment Method API
  phrasing_intents:
  - id: getV1PaymentMethod
    intent: Get the default card for automatic charges
    question: Which card does the system use to charge full-service cases automatically?
  - id: postV1PaymentMethodSetup
    intent: Start saving a card for automatic charges
    question: How do I add a card so the system can charge full-service cases automatically?
  - id: postV1PaymentMethodConfirm
    intent: Confirm a saved card for automatic charges
    question: How do I finish saving a card I just set up?
  - id: postV1PaymentMethodTestSetup
    intent: Test saving a card in sandbox mode
    question: Can I test saving a card in sandbox mode?
  phrasing_ops: 4
  slug: evictionsapi-com-payment-method-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Payment Methods API from evictionsapi-com — 4 operation(s) for payment methods.
  name: evictionsapi-com Payment Methods API
  phrasing_intents:
  - id: getV1PaymentMethods
    intent: List saved cards
    question: Which cards are saved for automatic charges?
  - id: postV1PaymentMethodsSetup
    intent: Start adding a card
    question: How do I add a new card for automatic charges?
  - id: postV1PaymentMethodsConfirm
    intent: Confirm a card setup
    question: How do I finish adding a card after the payment provider's page?
  - id: patchV1PaymentMethodsById
    intent: Rename or set a default card
    question: Can I rename a saved card?
  - id: deleteV1PaymentMethodsById
    intent: Remove a saved card
    question: How do I remove a card so it is never charged again?
  phrasing_ops: 5
  slug: evictionsapi-com-payment-methods-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Public API from evictionsapi-com — 2 operation(s) for public.
  name: evictionsapi-com Public API
  phrasing_intents:
  - id: getV1PublicPricing
    intent: Get the platform pricing
    question: What is the platform fee for each starting step?
  - id: postV1PublicLeads
    intent: Send a website lead request
    question: How do I send an access request from my website?
  phrasing_ops: 2
  slug: evictionsapi-com-public-api
- baseURL: https://api.evictionsapi.com
  baseurl_source: declared
  description: The Webhook Endpoints API from evictionsapi-com — 2 operation(s) for webhook endpoints.
  name: evictionsapi-com Webhook Endpoints API
  phrasing_intents:
  - id: postV1WebhookEndpoints
    intent: Register a webhook endpoint
    question: How do I start receiving webhook events for my account?
  - id: getV1WebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints does my organization have registered?
  - id: deleteV1WebhookEndpointsById
    intent: Delete a webhook endpoint
    question: How do I stop sending webhook events to a URL?
  phrasing_ops: 3
  slug: evictionsapi-com-webhook-endpoints-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/evictionsapi-com/capabilities/evictionsapi-com-capability-edges.yml
  title: evictionsapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/evictionsapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evictionsapi-com/agentic-access/evictionsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evictionsapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/evictionsapi-com/rate-limits/evictionsapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evictionsapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evictionsapi-com/plans/evictionsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evictionsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/rules/evictionsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/evictionsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/json-ld/evictionsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evictionsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/vocabulary/evictionsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evictionsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evictionsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/data-model/evictionsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evictionsapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/conventions/evictionsapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/evictionsapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/conventions/evictionsapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evictionsapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/evictionsapi-com/authentication/evictionsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evictionsapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/errors/evictionsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evictionsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evictionsapi-com/conformance/evictionsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evictionsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evictionsapi-com/llms/evictionsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evictionsapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/evictionsapi-com/mcp/evictionsapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/evictionsapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/evictionsapi-com/mcp/evictionsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evictionsapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evictionsapi-com/well-known/evictionsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evictionsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/evictionsapi-com/hosts/evictionsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evictionsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evictionsapi-com/vendors/evictionsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evictionsapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evictionsapi.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evictionsapi.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.evictionsapi.com<!--
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evictionsapi
- group: auth
  href: https://artifacts.apis.io/evictionsapi-com/security/evictionsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evictionsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evictionsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://evictionsapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://evictionsapi.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://evictionsapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://evictionsapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://evictionsapi.com/signup
- group: commercial
  href: https://artifacts.apis.io/evictionsapi-com/terms/evictionsapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evictionsapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evictionsapi-com/privacy/evictionsapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evictionsapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evictionsapi-com/eligibility/evictionsapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evictionsapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evictionsapi-com/ai-preferences/evictionsapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evictionsapi-com-ai-preferences.yml
created: '2026-10-30'
description: Evictions API provides a platform to start eviction cases online across all 50 US states and DC. Users can submit case details via a web form, API, or AI agent; a licensed attorney reviews, serves notice, and files in court. The service charges a platform fee per step and integrates with webhooks for status updates.
finops:
- has_sources: true
  method: derived
  name: evictionsapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: evictionsapi-com-finops
  template: true
image: https://evictionsapi.com/opengraph-image
json_schemas:
- name: Card
  property_count: 8
  slug: evictionsapi-com-card
- name: CaseForAttorney
  property_count: 29
  slug: evictionsapi-com-case-for-attorney
- name: Case
  property_count: 27
  slug: evictionsapi-com-case
- name: Charge
  property_count: 8
  slug: evictionsapi-com-charge
- name: ComplaintToSign
  property_count: 3
  slug: evictionsapi-com-complaint-to-sign
- name: CustomerCharge
  property_count: 12
  slug: evictionsapi-com-customer-charge
- name: Document
  property_count: 8
  slug: evictionsapi-com-document
- name: IntakeFile
  property_count: 8
  slug: evictionsapi-com-intake-file
- name: Landlord
  property_count: 11
  slug: evictionsapi-com-landlord
- name: ManagedFacts
  property_count: 7
  slug: evictionsapi-com-managed-facts
- name: PaymentMethod
  property_count: 3
  slug: evictionsapi-com-payment-method
- name: PmsPull
  property_count: 4
  slug: evictionsapi-com-pms-pull
jsonld:
- class_count: 27
  name: Evictionsapi Com Context
  property_count: 115
  slug: evictionsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at evictionsapi.com.
  name: evictionsapi-com MCP Server
  slug: evictionsapi-com-mcp-yml
modified: '2026-10-30'
name: evictionsapi-com
nav: Providers
network: true
overview: 'evictionsapi-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Api Keys API, Attorney API, Auth API, and 18 more. Tagged areas include Legal Tech, Real Estate, Eviction, and US.


  The evictionsapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  evictionsapi-com''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 29 more developer resources.'
plans:
- name: evictionsapi-com Plans Pricing
  plan_count: 3
  slug: evictionsapi-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: evictionsapi-com Rate Limits
  slug: evictionsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: evictionsapi-com API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: evictionsapi-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.44
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 45.9
    discoverability: 66.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evictionsapi-com/evictionsapi-com-2026-11-03T131709.png
security:
- kind: authentication
  name: evictionsapi-com Authentication
  slug: evictionsapi-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: evictionsapi-com Domain Security
  slug: evictionsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: evictionsapi-com-agent
  slug: evictionsapi-com-agent
  url: https://artifacts.apis.io/evictionsapi-com/skills/evictionsapi-com-agent.md
slug: evictionsapi-com
tags:
- Legal Tech
- Real Estate
- Eviction
- US
website: https://evictionsapi.com/
---
