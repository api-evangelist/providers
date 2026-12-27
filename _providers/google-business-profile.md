---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Google Business Profile Agentic Access
  operation_count: 51
  slug: google-business-profile-agentic-access
  summary_line: 51 operations · 23 acting
api_count: 15
apis:
- baseURL: https://businessprofileperformance.googleapis.com
  baseurl_source: declared
  description: The Business Profile Businessprofileperformance Locations API from Google Business Profile — 3 operation(s) for business profile businessprofileperformance locations.
  name: Google Business Profile Business Profile Businessprofileperformance Locations API
  phrasing_intents:
  - id: businessprofileperformance.locations.fetchMultiDailyMetricsTimeSeries
    intent: Get daily time series for several metrics
    question: How do I pull daily website clicks and call clicks for a location over a range of days?
  - id: businessprofileperformance.locations.getDailyMetricsTimeSeries
    intent: Get a daily time series for one metric
    question: Can I get the day-by-day values for just one metric of a location?
  - id: businessprofileperformance.locations.searchkeywords.impressions.monthly.list
    intent: List monthly search keyword impressions
    question: Which search keywords are people using to find my location in Search or Maps?
  phrasing_ops: 3
  slug: google-business-profile-businessprofileperformance-locations-api
- baseURL: https://mybusinessaccountmanagement.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessaccountmanagement Accounts API from Google Business Profile — 7 operation(s) for business profile mybusinessaccountmanagement accounts.
  name: Google Business Profile Business Profile Mybusinessaccountmanagement Accounts API
  phrasing_intents:
  - id: mybusinessaccountmanagement.accounts.create
    intent: Create a new account
    question: How do I create a new account under an existing one?
  - id: mybusinessaccountmanagement.accounts.list
    intent: List accounts I can access
    question: Which business accounts does my user have access to?
  - id: mybusinessaccountmanagement.accounts.patch
    intent: Rename an account
    question: Can I change the name of an existing account?
  - id: mybusinessaccountmanagement.accounts.get
    intent: Get an account
    question: What type and verification state does a specific account have?
  - id: mybusinessaccountmanagement.accounts.invitations.decline
    intent: Decline an account invitation
    question: How do I turn down an invitation to manage an account?
  - id: mybusinessaccountmanagement.accounts.invitations.accept
    intent: Accept an account invitation
    question: How do I accept an invitation to manage an account?
  - id: mybusinessaccountmanagement.accounts.invitations.list
    intent: List pending account invitations
    question: Which account management invitations are still pending?
  - id: mybusinessaccountmanagement.accounts.admins.create
    intent: Invite a user as an account admin
    question: How do I invite someone to be an administrator of an account?
  phrasing_ops: 11
  slug: google-business-profile-mybusinessaccountmanagement-accounts-api
- baseURL: https://mybusinessaccountmanagement.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessaccountmanagement Locations API from Google Business Profile — 3 operation(s) for business profile mybusinessaccountmanagement locations.
  name: Google Business Profile Business Profile Mybusinessaccountmanagement Locations API
  phrasing_intents:
  - id: mybusinessaccountmanagement.locations.transfer
    intent: Transfer a location to another account
    question: How do I move a location from one account to another I administer?
  - id: mybusinessaccountmanagement.locations.admins.list
    intent: List admins of a location
    question: Who are the administrators of a location?
  - id: mybusinessaccountmanagement.locations.admins.create
    intent: Invite an admin to a location
    question: How do I invite someone to administer a location?
  - id: mybusinessaccountmanagement.locations.admins.patch
    intent: Change an admin's role at a location
    question: Can I change an admin's role at a location?
  - id: mybusinessaccountmanagement.locations.admins.delete
    intent: Remove an admin from a location
    question: How do I take away a manager's access to a location?
  phrasing_ops: 5
  slug: google-business-profile-mybusinessaccountmanagement-locations-api
- baseURL: https://mybusinessbusinessinformation.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessbusinessinformation Accounts API from Google Business Profile — 1 operation(s) for business profile mybusinessbusinessinformation accounts.
  name: Google Business Profile Business Profile Mybusinessbusinessinformation Accounts API
  phrasing_intents:
  - id: mybusinessbusinessinformation.accounts.locations.create
    intent: Create a location
    question: How do I add a new location to my account?
  - id: mybusinessbusinessinformation.accounts.locations.list
    intent: List locations for an account
    question: Which locations does my account own?
  phrasing_ops: 2
  slug: google-business-profile-mybusinessbusinessinformation-accounts-api
- baseURL: https://mybusinessbusinessinformation.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessbusinessinformation Attributes API from Google Business Profile — 1 operation(s) for business profile mybusinessbusinessinformation attributes.
  name: Google Business Profile Business Profile Mybusinessbusinessinformation Attributes API
  phrasing_intents:
  - id: mybusinessbusinessinformation.attributes.list
    intent: List attributes available for a category
    question: Which attributes can I set for a restaurant location in the US?
  phrasing_ops: 1
  slug: google-business-profile-mybusinessbusinessinformation-attributes-api
- baseURL: https://mybusinessbusinessinformation.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessbusinessinformation Categories API from Google Business Profile — 2 operation(s) for business profile mybusinessbusinessinformation categories.
  name: Google Business Profile Business Profile Mybusinessbusinessinformation Categories API
  phrasing_intents:
  - id: mybusinessbusinessinformation.categories.list
    intent: List business categories
    question: What business categories can I set for a location?
  - id: mybusinessbusinessinformation.categories.batchGet
    intent: Look up categories by GConcept ID
    question: How do I get localized category names for a list of GConcept IDs?
  phrasing_ops: 2
  slug: google-business-profile-mybusinessbusinessinformation-categories-api
- baseURL: https://mybusinessbusinessinformation.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessbusinessinformation Chains API from Google Business Profile — 2 operation(s) for business profile mybusinessbusinessinformation chains.
  name: Google Business Profile Business Profile Mybusinessbusinessinformation Chains API
  phrasing_intents:
  - id: mybusinessbusinessinformation.chains.search
    intent: Search chains by name
    question: How do I find a chain by its name?
  - id: mybusinessbusinessinformation.chains.get
    intent: Get a chain
    question: How do I look up a chain by its ID?
  phrasing_ops: 2
  slug: google-business-profile-mybusinessbusinessinformation-chains-api
- baseURL: https://mybusinessbusinessinformation.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessbusinessinformation Google Locations API from Google Business Profile — 1 operation(s) for business profile mybusinessbusinessinformation google locations.
  name: Google Business Profile Business Profile Mybusinessbusinessinformation Google Locations API
  phrasing_intents:
  - id: mybusinessbusinessinformation.googleLocations.search
    intent: Search locations by name or address
    question: How do I find a location by its name or address?
  phrasing_ops: 1
  slug: google-business-profile-mybusinessbusinessinformation-google-locations-api
- baseURL: https://mybusinessbusinessinformation.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessbusinessinformation Locations API from Google Business Profile — 4 operation(s) for business profile mybusinessbusinessinformation locations.
  name: Google Business Profile Business Profile Mybusinessbusinessinformation Locations API
  phrasing_intents:
  - id: mybusinessbusinessinformation.locations.updateAttributes
    intent: Update a location's attributes
    question: How do I change a location's attributes, such as hours or categories?
  - id: mybusinessbusinessinformation.locations.getAttributes
    intent: Get a location's attributes
    question: What attributes are set for a location, like hours or categories?
  - id: mybusinessbusinessinformation.locations.get
    intent: Get a location as the merchant set it
    question: What does a location look like according to the merchant's own information?
  - id: mybusinessbusinessinformation.locations.delete
    intent: Delete a location
    question: How do I delete a location from my account?
  - id: mybusinessbusinessinformation.locations.patch
    intent: Update a location's details
    question: How do I change a location's name, hours or website?
  - id: mybusinessbusinessinformation.locations.getGoogleUpdated
    intent: Get a location as it appears on Google Maps
    question: What does a location look like live on Google Maps and Search?
  - id: mybusinessbusinessinformation.locations.attributes.getGoogleUpdated
    intent: Get a location's attributes as they appear on Google Maps
    question: What attributes does Google show for a location on Maps?
  phrasing_ops: 7
  slug: google-business-profile-mybusinessbusinessinformation-locations-api
- baseURL: https://mybusinesslodging.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinesslodging Locations API from Google Business Profile — 2 operation(s) for business profile mybusinesslodging locations.
  name: Google Business Profile Business Profile Mybusinesslodging Locations API
  phrasing_intents:
  - id: mybusinesslodging.locations.getLodging
    intent: Get a hotel's lodging details
    question: What swimming pools and sustainability practices does my hotel offer?
  - id: mybusinesslodging.locations.updateLodging
    intent: Update a hotel's lodging details
    question: How do I add a pool or update sustainability practices for a hotel?
  - id: mybusinesslodging.locations.lodging.getGoogleUpdated
    intent: Get Google's updated lodging details
    question: What lodging details has Google updated for my hotel?
  phrasing_ops: 3
  slug: google-business-profile-mybusinesslodging-locations-api
- baseURL: https://mybusinessnotifications.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessnotifications Accounts API from Google Business Profile — 1 operation(s) for business profile mybusinessnotifications accounts.
  name: Google Business Profile Business Profile Mybusinessnotifications Accounts API
  phrasing_intents:
  - id: mybusinessnotifications.accounts.updateNotificationSetting
    intent: Set pubsub notification settings
    question: How do I start receiving Pub/Sub notifications when locations are updated?
  - id: mybusinessnotifications.accounts.getNotificationSetting
    intent: Get pubsub notification settings
    question: Which Pub/Sub topic receives notifications for my account?
  phrasing_ops: 2
  slug: google-business-profile-mybusinessnotifications-accounts-api
- baseURL: https://mybusinessplaceactions.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessplaceactions Locations API from Google Business Profile — 2 operation(s) for business profile mybusinessplaceactions locations.
  name: Google Business Profile Business Profile Mybusinessplaceactions Locations API
  phrasing_intents:
  - id: mybusinessplaceactions.locations.placeActionLinks.patch
    intent: Update a place action link
    question: How do I change the URL of a place action link?
  - id: mybusinessplaceactions.locations.placeActionLinks.delete
    intent: Delete a place action link
    question: How do I remove a place action link from my location's page?
  - id: mybusinessplaceactions.locations.placeActionLinks.get
    intent: Get a place action link
    question: What does a specific place action link on my location's page contain?
  - id: mybusinessplaceactions.locations.placeActionLinks.list
    intent: List a location's place action links
    question: Which place action links are on my location's page?
  - id: mybusinessplaceactions.locations.placeActionLinks.create
    intent: Add a place action link to a location
    question: How do I add a link to my location's page for a place action type?
  phrasing_ops: 5
  slug: google-business-profile-mybusinessplaceactions-locations-api
- baseURL: https://mybusinessplaceactions.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessplaceactions Place Action Type Metadata API from Google Business Profile — 1 operation(s) for business profile mybusinessplaceactions place action type metadata.
  name: Google Business Profile Business Profile Mybusinessplaceactions Place Action Type Metadata API
  phrasing_intents:
  - id: mybusinessplaceactions.placeActionTypeMetadata.list
    intent: List place action types for a location
    question: Which place action types can I offer at a location?
  phrasing_ops: 1
  slug: google-business-profile-mybusinessplaceactions-place-action-type-metadata-api
- baseURL: https://mybusinessverifications.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessverifications Locations API from Google Business Profile — 5 operation(s) for business profile mybusinessverifications locations.
  name: Google Business Profile Business Profile Mybusinessverifications Locations API
  phrasing_intents:
  - id: mybusinessverifications.locations.fetchVerificationOptions
    intent: List verification options for a location
    question: What verification options are available for a location in a given language?
  - id: mybusinessverifications.locations.verify
    intent: Start verifying a location
    question: How do I start the verification process for a location?
  - id: mybusinessverifications.locations.getVoiceOfMerchantState
    intent: Get Voice of Merchant state
    question: What is the Voice of Merchant state of a location?
  - id: mybusinessverifications.locations.verifications.list
    intent: List a location's verifications
    question: Which verifications have been run on a location?
  - id: mybusinessverifications.locations.verifications.complete
    intent: Complete a pending verification
    question: How do I confirm a verification PIN once I've received it?
  phrasing_ops: 5
  slug: google-business-profile-mybusinessverifications-locations-api
- baseURL: https://mybusinessverifications.googleapis.com
  baseurl_source: declared
  description: The Business Profile Mybusinessverifications Verification Tokens API from Google Business Profile — 1 operation(s) for business profile mybusinessverifications verification tokens.
  name: Google Business Profile Business Profile Mybusinessverifications Verification Tokens API
  phrasing_intents:
  - id: mybusinessverifications.verificationTokens.generate
    intent: Generate a verification token for a location
    question: How do I get a verification code for a location I'm not sure is claimed?
  phrasing_ops: 1
  slug: google-business-profile-mybusinessverifications-verification-tokens-api
artifact_total: 31
collections:
- collection_type: postman
  name: Google Business Profile Accounts API
  slug: postman-google-business-profile-accounts-api
- collection_type: open
  name: Google Business Profile Accounts API
  slug: open-google-business-profile-accounts-api
- collection_type: open
  name: Google Business Profile API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-business-profile/rules/google-business-profile-rules.yml
  title: ''
  type: Spectral
  url: rules/google-business-profile-rules.yml
- group: design
  href: https://artifacts.apis.io/google-business-profile/rules/google-business-profile-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-business-profile-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-business-profile/json-ld/google-business-profile-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-business-profile-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-business-profile/vocabulary/google-business-profile-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-business-profile-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-business-profile/data-model/google-business-profile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-business-profile-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-business-profile/errors/google-business-profile-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-business-profile-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-business-profile/conformance/google-business-profile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-business-profile-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-business-profile/llms/google-business-profile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-business-profile-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-business-profile/well-known/google-business-profile-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-business-profile-security.txt
- group: agent
  href: https://artifacts.apis.io/google-business-profile/well-known/google-business-profile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-business-profile-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-business-profile/hosts/google-business-profile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-business-profile-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-business-profile/integrations/google-business-profile-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-business-profile-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-business-profile/packages/google-business-profile-packages.yml
  title: ''
  type: SDKs
  url: packages/google-business-profile-packages.yml
- group: build
  href: https://artifacts.apis.io/google-business-profile/packages/google-business-profile-packages.yml
  title: ''
  type: Packages
  url: packages/google-business-profile-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794444128682777
- group: operate
  href: https://artifacts.apis.io/google-business-profile/rate-limits/google-business-profile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-business-profile-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-business-profile/finops/google-business-profile-finops.yml
  title: ''
  type: FinOps
  url: finops/google-business-profile-finops.yml
- group: other
  href: https://artifacts.apis.io/google-business-profile/capabilities/google-business-profile-capability-edges.yml
  title: Google Business Profile Business Capability Map
  type: CapabilityMap
  url: capabilities/google-business-profile-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-business-profile/overview
- group: agent
  href: https://artifacts.apis.io/google-business-profile/agentic-access/google-business-profile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-business-profile-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-business-profile/security/google-business-profile-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-business-profile-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-business-profile/security/google-business-profile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-business-profile-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-business-profile/authentication/google-business-profile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-business-profile-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-business-profile/scopes/google-business-profile-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-business-profile-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-my-business
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/my-business
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/my-business/reference/rest
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/my-business/content/prereqs
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/my-business
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/my-business/content/support
- group: design
  href: https://artifacts.apis.io/google-business-profile/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-business-profile/terms/google-business-profile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-business-profile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-business-profile/eligibility/google-business-profile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-business-profile-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-business-profile/data-license/google-business-profile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-business-profile-data-license.yml
created: '2026-03-13'
description: The Google Business Profile API provides an interface for managing business location information on Google. It enables developers to programmatically manage accounts, locations, reviews, media, posts, questions and answers, and verification for business listings.
finops:
- has_sources: false
  method: generated
  name: Google Business Profile Finops
  primary_unit: request
  service_category: API
  slug: google-business-profile-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-business-profile.png
json_schemas:
- name: Google Business Profile Location
  property_count: 9
  slug: Location
jsonld:
- class_count: 13
  name: context Context
  property_count: 0
  slug: context
- class_count: 120
  name: Google Business Profile Context
  property_count: 745
  slug: google-business-profile-context
layout: provider
modified: '2026-05-19'
name: Google Business Profile
nav: Providers
network: true
overview: 'Google Business Profile is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Business Profile Businessprofileperformance Locations API, Business Profile Mybusinessaccountmanagement Accounts API, Business Profile Mybusinessaccountmanagement Locations API, and 12 more. Tagged areas include Business Profiles, Google, Local Business, Location, and Reviews.


  The Google Business Profile catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Business Profile''s developer surface includes sandbox, authentication, developer portal, documentation, pricing, support, and 35 more developer resources.'
plans:
- name: Google Business Profile Plans Pricing
  plan_count: 0
  slug: google-business-profile-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 11
  name: Google Business Profile Rate Limits
  slug: google-business-profile-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Business Profile — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-business-profile-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Google Business Profile API Rules
  rule_count: 71
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 13
  slug: google-business-profile-rules
scopes:
- name: Google Business Profile Scopes
  scope_count: 1
  slug: google-business-profile-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.73
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 53.0
    discoverability: 89.3
    operational_transparency: 57.1
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-business-profile/google-business-profile-2026-06-20T182034.png
security:
- kind: authentication
  name: Google Business Profile Authentication
  slug: google-business-profile-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Business Profile Domain Security
  slug: google-business-profile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Business Profile Vulnerability Disclosure
  slug: google-business-profile-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-business-profile
tags:
- Business Profiles
- Google
- Local Business
- Location
- Reviews
website: https://www.google.com/
---
