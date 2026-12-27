---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    cli: false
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Autohost Agentic Access
  operation_count: 96
  slug: autohost-agentic-access
  summary_line: 96 operations · 30 acting
api_count: 1
apis:
- description: The Accounts API from Autohost — 7 operation(s) for accounts.
  name: Autohost Accounts API
  phrasing_intents:
  - id: accounts-me
    intent: Get my own account details
    question: How do I check which account my API key belongs to?
  - id: accounts-children
    intent: List accounts under my reseller profile
    question: Which user accounts belong to my reseller profile?
  - id: accounts-keys
    intent: List API keys for accounts I own
    question: What API keys exist for the accounts I own?
  - id: accounts-register
    intent: Create a new reseller account
    question: How do I create a new user account under my reseller profile?
  - id: accounts-update
    intent: Update a reseller account
    question: How do I suspend or enable a reseller account?
  - id: accounts-signup
    intent: Generate a reseller signup link
    question: How do I get a self-signup link for a PMS integration?
  - id: accounts-webhooks-create
    intent: Register a webhook for account events
    question: How do I register a webhook so platforms like Zapier can receive account events?
  - id: accounts-webhooks-delete
    intent: Remove a webhook from my account
    question: How do I unregister a webhook from my account?
  phrasing_ops: 8
  slug: autohost-accounts-api
- description: The Background Check API from Autohost — 2 operation(s) for background check.
  name: Autohost Background Check API
  phrasing_intents:
  - id: background-check-submit
    intent: Start a background check
    question: How do I start a background check for a candidate?
  - id: background-check-results
    intent: Get background check results
    question: What were the results of a background check?
  phrasing_ops: 2
  slug: autohost-background-check-api
- description: The Fraud API from Autohost — 1 operation(s) for fraud.
  name: Autohost Fraud API
  phrasing_intents:
  - id: fraud-analyze
    intent: Analyze a transaction for fraud
    question: Can I check whether a charge is fraudulent before accepting it?
  phrasing_ops: 1
  slug: autohost-fraud-api
- description: The Idcheck API from Autohost — 3 operation(s) for idcheck.
  name: Autohost Idcheck API
  phrasing_intents:
  - id: idcheck-upload
    intent: Upload an ID photo for verification
    question: How do I upload a driver's license photo for ID verification?
  - id: idcheck-status
    intent: Check ID verification results
    question: Has the ID verification for my reservation passed?
  - id: idcheck-image
    intent: Get an uploaded ID photo
    question: Can I download the selfie I uploaded for ID verification?
  phrasing_ops: 3
  slug: autohost-idcheck-api
- description: The Listings API from Autohost — 4 operation(s) for listings.
  name: Autohost Listings API
  phrasing_intents:
  - id: listings-detail
    intent: Get a listing's details
    question: What are the details of a listing in my account?
  - id: listings-update
    intent: Update a listing
    question: How do I change a listing's status or name?
  - id: listings-search
    intent: Search my listings
    question: Which listings in my account are available?
  - id: listings-create
    intent: Create a listing
    question: How do I add a new listing to my account?
  - id: listings-propertyTypes
    intent: List supported listing property types
    question: What property types can I choose when creating a listing?
  - id: listings-superhog
    intent: Connect or disconnect a listing from SuperHog
    question: How do I connect my listing to SuperHog?
  phrasing_ops: 6
  slug: autohost-listings-api
- description: The Lookup API from Autohost — 12 operation(s) for lookup.
  name: Autohost Lookup API
  phrasing_intents:
  - id: lookup-phone
    intent: Look up a phone number's carrier
    question: Which carrier is a given phone number registered with?
  - id: lookup-social
    intent: Check social accounts for a person
    question: Can I verify a user's profile is real by checking their social accounts?
  - id: lookup-breaches
    intent: Count how many times an email has been breached
    question: How many times has a given email address been exposed in data breaches?
  - id: lookup-whois
    intent: Find the owner of a domain
    question: Who owns a particular domain name?
  - id: lookup-domain
    intent: Find company details from a domain
    question: What company is behind a given domain name?
  - id: lookup-geoip
    intent: Find the location of an IP address
    question: Where is a given IP address located?
  - id: lookup-sexoffender
    intent: Search US sex offenders
    question: Is a person on the US sex offender registry?
  - id: lookup-watchlist
    intent: Search the global watchlist
    question: Is a person on the global watchlist?
  phrasing_ops: 12
  slug: autohost-lookup-api
- description: The Reservations API from Autohost — 11 operation(s) for reservations.
  name: Autohost Reservations API
  phrasing_intents:
  - id: reservations-detail
    intent: Get a reservation's details
    question: What are the full details of one reservation?
  - id: reservations-update
    intent: Update a reservation
    question: How do I change the status and price of an existing reservation?
  - id: reservations-summary
    intent: Get a reservation's verification summary
    question: What verification checks has Screening AI run on a reservation?
  - id: reservations-status
    intent: Get a reservation's status and verification details
    question: Is a reservation approved, pending review or declined?
  - id: reservations-status-update
    intent: Approve or decline a reservation
    question: How do I manually approve a reservation that Screening AI flagged?
  - id: reservations-screens
    intent: Get a reservation's Guest Portal screens
    question: What Guest Portal screens are configured for a reservation?
  - id: reservations-embed-link
    intent: Generate an embed link for a reservation
    question: Can I embed a reservation's details on my own website?
  - id: reservations-notes
    intent: List notes on a reservation
    question: What notes have been added to a reservation?
  phrasing_ops: 14
  slug: autohost-reservations-api
- description: The Validate API from Autohost — 2 operation(s) for validate.
  name: Autohost Validate API
  phrasing_intents:
  - id: validate-phone
    intent: Validate a phone number
    question: Is this phone number valid?
  - id: validate-email
    intent: Validate an email address
    question: Is this email address valid?
  phrasing_ops: 2
  slug: autohost-validate-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/autohost/capabilities/autohost-capability-edges.yml
  title: Autohost Business Capability Map
  type: CapabilityMap
  url: capabilities/autohost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autohost/agentic-access/autohost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autohost-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/autohost/rules/autohost-rules.yml
  title: ''
  type: Spectral
  url: rules/autohost-rules.yml
- group: design
  href: https://artifacts.apis.io/autohost/json-ld/autohost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autohost-context.jsonld
- group: design
  href: https://artifacts.apis.io/autohost/vocabulary/autohost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autohost-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autohost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autohost/data-model/autohost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autohost-data-model.yml
- group: operate
  href: https://artifacts.apis.io/autohost/changelog/autohost-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autohost-changelog.yml
- group: auth
  href: https://artifacts.apis.io/autohost/authentication/autohost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autohost-authentication.yml
- group: design
  href: https://artifacts.apis.io/autohost/errors/autohost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autohost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autohost/conformance/autohost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autohost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autohost/llms/autohost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autohost-llms.txt
- group: other
  href: https://artifacts.apis.io/autohost/hosts/autohost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autohost-hosts.yml
- group: other
  href: https://artifacts.apis.io/autohost/vendors/autohost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autohost-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.autohost.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.autohost.ai/docs/category/reference
- group: auth
  href: https://artifacts.apis.io/autohost/security/autohost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autohost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autohost.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.autohost.ai/knowledge
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autohost.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autohost.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.autohost.ai/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AutohostAI/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.autohost.ai/knowledge/getting-started?hsLang=en
- group: other
  href: https://artifacts.apis.io/autohost/privacy/autohost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autohost-privacy-policy.yml
created: '2026-10-28'
description: Autohost provides AI-powered identity verification, background checks, credit history verification, and fraud detection services tailored for the hospitality and real‑estate sectors. Their platform offers a suite of APIs that enable businesses to integrate secure guest screening, touchless verification, and risk assessment into property‑management systems, with flexible, usage‑based pricing and comprehensive privacy and support resources.
image: https://www.autohost.ai/images/social.jpg
json_schemas:
- name: AccountApiKeysResponse
  property_count: 0
  slug: autohost-account-api-keys-response
- name: AccountChildrenResponse
  property_count: 4
  slug: autohost-account-children-response
- name: AccountDetailsResponse
  property_count: 10
  slug: autohost-account-details-response
- name: AccountRegistrationRequest
  property_count: 5
  slug: autohost-account-registration-request
- name: AccountSignupLinkResponse
  property_count: 2
  slug: autohost-account-signup-link-response
- name: AccountWebhooksRequest
  property_count: 2
  slug: autohost-account-webhooks-request
- name: AdverseMediaReportResponse
  property_count: 6
  slug: autohost-adverse-media-report-response
- name: BackgroundCheckResultsResponse
  property_count: 8
  slug: autohost-background-check-results-response
- name: FraudAnalysisRequest
  property_count: 8
  slug: autohost-fraud-analysis-request
- name: FraudAnalysisResponse
  property_count: 3
  slug: autohost-fraud-analysis-response
- name: IDCheckImageResponse
  property_count: 1
  slug: autohost-idcheck-image-response
- name: IDCheckStatusResponse
  property_count: 2
  slug: autohost-idcheck-status-response
- name: IDCheckUploadRequest
  property_count: 1
  slug: autohost-idcheck-upload-request
- name: IDCheckUploadResponse
  property_count: 3
  slug: autohost-idcheck-upload-response
- name: ListingCreateRequest
  property_count: 14
  slug: autohost-listing-create-request
- name: ListingDetailsResponse
  property_count: 16
  slug: autohost-listing-details-response
- name: ListingPropertyTypesResponse
  property_count: 0
  slug: autohost-listing-property-types-response
- name: ListingSearchResponse
  property_count: 5
  slug: autohost-listing-search-response
- name: ListingSuperhogRequest
  property_count: 1
  slug: autohost-listing-superhog-request
- name: ListingSuperhogResponse
  property_count: 2
  slug: autohost-listing-superhog-response
- name: LookupAddressResponse
  property_count: 9
  slug: autohost-lookup-address-response
- name: LookupIPThreatsResponse
  property_count: 0
  slug: autohost-lookup-ipthreats-response
- name: LookupSexOffenderResponse
  property_count: 4
  slug: autohost-lookup-sex-offender-response
- name: LookupSocialResponse
  property_count: 2
  slug: autohost-lookup-social-response
- name: LookupWatchlistResponse
  property_count: 4
  slug: autohost-lookup-watchlist-response
- name: PaymentEventRequest
  property_count: 32
  slug: autohost-payment-event-request
- name: ReservationCreateRequest
  property_count: 11
  slug: autohost-reservation-create-request
- name: ReservationPaymentsResponse
  property_count: 4
  slug: autohost-reservation-payments-response
- name: ReservationScreensResponse
  property_count: 22
  slug: autohost-reservation-screens-response
- name: ReservationSummaryResponse
  property_count: 11
  slug: autohost-reservation-summary-response
- name: VerifyEmailResponse
  property_count: 1
  slug: autohost-verify-email-response
- name: VerifyPhoneResponse
  property_count: 4
  slug: autohost-verify-phone-response
jsonld:
- class_count: 48
  name: Autohost Context
  property_count: 176
  slug: autohost-context
layout: provider
modified: '2026-10-28'
name: Autohost
nav: Providers
network: true
overview: 'Autohost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Background Check API, Fraud API, and 5 more. Tagged areas include Company, Identity Verification, Background Checks, Fraud Prevention, and Hospitality.


  The Autohost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Autohost''s developer surface includes changelog, authentication, API reference, documentation, pricing, support, getting-started guide, and 18 more developer resources.'
plans:
- name: Autohost Plans Pricing
  plan_count: 0
  slug: autohost-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Autohost Rate Limits
  slug: autohost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Autohost API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: autohost-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.17
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autohost/autohost-2026-11-03T121400.png
security:
- kind: authentication
  name: Autohost Authentication
  slug: autohost-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Autohost Domain Security
  slug: autohost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-listing
  slug: autohost-create-listing
  url: https://artifacts.apis.io/autohost/skills/autohost-create-listing.md
slug: autohost
tags:
- Company
- Identity Verification
- Background Checks
- Fraud Prevention
- Hospitality
- Real Estate
website: https://www.autohost.ai/
---
