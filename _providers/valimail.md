---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Valimail Agentic Access
  operation_count: 67
  slug: valimail-agentic-access
  summary_line: 67 operations · 34 acting
api_count: 3
apis:
- description: Retrieve email authentication metrics, sender reports, and unidentified sender reports for compliance dashboards and security insights. Documented for customers in the Valimail help center; credential
  name: Valimail Reporting Data API
  slug: valimail-reporting-data-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Accounts API from Valimail — 4 operation(s) for accounts.
  name: Valimail Accounts API
  phrasing_intents:
  - id: getAccountsPackages
    intent: List packages available to a partner
    question: Which account packages can I offer my customers?
  - id: getAccounts
    intent: List partner accounts and subsidiaries
    question: Which customer accounts and subsidiaries are linked to my partner account?
  - id: postAccounts
    intent: Create a customer account under my partner
    question: How do I create a new customer account under my partner account?
  - id: getAccountsBySlug
    intent: Get one partner account
    question: What limits and package does a specific customer account have?
  - id: putAccountsBySlug
    intent: Update an authorized account's package and limits
    question: How do I change the package on an account by slug?
  - id: deleteAccountsBySlug
    intent: Deactivate a partner account
    question: How do I deactivate a customer account without deleting it?
  - id: deleteAccountsBySlugV2
    intent: Delete a partner account
    question: How do I permanently delete a customer account?
  phrasing_ops: 7
  slug: valimail-accounts-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Authentication API from Valimail — 1 operation(s) for authentication.
  name: Valimail Authentication API
  phrasing_intents:
  - id: postAuth
    intent: Get an API bearer token
    question: How do I authenticate my API client to get a bearer token?
  phrasing_ops: 1
  slug: valimail-authentication-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The DKIMs by Domain API from Valimail — 2 operation(s) for dkims by domain.
  name: Valimail DKIMs by Domain API
  phrasing_intents:
  - id: getAccountsBySlugDomainsByDomainDkims
    intent: List DKIMs for a domain
    question: Which DKIM records are set up for my domain?
  - id: postAccountsBySlugDomainsByDomainDkims
    intent: Create a DKIM record for a domain
    question: How do I add a DKIM record to my domain?
  - id: getAccountsBySlugDomainsByDomainDkimsBySelector
    intent: Get one DKIM record by selector
    question: What public key and comment does a specific DKIM selector have?
  - id: putAccountsBySlugDomainsByDomainDkimsBySelector
    intent: Update a DKIM record
    question: How do I change the sender owner of an existing DKIM?
  phrasing_ops: 4
  slug: valimail-dkims-by-domain-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The DKIMs by Sender API from Valimail — 2 operation(s) for dkims by sender.
  name: Valimail DKIMs by Sender API
  phrasing_intents:
  - id: getAccountsBySlugDomainsByDomainSendersBySenderSlugDkims
    intent: List a sender's DKIM records
    question: Which DKIM records are configured for a sender on my domain?
  - id: postAccountsBySlugDomainsByDomainSendersBySenderSlugDkims
    intent: Create a DKIM record for a sender
    question: How do I add a DKIM record to a sender on my domain?
  - id: getAccountsBySlugDomainsByDomainSendersBySenderSlugDkimsBySelector
    intent: Get one DKIM record by selector
    question: What does a specific DKIM record on my domain contain?
  - id: putAccountsBySlugDomainsByDomainSendersBySenderSlugDkimsBySelector
    intent: Update a DKIM record's comment or owner
    question: How do I change the comment on a DKIM record?
  phrasing_ops: 4
  slug: valimail-dkims-by-sender-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Domains API from Valimail — 2 operation(s) for domains.
  name: Valimail Domains API
  phrasing_intents:
  - id: getAccountsBySlugDomains
    intent: List domains and subdomains for an account
    question: Which domains and subdomains are configured for my account?
  - id: postAccountsBySlugDomains
    intent: Add a domain or subdomain to an account
    question: How do I add a new domain to my account?
  - id: getAccountsBySlugDomainsByDomain
    intent: Get a domain's data for an account
    question: What is the DMARC record type and sending status of a domain?
  - id: putAccountsBySlugDomainsByDomain
    intent: Update a domain's DMARC policy or sending status
    question: How do I change the DMARC policy of a domain?
  - id: deleteAccountsBySlugDomainsByDomain
    intent: Delete a domain from an account
    question: How do I remove a domain from my account?
  phrasing_ops: 5
  slug: valimail-domains-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The MTA-STS Policy API from Valimail — 2 operation(s) for mta-sts policy.
  name: Valimail MTA-STS Policy API
  phrasing_intents:
  - id: getAccountsBySlugDomainsByDomainMtaStsPolicy
    intent: Get a domain's MTA-STS policy
    question: What MTA-STS policy is set on my domain?
  - id: postAccountsBySlugDomainsByDomainMtaStsPolicy
    intent: Create an MTA-STS policy for a domain
    question: How do I publish an MTA-STS policy for a domain?
  - id: putAccountsBySlugDomainsByDomainMtaStsPolicy
    intent: Update a domain's MTA-STS policy
    question: How do I change the MX hosts allowed in my domain's MTA-STS policy?
  - id: getAccountsBySlugMtaStsPolicies
    intent: List all MTA-STS policies for an account
    question: Which domains have an MTA-STS policy published in my account?
  phrasing_ops: 4
  slug: valimail-mta-sts-policy-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The MTA-STS Policy Reports API from Valimail — 3 operation(s) for mta-sts policy reports.
  name: Valimail MTA-STS Policy Reports API
  phrasing_intents:
  - id: getAccountsBySlugMtaStsTls
    intent: Get MTA-STS TLS policy reports
    question: How do I see the MTA-STS policy reports for my domains?
  - id: getAccountsBySlugMtaStsTlsSummary
    intent: Summarize MTA-STS TLS reports
    question: What are the overall success and failure counts for MTA-STS TLS reports?
  - id: getAccountsBySlugMtaStsTlsFailureDetails
    intent: Get TLS failure details from MTA-STS reports
    question: Which domains failed to connect with TLS when sending email, according to MTA-STS reports?
  phrasing_ops: 3
  slug: valimail-mta-sts-policy-reports-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Netblocks API from Valimail — 2 operation(s) for netblocks.
  name: Valimail Netblocks API
  phrasing_intents:
  - id: getAccountsBySlugDomainsByDomainNetblocks
    intent: List a domain's netblocks
    question: Which IP ranges are allowed to send mail for my domain?
  - id: postAccountsBySlugDomainsByDomainNetblocks
    intent: Add a netblock to a domain
    question: How do I allow a new IP range to send mail for my domain?
  - id: getAccountsBySlugDomainsByDomainNetblocksByNetblock
    intent: Get one netblock of a domain
    question: Is a specific IP range already on my domain's netblocks?
  - id: putAccountsBySlugDomainsByDomainNetblocksByNetblock
    intent: Update a domain netblock
    question: How do I change the comment on an existing netblock?
  phrasing_ops: 4
  slug: valimail-netblocks-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Portfolios API from Valimail — 1 operation(s) for portfolios.
  name: Valimail Portfolios API
  phrasing_intents:
  - id: getAccountsBySlugPortfolios
    intent: List portfolios of linked accounts
    question: Which portfolios are connected to the linked accounts of a given slug?
  - id: getAccountsBySlugV2Portfolios
    intent: List portfolios of an account
    question: What portfolios are linked to my account slug?
  - id: postAccountsBySlugV2Portfolios
    intent: Create a portfolio for an account
    question: How do I create a portfolio for one of my account's domains?
  - id: getAccountsBySlugV2PortfoliosByPortfolioSlug
    intent: Get a portfolio of an account
    question: What domains are in a specific portfolio of my account?
  - id: putAccountsBySlugV2PortfoliosByPortfolioSlug
    intent: Update a portfolio of an account
    question: How do I rename or change the domains in an existing portfolio?
  phrasing_ops: 5
  slug: valimail-portfolios-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The SCIM API from Valimail — 2 operation(s) for scim.
  name: Valimail SCIM API
  phrasing_intents:
  - id: getAccountsBySlugScimV2Users
    intent: List users in SCIM format
    question: How do I export all users from my account as SCIM users?
  - id: postAccountsBySlugScimV2Users
    intent: Create a SCIM user
    question: How do I provision a new user into my account using SCIM?
  - id: getAccountsBySlugScimV2UsersById
    intent: Get a SCIM user
    question: How do I look up one user's SCIM profile by ID?
  - id: patchAccountsBySlugScimV2UsersById
    intent: Update a SCIM user's attributes
    question: How do I deactivate a SCIM user with an id in an account?
  phrasing_ops: 4
  slug: valimail-scim-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Senders API from Valimail — 3 operation(s) for senders.
  name: Valimail Senders API
  phrasing_intents:
  - id: getAccountsBySlugDomainsByDomainSenders
    intent: List senders on a domain
    question: Which senders are connected to my domain?
  - id: postAccountsBySlugDomainsByDomainSenders
    intent: Connect a sender to a domain
    question: How do I add a sender to my domain?
  - id: getAccountsBySlugDomainsByDomainSendersBySenderSlug
    intent: Get one sender on a domain
    question: What are the details of a single sender on my domain?
  - id: putAccountsBySlugDomainsByDomainSendersBySenderSlug
    intent: Approve or reject a sender on a domain
    question: How do I approve a sender on my domain?
  - id: getResourceSenders
    intent: List senders available to connect
    question: Which senders can I connect to my domain?
  phrasing_ops: 5
  slug: valimail-senders-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The SSO API from Valimail — 1 operation(s) for sso.
  name: Valimail SSO API
  phrasing_intents:
  - id: getAccountsBySlugAppSso
    intent: Get an account's SSO configuration
    question: What SSO settings does my account have?
  - id: postAccountsBySlugAppSso
    intent: Create an account's SSO configuration
    question: How do I set up SSO for a new account?
  - id: putAccountsBySlugAppSso
    intent: Update an account's SSO configuration
    question: How do I change the SSO settings for an account?
  - id: deleteAccountsBySlugAppSso
    intent: Delete an account's SSO configuration
    question: How do I remove SSO from an account?
  phrasing_ops: 4
  slug: valimail-sso-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The TLS Configuration API from Valimail — 2 operation(s) for tls configuration.
  name: Valimail TLS Configuration API
  phrasing_intents:
  - id: getAccountsBySlugDomainsByDomainSmtpTlsPolicy
    intent: Get a domain's TLS reporting policy
    question: Where are the reporting URIs for TLS failure reports on my domain?
  - id: postAccountsBySlugDomainsByDomainSmtpTlsPolicy
    intent: Create a TLS reporting policy for a domain
    question: How do I start reporting TLS failures for a new domain?
  - id: putAccountsBySlugDomainsByDomainSmtpTlsPolicy
    intent: Update a domain's TLS reporting policy
    question: How do I change the reporting URIs for TLS failure reports on a domain?
  - id: getAccountsBySlugSmtpTlsPolicies
    intent: List all TLS reporting policies for an account
    question: Which domains in my account have TLS reporting policies?
  phrasing_ops: 4
  slug: valimail-tls-configuration-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Users API from Valimail — 4 operation(s) for users.
  name: Valimail Users API
  phrasing_intents:
  - id: getAccountsBySlugUsers
    intent: List users of an account
    question: Which users are linked to my Valimail account?
  - id: postAccountsBySlugUsers
    intent: Invite a new user to an account
    question: How do I add a new person to my account?
  - id: postAccountsBySlugUsersByUserSlugInvitation
    intent: Resend an invitation to a user
    question: How do I send a user a new invitation?
  - id: getAccountsBySlugUsersByUserSlug
    intent: Get an account user
    question: What role and details does a specific user have?
  - id: putAccountsBySlugUsersByUserSlug
    intent: Update an account user
    question: How do I change a user's name or email?
  - id: deleteAccountsBySlugUsersByUserSlug
    intent: Inactivate a user via the v1 path
    question: How do I deactivate a user with the older v1 endpoint?
  - id: deleteAccountsBySlugV2UsersByUserSlug
    intent: Inactivate a user via the v2 path
    question: How do I deactivate a user with the v2 path?
  phrasing_ops: 7
  slug: valimail-users-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Webhooks API from Valimail — 1 operation(s) for webhooks.
  name: Valimail Webhooks API
  phrasing_intents:
  - id: getWebhooksKeys
    intent: Get the public keys for webhook signatures
    question: Where do I get the public keys to verify webhook signatures?
  phrasing_ops: 1
  slug: valimail-webhooks-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Senders Reports API from Valimail — 1 operation(s) for senders reports.
  name: Valimail Senders Reports API
  phrasing_intents:
  - id: getAccountsBySlugReportsSenders
    intent: Get sender reputation reports
    question: How do I get sender reputation reports for my domains?
  phrasing_ops: 1
  slug: valimail-senders-reports-api
- baseURL: https://api.valimail.com
  baseurl_source: declared
  description: The Teams API from Valimail — 2 operation(s) for teams.
  name: Valimail Teams API
  phrasing_intents:
  - id: getAccountsBySlugTeams
    intent: List teams in an account
    question: Which teams are set up in my account?
  - id: postAccountsBySlugTeams
    intent: Create a team in an account
    question: How do I create a new team under an account?
  - id: getAccountsBySlugTeamsByTeamSlug
    intent: Get a team in an account
    question: What are the details of one team in my account?
  - id: putAccountsBySlugTeamsByTeamSlug
    intent: Update a team in an account
    question: How do I rename an existing team?
  phrasing_ops: 4
  slug: valimail-teams-api
artifact_total: 47
asyncapis:
- description: ''
  name: Valimail Webhooks
  slug: valimail-webhooks
collections:
- collection_type: open
  name: Account Management Accounts API
  slug: open-valimail-accounts-api
- collection_type: open
  name: Account Management Accounts Authentication API
  slug: open-valimail-authentication-api
- collection_type: open
  name: Account Management Accounts DKIMs by Domain API
  slug: open-valimail-dkims-by-domain-api
- collection_type: open
  name: Account Management Accounts DKIMs by Sender API
  slug: open-valimail-dkims-by-sender-api
- collection_type: open
  name: Account Management Accounts Domains API
  slug: open-valimail-domains-api
- collection_type: open
  name: Account Management Accounts MTA-STS Policy API
  slug: open-valimail-mta-sts-policy-api
- collection_type: open
  name: Account Management Accounts MTA-STS Policy Reports API
  slug: open-valimail-mta-sts-policy-reports-api
- collection_type: open
  name: Account Management Accounts Netblocks API
  slug: open-valimail-netblocks-api
- collection_type: open
  name: Account Management Accounts Portfolios API
  slug: open-valimail-portfolios-api
- collection_type: open
  name: Account Management Accounts SCIM API
  slug: open-valimail-scim-api
- collection_type: open
  name: Account Management Accounts Senders API
  slug: open-valimail-senders-api
- collection_type: open
  name: Account Management Accounts SSO API
  slug: open-valimail-sso-api
- collection_type: open
  name: Account Management Accounts TLS Configuration API
  slug: open-valimail-tls-configuration-api
- collection_type: open
  name: Account Management Accounts Users API
  slug: open-valimail-users-api
- collection_type: open
  name: Account Management Accounts Webhooks API
  slug: open-valimail-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/valimail/overview
- group: other
  href: https://artifacts.apis.io/valimail/capabilities/valimail-capability-edges.yml
  title: Valimail Business Capability Map
  type: CapabilityMap
  url: capabilities/valimail-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/valimail/overlays/valimail-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valimail-account-overlay.yaml
- group: other
  href: https://artifacts.apis.io/valimail/overlays/valimail-config-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valimail-config-overlay.yaml
- group: other
  href: https://artifacts.apis.io/valimail/overlays/valimail-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valimail-partner-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.valimail.com/
- group: start
  title: ''
  type: Portal
  url: https://app.valimail.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.valimail.com/en/collections/6449843-learn-more-about-our-apis
- group: docs
  title: ''
  type: APIReference
  url: https://api.valimail.com/docs/config.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.valimail.com/en/articles/10580387-requesting-api-access
- group: operate
  title: ''
  type: Support
  url: https://support.valimail.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.valimail.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ValiMail
- group: commercial
  title: ''
  type: Pricing
  url: https://www.valimail.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.valimail.com/auth/users/sign_in
- group: start
  title: ''
  type: SignUp
  url: https://www.valimail.com/try-monitor-free/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.valimail.com/en/collections/12071845-introduction-to-the-valimail-apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.valimail.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.valimail.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.valimail.com
- group: operate
  href: https://artifacts.apis.io/valimail/changelog/valimail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valimail-changelog.yml
- group: design
  href: https://artifacts.apis.io/valimail/lifecycle/valimail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valimail-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/valimail/authentication/valimail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valimail-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://security.valimail.com/
- group: auth
  href: https://artifacts.apis.io/valimail/security/valimail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/valimail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/valimail/security/valimail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/valimail-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.valimail.com/
- group: auth
  href: https://artifacts.apis.io/valimail/security/valimail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valimail-domain-security.yml
- group: design
  href: https://artifacts.apis.io/valimail/conformance/valimail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valimail-conformance.yml
- group: design
  href: https://artifacts.apis.io/valimail/errors/valimail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valimail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valimail/conventions/valimail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/valimail-conventions.yml
- group: start
  href: https://artifacts.apis.io/valimail/sandbox/valimail-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/valimail-sandbox.yml
- group: build
  href: https://artifacts.apis.io/valimail/packages/valimail-packages.yml
  title: ''
  type: Packages
  url: packages/valimail-packages.yml
- group: agent
  href: https://artifacts.apis.io/valimail/mcp/valimail-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/valimail-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valimail/llms/valimail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valimail-llms.txt
- group: commercial
  href: https://artifacts.apis.io/valimail/plans/valimail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valimail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/valimail/rate-limits/valimail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valimail-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/valimail/asyncapi/valimail-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/valimail-webhooks.yml
- group: design
  href: https://artifacts.apis.io/valimail/data-model/valimail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valimail-data-model.yml
- group: agent
  href: https://artifacts.apis.io/valimail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/valimail/agentic-access/valimail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valimail-agentic-access.yml
- group: commercial
  title: ''
  type: APITermsOfUse
  url: https://www.valimail.com/api-terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/valimail/terms/valimail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valimail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valimail/privacy/valimail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valimail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valimail/eligibility/valimail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valimail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/valimail/ai-preferences/valimail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/valimail-ai-preferences.yml
created: '2026-07-17'
description: Valimail is an email authentication platform that automates DMARC enforcement to stop phishing, spoofing, and brand impersonation. Its Monitor, Enforce, Amplify, and Align products give organizations visibility into every service sending on their domains and manage SPF, DKIM, DMARC, BIMI, MTA-STS, and TLS-RPT at scale. Valimail publishes REST APIs — a DMARC Configuration API, a partner Account Management API, and a Reporting Data API — secured with bearer tokens, plus SCIM 2.0 user provisioning and Ed25519-signed webhooks. The platform is FedRAMP LI-SaaS authorized and SOC 2 Type II certified.
finops:
- has_sources: true
  method: derived
  name: Valimail Finops
  primary_unit: ''
  service_category: ''
  slug: valimail-finops
  template: true
image: https://api.valimail.com/images/sites/valimail/favicon_64.png
layout: provider
modified: '2026-08-14'
name: Valimail
nav: Providers
network: true
overview: 'Valimail publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Authentication API, DKIMs by Domain API, and 15 more. Tagged areas include Email Authentication, DMARC, Email Security, SPF, and DKIM.


  The Valimail catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Valimail''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Valimail Plans Pricing
  plan_count: 5
  slug: valimail-plans-pricing
- name: Valimail Price Estimates
  plan_count: 0
  slug: valimail-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: Valimail Rate Limits
  slug: valimail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Valimail API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 13
  slug: valimail-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.56
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 65.7
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 64.7
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/valimail/valimail-2026-08-17T082710.png
security:
- kind: authentication
  name: Valimail Authentication
  slug: valimail-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Valimail Domain Security
  slug: valimail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Valimail Vulnerability Disclosure
  slug: valimail-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Valimail Trust Center
  slug: valimail-trust-center
  summary_line: SOC 2 Type II, SOC 3, FedRAMP LI-SaaS
skill_count: 3
skills:
- name: Roll out hosted MTA-STS and TLS-RPT for a domain
  slug: valimail-mta-sts-tls-rpt-rollout
  url: https://artifacts.apis.io/valimail/skills/valimail-mta-sts-tls-rpt-rollout.md
- name: Onboard a domain and manage its DMARC policy
  slug: valimail-onboard-domain-to-dmarc-enforcement
  url: https://artifacts.apis.io/valimail/skills/valimail-onboard-domain-to-dmarc-enforcement.md
- name: Provision a customer account as a Valimail partner
  slug: valimail-partner-account-provisioning
  url: https://artifacts.apis.io/valimail/skills/valimail-partner-account-provisioning.md
slug: valimail
tags:
- Email Authentication
- DMARC
- Email Security
- SPF
- DKIM
- BIMI
- MTA-STS
- Anti-Phishing
- Deliverability
- Cybersecurity
website: https://www.valimail.com/
---
