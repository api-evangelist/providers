---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Goodstack Agentic Access
  operation_count: 115
  slug: goodstack-agentic-access
  summary_line: 115 operations · 60 acting
api_count: 1
apis:
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Activities API from Goodstack — 2 operation(s) for activities.
  name: Goodstack Activities API
  phrasing_intents:
  - id: getV1ActivityTags
    intent: List activity tags
    question: What activity tags can I use to tag donations?
  - id: getV1ActivityTagsByTagId
    intent: Retrieve an activity tag
    question: How do I look up one activity tag by its ID?
  phrasing_ops: 2
  slug: goodstack-activities-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: 'Agent verification is a one-off check. It is used to confirm that: 1. The person applying is who they say they are. 2. They represent the nonprofit. They are not editable once created.'
  name: Goodstack Agent Verifications API
  phrasing_intents:
  - id: getV1AgentVerifications
    intent: List agent verifications
    question: Which agents have been verified?
  - id: postV1AgentVerifications
    intent: Create an agent verification
    question: How do I verify an agent?
  - id: getV1AgentVerificationsById
    intent: Retrieve an agent verification
    question: What are the details of one agent verification?
  - id: patchV1AgentVerificationsById
    intent: Edit an agent verification's metadata
    question: Can I update the metadata on an agent verification?
  phrasing_ops: 4
  slug: goodstack-agent-verifications-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Categories represent collections of Organisations, which can be used to group and filter Organisations.
  name: Goodstack Categories API
  phrasing_intents:
  - id: getV1Categories
    intent: List donation categories
    question: What categories can I donate to?
  - id: postV1Categories
    intent: Create a donation category
    question: How do I add a new category for donations?
  - id: patchV1CategoriesById
    intent: Edit a donation category
    question: Can I rename an existing category?
  - id: deleteV1CategoriesById
    intent: Delete a donation category
    question: How do I remove a category I no longer need?
  - id: getV1CategoriesById
    intent: Retrieve a donation category
    question: What is the name and attributes of a category?
  - id: putV1CategoriesByCategoryIdByOrganisationId
    intent: Add an organisation to a category
    question: How do I make an organisation appear under a category?
  - id: deleteV1CategoriesByCategoryIdByOrganisationId
    intent: Remove an organisation from a category
    question: How do I take an organisation out of a category?
  - id: postV1CategoriesByCategoryIdImage
    intent: Set an image for a category
    question: How do I upload a logo for a category?
  phrasing_ops: 8
  slug: goodstack-categories-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Countries API from Goodstack — 1 operation(s) for countries.
  name: Goodstack Countries API
  phrasing_intents:
  - id: getV1Countries
    intent: List countries Goodstack supports
    question: Which countries can I donate to through Goodstack?
  phrasing_ops: 1
  slug: goodstack-countries-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Donation Sessions API from Goodstack — 2 operation(s) for donation sessions.
  name: Goodstack Donation Sessions API
  phrasing_intents:
  - id: getV1DonationSessions
    intent: List donation sessions
    question: Which donation sessions have been created for my users?
  - id: postV1DonationSessions
    intent: Create a donation session
    question: How do I let a user donate to a nonprofit through a hosted gateway?
  - id: getV1DonationSessionsById
    intent: Retrieve a donation session
    question: What is the status of a specific donation session?
  - id: patchV1DonationSessionsBySessionIdDonations
    intent: Update donor details on a donation session
    question: Can I change the donor's email or gift note on a donation session?
  phrasing_ops: 4
  slug: goodstack-donation-sessions-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: A Donation object tracks the lifecycle of a Donation from creation and payment to disbursement to the nonprofit. Donations can be created during a Donation Session by the Hosted Donation Gateway or cr
  name: Goodstack Donations API
  phrasing_intents:
  - id: getV1Donations
    intent: List donations
    question: Which donations have been made to a fundraiser?
  - id: postV1Donations
    intent: Create a donation
    question: How do I record a donation made through my product?
  - id: getV1DonationsById
    intent: Retrieve a donation
    question: What is the status of a specific donation?
  - id: patchV1DonationsById
    intent: Change a donation's recipient or metadata
    question: Can I change which organisation a donation goes to?
  - id: postV1DonationsByIdCancel
    intent: Cancel a donation
    question: Can I cancel a donation that was created through the Create A Donation API?
  phrasing_ops: 5
  slug: goodstack-donations-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Eligibility Subscriptions API from Goodstack — 3 operation(s) for eligibility subscriptions.
  name: Goodstack Eligibility Subscriptions API
  phrasing_intents:
  - id: getV1EligibilitySubscriptions
    intent: List eligibility subscriptions
    question: Which eligibility subscriptions are set up for my organisation?
  - id: postV1EligibilitySubscriptions
    intent: Create an eligibility subscription
    question: How do I set up a new eligibility subscription?
  - id: getV1EligibilitySubscriptionsById
    intent: Retrieve an eligibility subscription
    question: What are the details of one eligibility subscription?
  - id: patchV1EligibilitySubscriptionsById
    intent: Edit an eligibility subscription's metadata
    question: How do I update the metadata on an existing eligibility subscription?
  - id: postV1EligibilitySubscriptionsByIdCancel
    intent: Cancel an eligibility subscription
    question: How do I cancel an eligibility subscription?
  phrasing_ops: 5
  slug: goodstack-eligibility-subscriptions-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Gift Aid API from Goodstack — 2 operation(s) for gift aid.
  name: Goodstack Gift Aid API
  phrasing_intents:
  - id: postV1GiftAid
    intent: Declare GiftAid for a donor
    question: How do I claim GiftAid on a donation a user made?
  - id: getV1UsersByIdHasGiftAid
    intent: Get a user's GiftAid declaration
    question: Has a GiftAid declaration been created for this user?
  phrasing_ops: 2
  slug: goodstack-gift-aid-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Monitoring Subscriptions API from Goodstack — 3 operation(s) for monitoring subscriptions.
  name: Goodstack Monitoring Subscriptions API
  phrasing_intents:
  - id: getV1MonitoringSubscriptions
    intent: List monitoring subscriptions
    question: Which organisations are subscribed to monitoring?
  - id: postV1MonitoringSubscriptions
    intent: Create a monitoring subscription
    question: How do I subscribe an organisation to monitoring?
  - id: getV1MonitoringSubscriptionsById
    intent: Retrieve a monitoring subscription
    question: What does a specific monitoring subscription cover?
  - id: postV1MonitoringSubscriptionsByIdCancel
    intent: Cancel a monitoring subscription
    question: How do I cancel a monitoring subscription?
  phrasing_ops: 4
  slug: goodstack-monitoring-subscriptions-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Org name search API from Goodstack — 1 operation(s) for org name search.
  name: Goodstack Org name search API
  phrasing_intents:
  - id: getV1ValidationSubmissionsOrganisations
    intent: Search organisations by name
    question: How do I find a charity by its name?
  phrasing_ops: 1
  slug: goodstack-org-name-search-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Organisation API from Goodstack — 1 operation(s) for organisation.
  name: Goodstack Organisation API
  phrasing_intents:
  - id: putV1CategoriesByCategoryIdByOrganisationId
    intent: Add an organisation to a category
    question: How do I put an organisation into a category?
  - id: deleteV1CategoriesByCategoryIdByOrganisationId
    intent: Remove an organisation from a category
    question: How do I take an organisation out of a category?
  phrasing_ops: 2
  slug: goodstack-organisation-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Nonprofits are represented by the Organisation object. You can retrieve and query for Organisations.
  name: Goodstack Organisations API
  phrasing_intents:
  - id: getV1Organisations
    intent: Search charities and nonprofits
    question: Which charities are registered in a given country?
  - id: getV1OrganisationsById
    intent: Get a charity by ID
    question: What are the details of one charity I already found?
  - id: getV1OrganisationsByIdMilestones
    intent: List a charity's milestones
    question: What milestones has a charity achieved?
  - id: getV1OrganisationsByCountryCodeByRegistryByRegistryId
    intent: Look up a charity by registry ID
    question: How do I find a charity when I only have its registry ID?
  - id: getV1OrganisationsByIdProfile
    intent: Get a charity's profile info
    question: What profile information is available for a charity?
  phrasing_ops: 5
  slug: goodstack-organisations-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Registries API from Goodstack — 2 operation(s) for registries.
  name: Goodstack Registries API
  phrasing_intents:
  - id: getV1Registries
    intent: List charity registries in a country
    question: Which charity registries are available in a given country?
  - id: getV1RegistriesById
    intent: Retrieve a charity registry
    question: How do I look up one charity registry by ID?
  phrasing_ops: 2
  slug: goodstack-registries-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The User object represents a user of your application. It can be used to track Donations that belong to that user.
  name: Goodstack Users API
  phrasing_intents:
  - id: postV1Users
    intent: Create a user
    question: How do I create a user account for a donor?
  - id: getV1UsersById
    intent: Retrieve a user
    question: What details are stored for a user?
  - id: SupportOrganisation
    intent: Set a user's default charity
    question: How do I make a user donate to a charity by default?
  phrasing_ops: 3
  slug: goodstack-users-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Validation Invites API from Goodstack — 1 operation(s) for validation invites.
  name: Goodstack Validation Invites API
  phrasing_intents:
  - id: postV1ValidationInvites
    intent: Create a validation invite for a charity
    question: How do I invite a charity to validate its cause?
  phrasing_ops: 1
  slug: goodstack-validation-invites-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Validation Request Documents API from Goodstack — 1 operation(s) for validation request documents.
  name: Goodstack Validation Request Documents API
  phrasing_intents:
  - id: postV1ValidationRequestsByValidationRequestIdDocument
    intent: Upload a document for a validation request
    question: How do I upload an ID photo for a validation request?
  phrasing_ops: 1
  slug: goodstack-validation-request-documents-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: If you want to know if a nonprofit exists in an official registry, create a Validation Request and we will check it for you. Documentary evidence can be attached to a Validation Request. When a Valida
  name: Goodstack Validation Requests API
  phrasing_intents:
  - id: getV1ValidationRequests
    intent: List validation requests
    question: Which charities have validation requests waiting?
  - id: postV1ValidationRequests
    intent: Request validation for a charity
    question: How do I get a charity validated through Goodstack?
  - id: getV1ValidationRequestsById
    intent: Get a validation request
    question: What is the status of a specific validation request?
  phrasing_ops: 3
  slug: goodstack-validation-requests-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Validation Submission Configuration API from Goodstack — 2 operation(s) for validation submission configuration.
  name: Goodstack Validation Submission Configuration API
  phrasing_intents:
  - id: getV1ValidationSubmissionConfigurations
    intent: List validation submission configurations
    question: Which validation submission configurations are set up for my partner?
  - id: getV1ValidationSubmissionConfigurationsById
    intent: Get one validation submission configuration
    question: How do I see a single validation submission configuration?
  phrasing_ops: 2
  slug: goodstack-validation-submission-configuration-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Validation Submission Documents API from Goodstack — 2 operation(s) for validation submission documents.
  name: Goodstack Validation Submission Documents API
  phrasing_intents:
  - id: postV1ValidationSubmissionDocuments
    intent: Upload a document for a validation submission
    question: How do I upload a document to verify a validation submission?
  - id: getV1ValidationSubmissionsByIdDocuments
    intent: List documents for a validation submission
    question: Which documents have been uploaded for a validation submission?
  phrasing_ops: 2
  slug: goodstack-validation-submission-documents-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Validation Submissions API from Goodstack — 2 operation(s) for validation submissions.
  name: Goodstack Validation Submissions API
  phrasing_intents:
  - id: getV1ValidationSubmissions
    intent: List validation submissions
    question: Which validation submissions are still pending?
  - id: postV1ValidationSubmissions
    intent: Submit a validation request
    question: How do I submit a validation request for a charity?
  - id: getV1ValidationSubmissionsById
    intent: Retrieve a validation submission
    question: What is the status of one validation submission?
  phrasing_ops: 3
  slug: goodstack-validation-submissions-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Webhook Subscriptions API from Goodstack — 2 operation(s) for webhook subscriptions.
  name: Goodstack Webhook Subscriptions API
  phrasing_intents:
  - id: getV1WebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions have I set up?
  - id: postV1WebhookSubscriptions
    intent: Subscribe a URL to events
    question: How do I start receiving webhook notifications when a payment is refunded?
  - id: getV1WebhookSubscriptionsById
    intent: Get a webhook subscription
    question: What URL and events does a given webhook subscription use?
  - id: patchV1WebhookSubscriptionsById
    intent: Change a webhook subscription
    question: Can I change the URL a webhook subscription sends to?
  - id: deleteV1WebhookSubscriptionsById
    intent: Delete a webhook subscription
    question: How do I stop webhook notifications going to a URL?
  phrasing_ops: 5
  slug: goodstack-webhook-subscriptions-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered during the agent verification process, from pending states to final approval or rejection.
  name: Goodstack Agent Verification Events API
  phrasing_intents:
  - id: webhookAgentVerificationPendingUserVerification
    intent: Notify when an agent awaits email verification
    question: What happens to an agent after it passes the Goodstack review but hasn't verified its email yet?
  - id: webhookAgentVerificationPendingReview
    intent: Notify when an agent awaits Goodstack review
    question: After an agent verifies its email, which webhook tells me it's still awaiting review?
  - id: webhookAgentVerificationApproved
    intent: Notify when an agent is approved
    question: Which webhook fires when an agent's verification is approved?
  - id: webhookAgentVerificationRejected
    intent: Notify when an agent is rejected
    question: What webhook fires when an agent's verification is rejected?
  phrasing_ops: 4
  slug: goodstack-agent-verification-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Budgets API from Goodstack — 1 operation(s) for budgets.
  name: Goodstack Budgets API
  phrasing_intents:
  - id: getV1GivingAccountBudgetsChanges
    intent: List changes to an account's budget
    question: How has my account's budget changed over time?
  phrasing_ops: 1
  slug: goodstack-budgets-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Campaigns API from Goodstack — 1 operation(s) for campaigns.
  name: Goodstack Campaigns API
  phrasing_intents:
  - id: getV1GivingCampaigns
    intent: List giving campaigns
    question: Which charity campaigns are available to give to?
  phrasing_ops: 1
  slug: goodstack-campaigns-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered when a country compliance check result is stored or re-evaluated for an organisation in your program.
  name: Goodstack Country Compliance Check Events API
  phrasing_intents:
  - id: webhookCountryComplianceCheckUpdated
    intent: Notify of a country compliance check result
    question: How do I know when an organisation's country compliance check result is stored?
  phrasing_ops: 1
  slug: goodstack-country-compliance-check-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered throughout the donation lifecycle, from payment receipt to final disbursement or cancellation.
  name: Goodstack Donation Events API
  phrasing_intents:
  - id: webhookDonationHostedPaymentReceived
    intent: Handle a hosted donation payment
    question: What happens when a user pays for a hosted donation?
  - id: webhookDonationCreated
    intent: Handle a new donation record
    question: How do I know a new donation was created?
  - id: webhookDonationPaymentSuccessful
    intent: Handle a successful donation payment
    question: How do I know a donation payment went through?
  - id: webhookDonationSettled
    intent: Handle funds settled to the foundation
    question: When are donated funds reconciled by the foundation?
  - id: webhookDonationDisbursed
    intent: Handle funds disbursed to the nonprofit
    question: When are donated funds transferred to the nonprofit?
  - id: webhookDonationCancelled
    intent: Handle a cancelled donation
    question: What happens when a donation is cancelled?
  - id: webhookDonationReassigned
    intent: Handle a donation reassigned to another nonprofit
    question: Why would a donation be reassigned to another organisation?
  phrasing_ops: 7
  slug: goodstack-donation-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Donation Match Request API from Goodstack — 1 operation(s) for donation match request.
  name: Goodstack Donation Match Request API
  phrasing_intents:
  - id: getV1DonationMatchRequests
    intent: List donation match requests
    question: Which donation match requests have been created for my partner account?
  phrasing_ops: 1
  slug: goodstack-donation-match-request-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Donation Wallets API from Goodstack — 1 operation(s) for donation wallets.
  name: Goodstack Donation Wallets API
  phrasing_intents:
  - id: getV1DonationWalletsChanges
    intent: List donation wallet balance changes
    question: How has a donation wallet's balance changed over time?
  phrasing_ops: 1
  slug: goodstack-donation-wallets-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered when eligibility subscription status changes, including activity tag confirmations.
  name: Goodstack Eligibility Subscription Events API
  phrasing_intents:
  - id: webhookEligibilitySubscriptionUpdated
    intent: Handle an updated eligibility subscription
    question: What does the eligibility-subscription-updated webhook carry?
  phrasing_ops: 1
  slug: goodstack-eligibility-subscription-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Employees API from Goodstack — 1 operation(s) for employees.
  name: Goodstack Employees API
  phrasing_intents:
  - id: getV1GivingProfiles
    intent: List employee giving profiles
    question: Which employees have set up workplace giving profiles?
  phrasing_ops: 1
  slug: goodstack-employees-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Experience API from Goodstack — 2 operation(s) for experience.
  name: Goodstack Experience API
  phrasing_intents:
  - id: getV1ExperienceOrganisationsByIdDefaultLocale
    intent: Get an organisation's default locale
    question: What default language does an organisation use?
  - id: getV1ExperienceOrganisationsByIdImages
    intent: List an organisation's images
    question: Which images are set for an organisation?
  - id: postV1ExperienceOrganisationsByIdImages
    intent: Upload an image to an organisation
    question: How do I upload a banner image to an organisation?
  phrasing_ops: 3
  slug: goodstack-experience-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Fundraising API from Goodstack — 1 operation(s) for fundraising.
  name: Goodstack Fundraising API
  phrasing_intents:
  - id: getV1Fundraisers
    intent: List fundraisers
    question: Which fundraising campaigns are running on Goodstack?
  phrasing_ops: 1
  slug: goodstack-fundraising-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Gamification API from Goodstack — 1 operation(s) for gamification.
  name: Goodstack Gamification API
  phrasing_intents:
  - id: getV1GamificationAccountAchievements
    intent: List a user's account achievements
    question: What achievements has a user earned on their account?
  phrasing_ops: 1
  slug: goodstack-gamification-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Giving Donations API from Goodstack — 1 operation(s) for giving donations.
  name: Goodstack Giving Donations API
  phrasing_intents:
  - id: getV1GivingDonations
    intent: List donations
    question: Which donations have been made to good causes through my app?
  phrasing_ops: 1
  slug: goodstack-giving-donations-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered during the monetary donation verification lifecycle, from receiving a new verification to status changes as checks progress.
  name: Goodstack Monetary Donation Verification Events API
  phrasing_intents:
  - id: webhookMonetaryDonationVerificationReceived
    intent: Handle a new monetary donation verification
    question: What webhook fires when a new monetary donation verification is received?
  - id: webhookMonetaryDonationVerificationProgressed
    intent: Track a monetary donation verification's progress
    question: What happens when a monetary donation verification succeeds or fails?
  phrasing_ops: 2
  slug: goodstack-monetary-donation-verification-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Monetary Donation Verification is a check used to confirm whether a given organisation is eligible to receive monetary donations.
  name: Goodstack Monetary Donation Verifications API
  phrasing_intents:
  - id: postV1MonetaryDonationVerifications
    intent: Create a monetary donation verification
    question: How do I create a monetary donation verification for a partner?
  - id: getV1MonetaryDonationVerificationsById
    intent: Get a monetary donation verification
    question: How do I look up a monetary donation verification by ID?
  phrasing_ops: 2
  slug: goodstack-monetary-donation-verifications-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered when monitoring subscription status changes, including compliance check results.
  name: Goodstack Monitoring Subscription Events API
  phrasing_intents:
  - id: webhookMonitoringSubscriptionUpdated
    intent: Notify on monitoring subscription updates
    question: What event fires when a monitoring subscription changes?
  phrasing_ops: 1
  slug: goodstack-monitoring-subscription-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Organisation Branding API from Goodstack — 1 operation(s) for organisation branding.
  name: Goodstack Organisation Branding API
  phrasing_intents:
  - id: getV1BrandingOrganisationsByOrganisationId
    intent: Get an organisation's branding
    question: What logo and colours does a charity use in my app?
  phrasing_ops: 1
  slug: goodstack-organisation-branding-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: SCIM 2.0 compliant API for provisioning and managing users. All `/scim/v2` endpoints authenticate with a partner SCIM API key as a bearer token and require the partner's `scim_api` scope. Responses us
  name: Goodstack SCIM API
  phrasing_intents:
  - id: getScimV2Users
    intent: List users provisioned to a partner
    question: Which users have been provisioned for my partner account?
  - id: postScimV2Users
    intent: Provision a new user
    question: How do I provision a new user for my partner?
  - id: getScimV2UsersById
    intent: Retrieve a user
    question: What details are stored for one user?
  - id: putScimV2UsersById
    intent: Replace a user account's attributes
    question: How do I deactivate a user by changing their active status?
  - id: patchScimV2UsersById
    intent: Patch a user's attributes
    question: How do I change just a user's email or address?
  - id: deleteScimV2UsersById
    intent: Deactivate a user
    question: How do I deactivate a user without deleting their record?
  - id: postScimV2Bulk
    intent: Apply many user operations in one request
    question: Can I create, update and deactivate many users in a single SCIM request?
  - id: getScimV2Schemas
    intent: List supported SCIM schemas
    question: Which SCIM schemas does the service provider support?
  phrasing_ops: 11
  slug: goodstack-scim-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered when validation requests are approved or rejected by Goodstack.
  name: Goodstack Validation Request Events API
  phrasing_intents:
  - id: webhookValidationRequestApproved
    intent: Handle an approved validation request
    question: What happens when a validation request is approved?
  - id: webhookValidationRequestRejected
    intent: Handle a rejected validation request
    question: What happens when a validation request is rejected?
  phrasing_ops: 2
  slug: goodstack-validation-request-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: Webhook events triggered throughout the validation submission lifecycle, from creation to completion or failure.
  name: Goodstack Validation Submission Events API
  phrasing_intents:
  - id: webhookValidationSubmissionCreated
    intent: Notify when a validation submission is created
    question: What webhook fires when a validation submission is first created?
  - id: webhookValidationSubmissionSucceeded
    intent: Notify when a validation submission passes checks
    question: What happens when a validation submission passes all checks?
  - id: webhookValidationSubmissionFailed
    intent: Notify when a validation submission fails checks
    question: What webhook fires when a validation submission fails validation?
  - id: webhookValidationSubmissionUpdated
    intent: Notify when a validation submission status changes
    question: What webhook fires when a validation submission's status is updated?
  phrasing_ops: 4
  slug: goodstack-validation-submission-events-api
- baseURL: https://api.goodstack.io/v1
  baseurl_source: declared
  description: The Volunteering API from Goodstack — 3 operation(s) for volunteering.
  name: Goodstack Volunteering API
  phrasing_intents:
  - id: getV1VolunteeringOpportunities
    intent: List volunteering opportunities
    question: What volunteering opportunities are available for my users?
  - id: getV1VolunteeringOpportunityParticipants
    intent: List volunteering opportunity participants
    question: Which volunteers have taken part in a volunteering opportunity?
  - id: getV1VolunteeringTimeLogs
    intent: List volunteering time logs
    question: What hours have volunteers logged on volunteering opportunities?
  phrasing_ops: 3
  slug: goodstack-volunteering-api
artifact_total: 74
asyncapis:
- description: ''
  name: Goodstack Webhooks
  slug: goodstack-webhooks
collections:
- collection_type: open
  name: Goodstack Services Activities API
  slug: open-goodstack-activities-api
- collection_type: open
  name: Goodstack Services Activities Agent Verifications API
  slug: open-goodstack-agent-verifications-api
- collection_type: open
  name: Goodstack Services Activities Categories API
  slug: open-goodstack-categories-api
- collection_type: open
  name: Goodstack Services Activities Countries API
  slug: open-goodstack-countries-api
- collection_type: open
  name: Goodstack Services Activities Donation Sessions API
  slug: open-goodstack-donation-sessions-api
- collection_type: open
  name: Goodstack Services Activities Donations API
  slug: open-goodstack-donations-api
- collection_type: open
  name: Goodstack Services Activities Eligibility Subscriptions API
  slug: open-goodstack-eligibility-subscriptions-api
- collection_type: open
  name: Goodstack Services Activities Gift Aid API
  slug: open-goodstack-gift-aid-api
- collection_type: open
  name: Goodstack Services Activities Monitoring Subscriptions API
  slug: open-goodstack-monitoring-subscriptions-api
- collection_type: open
  name: Goodstack Services Activities Org name search API
  slug: open-goodstack-org-name-search-api
- collection_type: open
  name: Goodstack Services Activities Organisation API
  slug: open-goodstack-organisation-api
- collection_type: open
  name: Goodstack Services Activities Organisations API
  slug: open-goodstack-organisations-api
- collection_type: open
  name: Goodstack Services Activities Registries API
  slug: open-goodstack-registries-api
- collection_type: open
  name: Goodstack Services Activities Users API
  slug: open-goodstack-users-api
- collection_type: open
  name: Goodstack Services Activities Validation Invites API
  slug: open-goodstack-validation-invites-api
- collection_type: open
  name: Goodstack Services Activities Validation Request Documents API
  slug: open-goodstack-validation-request-documents-api
- collection_type: open
  name: Goodstack Services Activities Validation Requests API
  slug: open-goodstack-validation-requests-api
- collection_type: open
  name: Goodstack Services Activities Validation Submission Configuration API
  slug: open-goodstack-validation-submission-configuration-api
- collection_type: open
  name: Goodstack Services Activities Validation Submission Documents API
  slug: open-goodstack-validation-submission-documents-api
- collection_type: open
  name: Goodstack Services Activities Validation Submissions API
  slug: open-goodstack-validation-submissions-api
- collection_type: open
  name: Goodstack Services Activities Webhook Subscriptions API
  slug: open-goodstack-webhook-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/goodstack/plans/goodstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodstack-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/goodstack/overview
- group: other
  href: https://artifacts.apis.io/goodstack/capabilities/goodstack-capability-edges.yml
  title: Goodstack Business Capability Map
  type: CapabilityMap
  url: capabilities/goodstack-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodstack.io/
- group: agent
  href: https://artifacts.apis.io/goodstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goodstack/asyncapi/goodstack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goodstack-webhooks.yml
- group: design
  href: https://artifacts.apis.io/goodstack/data-model/goodstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goodstack-data-model.yml
- group: start
  href: https://artifacts.apis.io/goodstack/sandbox/goodstack-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/goodstack-sandbox.yml
- group: design
  href: https://artifacts.apis.io/goodstack/conformance/goodstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodstack-conformance.yml
- group: other
  href: https://artifacts.apis.io/goodstack/overlays/goodstack-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goodstack-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/goodstack/llms/goodstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodstack-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodstack/mcp/goodstack-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/goodstack-mcp.yml
- group: operate
  href: https://artifacts.apis.io/goodstack/changelog/goodstack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goodstack-changelog.yml
- group: design
  href: https://artifacts.apis.io/goodstack/lifecycle/goodstack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goodstack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goodstack/errors/goodstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goodstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goodstack/conventions/goodstack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/goodstack/conventions/goodstack-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goodstack-conventions.yml
- group: auth
  href: https://artifacts.apis.io/goodstack/authentication/goodstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodstack-authentication.yml
- group: agent
  href: https://artifacts.apis.io/goodstack/agentic-access/goodstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goodstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goodstack/security/goodstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodstack-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.goodstack.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goodstack.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.goodstack.io/docs/api/goodstack-services
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.goodstack.io/docs/guides
- group: operate
  title: ''
  type: Support
  url: https://goodstack.io/get-in-touch
- group: company
  title: ''
  type: Blog
  url: https://goodstack.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://goodstack.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://goodstack.io/demo-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodstack.io/legal/standard-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodstack.io/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://goodstack.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.goodstack.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.goodstack.io/
- group: commercial
  href: https://artifacts.apis.io/goodstack/terms/goodstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodstack/privacy/goodstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodstack/compliance/goodstack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/goodstack-compliance.yml
- group: other
  href: https://artifacts.apis.io/goodstack/eligibility/goodstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodstack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodstack/ai-preferences/goodstack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodstack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodstack/data-license/goodstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodstack-data-license.yml
created: '2026-07-17'
description: Goodstack (formerly Percent) is an impact platform whose REST API lets businesses build charitable giving, nonprofit verification, and fund disbursement into their own products. The Goodstack Services API covers monetary donations (direct and via a hosted donation gateway), a global registry of verified nonprofit and educational organisations, organisation name search, eligibility and monitoring subscriptions, agent verifications, validation requests and submissions, Gift Aid declarations, categories, and webhook subscriptions. Goodstack handles the vetting, validation, and timely disbursement of donations to good causes across multiple countries and currencies. The API is organised around REST, uses API-key authentication (publishable pk_ and secret sk_ keys), returns JSON with standard HTTP status codes, and offers a sandbox environment.
finops:
- has_sources: true
  method: derived
  name: Goodstack Finops
  primary_unit: donation
  service_category: ''
  slug: goodstack-finops
  template: false
image: https://goodstack.io/favicon.ico
layout: provider
modified: '2026-07-19'
name: Goodstack
nav: Providers
network: true
overview: 'Goodstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Activities API, Agent Verifications API, Categories API, and 39 more. Tagged areas include Company, Non-Profit, Donations, Charitable Giving, and Fundraising.


  The Goodstack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Goodstack''s developer surface includes sandbox, changelog, authentication, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: Goodstack Plans Pricing
  plan_count: 4
  slug: goodstack-plans-pricing
- name: Goodstack Price Estimates
  plan_count: 0
  slug: goodstack-price-estimates
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Goodstack API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 12
  slug: goodstack-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.91
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goodstack/goodstack-2026-07-25T220057.png
security:
- kind: authentication
  name: Goodstack Authentication
  slug: goodstack-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Goodstack Domain Security
  slug: goodstack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Search a nonprofit and create a donation
  slug: goodstack-search-and-donate
  url: https://artifacts.apis.io/goodstack/skills/goodstack-search-and-donate.md
- name: Subscribe to donation and verification webhooks
  slug: goodstack-subscribe-webhooks
  url: https://artifacts.apis.io/goodstack/skills/goodstack-subscribe-webhooks.md
- name: Verify a nonprofit organisation
  slug: goodstack-verify-nonprofit
  url: https://artifacts.apis.io/goodstack/skills/goodstack-verify-nonprofit.md
slug: goodstack
tags:
- Company
- Non-Profit
- Donations
- Charitable Giving
- Fundraising
- Verification
- Compliance
- Payments
- Disbursements
- Social Impact
website: https://www.goodstack.io/
---
