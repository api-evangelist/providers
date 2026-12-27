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
  - sandbox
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Griffin Agentic Access
  operation_count: 97
  slug: griffin-agentic-access
  summary_line: 97 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The `api-key-secret` field is only shown once when you create an API key. We cannot recover the value, so you should store it securely. Pass an `Authorization` header with `GriffinAPIKey api-key-secre
  name: Griffin API keys API
  phrasing_intents:
  - id: getV0ApiKeysByApiKeyId
    intent: Get an API key
    question: Can I view an API key's details after creation?
  - id: deleteV0ApiKeysByApiKeyId
    intent: Delete an API key
    question: How do I revoke an API key permanently?
  - id: getV0OrganizationsByOrganizationIdApiKeys
    intent: List my organization's API keys
    question: Which API keys are active across my organization?
  - id: postV0OrganizationsByOrganizationIdApiKeys
    intent: Create an API key
    question: How do I generate a new Griffin API key?
  - id: getV0UsersByUserIdApiKeys
    intent: List a user's own API keys
    question: Which API keys belong to me as a user?
  phrasing_ops: 5
  slug: griffin-api-keys-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Bank account holds API from Griffin — 2 operation(s) for bank account holds.
  name: Griffin Bank account holds API
  phrasing_intents:
  - id: getV0BankAccountsByBankAccountIdHolds
    intent: List holds on a bank account
    question: What funds are on hold in this bank account?
  - id: getV0BankHoldsByHoldId
    intent: Get a hold
    question: What are the details of a particular hold?
  phrasing_ops: 2
  slug: griffin-bank-account-holds-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Restrictions prevent payments on a bank account. A `freeze` blocks outbound payments while still allowing inbound payments. A `block` prevents both inbound and outbound payments. Restrictions can be a
  name: Griffin Bank account restrictions API
  phrasing_intents:
  - id: getV0BankAccountRestrictionsByBankAccountRestrictionId
    intent: Get a bank account restriction
    question: Is a given account restriction still active or lifted?
  - id: postV0BankAccountRestrictionsByBankAccountRestrictionIdActionsLift
    intent: Lift a bank account restriction
    question: How do I remove a restriction from a bank account?
  - id: postV0BankAccountRestrictionsByBankAccountRestrictionIdActionsUpdate
    intent: Change an existing account restriction
    question: Can I change the type or reason code of a restriction already applied?
  - id: getV0BankAccountsByBankAccountIdRestrictions
    intent: List restrictions on a bank account
    question: What restrictions are on this bank account?
  - id: postV0BankAccountsByBankAccountIdRestrictions
    intent: Restrict a bank account
    question: How do I freeze or restrict a customer's bank account?
  phrasing_ops: 5
  slug: griffin-bank-account-restrictions-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Bank accounts are used for managing funds. Every bank account is opened against a [bank product](/docs/guides/bank-products), which determines the account's behaviour (type, pooled vs dedicated, inter
  name: Griffin Bank accounts API
  phrasing_intents:
  - id: getV0BankAccountsByBankAccountId
    intent: Get a bank account
    question: How do I look up a single bank account?
  - id: patchV0BankAccountsByBankAccountId
    intent: Rename a bank account
    question: Can I change a bank account's display name?
  - id: postV0BankAccountsByBankAccountIdActionsClose
    intent: Close a bank account
    question: How do I close a bank account in Griffin?
  - id: getV0BankProductsByBankProductId
    intent: Get a bank account product
    question: What does a particular bank account product offer?
  - id: postV0BankProductsByBankProductIdAccounts
    intent: Open an account from a bank product
    question: How do I open an account using a specific bank product?
  - id: getV0OrganizationsByOrganizationIdBankAccounts
    intent: List my organization's bank accounts
    question: Which bank accounts does my organization control?
  - id: postV0OrganizationsByOrganizationIdBankAccounts
    intent: Open a new bank account
    question: How do I open a new bank account for my organization?
  - id: postV0OrganizationsByOrganizationIdBankAccountsSearch
    intent: Search bank accounts by account number
    question: Can I find a bank account by its account number?
  phrasing_ops: 9
  slug: griffin-bank-accounts-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: 'A [claim](/docs/terms/claim) is an unverified data point or series of data points attached to a [legal person](#tag/Legal-persons). Claims are verified by running a [verification](#tag/Verifications) '
  name: Griffin Claims API
  phrasing_intents:
  - id: deleteV0ClaimsByClaimId
    intent: Delete a claim about a legal person
    question: How do I remove an incorrect claim from a customer?
  - id: getV0LegalPersonsByLegalPersonIdClaims
    intent: List claims about a legal person
    question: What claims are recorded about this customer?
  - id: postV0LegalPersonsByLegalPersonIdClaims
    intent: Add a claim about a legal person
    question: How do I add details like an address or date of birth to a customer?
  phrasing_ops: 3
  slug: griffin-claims-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Companies House API from Griffin — 1 operation(s) for companies house.
  name: Griffin Companies House API
  phrasing_intents:
  - id: getV0CompaniesHouseCompaniesByCompanyNumber
    intent: Look up a UK company on Companies House
    question: How do I fetch a UK company's details by company number?
  phrasing_ops: 1
  slug: griffin-companies-house-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Confirmation of payee API from Griffin — 2 operation(s) for confirmation of payee.
  name: Griffin Confirmation of payee API
  phrasing_intents:
  - id: postV0OrganizationsByOrganizationIdCopRequest
    intent: Check a payee name with Confirmation of Payee
    question: How do I confirm a payee's name matches their account before paying?
  - id: postV0SimulationOrganizationsByOrganizationIdCopRequestSimulateByCopSimulationType
    intent: Simulate a Confirmation of Payee outcome
    question: Can I simulate a CoP result in testing?
  phrasing_ops: 2
  slug: griffin-confirmation-of-payee-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Connectivity API from Griffin — 1 operation(s) for connectivity.
  name: Griffin Connectivity API
  phrasing_intents:
  - id: getV0Ping
    intent: Check API connectivity
    question: How can I test that I can reach the Griffin API?
  phrasing_ops: 1
  slug: griffin-connectivity-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Decisions API from Griffin — 1 operation(s) for decisions.
  name: Griffin Decisions API
  phrasing_intents:
  - id: getV0LegalPersonsByLegalPersonIdDecisions
    intent: List onboarding decisions for a legal person
    question: Was this customer approved or declined?
  - id: postV0LegalPersonsByLegalPersonIdDecisions
    intent: Approve or decline a legal person
    question: How do I record an accept or decline decision after verification?
  phrasing_ops: 2
  slug: griffin-decisions-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Events API from Griffin — 2 operation(s) for events.
  name: Griffin Events API
  phrasing_intents:
  - id: getV0EventsByEventId
    intent: Get an event
    question: What does a single Griffin event payload look like?
  - id: getV0OrganizationsByOrganizationIdEvents
    intent: List my organization's events
    question: Which events happened in my organization?
  phrasing_ops: 2
  slug: griffin-events-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Invitations enable [users](#tag/Users) to create new [memberships](#tag/Memberships) for their [organization](#tag/Organizations). The new membership is only created once when the invitation is accept
  name: Griffin Invitations API
  phrasing_intents:
  - id: postV0OrganizationsByOrganizationIdInvitations
    intent: Invite someone to my organization
    question: How do I invite a colleague to join my organization?
  phrasing_ops: 1
  slug: griffin-invitations-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Legal person history API from Griffin — 1 operation(s) for legal person history.
  name: Griffin Legal person history API
  phrasing_intents:
  - id: getV0LegalPersonsByLegalPersonIdHistory
    intent: View a legal person's event history
    question: What has happened to this customer's record over time?
  phrasing_ops: 1
  slug: griffin-legal-person-history-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: In the Griffin API, your organization and your customers are all represented by [legal persons](/docs/terms/legal-person). When you sign up with Griffin, your organization will be automatically assign
  name: Griffin Legal persons API
  phrasing_intents:
  - id: getV0LegalPersonsByLegalPersonId
    intent: Get a legal person
    question: How do I look up one customer's legal person record?
  - id: putV0LegalPersonsByLegalPersonId
    intent: Rename a legal person
    question: Can I change a legal person's display name?
  - id: getV0OrganizationsByOrganizationIdLegalPersons
    intent: List legal persons in my organization
    question: Which customers are on file as legal persons in my organization?
  - id: postV0OrganizationsByOrganizationIdLegalPersons
    intent: Create a legal person
    question: How do I onboard a new individual or company as a legal person?
  - id: postV0OrganizationsByOrganizationIdLegalPersonsSearch
    intent: Search legal persons by legal name
    question: Can I find a customer by their legal name?
  phrasing_ops: 5
  slug: griffin-legal-persons-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Memberships represents the relationship between a [user](#tag/Users) and an [organization](#tag/Organizations). A membership must have at least one [role](#tag/Roles) assigned to it.
  name: Griffin Memberships API
  phrasing_intents:
  - id: getV0MembershipsByMembershipId
    intent: Get a membership
    question: How do I look up one user's organization membership?
  - id: deleteV0MembershipsByMembershipId
    intent: Remove a user from an organization
    question: How do I remove a teammate from my organization?
  - id: getV0OrganizationsByOrganizationIdMemberships
    intent: List an organization's members
    question: Who are the members of my organization?
  - id: getV0UsersByUserIdMemberships
    intent: List the organizations a user belongs to
    question: Which organizations is this user a member of?
  phrasing_ops: 4
  slug: griffin-memberships-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: 'Message Signatures confirm the identity of the sender and integrity of request messages. Key points: - Uses Ed25519 algorithm - Requires registering a public key with Griffin - Signatures cover specif'
  name: Griffin Message Signatures API
  phrasing_intents:
  - id: getV0SecurityMessageSignatureVerify
    intent: Debug a GET request's HTTP signature
    question: How can I check that my HTTP message signature is valid on a GET?
  - id: postV0SecurityMessageSignatureVerify
    intent: Debug a POST request's HTTP signature
    question: How do I confirm my signed POST requests will validate?
  - id: putV0SecurityMessageSignatureVerify
    intent: Debug a PUT request's HTTP signature
    question: Can I test message signing on a PUT request?
  - id: deleteV0SecurityMessageSignatureVerify
    intent: Debug a DELETE request's HTTP signature
    question: Can I check signature validation for DELETE requests?
  - id: patchV0SecurityMessageSignatureVerify
    intent: Debug a PATCH request's HTTP signature
    question: Is my PATCH request signature computed correctly?
  phrasing_ops: 5
  slug: griffin-message-signatures-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Navigation API from Griffin — 1 operation(s) for navigation.
  name: Griffin Navigation API
  phrasing_intents:
  - id: getV0Index
    intent: Discover the API's global URLs
    question: Where do I find my organization URL from my API key?
  phrasing_ops: 1
  slug: griffin-navigation-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Open banking allows regulated third-party providers (TPPs) to access your customers' account data or initiate payments on their behalf. Griffin partners with [tell.money](https://tell.money/) to provi
  name: Griffin Open banking API
  phrasing_intents:
  - id: getV0OpenBankingTellConsentsByConsentId
    intent: Get a Tell open banking consent
    question: What does a registered Tell consent contain?
  - id: postV0OpenBankingTellConsentsByConsentIdActionsRevoke
    intent: Revoke a Tell open banking consent
    question: How do I revoke an open banking consent with Griffin after revoking it with Tell Money?
  - id: postV0OrganizationsByOrganizationIdOpenBankingTellConsents
    intent: Register a Tell open banking consent
    question: How do I register a Tell Money consent on customer accounts?
  phrasing_ops: 3
  slug: griffin-open-banking-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The organization resource represents your company and acts as a container for the majority of other resources, including [legal persons](#tag/Legal-Persons) and [bank accounts](#tag/Bank-accounts). Wh
  name: Griffin Organizations API
  phrasing_intents:
  - id: getV0OrganizationsByOrganizationId
    intent: Get my organization's details
    question: How do I view my organization's details?
  phrasing_ops: 1
  slug: griffin-organizations-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: A payee is the person or business to whom you are paying money. When you create a payee, you need to provide their name (`"account-holder"`), and their bank account number (`"account-number"`) and sor
  name: Griffin Payees API
  phrasing_intents:
  - id: getV0LegalPersonsByLegalPersonIdBankPayees
    intent: List a legal person's payees
    question: Which payees has this customer saved?
  - id: postV0LegalPersonsByLegalPersonIdBankPayees
    intent: Add a payee for a legal person
    question: How do I register a new payee to pay?
  - id: getV0PayeesByPayeeId
    intent: Get a payee
    question: What are the details of one saved payee?
  - id: patchV0PayeesByPayeeId
    intent: Update a payee's status or CoP result
    question: Can I deactivate an existing payee?
  phrasing_ops: 4
  slug: griffin-payees-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: A payment captures the intent to move funds from a bank account to another bank account. Outbound payments can be made from your [bank account](#tag/Bank-accounts) to a [payee](#tag/Payees). Griffin a
  name: Griffin Payments API
  phrasing_intents:
  - id: getV0AdmissionsByAdmissionId
    intent: Get a payment admission
    question: What does an inbound payment admission record contain?
  - id: getV0BankAccountsByBankAccountIdAdmissions
    intent: List admissions into a bank account
    question: How do I see the incoming payments admitted to one of my bank accounts?
  - id: getV0BankAccountsByBankAccountIdPayments
    intent: List payments from a bank account
    question: Which payments have been made from this bank account?
  - id: postV0BankAccountsByBankAccountIdPayments
    intent: Create a payment from a bank account
    question: How do I set up a new outgoing payment from a Griffin bank account?
  - id: getV0BankAccountsByBankAccountIdSubmissions
    intent: List payment submissions from an account
    question: What payment submissions have gone out from this bank account?
  - id: getV0OrganizationsByOrganizationIdPayments
    intent: List all payments in my organization
    question: How can I see every payment across my whole organization?
  - id: postV0OrganizationsByOrganizationIdPaymentsSearch
    intent: Search payments by reference or scheme ID
    question: Can I find a payment by its reference text?
  - id: getV0PaymentsByPaymentId
    intent: Get a payment
    question: How do I check the details of one payment?
  phrasing_ops: 13
  slug: griffin-payments-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Pooled account membership API from Griffin — 2 operation(s) for pooled account membership.
  name: Griffin Pooled account membership API
  phrasing_intents:
  - id: getV0BankAccountsByBankAccountIdMembership
    intent: List members of a pooled account
    question: Which legal persons share this pooled account?
  - id: postV0BankAccountsByBankAccountIdMembershipUpdates
    intent: Add or remove pooled account members
    question: How do I add legal persons to a pooled account?
  phrasing_ops: 2
  slug: griffin-pooled-account-membership-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Reliance onboarding allows you to create and submit an application on behalf of your customer, using information about them you have already collected. For more information, checkout our [onboarding g
  name: Griffin Reliance onboarding API
  phrasing_intents:
  - id: getV0OnboardingApplicationsByOnboardingApplicationId
    intent: Get an onboarding application
    question: What is the status of an onboarding application?
  - id: postV0OrganizationsByOrganizationIdOnboardingApplications
    intent: Submit a reliance onboarding application
    question: How do I onboard a customer using reliance onboarding?
  phrasing_ops: 2
  slug: griffin-reliance-onboarding-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  conformant_ops: 1
  description: A role represents a pre-defined set of capabilities that can be assigned to a [user](#tag/Users) via their [membership](#tag/Memberships) in an [organization](#tag/Organization). By default, the first
  name: Griffin Roles API
  phrasing_intents:
  - id: getV0MembershipsByMembershipIdRoles
    intent: List a membership's roles
    question: What roles does this team member have?
  - id: putV0MembershipsByMembershipIdRoles
    intent: Assign roles to a membership
    question: How do I change a team member's roles?
  - id: getV0Roles
    intent: List all available roles
    question: What roles exist in Griffin?
  - id: getV0RolesByRoleId
    intent: Get a role
    question: What does a specific role allow?
  phrasing_ops: 4
  slug: griffin-roles-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: A transaction represents funds deposited or withdrawn from a bank account. Read more about transactions [in our guides](/docs/guides/transactions).
  name: Griffin Transactions API
  phrasing_intents:
  - id: getV0BankAccountsByBankAccountIdTransactions
    intent: List a bank account's transactions
    question: How do I pull the transaction history of a bank account?
  - id: getV0BankTransactionsByTransactionId
    intent: Get a transaction
    question: What are the details of one account transaction?
  phrasing_ops: 2
  slug: griffin-transactions-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: Users represent individuals who use the Griffin platform. A user must have a [membership](#tag/Memberships) in at least one [organization](#tag/Organizations), and may have memberships in multiple org
  name: Griffin Users API
  phrasing_intents:
  - id: getV0UsersByUserId
    intent: Get a user
    question: How do I see my own user profile?
  phrasing_ops: 1
  slug: griffin-users-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Verifications API from Griffin — 4 operation(s) for verifications.
  name: Griffin Verifications API
  phrasing_intents:
  - id: getV0LegalPersonsByLegalPersonIdVerifications
    intent: List a legal person's verifications
    question: What verifications have been run on this customer?
  - id: postV0LegalPersonsByLegalPersonIdVerifications
    intent: Start verifying a legal person
    question: How do I run KYC or KYB checks on a customer?
  - id: getV0VerificationsByVerificationId
    intent: Get a verification
    question: Has a verification finished, and what was its status?
  - id: getV0VerificationsByVerificationIdProfiles
    intent: Get the claim profiles used in a verification
    question: Which claims were used in a particular verification?
  - id: getV0VerificationsByVerificationIdResources
    intent: Get a verification's check resources
    question: What check results back up a verification?
  phrasing_ops: 5
  slug: griffin-verifications-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: The Webhooks API from Griffin — 5 operation(s) for webhooks.
  name: Griffin Webhooks API
  phrasing_intents:
  - id: getV0OrganizationsByOrganizationIdWebhooks
    intent: List my organization's webhooks
    question: Which webhooks are set up for my organization?
  - id: postV0OrganizationsByOrganizationIdWebhooks
    intent: Create a webhook
    question: How do I register a webhook to receive Griffin events?
  - id: getV0WebhooksByWebhookId
    intent: Get a webhook
    question: What is configured on a specific webhook?
  - id: deleteV0WebhooksByWebhookId
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: patchV0WebhooksByWebhookId
    intent: Update a webhook's description
    question: Can I change the description of an existing webhook?
  - id: postV0WebhooksByWebhookIdActionsActivate
    intent: Activate a webhook
    question: How do I turn a webhook back on?
  - id: postV0WebhooksByWebhookIdActionsDeactivate
    intent: Deactivate a webhook
    question: Can I pause a webhook without deleting it?
  - id: getV0WebhooksByWebhookIdActionsTest
    intent: Check the latest webhook test result
    question: Did my last webhook test event get delivered?
  phrasing_ops: 9
  slug: griffin-webhooks-api
- baseURL: https://api.griffin.com/v0
  baseurl_source: declared
  description: A [workflow](/docs/terms/workflow) determines which checks will be run against a [legal person](#tag/Legal-persons) as part of a [verification](#tag/Verifications)
  name: Griffin Workflows API
  phrasing_intents:
  - id: getV0OrganizationsByOrganizationIdWorkflows
    intent: List verification workflows
    question: Which verification workflows can I use?
  - id: getV0WorkflowsByWorkflowId
    intent: Get a workflow
    question: What checks does a particular workflow run?
  phrasing_ops: 2
  slug: griffin-workflows-api
artifact_total: 69
asyncapis:
- description: ''
  name: Griffin Webhooks
  slug: griffin-webhooks
collections:
- collection_type: open
  name: The Griffin API keys API
  slug: open-griffin-api-keys-api
- collection_type: open
  name: The Griffin API keys Bank account holds API
  slug: open-griffin-bank-account-holds-api
- collection_type: open
  name: The Griffin API keys Bank account restrictions API
  slug: open-griffin-bank-account-restrictions-api
- collection_type: open
  name: The Griffin API keys Bank accounts API
  slug: open-griffin-bank-accounts-api
- collection_type: open
  name: The Griffin API keys Claims API
  slug: open-griffin-claims-api
- collection_type: open
  name: The Griffin API keys Companies House API
  slug: open-griffin-companies-house-api
- collection_type: open
  name: The Griffin API keys Confirmation of payee API
  slug: open-griffin-confirmation-of-payee-api
- collection_type: open
  name: The Griffin API keys Connectivity API
  slug: open-griffin-connectivity-api
- collection_type: open
  name: The Griffin API keys Decisions API
  slug: open-griffin-decisions-api
- collection_type: open
  name: The Griffin API keys Events API
  slug: open-griffin-events-api
- collection_type: open
  name: The Griffin API keys Invitations API
  slug: open-griffin-invitations-api
- collection_type: open
  name: The Griffin API keys Legal person history API
  slug: open-griffin-legal-person-history-api
- collection_type: open
  name: The Griffin API keys Legal persons API
  slug: open-griffin-legal-persons-api
- collection_type: open
  name: The Griffin API keys Memberships API
  slug: open-griffin-memberships-api
- collection_type: open
  name: The Griffin API keys Message Signatures API
  slug: open-griffin-message-signatures-api
- collection_type: open
  name: The Griffin API keys Navigation API
  slug: open-griffin-navigation-api
- collection_type: open
  name: The Griffin API keys Open banking API
  slug: open-griffin-open-banking-api
- collection_type: open
  name: The Griffin API keys Organizations API
  slug: open-griffin-organizations-api
- collection_type: open
  name: The Griffin API keys Payees API
  slug: open-griffin-payees-api
- collection_type: open
  name: The Griffin API keys Payments API
  slug: open-griffin-payments-api
- collection_type: open
  name: The Griffin API keys Pooled account membership API
  slug: open-griffin-pooled-account-membership-api
- collection_type: open
  name: The Griffin API keys Reliance onboarding API
  slug: open-griffin-reliance-onboarding-api
- collection_type: open
  name: The Griffin API keys Roles API
  slug: open-griffin-roles-api
- collection_type: open
  name: The Griffin API keys Transactions API
  slug: open-griffin-transactions-api
- collection_type: open
  name: The Griffin API keys Users API
  slug: open-griffin-users-api
- collection_type: open
  name: The Griffin API keys Verifications API
  slug: open-griffin-verifications-api
- collection_type: open
  name: The Griffin API keys Webhooks API
  slug: open-griffin-webhooks-api
- collection_type: open
  name: The Griffin API keys Workflows API
  slug: open-griffin-workflows-api
common:
- group: operate
  href: https://artifacts.apis.io/griffin/rate-limits/griffin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/griffin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/griffin/rules/griffin-rules.yml
  title: ''
  type: Spectral
  url: rules/griffin-rules.yml
- group: design
  href: https://artifacts.apis.io/griffin/vocabulary/griffin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/griffin-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/griffin/hosts/griffin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/griffin-hosts.yml
- group: build
  href: https://artifacts.apis.io/griffin/integrations/griffin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/griffin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/griffin/vendors/griffin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/griffin-vendors.yml
- group: build
  href: https://artifacts.apis.io/griffin/packages/griffin-packages.yml
  title: ''
  type: SDKs
  url: packages/griffin-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://griffin.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://griffin.com/team
- group: commercial
  href: https://artifacts.apis.io/griffin/plans/griffin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/griffin-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/griffin/capabilities/griffin-capability-edges.yml
  title: Griffin Business Capability Map
  type: CapabilityMap
  url: capabilities/griffin-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://griffin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.griffin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.griffin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.griffin.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.griffin.com/docs/guides/get-started-with-the-api
- group: commercial
  title: ''
  type: Pricing
  url: https://griffin.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.griffin.com/register
- group: start
  title: ''
  type: Login
  url: https://app.griffin.com
- group: company
  title: ''
  type: Blog
  url: https://griffin.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.griffin.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/griffinbank
- group: commercial
  title: ''
  type: TermsOfService
  url: https://griffin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://griffin.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.griffin.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.griffin.com/
- group: build
  title: ''
  type: Postman
  url: https://github.com/griffinbank/griffin-postman
- group: docs
  href: https://artifacts.apis.io/griffin/openapi/_original/griffin-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/griffin-openapi-original.yml
- group: auth
  href: https://artifacts.apis.io/griffin/authentication/griffin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/griffin-authentication.yml
- group: design
  href: https://artifacts.apis.io/griffin/conventions/griffin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/griffin-conventions.yml
- group: design
  href: https://artifacts.apis.io/griffin/errors/griffin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/griffin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/griffin/lifecycle/griffin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/griffin-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/griffin/lifecycle/griffin-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/griffin-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/griffin/sandbox/griffin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/griffin-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/griffin/changelog/griffin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/griffin-changelog.yml
- group: agent
  href: https://artifacts.apis.io/griffin/mcp/griffin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/griffin-mcp.yml
- group: build
  href: https://artifacts.apis.io/griffin/packages/griffin-packages.yml
  title: ''
  type: Packages
  url: packages/griffin-packages.yml
- group: design
  href: https://artifacts.apis.io/griffin/asyncapi/griffin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/griffin-webhooks.yml
- group: design
  href: https://artifacts.apis.io/griffin/data-model/griffin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/griffin-data-model.yml
- group: design
  href: https://artifacts.apis.io/griffin/conformance/griffin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/griffin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/griffin/llms/griffin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/griffin-llms.txt
- group: other
  href: https://artifacts.apis.io/griffin/overlays/griffin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/griffin-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/griffin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/griffin/agentic-access/griffin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/griffin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/griffin/security/griffin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/griffin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/griffin/terms/griffin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/griffin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/griffin/privacy/griffin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/griffin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/griffin/eligibility/griffin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/griffin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/griffin/data-license/griffin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/griffin-data-license.yml
created: '2026-07-17'
description: Griffin is a UK-regulated bank (Financial Conduct Authority authorised, Prudential Regulation Authority regulated) offering Banking-as-a-Service via a REST API. Fintechs and businesses embed FSCS-eligible bank accounts, payments (Faster Payments, BACS, CHAPS, book transfers, Confirmation of Payee), automated KYC/KYB onboarding (Verify), client-money and safeguarding accounts, savings accounts, and open banking directly into their own products. The v0 API uses API-key authentication with mandatory HTTP message signatures in live, documented webhooks, a full sandbox, and a first-party MCP server.
finops:
- has_sources: true
  method: derived
  name: Griffin Finops
  primary_unit: minimum spend
  service_category: ''
  slug: griffin-finops
  template: false
image: https://griffin.com/social.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 11 tools listed.
  name: Griffin MCP Server
  slug: griffin
modified: '2026-07-19'
name: Griffin
nav: Providers
network: true
overview: 'Griffin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including API keys API, Bank account holds API, Bank account restrictions API, and 25 more. Tagged areas include Company, Fintech, Banking, Banking as a Service, and Payments.


  The Griffin catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Griffin''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 42 more developer resources.'
plans:
- name: Griffin Plans Pricing
  plan_count: 6
  slug: griffin-plans-pricing
- name: Griffin Price Estimates
  plan_count: 0
  slug: griffin-price-estimates
random_paper: 21
rate_limits:
- limit_count: 1
  name: Griffin Rate Limits
  slug: griffin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Griffin API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: griffin-rules
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.88
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 72.4
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-open-banking
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/griffin/griffin-2026-07-25T220332.png
security:
- kind: authentication
  name: Griffin Authentication
  slug: griffin-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Griffin Domain Security
  slug: griffin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: griffin-create-and-submit-a-payment
  slug: griffin-create-and-submit-a-payment
  url: https://artifacts.apis.io/griffin/skills/griffin-create-and-submit-a-payment.md
- name: griffin-onboard-a-legal-person
  slug: griffin-onboard-a-legal-person
  url: https://artifacts.apis.io/griffin/skills/griffin-onboard-a-legal-person.md
- name: griffin-open-a-bank-account
  slug: griffin-open-a-bank-account
  url: https://artifacts.apis.io/griffin/skills/griffin-open-a-bank-account.md
slug: griffin
tags:
- Company
- Fintech
- Banking
- Banking as a Service
- Payments
- KYC
- Open Banking
- Bank Accounts
- Financial Services
website: https://griffin.com/
---
