---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 2
  name: Axway Agentic Access
  operation_count: 145
  slug: axway-agentic-access
  summary_line: 145 operations · 87 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Axway Amplify Central is the unified API management hub that enables discovery, consumption, and governance of APIs across the enterprise. It provides a central catalog for registering APIs from any g
  name: Axway Amplify Central API
  slug: axway-amplify-central-api
- description: Axway API Gateway is an enterprise-grade API gateway providing security, mediation, and traffic management for APIs deployed on-premises or in hybrid environments. It supports policy-based security wi
  name: Axway API Gateway
  slug: axway-api-gateway
- description: 'Axway API Manager is a web-based management interface layered on top of API Gateway that enables organizations to register, virtualize, secure, and publish APIs to internal and external consumers. It '
  name: Axway API Manager
  slug: axway-api-manager
- description: Axway API Builder is a low-code tool for building and deploying microservices and APIs from data sources and business logic. It provides a visual flow editor to compose API endpoints, connect to datab
  name: Axway API Builder
  slug: axway-api-builder
- description: Axway Amplify Streams provides a real-time event streaming API platform enabling publishers to push data updates to subscribers over Server-Sent Events (SSE) or WebSocket connections. It decouples pro
  name: Axway Amplify Streams
  slug: axway-amplify-streams
- description: Axway Amplify Engage is a centralized API marketplace solution that curates, packages, and monetizes APIs. It provides automated API discovery and threat detection, multi-gateway support via agent-bas
  name: Axway Amplify Engage
  slug: axway-amplify-engage
- description: Axway Amplify AI Gateway is a secure, enterprise-grade AI gateway that governs AI integration, orchestrates intelligence, and accelerates innovation by integrating LLMs, vector databases, and chatbots
  name: Axway Amplify AI Gateway
  slug: axway-amplify-ai-gateway
- description: Axway Amplify Fusion integrates applications, data, APIs, and AI systems into unified workflows across hybrid environments. It unifies APIs, file transfers, and B2B integrations with no-code and low-c
  name: Axway Amplify Fusion
  slug: axway-amplify-fusion
- description: Axway Flow Manager is a managed file transfer and B2B integration orchestration solution that automates business flows involving file exchange with trading partners. It provides visibility, governance
  name: Axway Flow Manager
  slug: axway-flow-manager
- description: Axway SecureTransport is a managed file transfer gateway for receiving and exchanging business data securely. It supports high-volume, mission-critical file transfers across cloud, on-premises, and hy
  name: Axway SecureTransport
  slug: axway-securetransport
- description: Axway Transfer CFT enables decentralized file transfers across cloud, on-premises, and data pipelines. It provides reliable, automated file exchange for enterprise integration scenarios requiring dist
  name: Axway Transfer CFT
  slug: axway-transfer-cft
- description: Axway B2Bi is a B2B and EDI integration solution for automating partner data exchange. It supports EDI, AS2, and other B2B protocols for trading partner onboarding, document transformation, and compli
  name: Axway B2Bi
  slug: axway-b2bi
- description: Axway Open Banking provides prebuilt APIs for regulatory compliance and ecosystem engagement, supporting PSD2 and open banking standards. It enables financial institutions to expose and manage banking
  name: Axway Open Banking
  slug: axway-open-banking
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The aca API from Axway — 2 operation(s) for aca.
  name: Axway Aca API
  phrasing_intents:
  - id: aca_setMetadata
    intent: Set metadata on a crash record
    question: How do I attach a custom metadata field to a crash report?
  - id: aca_findOne
    intent: Get a crash record
    question: How do I look up one crash report by its ID?
  phrasing_ops: 2
  slug: axway-aca-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The activity API from Axway — 2 operation(s) for activity.
  name: Axway Activity API
  phrasing_intents:
  - id: activity_findEvents
    intent: List known activity event names
    question: Which activity event names are known?
  - id: activity_find
    intent: Search user activity events
    question: What has a user done in the platform recently?
  phrasing_ops: 2
  slug: axway-activity-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The analytics API from Axway — 6 operation(s) for analytics.
  name: Axway Analytics API
  phrasing_intents:
  - id: analytics_query
    intent: Run a Lexus analytics query
    question: How do I run a Lexus query against my organization's analytics?
  - id: analytics_error
    intent: Report an error to analytics
    question: How do I report a runtime error to platform analytics?
  - id: analytics_customCreate
    intent: Save a custom analytics query
    question: How do I save a custom query for an organization-wide analytics dashboard?
  - id: analytics_customFind
    intent: List custom analytics queries
    question: What custom queries have I saved for my organization?
  - id: analytics_customRemove
    intent: Delete a custom analytics query
    question: How do I delete a custom query I saved on my organization?
  - id: analytics_customUpdate
    intent: Update a custom analytics query
    question: How do I change the filters on a custom query?
  - id: analytics_customFindOne
    intent: Get one custom analytics query
    question: How do I view the filters and field of one custom query?
  phrasing_ops: 7
  slug: axway-analytics-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The app API from Axway — 2 operation(s) for app.
  name: Axway App API
  phrasing_intents:
  - id: app_create
    intent: Register a new application
    question: How do I register a new application on the platform?
  - id: app_find
    intent: List my applications
    question: Which applications have I registered on the platform?
  - id: app_findOne
    intent: Get one application
    question: What are the details of a single application I registered?
  - id: app_remove
    intent: Delete an application
    question: How do I delete an app from the platform?
  - id: app_update
    intent: Rename an application
    question: How do I rename an application I already registered?
  phrasing_ops: 5
  slug: axway-app-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The auth API from Axway — 26 operation(s) for auth.
  name: Axway Auth API
  phrasing_intents:
  - id: auth_validatePassword
    intent: Validate a user's password
    question: How do I check that a password is valid for the signed-in user?
  - id: auth_acceptTerms
    intent: Accept the Terms & Conditions
    question: How do I accept the Terms & Conditions after logging in?
  - id: auth_sessionSwitchOrg
    intent: Switch the signed-in organization
    question: How do I switch my session to a different organization I can access?
  - id: auth_signup
    intent: Sign up an organization and admin user
    question: How do I sign up a new organization with an administrator?
  - id: auth_findPasswordPolicy
    intent: Get the effective password policy
    question: What are the password requirements for my user or provider?
  - id: auth_onboarding
    intent: Capture onboarding data
    question: How do I capture onboarding data before a session is created?
  - id: auth_mfaVerify
    intent: Verify an MFA authorization code
    question: How do I verify a one-time code from my authenticator app?
  - id: auth_mfaSend
    intent: Send an MFA authorization code
    question: How do I send a one-time code to a user's authenticator app?
  phrasing_ops: 28
  slug: axway-auth-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The client API from Axway — 3 operation(s) for client.
  name: Axway Client API
  phrasing_intents:
  - id: client_create
    intent: Register a service account
    question: How do I register a new service account for my organization?
  - id: client_find
    intent: List service accounts
    question: Which service accounts exist in my organization?
  - id: client_download
    intent: Download a service account as JSON
    question: Can I export a service account as a JSON file?
  - id: client_findOne
    intent: Get a service account
    question: What roles and teams does a specific service account have?
  - id: client_remove
    intent: Delete a service account
    question: Is deleting a service account permanent?
  - id: client_update
    intent: Update a service account
    question: How do I rotate the secret of an existing service account?
  phrasing_ops: 6
  slug: axway-client-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The domain API from Axway — 8 operation(s) for domain.
  name: Axway Domain API
  phrasing_intents:
  - id: org_domainAssociate
    intent: Send a domain association verification email
    question: How do I verify an identity provider owns a domain for my organization?
  - id: org_domainAssociateSubdomain
    intent: Associate a subdomain with its parent's IdP
    question: How do I add a subdomain so users can sign in with the parent domain's identity provider?
  - id: org_domainEnable
    intent: Enable an IdP for a domain
    question: How do I require everyone on a specific domain to sign in with an identity provider?
  - id: org_domainDissociate
    intent: Remove a domain from its identity provider
    question: How do I disconnect a domain from its identity provider?
  - id: org_domainConsolidate
    intent: Add unaffiliated users of a domain to an organization
    question: How do I bring every user on a domain into my organization?
  - id: org_domainConfirm
    intent: Confirm domain ownership via DNS TXT record
    question: How do I confirm my organization owns a domain by checking its DNS TXT record?
  - id: org_domainRemove
    intent: Remove a domain association from an organization
    question: How do I remove a domain from my organization's IdP associations?
  - id: org_domainAssociateConfirm
    intent: Confirm a domain IdP association
    question: How do I confirm an email domain is associated with an identity provider?
  phrasing_ops: 10
  slug: axway-domain-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The entitlement API from Axway — 1 operation(s) for entitlement.
  name: Axway Entitlement API
  phrasing_intents:
  - id: entitlement_find
    intent: Get entitlement definitions
    question: What entitlement definitions are available for my account?
  phrasing_ops: 1
  slug: axway-entitlement-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The env API from Axway — 2 operation(s) for env.
  name: Axway Env API
  phrasing_intents:
  - id: env_create
    intent: Create an environment
    question: How do I create a new environment for my applications?
  - id: env_find
    intent: List environments
    question: What environments exist in my organization?
  - id: env_findOne
    intent: Get an environment
    question: What governance and URL does a specific environment have?
  - id: env_remove
    intent: Delete an environment
    question: How do I delete an environment I no longer use?
  - id: env_update
    intent: Update an environment
    question: How do I change the URL of an existing environment?
  phrasing_ops: 5
  slug: axway-env-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The export API from Axway — 3 operation(s) for export.
  name: Axway Export API
  phrasing_intents:
  - id: export_create
    intent: Export data for an organization
    question: How do I export all the activity data for an organization?
  - id: export_findAll
    intent: List my data exports
    question: Which data exports have I created?
  - id: export_download
    intent: Get a download link for an export
    question: Where do I download a data export I requested?
  - id: export_remove
    intent: Delete a data export
    question: Can I delete an old data export?
  phrasing_ops: 4
  slug: axway-export-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The idp API from Axway — 10 operation(s) for idp.
  name: Axway Idp API
  phrasing_intents:
  - id: provider_idpCreateSAML
    intent: Create a SAML identity provider for consumer orgs
    question: How do I set up SAML single sign-on for my marketplace's consumer organizations?
  - id: provider_idpCreateOIDC
    intent: Create an OIDC identity provider for consumer orgs
    question: How do I federate my marketplace's consumer organizations with an OpenID Connect identity provider?
  - id: provider_idpFind
    intent: Get the consumer identity provider configuration
    question: What SAML or OIDC identity provider is configured for my marketplace's consumer organizations?
  - id: provider_idpRemove
    intent: Remove the consumer identity provider
    question: How do I remove the SAML or OIDC identity provider from my marketplace's consumer organizations?
  - id: provider_idpUpdate
    intent: Update the consumer identity provider
    question: How do I change the SSO URL of my existing consumer identity provider?
  - id: org_idpCreateSAML
    intent: Configure a SAML identity provider
    question: How do I set up a SAML IdP for my organization?
  - id: org_idpCreateOIDC
    intent: Configure an OIDC identity provider
    question: How do I connect an OIDC IdP to my organization?
  - id: org_idpReloadKeys
    intent: Reload SAML validating certificates
    question: How do I refresh the SAML IdP certificates from the descriptor URL?
  phrasing_ops: 15
  slug: axway-idp-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The org API from Axway — 6 operation(s) for org.
  name: Axway Org API
  phrasing_intents:
  - id: org_findEnvs
    intent: List environments in my organization
    question: Which environments are available to me in my organization?
  - id: org_userPrimary
    intent: Set a user as the organization's primary contact
    question: How do I make a user the primary contact for my organization?
  - id: org_userFindOne
    intent: Get one user in my organization
    question: How do I look up a single user in my organization?
  - id: org_userRemove
    intent: Remove a user from my organization
    question: How do I remove a user from my organization?
  - id: org_userUpdate
    intent: Change a user's roles or identity provider
    question: Can I change a user's roles or identity provider in my organization?
  - id: org_userCreate
    intent: Add a user to my organization
    question: How do I add a new user to my organization?
  - id: org_userFind
    intent: Find users in my organization
    question: How do I find users in my organization by email or role?
  - id: org_stats
    intent: Get usage stats for my organization
    question: How much usage has my organization consumed?
  phrasing_ops: 11
  slug: axway-org-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The provider API from Axway — 13 operation(s) for provider.
  name: Axway Provider API
  phrasing_intents:
  - id: provider_create
    intent: Create a provider marketplace
    question: How do I create a provider marketplace for my organization?
  - id: provider_find
    intent: List provider marketplaces
    question: Which provider marketplaces exist in my organization?
  - id: provider_findOnboarding
    intent: Get a provider marketplace's onboarding settings
    question: What onboarding settings does my provider marketplace use?
  - id: provider_oauthConfirm
    intent: Finish an OAuth signup confirmation
    question: How do I confirm a user's signup through the OAuth 2.0 flow?
  - id: provider_oauthCallback
    intent: Complete an OAuth callback
    question: What completes an OAuth 2.0 authorization flow once I have the auth code?
  - id: provider_oauthAuthorize
    intent: Start an OAuth 2.0 authorization
    question: How do I start an OAuth 2.0 login for a consumer organization?
  - id: provider_idpCreateSAML
    intent: Configure a SAML IdP for consumers
    question: How do I let consumer organizations log in with their own SAML identity provider?
  - id: provider_idpCreateOIDC
    intent: Register an OIDC identity provider
    question: How do I add an external OIDC identity provider to Amplify?
  phrasing_ops: 19
  slug: axway-provider-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The role API from Axway — 2 operation(s) for role.
  name: Axway Role API
  phrasing_intents:
  - id: role_find
    intent: List roles in an organization
    question: Which roles are defined in my organization?
  - id: role_findOne
    intent: Get a role
    question: What does a specific role include?
  phrasing_ops: 2
  slug: axway-role-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The session API from Axway — 3 operation(s) for session.
  name: Axway Session API
  phrasing_intents:
  - id: session_query
    intent: Find sessions by criteria
    question: How do I find sessions created by a user within a date range?
  - id: session_find
    intent: Get the active session
    question: What is my current active session?
  - id: session_remove
    intent: Delete a session
    question: How do I end a session I no longer need?
  phrasing_ops: 3
  slug: axway-session-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The subscription API from Axway — 2 operation(s) for subscription.
  name: Axway Subscription API
  phrasing_intents:
  - id: org_findOneSubscription
    intent: Get one subscription
    question: How do I look up a single subscription for my organization?
  - id: org_findSubscriptions
    intent: List an organization's subscriptions
    question: Which subscriptions does my organization have?
  phrasing_ops: 2
  slug: axway-subscription-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The team API from Axway — 4 operation(s) for team.
  name: Axway Team API
  phrasing_intents:
  - id: team_create
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: team_find
    intent: List teams I can access
    question: Which teams can I see in my organization?
  - id: team_userAdd
    intent: Add a user to a team
    question: How do I add a new person to a team?
  - id: team_userRemove
    intent: Remove a user from a team
    question: How do I remove someone from a team?
  - id: team_userUpdateRole
    intent: Change a team member's role
    question: How do I promote a member to admin on a team?
  - id: team_userFind
    intent: List members of a team
    question: Who are the members of a particular team?
  - id: team_findOne
    intent: Get a team
    question: What are the details of one team?
  - id: team_remove
    intent: Delete a team
    question: How do I delete a team I no longer need?
  phrasing_ops: 9
  slug: axway-team-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The telemetry API from Axway — 1 operation(s) for telemetry.
  name: Axway Telemetry API
  phrasing_intents:
  - id: analytics_create
    intent: Send analytics events
    question: How do I send analytics events to Amplify?
  phrasing_ops: 1
  slug: axway-telemetry-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The usage API from Axway — 4 operation(s) for usage.
  name: Axway Usage API
  phrasing_intents:
  - id: usage_uploadAutomatic
    intent: Upload an automatic usage report
    question: How do I upload an automatic usage report for my organization?
  - id: usage_find
    intent: List usage reports
    question: Which usage reports have been received for my organization?
  - id: usage_upload
    intent: Upload a usage report
    question: How do I upload a usage report for my organization?
  - id: usage_download
    intent: Download a usage report
    question: How do I download a usage report for my organization?
  - id: org_findUsage
    intent: Get an organization's usage
    question: How much has my organization used this month?
  phrasing_ops: 5
  slug: axway-usage-api
- baseURL: https://platform.axway.com/api/v1
  baseurl_source: declared
  description: The user API from Axway — 7 operation(s) for user.
  name: Axway User API
  phrasing_intents:
  - id: user_updatePref
    intent: Save a user preference
    question: How do I save a preference setting on my user record?
  - id: user_findOrgs
    intent: List organizations a user belongs to
    question: Which organizations does the signed-in user belong to?
  - id: user_updateCredentials
    intent: Set a password for tooling access
    question: How do I set a password for a user who is provisioned externally?
  - id: user_update
    intent: Update a user's profile
    question: How do I change a user's timezone or preferred language?
  - id: user_findDomain
    intent: Find users on a domain not in the org
    question: Which users on a given domain are not members of my organization?
  - id: user_findAttribute
    intent: Get an IDP mapped attribute for a user
    question: What value does an identity provider mapped attribute have for a user?
  - id: user_findOne
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  - id: user_remove
    intent: Remove a user and their data
    question: How do I permanently remove a user and their data from the platform?
  phrasing_ops: 8
  slug: axway-user-api
artifact_total: 929
collections:
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca API
  slug: postman-axway-aca-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca activity API
  slug: postman-axway-activity-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca analytics API
  slug: postman-axway-analytics-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca app API
  slug: postman-axway-app-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca auth API
  slug: postman-axway-auth-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca client API
  slug: postman-axway-client-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca domain API
  slug: postman-axway-domain-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca entitlement API
  slug: postman-axway-entitlement-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca env API
  slug: postman-axway-env-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca export API
  slug: postman-axway-export-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca idp API
  slug: postman-axway-idp-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca org API
  slug: postman-axway-org-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca provider API
  slug: postman-axway-provider-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca role API
  slug: postman-axway-role-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca session API
  slug: postman-axway-session-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca subscription API
  slug: postman-axway-subscription-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca team API
  slug: postman-axway-team-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca telemetry API
  slug: postman-axway-telemetry-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca usage API
  slug: postman-axway-usage-api
- collection_type: postman
  name: Amplify Platform API v1.0.0 aca user API
  slug: postman-axway-user-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca API
  slug: open-axway-aca-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca activity API
  slug: open-axway-activity-api
- collection_type: open
  name: Amplify Platform API v1.0.0
  slug: open-axway-amplify-platform-openapi-original
- collection_type: open
  name: Amplify Platform API v1.0.0 aca analytics API
  slug: open-axway-analytics-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca app API
  slug: open-axway-app-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca auth API
  slug: open-axway-auth-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca client API
  slug: open-axway-client-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca domain API
  slug: open-axway-domain-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca entitlement API
  slug: open-axway-entitlement-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca env API
  slug: open-axway-env-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca export API
  slug: open-axway-export-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca idp API
  slug: open-axway-idp-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca org API
  slug: open-axway-org-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca provider API
  slug: open-axway-provider-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca role API
  slug: open-axway-role-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca session API
  slug: open-axway-session-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca subscription API
  slug: open-axway-subscription-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca team API
  slug: open-axway-team-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca telemetry API
  slug: open-axway-telemetry-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca usage API
  slug: open-axway-usage-api
- collection_type: open
  name: Amplify Platform API v1.0.0 aca user API
  slug: open-axway-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/axway/finops/axway-finops.yml
  title: ''
  type: FinOps
  url: finops/axway-finops.yml
- group: operate
  href: https://artifacts.apis.io/axway/rate-limits/axway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axway/plans/axway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axway-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axway/rules/axway-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/axway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/axway/rules/axway-rules.yml
  title: ''
  type: Spectral
  url: rules/axway-rules.yml
- group: design
  href: https://artifacts.apis.io/axway/rules/axway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/axway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/axway/json-ld/axway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axway-context.jsonld
- group: design
  href: https://artifacts.apis.io/axway/json-ld/axway-amplify-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axway-amplify-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/axway/vocabulary/axway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axway-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/axway/data-model/axway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axway-data-model.yml
- group: operate
  href: https://artifacts.apis.io/axway/changelog/axway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/axway-changelog.yml
- group: design
  href: https://artifacts.apis.io/axway/errors/axway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axway/conformance/axway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axway/well-known/axway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axway-well-known.yml
- group: other
  href: https://artifacts.apis.io/axway/hosts/axway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axway-hosts.yml
- group: other
  href: https://artifacts.apis.io/axway/vendors/axway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axway-vendors.yml
- group: build
  href: https://artifacts.apis.io/axway/packages/axway-packages.yml
  title: ''
  type: Packages
  url: packages/axway-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://platform.axway.com/signup/?referrerUri=
- group: company
  title: ''
  type: Newsroom
  url: https://www.axway.com/en/newsroom
- group: auth
  title: ''
  type: Compliance
  url: https://www.axway.com/en/gdpr
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/axway/overview
- group: agent
  href: https://artifacts.apis.io/axway/agentic-access/axway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/axway/security/axway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/axway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/axway/security/axway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/axway/authentication/axway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axway-authentication.yml
- group: auth
  href: https://artifacts.apis.io/axway/scopes/axway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/axway-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.axway.com/
- group: company
  title: ''
  type: Website
  url: https://www.axway.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.axway.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.axway.com/
- group: start
  title: ''
  type: Console
  url: https://platform.axway.com/
- group: operate
  title: ''
  type: Support
  url: https://support.axway.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.axway.com/
- group: operate
  title: ''
  type: Community
  url: https://community.axway.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Axway
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AxwaySoftware
- group: other
  title: ''
  type: X
  url: https://x.com/Axway
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/axway
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.axway.com/bundle/axway-open-docs/page/docs/apigw_releasenotes/index.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.axway.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.axway.com/
- group: other
  title: ''
  type: Resources
  url: https://resources.axway.com/
- group: build
  title: Swagger Tools (Node.js)
  type: SDKs
  url: https://www.npmjs.com/package/@axway/swagger-tools
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/axway/refs/heads/main/rules/axway-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/axway/refs/heads/main/vocabulary/axway-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.axway.com/en/partners
- group: other
  href: https://artifacts.apis.io/axway/capabilities/axway-capability-edges.yml
  title: Axway Business Capability Map
  type: CapabilityMap
  url: capabilities/axway-capability-edges.yml
- group: build
  title: API Builder Examples
  type: CodeExamples
  url: https://github.com/Axway/api-builder-examples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.axway.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axway.com/en/legal/privacy-statement
- group: other
  href: https://artifacts.apis.io/axway/compliance/axway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/axway-compliance.yml
created: '2026-03-16'
description: Axway provides API management, integration, and security solutions enabling organizations to connect, secure, and manage APIs across hybrid IT environments. Axway offers the Amplify platform for API management and a range of integration and security products for enterprises.
examples:
- key_count: 6
  name: Amplify Platform Activation Example
  slug: amplify-platform-activation-example
- key_count: 2
  name: Amplify Platform Api_Central.Provision Example
  slug: amplify-platform-api_central.provision-example
- key_count: 5
  name: Amplify Platform Api_Central.Provisioned Example
  slug: amplify-platform-api_central.provisioned-example
- key_count: 3
  name: Amplify Platform Apic.Ucs.Catalogitem.Create Example
  slug: amplify-platform-apic.ucs.catalogitem.create-example
- key_count: 2
  name: Amplify Platform Apic.Ucs.Subscription.Create Example
  slug: amplify-platform-apic.ucs.subscription.create-example
- key_count: 1
  name: Amplify Platform Apicentral._._ Example
  slug: amplify-platform-apicentral._._-example
- key_count: 1
  name: Amplify Platform Apicentral._._.Update Example
  slug: amplify-platform-apicentral._._.update-example
- key_count: 4
  name: Amplify Platform Apicentral.Agent.Create Example
  slug: amplify-platform-apicentral.agent.create-example
- key_count: 5
  name: Amplify Platform Apicentral.Agent.Start Example
  slug: amplify-platform-apicentral.agent.start-example
- key_count: 3
  name: Amplify Platform Apicentral.Apiservice.Create Example
  slug: amplify-platform-apicentral.apiservice.create-example
- key_count: 2
  name: Amplify Platform Apicentral.Asset.Create Example
  slug: amplify-platform-apicentral.asset.create-example
- key_count: 11
  name: Amplify Platform Apicentral.Credential.Expire Example
  slug: amplify-platform-apicentral.credential.expire-example
- key_count: 6
  name: Amplify Platform Apicentral.Documentresource.Create Example
  slug: amplify-platform-apicentral.documentresource.create-example
- key_count: 4
  name: Amplify Platform Apicentral.Env.Create Example
  slug: amplify-platform-apicentral.env.create-example
- key_count: 3
  name: Amplify Platform Apicentral.Publisheddocumentresource.Create Example
  slug: amplify-platform-apicentral.publisheddocumentresource.create-example
- key_count: 3
  name: Amplify Platform Apicentral.Publishedproduct.Create Example
  slug: amplify-platform-apicentral.publishedproduct.create-example
- key_count: 2
  name: Amplify Platform Apicentral.Subscription.Create Example
  slug: amplify-platform-apicentral.subscription.create-example
- key_count: 12
  name: Amplify Platform Application Example
  slug: amplify-platform-application-example
- key_count: 8
  name: Amplify Platform Client Example
  slug: amplify-platform-client-example
- key_count: 5
  name: Amplify Platform Com.Appcelerator.Platform.Org.User.Create Example
  slug: amplify-platform-com.appcelerator.platform.org.user.create-example
- key_count: 9
  name: Amplify Platform Consumer Example
  slug: amplify-platform-consumer-example
- key_count: 23
  name: Amplify Platform Custom Query Example
  slug: amplify-platform-custom-query-example
- key_count: 10
  name: Amplify Platform Data Export Example
  slug: amplify-platform-data-export-example
- key_count: 3
  name: Amplify Platform Default Fields Example
  slug: amplify-platform-default-fields-example
- key_count: 4
  name: Amplify Platform Domain Example
  slug: amplify-platform-domain-example
- key_count: 3
  name: Amplify Platform Entitlement Example
  slug: amplify-platform-entitlement-example
- key_count: 150
  name: Amplify Platform Entitlements Example
  slug: amplify-platform-entitlements-example
- key_count: 9
  name: Amplify Platform Environment Example
  slug: amplify-platform-environment-example
- key_count: 3
  name: Amplify Platform Event Data Action Client Example
  slug: amplify-platform-event-data-action-client-example
- key_count: 1
  name: Amplify Platform Event Data Action User Example
  slug: amplify-platform-event-data-action-user-example
- key_count: 5
  name: Amplify Platform Event Data Central Example
  slug: amplify-platform-event-data-central-example
- key_count: 3
  name: Amplify Platform Event Data Client Example
  slug: amplify-platform-event-data-client-example
- key_count: 5
  name: Amplify Platform Event Data Org Example
  slug: amplify-platform-event-data-org-example
- key_count: 2
  name: Amplify Platform Event Data User Example
  slug: amplify-platform-event-data-user-example
- key_count: 5
  name: Amplify Platform Event Example
  slug: amplify-platform-event-example
- key_count: 7
  name: Amplify Platform Identity Provider Example
  slug: amplify-platform-identity-provider-example
- key_count: 2
  name: Amplify Platform Marketplace.Ai.Disable Example
  slug: amplify-platform-marketplace.ai.disable-example
- key_count: 4
  name: Amplify Platform Marketplace.Ai.Enable Example
  slug: amplify-platform-marketplace.ai.enable-example
- key_count: 3
  name: Amplify Platform Marketplace.Appearance.Update Example
  slug: amplify-platform-marketplace.appearance.update-example
- key_count: 2
  name: Amplify Platform Marketplace.Billing.Disable Example
  slug: amplify-platform-marketplace.billing.disable-example
- key_count: 4
  name: Amplify Platform Marketplace.Billing.Enable Example
  slug: amplify-platform-marketplace.billing.enable-example
- key_count: 5
  name: Amplify Platform Marketplace.Consumer.Approve Example
  slug: amplify-platform-marketplace.consumer.approve-example
- key_count: 6
  name: Amplify Platform Marketplace.Consumer.Signup Example
  slug: amplify-platform-marketplace.consumer.signup-example
- key_count: 23
  name: Amplify Platform Marketplace.Create Example
  slug: amplify-platform-marketplace.create-example
- key_count: 3
  name: Amplify Platform Marketplace.Idp.Create Example
  slug: amplify-platform-marketplace.idp.create-example
- key_count: 1
  name: Amplify Platform Marketplace.Idp.Update Example
  slug: amplify-platform-marketplace.idp.update-example
- key_count: 6
  name: Amplify Platform Marketplace.Lang.Update Example
  slug: amplify-platform-marketplace.lang.update-example
- key_count: 2
  name: Amplify Platform Marketplace.Onboarding.Disable Example
  slug: amplify-platform-marketplace.onboarding.disable-example
- key_count: 3
  name: Amplify Platform Marketplace.Onboarding.Enable Example
  slug: amplify-platform-marketplace.onboarding.enable-example
- key_count: 2
  name: Amplify Platform Marketplace.Publisheddocumentresource.Add Example
  slug: amplify-platform-marketplace.publisheddocumentresource.add-example
- key_count: 2
  name: Amplify Platform Marketplace.Publisheddocumentresource.Remove Example
  slug: amplify-platform-marketplace.publisheddocumentresource.remove-example
- key_count: 4
  name: Amplify Platform Marketplace.Remove Example
  slug: amplify-platform-marketplace.remove-example
- key_count: 24
  name: Amplify Platform Marketplace.Settings.Update Example
  slug: amplify-platform-marketplace.settings.update-example
- key_count: 3
  name: Amplify Platform Marketplace.User.Remove Example
  slug: amplify-platform-marketplace.user.remove-example
- key_count: 25
  name: Amplify Platform Org Example
  slug: amplify-platform-org-example
- key_count: 9
  name: Amplify Platform Password Policy Example
  slug: amplify-platform-password-policy-example
- key_count: 2
  name: Amplify Platform Platform.Activation.Access Example
  slug: amplify-platform-platform.activation.access-example
- key_count: 1
  name: Amplify Platform Platform.Activation.Complete Example
  slug: amplify-platform-platform.activation.complete-example
- key_count: 1
  name: Amplify Platform Platform.Activation.Send Example
  slug: amplify-platform-platform.activation.send-example
- key_count: 1
  name: Amplify Platform Platform.App.Create Example
  slug: amplify-platform-platform.app.create-example
- key_count: 2
  name: Amplify Platform Platform.App.Remove Example
  slug: amplify-platform-platform.app.remove-example
- key_count: 2
  name: Amplify Platform Platform.App.Update Example
  slug: amplify-platform-platform.app.update-example
- key_count: 1
  name: Amplify Platform Platform.Client.Create Example
  slug: amplify-platform-platform.client.create-example
- key_count: 1
  name: Amplify Platform Platform.Client.Update Example
  slug: amplify-platform-platform.client.update-example
- key_count: 2
  name: Amplify Platform Platform.Documentresource.Add Example
  slug: amplify-platform-platform.documentresource.add-example
- key_count: 2
  name: Amplify Platform Platform.Documentresource.Remove Example
  slug: amplify-platform-platform.documentresource.remove-example
- key_count: 4
  name: Amplify Platform Platform.Env.Create Example
  slug: amplify-platform-platform.env.create-example
- key_count: 1
  name: Amplify Platform Platform.Env.Update Example
  slug: amplify-platform-platform.env.update-example
- key_count: 2
  name: Amplify Platform Platform.Login Example
  slug: amplify-platform-platform.login-example
- key_count: 2
  name: Amplify Platform Platform.Login.Failed Example
  slug: amplify-platform-platform.login.failed-example
- key_count: 2
  name: Amplify Platform Platform.Logout Example
  slug: amplify-platform-platform.logout-example
- key_count: 1
  name: Amplify Platform Platform.Org.Branding.Update Example
  slug: amplify-platform-platform.org.branding.update-example
- key_count: 2
  name: Amplify Platform Platform.Org.Create Example
  slug: amplify-platform-platform.org.create-example
- key_count: 2
  name: Amplify Platform Platform.Org.Delete Example
  slug: amplify-platform-platform.org.delete-example
- key_count: 2
  name: Amplify Platform Platform.Org.Idp.Create Example
  slug: amplify-platform-platform.org.idp.create-example
- key_count: 3
  name: Amplify Platform Platform.Org.Idp.Domain.Associate Example
  slug: amplify-platform-platform.org.idp.domain.associate-example
- key_count: 2
  name: Amplify Platform Platform.Org.Idp.Domain.Create Example
  slug: amplify-platform-platform.org.idp.domain.create-example
- key_count: 1
  name: Amplify Platform Platform.Org.Idp.Update Example
  slug: amplify-platform-platform.org.idp.update-example
- key_count: 3
  name: Amplify Platform Platform.Org.Security.Update Example
  slug: amplify-platform-platform.org.security.update-example
- key_count: 3
  name: Amplify Platform Platform.Org.Update Example
  slug: amplify-platform-platform.org.update-example
- key_count: 2
  name: Amplify Platform Platform.Org.User.Idp.Update Example
  slug: amplify-platform-platform.org.user.idp.update-example
- key_count: 1
  name: Amplify Platform Platform.Org.User.Primary Example
  slug: amplify-platform-platform.org.user.primary-example
- key_count: 1
  name: Amplify Platform Platform.Org.User.Resent Example
  slug: amplify-platform-platform.org.user.resent-example
- key_count: 5
  name: Amplify Platform Platform.Org.User.Role.Update Example
  slug: amplify-platform-platform.org.user.role.update-example
- key_count: 5
  name: Amplify Platform Platform.Session.Create Example
  slug: amplify-platform-platform.session.create-example
- key_count: 2
  name: Amplify Platform Platform.Subscription.Create Example
  slug: amplify-platform-platform.subscription.create-example
- key_count: 2
  name: Amplify Platform Platform.Subscription.Delete Example
  slug: amplify-platform-platform.subscription.delete-example
- key_count: 2
  name: Amplify Platform Platform.Subscription.Expired Example
  slug: amplify-platform-platform.subscription.expired-example
- key_count: 3
  name: Amplify Platform Platform.Subscription.Update Example
  slug: amplify-platform-platform.subscription.update-example
- key_count: 4
  name: Amplify Platform Platform.Team.App.Add Example
  slug: amplify-platform-platform.team.app.add-example
- key_count: 4
  name: Amplify Platform Platform.Team.App.Remove Example
  slug: amplify-platform-platform.team.app.remove-example
- key_count: 1
  name: Amplify Platform Platform.Team.Create Example
  slug: amplify-platform-platform.team.create-example
- key_count: 1
  name: Amplify Platform Platform.Team.Default Example
  slug: amplify-platform-platform.team.default-example
- key_count: 2
  name: Amplify Platform Platform.Team.Remove Example
  slug: amplify-platform-platform.team.remove-example
- key_count: 2
  name: Amplify Platform Platform.Team.Update Example
  slug: amplify-platform-platform.team.update-example
- key_count: 3
  name: Amplify Platform Platform.Team.User.Add Example
  slug: amplify-platform-platform.team.user.add-example
- key_count: 2
  name: Amplify Platform Platform.Team.User.Remove Example
  slug: amplify-platform-platform.team.user.remove-example
- key_count: 3
  name: Amplify Platform Platform.Team.User.Role.Update Example
  slug: amplify-platform-platform.team.user.role.update-example
- key_count: 10
  name: Amplify Platform Platform.Usage.Report Example
  slug: amplify-platform-platform.usage.report-example
- key_count: 1
  name: Amplify Platform Platform.User.Password.Change Example
  slug: amplify-platform-platform.user.password.change-example
- key_count: 1
  name: Amplify Platform Platform.User.Remove Example
  slug: amplify-platform-platform.user.remove-example
- key_count: 2
  name: Amplify Platform Platform.User.Social.Enable Example
  slug: amplify-platform-platform.user.social.enable-example
- key_count: 1
  name: Amplify Platform Platform.User.Update Example
  slug: amplify-platform-platform.user.update-example
- key_count: 40
  name: Amplify Platform Provider Example
  slug: amplify-platform-provider-example
- key_count: 6
  name: Amplify Platform Response Metadata Example
  slug: amplify-platform-response-metadata-example
- key_count: 16
  name: Amplify Platform Role Example
  slug: amplify-platform-role-example
- key_count: 25
  name: Amplify Platform Session Info Example
  slug: amplify-platform-session-info-example
- key_count: 11
  name: Amplify Platform Subscription Example
  slug: amplify-platform-subscription-example
- key_count: 10
  name: Amplify Platform Team Example
  slug: amplify-platform-team-example
- key_count: 13
  name: Amplify Platform Usage Entry Example
  slug: amplify-platform-usage-entry-example
- key_count: 9
  name: Amplify Platform User Device Example
  slug: amplify-platform-user-device-example
- key_count: 32
  name: Amplify Platform User Example
  slug: amplify-platform-user-example
- key_count: 6
  name: Axway Aca Findone Example
  slug: axway-aca-findone-example
- key_count: 6
  name: Axway Aca Setmetadata Example
  slug: axway-aca-setmetadata-example
- key_count: 6
  name: Axway Activity Find Example
  slug: axway-activity-find-example
- key_count: 6
  name: Axway Activity Findevents Example
  slug: axway-activity-findevents-example
- key_count: 6
  name: Axway Analytics Create Example
  slug: axway-analytics-create-example
- key_count: 6
  name: Axway Analytics Customcreate Example
  slug: axway-analytics-customcreate-example
- key_count: 6
  name: Axway Analytics Customfind Example
  slug: axway-analytics-customfind-example
- key_count: 6
  name: Axway Analytics Customfindone Example
  slug: axway-analytics-customfindone-example
- key_count: 6
  name: Axway Analytics Customremove Example
  slug: axway-analytics-customremove-example
- key_count: 6
  name: Axway Analytics Customupdate Example
  slug: axway-analytics-customupdate-example
- key_count: 6
  name: Axway Analytics Error Example
  slug: axway-analytics-error-example
- key_count: 6
  name: Axway Analytics Query Example
  slug: axway-analytics-query-example
- key_count: 6
  name: Axway App Create Example
  slug: axway-app-create-example
- key_count: 6
  name: Axway App Find Example
  slug: axway-app-find-example
- key_count: 6
  name: Axway App Findone Example
  slug: axway-app-findone-example
- key_count: 6
  name: Axway App Remove Example
  slug: axway-app-remove-example
- key_count: 6
  name: Axway App Update Example
  slug: axway-app-update-example
- key_count: 6
  name: Axway Auth Acceptterms Example
  slug: axway-auth-acceptterms-example
- key_count: 6
  name: Axway Auth Activationconfirm Example
  slug: axway-auth-activationconfirm-example
- key_count: 6
  name: Axway Auth Activationfind Example
  slug: axway-auth-activationfind-example
- key_count: 6
  name: Axway Auth Activationforgot Example
  slug: axway-auth-activationforgot-example
- key_count: 6
  name: Axway Auth Activationresend Example
  slug: axway-auth-activationresend-example
- key_count: 6
  name: Axway Auth Activationsignup Example
  slug: axway-auth-activationsignup-example
- key_count: 6
  name: Axway Auth Activationunlock Example
  slug: axway-auth-activationunlock-example
- key_count: 6
  name: Axway Auth Deviceauthconfirm Example
  slug: axway-auth-deviceauthconfirm-example
- key_count: 6
  name: Axway Auth Deviceauthcreate Example
  slug: axway-auth-deviceauthcreate-example
- key_count: 6
  name: Axway Auth Deviceauthfind Example
  slug: axway-auth-deviceauthfind-example
- key_count: 6
  name: Axway Auth Deviceauthremove Example
  slug: axway-auth-deviceauthremove-example
- key_count: 6
  name: Axway Auth Deviceauthremoveapp Example
  slug: axway-auth-deviceauthremoveapp-example
- key_count: 6
  name: Axway Auth Deviceauthresend Example
  slug: axway-auth-deviceauthresend-example
- key_count: 6
  name: Axway Auth Deviceauthvalidate Example
  slug: axway-auth-deviceauthvalidate-example
- key_count: 6
  name: Axway Auth Findpasswordpolicy Example
  slug: axway-auth-findpasswordpolicy-example
- key_count: 6
  name: Axway Auth Forgot Example
  slug: axway-auth-forgot-example
- key_count: 6
  name: Axway Auth Login Example
  slug: axway-auth-login-example
- key_count: 6
  name: Axway Auth Logout Example
  slug: axway-auth-logout-example
- key_count: 6
  name: Axway Auth Mfasend Example
  slug: axway-auth-mfasend-example
- key_count: 6
  name: Axway Auth Mfaverify Example
  slug: axway-auth-mfaverify-example
- key_count: 6
  name: Axway Auth Onboarding Example
  slug: axway-auth-onboarding-example
- key_count: 6
  name: Axway Auth Revokeoauth Example
  slug: axway-auth-revokeoauth-example
- key_count: 6
  name: Axway Auth Sessioncheck Example
  slug: axway-auth-sessioncheck-example
- key_count: 6
  name: Axway Auth Sessionfind Example
  slug: axway-auth-sessionfind-example
- key_count: 6
  name: Axway Auth Sessionswitchorg Example
  slug: axway-auth-sessionswitchorg-example
- key_count: 6
  name: Axway Auth Signup Example
  slug: axway-auth-signup-example
- key_count: 6
  name: Axway Auth Unimpersonate Example
  slug: axway-auth-unimpersonate-example
- key_count: 6
  name: Axway Auth Validatepassword Example
  slug: axway-auth-validatepassword-example
- key_count: 6
  name: Axway Client Create Example
  slug: axway-client-create-example
- key_count: 6
  name: Axway Client Download Example
  slug: axway-client-download-example
- key_count: 6
  name: Axway Client Find Example
  slug: axway-client-find-example
- key_count: 6
  name: Axway Client Findone Example
  slug: axway-client-findone-example
- key_count: 6
  name: Axway Client Remove Example
  slug: axway-client-remove-example
- key_count: 6
  name: Axway Client Update Example
  slug: axway-client-update-example
- key_count: 6
  name: Axway Entitlement Find Example
  slug: axway-entitlement-find-example
- key_count: 6
  name: Axway Env Create Example
  slug: axway-env-create-example
- key_count: 6
  name: Axway Env Find Example
  slug: axway-env-find-example
- key_count: 6
  name: Axway Env Findone Example
  slug: axway-env-findone-example
- key_count: 6
  name: Axway Env Remove Example
  slug: axway-env-remove-example
- key_count: 6
  name: Axway Env Update Example
  slug: axway-env-update-example
- key_count: 6
  name: Axway Export Create Example
  slug: axway-export-create-example
- key_count: 6
  name: Axway Export Download Example
  slug: axway-export-download-example
- key_count: 6
  name: Axway Export Findall Example
  slug: axway-export-findall-example
- key_count: 6
  name: Axway Export Remove Example
  slug: axway-export-remove-example
- key_count: 6
  name: Axway Org Domainassociate Example
  slug: axway-org-domainassociate-example
- key_count: 6
  name: Axway Org Domainassociateconfirm Example
  slug: axway-org-domainassociateconfirm-example
- key_count: 6
  name: Axway Org Domainassociatesubdomain Example
  slug: axway-org-domainassociatesubdomain-example
- key_count: 6
  name: Axway Org Domainconfirm Example
  slug: axway-org-domainconfirm-example
- key_count: 6
  name: Axway Org Domainconsolidate Example
  slug: axway-org-domainconsolidate-example
- key_count: 6
  name: Axway Org Domaincreate Example
  slug: axway-org-domaincreate-example
- key_count: 6
  name: Axway Org Domaindissociate Example
  slug: axway-org-domaindissociate-example
- key_count: 6
  name: Axway Org Domainenable Example
  slug: axway-org-domainenable-example
- key_count: 6
  name: Axway Org Domainfind Example
  slug: axway-org-domainfind-example
- key_count: 6
  name: Axway Org Domainremove Example
  slug: axway-org-domainremove-example
- key_count: 6
  name: Axway Org Findenvs Example
  slug: axway-org-findenvs-example
- key_count: 6
  name: Axway Org Findone Example
  slug: axway-org-findone-example
- key_count: 6
  name: Axway Org Findonesubscription Example
  slug: axway-org-findonesubscription-example
- key_count: 6
  name: Axway Org Findsubscriptions Example
  slug: axway-org-findsubscriptions-example
- key_count: 6
  name: Axway Org Findusage Example
  slug: axway-org-findusage-example
- key_count: 6
  name: Axway Org Idpassociate Example
  slug: axway-org-idpassociate-example
- key_count: 6
  name: Axway Org Idpcreateoidc Example
  slug: axway-org-idpcreateoidc-example
- key_count: 6
  name: Axway Org Idpcreatesaml Example
  slug: axway-org-idpcreatesaml-example
- key_count: 6
  name: Axway Org Idpdownloadcert Example
  slug: axway-org-idpdownloadcert-example
- key_count: 6
  name: Axway Org Idpdownloaddescriptor Example
  slug: axway-org-idpdownloaddescriptor-example
- key_count: 6
  name: Axway Org Idpfind Example
  slug: axway-org-idpfind-example
- key_count: 6
  name: Axway Org Idpfindone Example
  slug: axway-org-idpfindone-example
- key_count: 6
  name: Axway Org Idpreloadkeys Example
  slug: axway-org-idpreloadkeys-example
- key_count: 6
  name: Axway Org Idpremove Example
  slug: axway-org-idpremove-example
- key_count: 6
  name: Axway Org Idpupdate Example
  slug: axway-org-idpupdate-example
- key_count: 6
  name: Axway Org Remove Example
  slug: axway-org-remove-example
- key_count: 6
  name: Axway Org Stats Example
  slug: axway-org-stats-example
- key_count: 6
  name: Axway Org Update Example
  slug: axway-org-update-example
- key_count: 6
  name: Axway Org Usercreate Example
  slug: axway-org-usercreate-example
- key_count: 6
  name: Axway Org Userfind Example
  slug: axway-org-userfind-example
- key_count: 6
  name: Axway Org Userfindone Example
  slug: axway-org-userfindone-example
- key_count: 6
  name: Axway Org Userprimary Example
  slug: axway-org-userprimary-example
- key_count: 6
  name: Axway Org Userremove Example
  slug: axway-org-userremove-example
- key_count: 6
  name: Axway Org Userupdate Example
  slug: axway-org-userupdate-example
- key_count: 6
  name: Axway Provider Activity Example
  slug: axway-provider-activity-example
- key_count: 6
  name: Axway Provider Consumercreate Example
  slug: axway-provider-consumercreate-example
- key_count: 6
  name: Axway Provider Consumerfind Example
  slug: axway-provider-consumerfind-example
- key_count: 6
  name: Axway Provider Consumerfindone Example
  slug: axway-provider-consumerfindone-example
- key_count: 6
  name: Axway Provider Consumerremove Example
  slug: axway-provider-consumerremove-example
- key_count: 6
  name: Axway Provider Consumerupdate Example
  slug: axway-provider-consumerupdate-example
- key_count: 6
  name: Axway Provider Create Example
  slug: axway-provider-create-example
- key_count: 6
  name: Axway Provider Find Example
  slug: axway-provider-find-example
- key_count: 6
  name: Axway Provider Findonboarding Example
  slug: axway-provider-findonboarding-example
- key_count: 6
  name: Axway Provider Findone Example
  slug: axway-provider-findone-example
- key_count: 6
  name: Axway Provider Idpcreateoidc Example
  slug: axway-provider-idpcreateoidc-example
- key_count: 6
  name: Axway Provider Idpcreatesaml Example
  slug: axway-provider-idpcreatesaml-example
- key_count: 6
  name: Axway Provider Idpfind Example
  slug: axway-provider-idpfind-example
- key_count: 6
  name: Axway Provider Idpremove Example
  slug: axway-provider-idpremove-example
- key_count: 6
  name: Axway Provider Idpupdate Example
  slug: axway-provider-idpupdate-example
- key_count: 6
  name: Axway Provider Oauthauthorize Example
  slug: axway-provider-oauthauthorize-example
- key_count: 6
  name: Axway Provider Oauthcallback Example
  slug: axway-provider-oauthcallback-example
- key_count: 6
  name: Axway Provider Oauthconfirm Example
  slug: axway-provider-oauthconfirm-example
- key_count: 6
  name: Axway Provider Remove Example
  slug: axway-provider-remove-example
- key_count: 6
  name: Axway Provider Update Example
  slug: axway-provider-update-example
- key_count: 6
  name: Axway Role Find Example
  slug: axway-role-find-example
- key_count: 6
  name: Axway Role Findone Example
  slug: axway-role-findone-example
- key_count: 6
  name: Axway Session Find Example
  slug: axway-session-find-example
- key_count: 6
  name: Axway Session Query Example
  slug: axway-session-query-example
- key_count: 6
  name: Axway Session Remove Example
  slug: axway-session-remove-example
- key_count: 6
  name: Axway Team Create Example
  slug: axway-team-create-example
- key_count: 6
  name: Axway Team Find Example
  slug: axway-team-find-example
- key_count: 6
  name: Axway Team Findone Example
  slug: axway-team-findone-example
- key_count: 6
  name: Axway Team Remove Example
  slug: axway-team-remove-example
- key_count: 6
  name: Axway Team Update Example
  slug: axway-team-update-example
- key_count: 6
  name: Axway Team Useradd Example
  slug: axway-team-useradd-example
- key_count: 6
  name: Axway Team Userfind Example
  slug: axway-team-userfind-example
- key_count: 6
  name: Axway Team Userremove Example
  slug: axway-team-userremove-example
- key_count: 6
  name: Axway Team Userupdaterole Example
  slug: axway-team-userupdaterole-example
- key_count: 6
  name: Axway Usage Download Example
  slug: axway-usage-download-example
- key_count: 6
  name: Axway Usage Find Example
  slug: axway-usage-find-example
- key_count: 6
  name: Axway Usage Upload Example
  slug: axway-usage-upload-example
- key_count: 6
  name: Axway Usage Uploadautomatic Example
  slug: axway-usage-uploadautomatic-example
- key_count: 6
  name: Axway User Findattribute Example
  slug: axway-user-findattribute-example
- key_count: 6
  name: Axway User Finddomain Example
  slug: axway-user-finddomain-example
- key_count: 6
  name: Axway User Findone Example
  slug: axway-user-findone-example
- key_count: 6
  name: Axway User Findorgs Example
  slug: axway-user-findorgs-example
- key_count: 6
  name: Axway User Remove Example
  slug: axway-user-remove-example
- key_count: 6
  name: Axway User Update Example
  slug: axway-user-update-example
- key_count: 6
  name: Axway User Updatecredentials Example
  slug: axway-user-updatecredentials-example
- key_count: 6
  name: Axway User Updatepref Example
  slug: axway-user-updatepref-example
features:
- description: Manage the full API lifecycle from design, development, publishing to retirement.
  name: API Lifecycle Management
- description: Enterprise-grade API gateway with over 200 prebuilt security policies, OAuth, and traffic management.
  name: API Gateway
- description: Centralized catalog for discovering and consuming APIs from any gateway.
  name: Unified API Catalog
- description: Real-time event streaming with SSE and WebSocket for event-driven API patterns.
  name: Event Streaming
- description: Automate B2B file exchange with trading partners with SLA governance.
  name: Managed File Transfer
- description: Build and deploy microservices visually with Axway API Builder flow editor.
  name: Low-Code API Building
- description: Enable API consumers to discover, subscribe, and manage API access independently.
  name: Consumer Self-Service
- description: Deploy across on-premises, cloud, and hybrid environments with a unified control plane.
  name: Hybrid Deployment
- description: Secure and govern AI integration with LLM orchestration, prompt management, and MCP server support.
  name: AI Gateway
- description: Curate, package, and monetize APIs with automated discovery and multi-gateway support.
  name: API Marketplace
- description: Enforce standardization and compliance across distributed API gateways and environments.
  name: Federated Governance
- description: Visual orchestration with out-of-the-box connectors and templates for business users.
  name: No-Code Integration
finops:
- has_sources: true
  method: generated
  name: Axway Finops
  primary_unit: ''
  service_category: Developer Tools / API
  slug: axway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axway.png
integrations:
- description: Deploy Amplify Central and API Gateway on AWS infrastructure.
  name: AWS
- description: Connect and manage Azure API Management services via Amplify Central.
  name: Azure
- description: Discover and govern MuleSoft APIs from Amplify Central.
  name: MuleSoft Anypoint
- description: Integrate API incidents and change management with ServiceNow workflows.
  name: ServiceNow
- description: Stream API analytics and security events to Splunk for SIEM analysis.
  name: Splunk
- description: Route and govern OpenAI LLM traffic through the Amplify AI Gateway.
  name: OpenAI
- description: Integrate SAP systems and data via Amplify Fusion connectors.
  name: SAP
json_schemas:
- name: Activation
  property_count: 6
  slug: amplify-platform-activation
- name: api_central.provision
  property_count: 2
  slug: amplify-platform-api_central.provision
- name: api_central.provisioned
  property_count: 5
  slug: amplify-platform-api_central.provisioned
- name: apic.ucs.catalogitem.create
  property_count: 3
  slug: amplify-platform-apic.ucs.catalogitem.create
- name: apic.ucs.catalogitem.remove
  property_count: 0
  slug: amplify-platform-apic.ucs.catalogitem.remove
- name: apic.ucs.catalogitem.share
  property_count: 0
  slug: amplify-platform-apic.ucs.catalogitem.share
- name: apic.ucs.catalogitem.update
  property_count: 0
  slug: amplify-platform-apic.ucs.catalogitem.update
- name: apic.ucs.subscription.create
  property_count: 2
  slug: amplify-platform-apic.ucs.subscription.create
- name: apic.ucs.subscription.remove
  property_count: 0
  slug: amplify-platform-apic.ucs.subscription.remove
- name: apic.ucs.subscription.update
  property_count: 0
  slug: amplify-platform-apic.ucs.subscription.update
- name: apicentral._._
  property_count: 1
  slug: amplify-platform-apicentral._._
- name: apicentral._._.update
  property_count: 1
  slug: amplify-platform-apicentral._._.update
- name: apicentral.agent.create
  property_count: 4
  slug: amplify-platform-apicentral.agent.create
- name: apicentral.agent.failed
  property_count: 0
  slug: amplify-platform-apicentral.agent.failed
- name: apicentral.agent.remove
  property_count: 0
  slug: amplify-platform-apicentral.agent.remove
- name: apicentral.agent.start
  property_count: 5
  slug: amplify-platform-apicentral.agent.start
- name: apicentral.agent.stop
  property_count: 0
  slug: amplify-platform-apicentral.agent.stop
- name: apicentral.agent.unhealthy
  property_count: 0
  slug: amplify-platform-apicentral.agent.unhealthy
- name: apicentral.apiservice.create
  property_count: 3
  slug: amplify-platform-apicentral.apiservice.create
- name: apicentral.apiservice.remove
  property_count: 0
  slug: amplify-platform-apicentral.apiservice.remove
- name: apicentral.apiservice.update
  property_count: 0
  slug: amplify-platform-apicentral.apiservice.update
- name: apicentral.asset.create
  property_count: 2
  slug: amplify-platform-apicentral.asset.create
- name: apicentral.asset.remove
  property_count: 0
  slug: amplify-platform-apicentral.asset.remove
- name: apicentral.asset.update
  property_count: 0
  slug: amplify-platform-apicentral.asset.update
- name: apicentral.credential.expire
  property_count: 11
  slug: amplify-platform-apicentral.credential.expire
- name: apicentral.documentresource.create
  property_count: 6
  slug: amplify-platform-apicentral.documentresource.create
- name: apicentral.documentresource.remove
  property_count: 0
  slug: amplify-platform-apicentral.documentresource.remove
- name: apicentral.documentresource.update
  property_count: 0
  slug: amplify-platform-apicentral.documentresource.update
- name: apicentral.env.create
  property_count: 4
  slug: amplify-platform-apicentral.env.create
- name: apicentral.env.remove
  property_count: 0
  slug: amplify-platform-apicentral.env.remove
- name: apicentral.env.update
  property_count: 0
  slug: amplify-platform-apicentral.env.update
- name: apicentral.publisheddocumentresource.create
  property_count: 3
  slug: amplify-platform-apicentral.publisheddocumentresource.create
- name: apicentral.publisheddocumentresource.remove
  property_count: 0
  slug: amplify-platform-apicentral.publisheddocumentresource.remove
- name: apicentral.publishedproduct.create
  property_count: 3
  slug: amplify-platform-apicentral.publishedproduct.create
- name: apicentral.publishedproduct.remove
  property_count: 0
  slug: amplify-platform-apicentral.publishedproduct.remove
- name: apicentral.subscription.create
  property_count: 2
  slug: amplify-platform-apicentral.subscription.create
- name: apicentral.subscription.remove
  property_count: 0
  slug: amplify-platform-apicentral.subscription.remove
- name: ApplicationList
  property_count: 0
  slug: amplify-platform-application-list
- name: Application
  property_count: 12
  slug: amplify-platform-application
- name: ClientList
  property_count: 0
  slug: amplify-platform-client-list
- name: Client
  property_count: 8
  slug: amplify-platform-client
- name: com.appcelerator.platform.org.user.create
  property_count: 5
  slug: amplify-platform-com.appcelerator.platform.org.user.create
- name: com.appcelerator.platform.org.user.remove
  property_count: 0
  slug: amplify-platform-com.appcelerator.platform.org.user.remove
- name: Consumer
  property_count: 9
  slug: amplify-platform-consumer
- name: CustomQueryList
  property_count: 0
  slug: amplify-platform-custom-query-list
- name: CustomQuery
  property_count: 23
  slug: amplify-platform-custom-query
- name: DataExportList
  property_count: 0
  slug: amplify-platform-data-export-list
- name: DataExport
  property_count: 10
  slug: amplify-platform-data-export
- name: DefaultFields
  property_count: 3
  slug: amplify-platform-default-fields
- name: DomainList
  property_count: 0
  slug: amplify-platform-domain-list
- name: Domain
  property_count: 4
  slug: amplify-platform-domain
- name: EntitlementList
  property_count: 0
  slug: amplify-platform-entitlement-list
- name: Entitlement
  property_count: 3
  slug: amplify-platform-entitlement
- name: Entitlements
  property_count: 150
  slug: amplify-platform-entitlements
- name: EnvironmentList
  property_count: 0
  slug: amplify-platform-environment-list
- name: Environment
  property_count: 9
  slug: amplify-platform-environment
- name: EventDataActionClient
  property_count: 3
  slug: amplify-platform-event-data-action-client
- name: EventDataActionUser
  property_count: 1
  slug: amplify-platform-event-data-action-user
- name: EventDataActor
  property_count: 0
  slug: amplify-platform-event-data-actor
- name: EventDataCentral
  property_count: 5
  slug: amplify-platform-event-data-central
- name: EventDataChanges
  property_count: 0
  slug: amplify-platform-event-data-changes
- name: EventDataClient
  property_count: 3
  slug: amplify-platform-event-data-client
- name: EventDataFrom
  property_count: 0
  slug: amplify-platform-event-data-from
- name: EventDataModifiedBy
  property_count: 0
  slug: amplify-platform-event-data-modified-by
- name: EventDataOrg
  property_count: 5
  slug: amplify-platform-event-data-org
- name: EventDataUser
  property_count: 2
  slug: amplify-platform-event-data-user
- name: Event
  property_count: 5
  slug: amplify-platform-event
- name: IdentityProviderList
  property_count: 0
  slug: amplify-platform-identity-provider-list
- name: IdentityProvider
  property_count: 7
  slug: amplify-platform-identity-provider
- name: marketplace.ai.disable
  property_count: 2
  slug: amplify-platform-marketplace.ai.disable
- name: marketplace.ai.enable
  property_count: 4
  slug: amplify-platform-marketplace.ai.enable
- name: marketplace.ai.update
  property_count: 0
  slug: amplify-platform-marketplace.ai.update
- name: marketplace.appearance.update
  property_count: 3
  slug: amplify-platform-marketplace.appearance.update
- name: marketplace.billing.disable
  property_count: 2
  slug: amplify-platform-marketplace.billing.disable
- name: marketplace.billing.enable
  property_count: 4
  slug: amplify-platform-marketplace.billing.enable
- name: marketplace.billing.update
  property_count: 0
  slug: amplify-platform-marketplace.billing.update
- name: marketplace.consumer.active
  property_count: 0
  slug: amplify-platform-marketplace.consumer.active
- name: marketplace.consumer.approve
  property_count: 5
  slug: amplify-platform-marketplace.consumer.approve
- name: marketplace.consumer.deny
  property_count: 0
  slug: amplify-platform-marketplace.consumer.deny
- name: marketplace.consumer.inactive
  property_count: 0
  slug: amplify-platform-marketplace.consumer.inactive
- name: marketplace.consumer.remove
  property_count: 0
  slug: amplify-platform-marketplace.consumer.remove
- name: marketplace.consumer.signup
  property_count: 6
  slug: amplify-platform-marketplace.consumer.signup
- name: marketplace.create
  property_count: 23
  slug: amplify-platform-marketplace.create
- name: marketplace.idp.create
  property_count: 3
  slug: amplify-platform-marketplace.idp.create
- name: marketplace.idp.remove
  property_count: 0
  slug: amplify-platform-marketplace.idp.remove
- name: marketplace.idp.update
  property_count: 1
  slug: amplify-platform-marketplace.idp.update
- name: marketplace.lang.update
  property_count: 6
  slug: amplify-platform-marketplace.lang.update
- name: marketplace.onboarding.disable
  property_count: 2
  slug: amplify-platform-marketplace.onboarding.disable
- name: marketplace.onboarding.enable
  property_count: 3
  slug: amplify-platform-marketplace.onboarding.enable
- name: marketplace.onboarding.update
  property_count: 0
  slug: amplify-platform-marketplace.onboarding.update
- name: marketplace.publisheddocumentresource.add
  property_count: 2
  slug: amplify-platform-marketplace.publisheddocumentresource.add
- name: marketplace.publisheddocumentresource.remove
  property_count: 2
  slug: amplify-platform-marketplace.publisheddocumentresource.remove
- name: marketplace.remove
  property_count: 4
  slug: amplify-platform-marketplace.remove
- name: marketplace.settings.update
  property_count: 24
  slug: amplify-platform-marketplace.settings.update
- name: marketplace.user.remove
  property_count: 3
  slug: amplify-platform-marketplace.user.remove
- name: Org
  property_count: 25
  slug: amplify-platform-org
- name: PasswordPolicy
  property_count: 9
  slug: amplify-platform-password-policy
- name: platform.activation.access
  property_count: 2
  slug: amplify-platform-platform.activation.access
- name: platform.activation.complete
  property_count: 1
  slug: amplify-platform-platform.activation.complete
- name: platform.activation.send
  property_count: 1
  slug: amplify-platform-platform.activation.send
- name: platform.app.create
  property_count: 1
  slug: amplify-platform-platform.app.create
- name: platform.app.remove
  property_count: 2
  slug: amplify-platform-platform.app.remove
- name: platform.app.update
  property_count: 2
  slug: amplify-platform-platform.app.update
- name: platform.client.create
  property_count: 1
  slug: amplify-platform-platform.client.create
- name: platform.client.remove
  property_count: 0
  slug: amplify-platform-platform.client.remove
- name: platform.client.update
  property_count: 1
  slug: amplify-platform-platform.client.update
- name: platform.documentresource.add
  property_count: 2
  slug: amplify-platform-platform.documentresource.add
- name: platform.documentresource.remove
  property_count: 2
  slug: amplify-platform-platform.documentresource.remove
- name: platform.env.create
  property_count: 4
  slug: amplify-platform-platform.env.create
- name: platform.env.remove
  property_count: 0
  slug: amplify-platform-platform.env.remove
- name: platform.env.update
  property_count: 1
  slug: amplify-platform-platform.env.update
- name: platform.login
  property_count: 2
  slug: amplify-platform-platform.login
- name: platform.login.failed
  property_count: 2
  slug: amplify-platform-platform.login.failed
- name: platform.logout
  property_count: 2
  slug: amplify-platform-platform.logout
- name: platform.org.active
  property_count: 0
  slug: amplify-platform-platform.org.active
- name: platform.org.branding.update
  property_count: 1
  slug: amplify-platform-platform.org.branding.update
- name: platform.org.create
  property_count: 2
  slug: amplify-platform-platform.org.create
- name: platform.org.delete
  property_count: 2
  slug: amplify-platform-platform.org.delete
- name: platform.org.idp.create
  property_count: 2
  slug: amplify-platform-platform.org.idp.create
- name: platform.org.idp.domain.associate
  property_count: 3
  slug: amplify-platform-platform.org.idp.domain.associate
- name: platform.org.idp.domain.confirm
  property_count: 0
  slug: amplify-platform-platform.org.idp.domain.confirm
- name: platform.org.idp.domain.create
  property_count: 2
  slug: amplify-platform-platform.org.idp.domain.create
- name: platform.org.idp.domain.dissociate
  property_count: 0
  slug: amplify-platform-platform.org.idp.domain.dissociate
- name: platform.org.idp.domain.remove
  property_count: 0
  slug: amplify-platform-platform.org.idp.domain.remove
- name: platform.org.idp.remove
  property_count: 0
  slug: amplify-platform-platform.org.idp.remove
- name: platform.org.idp.update
  property_count: 1
  slug: amplify-platform-platform.org.idp.update
- name: platform.org.inactive
  property_count: 0
  slug: amplify-platform-platform.org.inactive
- name: platform.org.security.update
  property_count: 3
  slug: amplify-platform-platform.org.security.update
- name: platform.org.update
  property_count: 3
  slug: amplify-platform-platform.org.update
- name: platform.org.user.idp.update
  property_count: 2
  slug: amplify-platform-platform.org.user.idp.update
- name: platform.org.user.primary
  property_count: 1
  slug: amplify-platform-platform.org.user.primary
- name: platform.org.user.resent
  property_count: 1
  slug: amplify-platform-platform.org.user.resent
- name: platform.org.user.role.update
  property_count: 5
  slug: amplify-platform-platform.org.user.role.update
- name: platform.session.create
  property_count: 5
  slug: amplify-platform-platform.session.create
- name: platform.subscription.create
  property_count: 2
  slug: amplify-platform-platform.subscription.create
- name: platform.subscription.delete
  property_count: 2
  slug: amplify-platform-platform.subscription.delete
- name: platform.subscription.expired
  property_count: 2
  slug: amplify-platform-platform.subscription.expired
- name: platform.subscription.update
  property_count: 3
  slug: amplify-platform-platform.subscription.update
- name: platform.team.app.add
  property_count: 4
  slug: amplify-platform-platform.team.app.add
- name: platform.team.app.remove
  property_count: 4
  slug: amplify-platform-platform.team.app.remove
- name: platform.team.create
  property_count: 1
  slug: amplify-platform-platform.team.create
- name: platform.team.default
  property_count: 1
  slug: amplify-platform-platform.team.default
- name: platform.team.remove
  property_count: 2
  slug: amplify-platform-platform.team.remove
- name: platform.team.update
  property_count: 2
  slug: amplify-platform-platform.team.update
- name: platform.team.user.add
  property_count: 3
  slug: amplify-platform-platform.team.user.add
- name: platform.team.user.remove
  property_count: 2
  slug: amplify-platform-platform.team.user.remove
- name: platform.team.user.role.update
  property_count: 3
  slug: amplify-platform-platform.team.user.role.update
- name: platform.terms.accept
  property_count: 0
  slug: amplify-platform-platform.terms.accept
- name: platform.usage.report
  property_count: 10
  slug: amplify-platform-platform.usage.report
- name: platform.user.impersonate
  property_count: 0
  slug: amplify-platform-platform.user.impersonate
- name: platform.user.mfa.app.add
  property_count: 0
  slug: amplify-platform-platform.user.mfa.app.add
- name: platform.user.mfa.app.remove
  property_count: 0
  slug: amplify-platform-platform.user.mfa.app.remove
- name: platform.user.mfa.disabled
  property_count: 0
  slug: amplify-platform-platform.user.mfa.disabled
- name: platform.user.mfa.enabled
  property_count: 0
  slug: amplify-platform-platform.user.mfa.enabled
- name: platform.user.password.change
  property_count: 1
  slug: amplify-platform-platform.user.password.change
- name: platform.user.password.reset
  property_count: 0
  slug: amplify-platform-platform.user.password.reset
- name: platform.user.remove
  property_count: 1
  slug: amplify-platform-platform.user.remove
- name: platform.user.social.disable
  property_count: 0
  slug: amplify-platform-platform.user.social.disable
- name: platform.user.social.enable
  property_count: 2
  slug: amplify-platform-platform.user.social.enable
- name: platform.user.unimpersonate
  property_count: 0
  slug: amplify-platform-platform.user.unimpersonate
- name: platform.user.update
  property_count: 1
  slug: amplify-platform-platform.user.update
- name: Provider
  property_count: 40
  slug: amplify-platform-provider
- name: ResponseMetadata
  property_count: 6
  slug: amplify-platform-response-metadata
- name: RoleList
  property_count: 0
  slug: amplify-platform-role-list
- name: Role
  property_count: 16
  slug: amplify-platform-role
- name: SessionInfo
  property_count: 25
  slug: amplify-platform-session-info
- name: SubscriptionList
  property_count: 0
  slug: amplify-platform-subscription-list
- name: Subscription
  property_count: 11
  slug: amplify-platform-subscription
- name: TeamList
  property_count: 0
  slug: amplify-platform-team-list
- name: Team
  property_count: 10
  slug: amplify-platform-team
- name: UsageEntryList
  property_count: 0
  slug: amplify-platform-usage-entry-list
- name: UsageEntry
  property_count: 13
  slug: amplify-platform-usage-entry
- name: UserDeviceList
  property_count: 0
  slug: amplify-platform-user-device-list
- name: UserDevice
  property_count: 9
  slug: amplify-platform-user-device
- name: User
  property_count: 32
  slug: amplify-platform-user
- name: UserTeams
  property_count: 0
  slug: amplify-platform-user-teams
- name: Activation
  property_count: 6
  slug: axway-activation
- name: api_central.provision
  property_count: 2
  slug: axway-api-centralprovision
- name: api_central.provisioned
  property_count: 5
  slug: axway-api-centralprovisioned
- name: apicentral.credential.expire
  property_count: 11
  slug: axway-apicentral-credential-expire
- name: apicentral.{resource}.{action}
  property_count: 1
  slug: axway-apicentral
- name: apicentral.{resource}.{subresource}.update
  property_count: 1
  slug: axway-apicentral-update
- name: apicentral.agent.create
  property_count: 4
  slug: axway-apicentralagentcreate
- name: apicentral.agent.failed
  property_count: 0
  slug: axway-apicentralagentfailed
- name: apicentral.agent.remove
  property_count: 0
  slug: axway-apicentralagentremove
- name: apicentral.agent.start
  property_count: 5
  slug: axway-apicentralagentstart
- name: apicentral.agent.stop
  property_count: 0
  slug: axway-apicentralagentstop
- name: apicentral.agent.unhealthy
  property_count: 0
  slug: axway-apicentralagentunhealthy
- name: apicentral.apiservice.create
  property_count: 3
  slug: axway-apicentralapiservicecreate
- name: apicentral.apiservice.remove
  property_count: 0
  slug: axway-apicentralapiserviceremove
- name: apicentral.apiservice.update
  property_count: 0
  slug: axway-apicentralapiserviceupdate
- name: apicentral.asset.create
  property_count: 2
  slug: axway-apicentralassetcreate
- name: apicentral.asset.remove
  property_count: 0
  slug: axway-apicentralassetremove
- name: apicentral.asset.update
  property_count: 0
  slug: axway-apicentralassetupdate
- name: apicentral.credential.expire
  property_count: 11
  slug: axway-apicentralcredentialexpire
- name: apicentral.documentresource.create
  property_count: 6
  slug: axway-apicentraldocumentresourcecreate
- name: apicentral.documentresource.remove
  property_count: 0
  slug: axway-apicentraldocumentresourceremove
- name: apicentral.documentresource.update
  property_count: 0
  slug: axway-apicentraldocumentresourceupdate
- name: apicentral.env.create
  property_count: 4
  slug: axway-apicentralenvcreate
- name: apicentral.env.remove
  property_count: 0
  slug: axway-apicentralenvremove
- name: apicentral.env.update
  property_count: 0
  slug: axway-apicentralenvupdate
- name: apicentral.publisheddocumentresource.create
  property_count: 3
  slug: axway-apicentralpublisheddocumentresourcecreate
- name: apicentral.publisheddocumentresource.remove
  property_count: 0
  slug: axway-apicentralpublisheddocumentresourceremove
- name: apicentral.publishedproduct.create
  property_count: 3
  slug: axway-apicentralpublishedproductcreate
- name: apicentral.publishedproduct.remove
  property_count: 0
  slug: axway-apicentralpublishedproductremove
- name: apicentral.subscription.create
  property_count: 2
  slug: axway-apicentralsubscriptioncreate
- name: apicentral.subscription.remove
  property_count: 0
  slug: axway-apicentralsubscriptionremove
- name: apic.ucs.catalogitem.create
  property_count: 3
  slug: axway-apicucscatalogitemcreate
- name: apic.ucs.catalogitem.remove
  property_count: 0
  slug: axway-apicucscatalogitemremove
- name: apic.ucs.catalogitem.share
  property_count: 0
  slug: axway-apicucscatalogitemshare
- name: apic.ucs.catalogitem.update
  property_count: 0
  slug: axway-apicucscatalogitemupdate
- name: apic.ucs.subscription.create
  property_count: 2
  slug: axway-apicucssubscriptioncreate
- name: apic.ucs.subscription.remove
  property_count: 0
  slug: axway-apicucssubscriptionremove
- name: apic.ucs.subscription.update
  property_count: 0
  slug: axway-apicucssubscriptionupdate
- name: ApplicationList
  property_count: 0
  slug: axway-application-list
- name: Application
  property_count: 12
  slug: axway-application
- name: ApplicationList
  property_count: 0
  slug: axway-applicationlist
- name: ClientList
  property_count: 0
  slug: axway-client-list
- name: Client
  property_count: 8
  slug: axway-client
- name: ClientList
  property_count: 0
  slug: axway-clientlist
- name: com.appcelerator.platform.org.user.create
  property_count: 11
  slug: axway-com-appcelerator-platform-org-user-create
- name: com.appcelerator.platform.org.user.create
  property_count: 5
  slug: axway-comappceleratorplatformorgusercreate
- name: com.appcelerator.platform.org.user.remove
  property_count: 0
  slug: axway-comappceleratorplatformorguserremove
- name: Consumer
  property_count: 9
  slug: axway-consumer
- name: CustomQueryList
  property_count: 0
  slug: axway-custom-query-list
- name: CustomQuery
  property_count: 26
  slug: axway-custom-query
- name: CustomQuery
  property_count: 23
  slug: axway-customquery
- name: CustomQueryList
  property_count: 0
  slug: axway-customquerylist
- name: DataExportList
  property_count: 0
  slug: axway-data-export-list
- name: DataExport
  property_count: 10
  slug: axway-dataexport
- name: DataExportList
  property_count: 0
  slug: axway-dataexportlist
- name: DefaultFields
  property_count: 3
  slug: axway-default-fields
- name: DefaultFields
  property_count: 3
  slug: axway-defaultfields
- name: DomainList
  property_count: 0
  slug: axway-domain-list
- name: Domain
  property_count: 4
  slug: axway-domain
- name: DomainList
  property_count: 0
  slug: axway-domainlist
- name: EntitlementList
  property_count: 0
  slug: axway-entitlement-list
- name: Entitlement
  property_count: 3
  slug: axway-entitlement
- name: EntitlementList
  property_count: 0
  slug: axway-entitlementlist
- name: Entitlements
  property_count: 150
  slug: axway-entitlements
- name: Environment
  property_count: 9
  slug: axway-environment
- name: EnvironmentList
  property_count: 0
  slug: axway-environmentlist
- name: Error
  property_count: 3
  slug: axway-error
- name: Event
  property_count: 5
  slug: axway-event
- name: Action Service Account
  property_count: 3
  slug: axway-eventdataactionclient
- name: Action User
  property_count: 1
  slug: axway-eventdataactionuser
- name: EventDataActor
  property_count: 0
  slug: axway-eventdataactor
- name: EventDataCentral
  property_count: 5
  slug: axway-eventdatacentral
- name: EventDataChanges
  property_count: 0
  slug: axway-eventdatachanges
- name: Service Account
  property_count: 3
  slug: axway-eventdataclient
- name: EventDataFrom
  property_count: 0
  slug: axway-eventdatafrom
- name: EventDataModifiedBy
  property_count: 0
  slug: axway-eventdatamodifiedby
- name: EventDataOrg
  property_count: 5
  slug: axway-eventdataorg
- name: User
  property_count: 2
  slug: axway-eventdatauser
- name: IdentityProviderList
  property_count: 0
  slug: axway-identity-provider-list
- name: IdentityProvider
  property_count: 10
  slug: axway-identity-provider
- name: IdentityProvider
  property_count: 7
  slug: axway-identityprovider
- name: IdentityProviderList
  property_count: 0
  slug: axway-identityproviderlist
- name: marketplace.create
  property_count: 28
  slug: axway-marketplace-create
- name: marketplace.settings.update
  property_count: 29
  slug: axway-marketplace-settings-update
- name: marketplace.ai.disable
  property_count: 2
  slug: axway-marketplaceaidisable
- name: marketplace.ai.enable
  property_count: 4
  slug: axway-marketplaceaienable
- name: marketplace.ai.update
  property_count: 0
  slug: axway-marketplaceaiupdate
- name: marketplace.appearance.update
  property_count: 3
  slug: axway-marketplaceappearanceupdate
- name: marketplace.billing.disable
  property_count: 2
  slug: axway-marketplacebillingdisable
- name: marketplace.billing.enable
  property_count: 4
  slug: axway-marketplacebillingenable
- name: marketplace.billing.update
  property_count: 0
  slug: axway-marketplacebillingupdate
- name: marketplace.consumer.active
  property_count: 0
  slug: axway-marketplaceconsumeractive
- name: marketplace.consumer.approve
  property_count: 5
  slug: axway-marketplaceconsumerapprove
- name: marketplace.consumer.deny
  property_count: 0
  slug: axway-marketplaceconsumerdeny
- name: marketplace.consumer.inactive
  property_count: 0
  slug: axway-marketplaceconsumerinactive
- name: marketplace.consumer.remove
  property_count: 0
  slug: axway-marketplaceconsumerremove
- name: marketplace.consumer.signup
  property_count: 6
  slug: axway-marketplaceconsumersignup
- name: marketplace.create
  property_count: 23
  slug: axway-marketplacecreate
- name: marketplace.idp.create
  property_count: 3
  slug: axway-marketplaceidpcreate
- name: marketplace.idp.remove
  property_count: 0
  slug: axway-marketplaceidpremove
- name: marketplace.idp.update
  property_count: 1
  slug: axway-marketplaceidpupdate
- name: marketplace.lang.update
  property_count: 6
  slug: axway-marketplacelangupdate
- name: marketplace.onboarding.disable
  property_count: 2
  slug: axway-marketplaceonboardingdisable
- name: marketplace.onboarding.enable
  property_count: 3
  slug: axway-marketplaceonboardingenable
- name: marketplace.onboarding.update
  property_count: 0
  slug: axway-marketplaceonboardingupdate
- name: marketplace.publisheddocumentresource.add
  property_count: 2
  slug: axway-marketplacepublisheddocumentresourceadd
- name: marketplace.publisheddocumentresource.remove
  property_count: 2
  slug: axway-marketplacepublisheddocumentresourceremove
- name: marketplace.remove
  property_count: 4
  slug: axway-marketplaceremove
- name: marketplace.settings.update
  property_count: 24
  slug: axway-marketplacesettingsupdate
- name: marketplace.user.remove
  property_count: 3
  slug: axway-marketplaceuserremove
- name: Org
  property_count: 25
  slug: axway-org
- name: PasswordPolicy
  property_count: 9
  slug: axway-password-policy
- name: PasswordPolicy
  property_count: 9
  slug: axway-passwordpolicy
- name: platform.org.user.role.update
  property_count: 11
  slug: axway-platform-org-user-role-update
- name: platform.session.create
  property_count: 11
  slug: axway-platform-session-create
- name: platform.activation.access
  property_count: 2
  slug: axway-platformactivationaccess
- name: platform.activation.complete
  property_count: 1
  slug: axway-platformactivationcomplete
- name: platform.activation.send
  property_count: 1
  slug: axway-platformactivationsend
- name: platform.app.create
  property_count: 1
  slug: axway-platformappcreate
- name: platform.app.remove
  property_count: 2
  slug: axway-platformappremove
- name: platform.app.update
  property_count: 2
  slug: axway-platformappupdate
- name: platform.client.create
  property_count: 1
  slug: axway-platformclientcreate
- name: platform.client.remove
  property_count: 0
  slug: axway-platformclientremove
- name: platform.client.update
  property_count: 1
  slug: axway-platformclientupdate
- name: platform.documentresource.add
  property_count: 2
  slug: axway-platformdocumentresourceadd
- name: platform.documentresource.remove
  property_count: 2
  slug: axway-platformdocumentresourceremove
- name: platform.env.create
  property_count: 4
  slug: axway-platformenvcreate
- name: platform.env.remove
  property_count: 0
  slug: axway-platformenvremove
- name: platform.env.update
  property_count: 1
  slug: axway-platformenvupdate
- name: platform.login
  property_count: 2
  slug: axway-platformlogin
- name: platform.login.failed
  property_count: 2
  slug: axway-platformloginfailed
- name: platform.logout
  property_count: 2
  slug: axway-platformlogout
- name: platform.org.active
  property_count: 0
  slug: axway-platformorgactive
- name: platform.org.branding.update
  property_count: 1
  slug: axway-platformorgbrandingupdate
- name: platform.org.create
  property_count: 2
  slug: axway-platformorgcreate
- name: platform.org.delete
  property_count: 2
  slug: axway-platformorgdelete
- name: platform.org.idp.create
  property_count: 2
  slug: axway-platformorgidpcreate
- name: platform.org.idp.domain.associate
  property_count: 3
  slug: axway-platformorgidpdomainassociate
- name: platform.org.idp.domain.confirm
  property_count: 0
  slug: axway-platformorgidpdomainconfirm
- name: platform.org.idp.domain.create
  property_count: 2
  slug: axway-platformorgidpdomaincreate
- name: platform.org.idp.domain.dissociate
  property_count: 0
  slug: axway-platformorgidpdomaindissociate
- name: platform.org.idp.domain.remove
  property_count: 0
  slug: axway-platformorgidpdomainremove
- name: platform.org.idp.remove
  property_count: 0
  slug: axway-platformorgidpremove
- name: platform.org.idp.update
  property_count: 1
  slug: axway-platformorgidpupdate
- name: platform.org.inactive
  property_count: 0
  slug: axway-platformorginactive
- name: platform.org.security.update
  property_count: 3
  slug: axway-platformorgsecurityupdate
- name: platform.org.update
  property_count: 3
  slug: axway-platformorgupdate
- name: platform.org.user.idp.update
  property_count: 2
  slug: axway-platformorguseridpupdate
- name: platform.org.user.primary
  property_count: 1
  slug: axway-platformorguserprimary
- name: platform.org.user.resent
  property_count: 1
  slug: axway-platformorguserresent
- name: platform.org.user.role.update
  property_count: 5
  slug: axway-platformorguserroleupdate
- name: platform.session.create
  property_count: 5
  slug: axway-platformsessioncreate
- name: platform.subscription.create
  property_count: 2
  slug: axway-platformsubscriptioncreate
- name: platform.subscription.delete
  property_count: 2
  slug: axway-platformsubscriptiondelete
- name: platform.subscription.expired
  property_count: 2
  slug: axway-platformsubscriptionexpired
- name: platform.subscription.update
  property_count: 3
  slug: axway-platformsubscriptionupdate
- name: platform.team.app.add
  property_count: 4
  slug: axway-platformteamappadd
- name: platform.team.app.remove
  property_count: 4
  slug: axway-platformteamappremove
- name: platform.team.create
  property_count: 1
  slug: axway-platformteamcreate
- name: platform.team.default
  property_count: 1
  slug: axway-platformteamdefault
- name: platform.team.remove
  property_count: 2
  slug: axway-platformteamremove
- name: platform.team.update
  property_count: 2
  slug: axway-platformteamupdate
- name: platform.team.user.add
  property_count: 3
  slug: axway-platformteamuseradd
- name: platform.team.user.remove
  property_count: 2
  slug: axway-platformteamuserremove
- name: platform.team.user.role.update
  property_count: 3
  slug: axway-platformteamuserroleupdate
- name: platform.terms.accept
  property_count: 0
  slug: axway-platformtermsaccept
- name: platform.usage.report
  property_count: 10
  slug: axway-platformusagereport
- name: platform.user.impersonate
  property_count: 0
  slug: axway-platformuserimpersonate
- name: platform.user.mfa.app.add
  property_count: 0
  slug: axway-platformusermfaappadd
- name: platform.user.mfa.app.remove
  property_count: 0
  slug: axway-platformusermfaappremove
- name: platform.user.mfa.disabled
  property_count: 0
  slug: axway-platformusermfadisabled
- name: platform.user.mfa.enabled
  property_count: 0
  slug: axway-platformusermfaenabled
- name: platform.user.password.change
  property_count: 1
  slug: axway-platformuserpasswordchange
- name: platform.user.password.reset
  property_count: 0
  slug: axway-platformuserpasswordreset
- name: platform.user.remove
  property_count: 1
  slug: axway-platformuserremove
- name: platform.user.social.disable
  property_count: 0
  slug: axway-platformusersocialdisable
- name: platform.user.social.enable
  property_count: 2
  slug: axway-platformusersocialenable
- name: platform.user.unimpersonate
  property_count: 0
  slug: axway-platformuserunimpersonate
- name: platform.user.update
  property_count: 1
  slug: axway-platformuserupdate
- name: Provider
  property_count: 40
  slug: axway-provider
- name: ResponseMetadata
  property_count: 6
  slug: axway-response-metadata
- name: Response
  property_count: 1
  slug: axway-response
- name: ResponseMetadata
  property_count: 6
  slug: axway-responsemetadata
- name: RoleList
  property_count: 0
  slug: axway-role-list
- name: Role
  property_count: 16
  slug: axway-role
- name: RoleList
  property_count: 0
  slug: axway-rolelist
- name: SessionInfo
  property_count: 25
  slug: axway-session-info
- name: SessionInfo
  property_count: 25
  slug: axway-sessioninfo
- name: SubscriptionList
  property_count: 0
  slug: axway-subscription-list
- name: Subscription
  property_count: 11
  slug: axway-subscription
- name: SubscriptionList
  property_count: 0
  slug: axway-subscriptionlist
- name: Success
  property_count: 1
  slug: axway-success
- name: TeamList
  property_count: 0
  slug: axway-team-list
- name: Team
  property_count: 10
  slug: axway-team
- name: TeamList
  property_count: 0
  slug: axway-teamlist
- name: UsageEntryList
  property_count: 0
  slug: axway-usage-entry-list
- name: UsageEntry
  property_count: 13
  slug: axway-usageentry
- name: UsageEntryList
  property_count: 0
  slug: axway-usageentrylist
- name: UserDeviceList
  property_count: 0
  slug: axway-user-device-list
- name: User
  property_count: 32
  slug: axway-user
- name: UserTeams
  property_count: 0
  slug: axway-user-teams
- name: UserDevice
  property_count: 9
  slug: axway-userdevice
- name: UserDeviceList
  property_count: 0
  slug: axway-userdevicelist
- name: UserTeams
  property_count: 0
  slug: axway-userteams
json_structures:
- name: Amplify Platform Activation Structure
  property_count: 6
  slug: amplify-platform-activation-structure
- name: Amplify Platform Api_Central.Provision Structure
  property_count: 2
  slug: amplify-platform-api_central.provision-structure
- name: Amplify Platform Api_Central.Provisioned Structure
  property_count: 5
  slug: amplify-platform-api_central.provisioned-structure
- name: Amplify Platform Apic.Ucs.Catalogitem.Create Structure
  property_count: 3
  slug: amplify-platform-apic.ucs.catalogitem.create-structure
- name: Amplify Platform Apic.Ucs.Catalogitem.Remove Structure
  property_count: 0
  slug: amplify-platform-apic.ucs.catalogitem.remove-structure
- name: Amplify Platform Apic.Ucs.Catalogitem.Share Structure
  property_count: 0
  slug: amplify-platform-apic.ucs.catalogitem.share-structure
- name: Amplify Platform Apic.Ucs.Catalogitem.Update Structure
  property_count: 0
  slug: amplify-platform-apic.ucs.catalogitem.update-structure
- name: Amplify Platform Apic.Ucs.Subscription.Create Structure
  property_count: 2
  slug: amplify-platform-apic.ucs.subscription.create-structure
- name: Amplify Platform Apic.Ucs.Subscription.Remove Structure
  property_count: 0
  slug: amplify-platform-apic.ucs.subscription.remove-structure
- name: Amplify Platform Apic.Ucs.Subscription.Update Structure
  property_count: 0
  slug: amplify-platform-apic.ucs.subscription.update-structure
- name: Amplify Platform Apicentral._._ Structure
  property_count: 1
  slug: amplify-platform-apicentral._._-structure
- name: Amplify Platform Apicentral._._.Update Structure
  property_count: 1
  slug: amplify-platform-apicentral._._.update-structure
- name: Amplify Platform Apicentral.Agent.Create Structure
  property_count: 4
  slug: amplify-platform-apicentral.agent.create-structure
- name: Amplify Platform Apicentral.Agent.Failed Structure
  property_count: 0
  slug: amplify-platform-apicentral.agent.failed-structure
- name: Amplify Platform Apicentral.Agent.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.agent.remove-structure
- name: Amplify Platform Apicentral.Agent.Start Structure
  property_count: 5
  slug: amplify-platform-apicentral.agent.start-structure
- name: Amplify Platform Apicentral.Agent.Stop Structure
  property_count: 0
  slug: amplify-platform-apicentral.agent.stop-structure
- name: Amplify Platform Apicentral.Agent.Unhealthy Structure
  property_count: 0
  slug: amplify-platform-apicentral.agent.unhealthy-structure
- name: Amplify Platform Apicentral.Apiservice.Create Structure
  property_count: 3
  slug: amplify-platform-apicentral.apiservice.create-structure
- name: Amplify Platform Apicentral.Apiservice.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.apiservice.remove-structure
- name: Amplify Platform Apicentral.Apiservice.Update Structure
  property_count: 0
  slug: amplify-platform-apicentral.apiservice.update-structure
- name: Amplify Platform Apicentral.Asset.Create Structure
  property_count: 2
  slug: amplify-platform-apicentral.asset.create-structure
- name: Amplify Platform Apicentral.Asset.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.asset.remove-structure
- name: Amplify Platform Apicentral.Asset.Update Structure
  property_count: 0
  slug: amplify-platform-apicentral.asset.update-structure
- name: Amplify Platform Apicentral.Credential.Expire Structure
  property_count: 11
  slug: amplify-platform-apicentral.credential.expire-structure
- name: Amplify Platform Apicentral.Documentresource.Create Structure
  property_count: 6
  slug: amplify-platform-apicentral.documentresource.create-structure
- name: Amplify Platform Apicentral.Documentresource.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.documentresource.remove-structure
- name: Amplify Platform Apicentral.Documentresource.Update Structure
  property_count: 0
  slug: amplify-platform-apicentral.documentresource.update-structure
- name: Amplify Platform Apicentral.Env.Create Structure
  property_count: 4
  slug: amplify-platform-apicentral.env.create-structure
- name: Amplify Platform Apicentral.Env.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.env.remove-structure
- name: Amplify Platform Apicentral.Env.Update Structure
  property_count: 0
  slug: amplify-platform-apicentral.env.update-structure
- name: Amplify Platform Apicentral.Publisheddocumentresource.Create Structure
  property_count: 3
  slug: amplify-platform-apicentral.publisheddocumentresource.create-structure
- name: Amplify Platform Apicentral.Publisheddocumentresource.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.publisheddocumentresource.remove-structure
- name: Amplify Platform Apicentral.Publishedproduct.Create Structure
  property_count: 3
  slug: amplify-platform-apicentral.publishedproduct.create-structure
- name: Amplify Platform Apicentral.Publishedproduct.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.publishedproduct.remove-structure
- name: Amplify Platform Apicentral.Subscription.Create Structure
  property_count: 2
  slug: amplify-platform-apicentral.subscription.create-structure
- name: Amplify Platform Apicentral.Subscription.Remove Structure
  property_count: 0
  slug: amplify-platform-apicentral.subscription.remove-structure
- name: Amplify Platform Application List Structure
  property_count: 0
  slug: amplify-platform-application-list-structure
- name: Amplify Platform Application Structure
  property_count: 12
  slug: amplify-platform-application-structure
- name: Amplify Platform Client List Structure
  property_count: 0
  slug: amplify-platform-client-list-structure
- name: Amplify Platform Client Structure
  property_count: 8
  slug: amplify-platform-client-structure
- name: Amplify Platform Com.Appcelerator.Platform.Org.User.Create Structure
  property_count: 5
  slug: amplify-platform-com.appcelerator.platform.org.user.create-structure
- name: Amplify Platform Com.Appcelerator.Platform.Org.User.Remove Structure
  property_count: 0
  slug: amplify-platform-com.appcelerator.platform.org.user.remove-structure
- name: Amplify Platform Consumer Structure
  property_count: 9
  slug: amplify-platform-consumer-structure
- name: Amplify Platform Custom Query List Structure
  property_count: 0
  slug: amplify-platform-custom-query-list-structure
- name: Amplify Platform Custom Query Structure
  property_count: 23
  slug: amplify-platform-custom-query-structure
- name: Amplify Platform Data Export List Structure
  property_count: 0
  slug: amplify-platform-data-export-list-structure
- name: Amplify Platform Data Export Structure
  property_count: 10
  slug: amplify-platform-data-export-structure
- name: Amplify Platform Default Fields Structure
  property_count: 3
  slug: amplify-platform-default-fields-structure
- name: Amplify Platform Domain List Structure
  property_count: 0
  slug: amplify-platform-domain-list-structure
- name: Amplify Platform Domain Structure
  property_count: 4
  slug: amplify-platform-domain-structure
- name: Amplify Platform Entitlement List Structure
  property_count: 0
  slug: amplify-platform-entitlement-list-structure
- name: Amplify Platform Entitlement Structure
  property_count: 3
  slug: amplify-platform-entitlement-structure
- name: Amplify Platform Entitlements Structure
  property_count: 150
  slug: amplify-platform-entitlements-structure
- name: Amplify Platform Environment List Structure
  property_count: 0
  slug: amplify-platform-environment-list-structure
- name: Amplify Platform Environment Structure
  property_count: 9
  slug: amplify-platform-environment-structure
- name: Amplify Platform Event Data Action Client Structure
  property_count: 3
  slug: amplify-platform-event-data-action-client-structure
- name: Amplify Platform Event Data Action User Structure
  property_count: 1
  slug: amplify-platform-event-data-action-user-structure
- name: Amplify Platform Event Data Actor Structure
  property_count: 0
  slug: amplify-platform-event-data-actor-structure
- name: Amplify Platform Event Data Central Structure
  property_count: 5
  slug: amplify-platform-event-data-central-structure
- name: Amplify Platform Event Data Changes Structure
  property_count: 0
  slug: amplify-platform-event-data-changes-structure
- name: Amplify Platform Event Data Client Structure
  property_count: 3
  slug: amplify-platform-event-data-client-structure
- name: Amplify Platform Event Data From Structure
  property_count: 0
  slug: amplify-platform-event-data-from-structure
- name: Amplify Platform Event Data Modified By Structure
  property_count: 0
  slug: amplify-platform-event-data-modified-by-structure
- name: Amplify Platform Event Data Org Structure
  property_count: 5
  slug: amplify-platform-event-data-org-structure
- name: Amplify Platform Event Data User Structure
  property_count: 2
  slug: amplify-platform-event-data-user-structure
- name: Amplify Platform Event Structure
  property_count: 5
  slug: amplify-platform-event-structure
- name: Amplify Platform Identity Provider List Structure
  property_count: 0
  slug: amplify-platform-identity-provider-list-structure
- name: Amplify Platform Identity Provider Structure
  property_count: 7
  slug: amplify-platform-identity-provider-structure
- name: Amplify Platform Marketplace.Ai.Disable Structure
  property_count: 2
  slug: amplify-platform-marketplace.ai.disable-structure
- name: Amplify Platform Marketplace.Ai.Enable Structure
  property_count: 4
  slug: amplify-platform-marketplace.ai.enable-structure
- name: Amplify Platform Marketplace.Ai.Update Structure
  property_count: 0
  slug: amplify-platform-marketplace.ai.update-structure
- name: Amplify Platform Marketplace.Appearance.Update Structure
  property_count: 3
  slug: amplify-platform-marketplace.appearance.update-structure
- name: Amplify Platform Marketplace.Billing.Disable Structure
  property_count: 2
  slug: amplify-platform-marketplace.billing.disable-structure
- name: Amplify Platform Marketplace.Billing.Enable Structure
  property_count: 4
  slug: amplify-platform-marketplace.billing.enable-structure
- name: Amplify Platform Marketplace.Billing.Update Structure
  property_count: 0
  slug: amplify-platform-marketplace.billing.update-structure
- name: Amplify Platform Marketplace.Consumer.Active Structure
  property_count: 0
  slug: amplify-platform-marketplace.consumer.active-structure
- name: Amplify Platform Marketplace.Consumer.Approve Structure
  property_count: 5
  slug: amplify-platform-marketplace.consumer.approve-structure
- name: Amplify Platform Marketplace.Consumer.Deny Structure
  property_count: 0
  slug: amplify-platform-marketplace.consumer.deny-structure
- name: Amplify Platform Marketplace.Consumer.Inactive Structure
  property_count: 0
  slug: amplify-platform-marketplace.consumer.inactive-structure
- name: Amplify Platform Marketplace.Consumer.Remove Structure
  property_count: 0
  slug: amplify-platform-marketplace.consumer.remove-structure
- name: Amplify Platform Marketplace.Consumer.Signup Structure
  property_count: 6
  slug: amplify-platform-marketplace.consumer.signup-structure
- name: Amplify Platform Marketplace.Create Structure
  property_count: 23
  slug: amplify-platform-marketplace.create-structure
- name: Amplify Platform Marketplace.Idp.Create Structure
  property_count: 3
  slug: amplify-platform-marketplace.idp.create-structure
- name: Amplify Platform Marketplace.Idp.Remove Structure
  property_count: 0
  slug: amplify-platform-marketplace.idp.remove-structure
- name: Amplify Platform Marketplace.Idp.Update Structure
  property_count: 1
  slug: amplify-platform-marketplace.idp.update-structure
- name: Amplify Platform Marketplace.Lang.Update Structure
  property_count: 6
  slug: amplify-platform-marketplace.lang.update-structure
- name: Amplify Platform Marketplace.Onboarding.Disable Structure
  property_count: 2
  slug: amplify-platform-marketplace.onboarding.disable-structure
- name: Amplify Platform Marketplace.Onboarding.Enable Structure
  property_count: 3
  slug: amplify-platform-marketplace.onboarding.enable-structure
- name: Amplify Platform Marketplace.Onboarding.Update Structure
  property_count: 0
  slug: amplify-platform-marketplace.onboarding.update-structure
- name: Amplify Platform Marketplace.Publisheddocumentresource.Add Structure
  property_count: 2
  slug: amplify-platform-marketplace.publisheddocumentresource.add-structure
- name: Amplify Platform Marketplace.Publisheddocumentresource.Remove Structure
  property_count: 2
  slug: amplify-platform-marketplace.publisheddocumentresource.remove-structure
- name: Amplify Platform Marketplace.Remove Structure
  property_count: 4
  slug: amplify-platform-marketplace.remove-structure
- name: Amplify Platform Marketplace.Settings.Update Structure
  property_count: 24
  slug: amplify-platform-marketplace.settings.update-structure
- name: Amplify Platform Marketplace.User.Remove Structure
  property_count: 3
  slug: amplify-platform-marketplace.user.remove-structure
- name: Amplify Platform Org Structure
  property_count: 25
  slug: amplify-platform-org-structure
- name: Amplify Platform Password Policy Structure
  property_count: 9
  slug: amplify-platform-password-policy-structure
- name: Amplify Platform Platform.Activation.Access Structure
  property_count: 2
  slug: amplify-platform-platform.activation.access-structure
- name: Amplify Platform Platform.Activation.Complete Structure
  property_count: 1
  slug: amplify-platform-platform.activation.complete-structure
- name: Amplify Platform Platform.Activation.Send Structure
  property_count: 1
  slug: amplify-platform-platform.activation.send-structure
- name: Amplify Platform Platform.App.Create Structure
  property_count: 1
  slug: amplify-platform-platform.app.create-structure
- name: Amplify Platform Platform.App.Remove Structure
  property_count: 2
  slug: amplify-platform-platform.app.remove-structure
- name: Amplify Platform Platform.App.Update Structure
  property_count: 2
  slug: amplify-platform-platform.app.update-structure
- name: Amplify Platform Platform.Client.Create Structure
  property_count: 1
  slug: amplify-platform-platform.client.create-structure
- name: Amplify Platform Platform.Client.Remove Structure
  property_count: 0
  slug: amplify-platform-platform.client.remove-structure
- name: Amplify Platform Platform.Client.Update Structure
  property_count: 1
  slug: amplify-platform-platform.client.update-structure
- name: Amplify Platform Platform.Documentresource.Add Structure
  property_count: 2
  slug: amplify-platform-platform.documentresource.add-structure
- name: Amplify Platform Platform.Documentresource.Remove Structure
  property_count: 2
  slug: amplify-platform-platform.documentresource.remove-structure
- name: Amplify Platform Platform.Env.Create Structure
  property_count: 4
  slug: amplify-platform-platform.env.create-structure
- name: Amplify Platform Platform.Env.Remove Structure
  property_count: 0
  slug: amplify-platform-platform.env.remove-structure
- name: Amplify Platform Platform.Env.Update Structure
  property_count: 1
  slug: amplify-platform-platform.env.update-structure
- name: Amplify Platform Platform.Login Structure
  property_count: 2
  slug: amplify-platform-platform.login-structure
- name: Amplify Platform Platform.Login.Failed Structure
  property_count: 2
  slug: amplify-platform-platform.login.failed-structure
- name: Amplify Platform Platform.Logout Structure
  property_count: 2
  slug: amplify-platform-platform.logout-structure
- name: Amplify Platform Platform.Org.Active Structure
  property_count: 0
  slug: amplify-platform-platform.org.active-structure
- name: Amplify Platform Platform.Org.Branding.Update Structure
  property_count: 1
  slug: amplify-platform-platform.org.branding.update-structure
- name: Amplify Platform Platform.Org.Create Structure
  property_count: 2
  slug: amplify-platform-platform.org.create-structure
- name: Amplify Platform Platform.Org.Delete Structure
  property_count: 2
  slug: amplify-platform-platform.org.delete-structure
- name: Amplify Platform Platform.Org.Idp.Create Structure
  property_count: 2
  slug: amplify-platform-platform.org.idp.create-structure
- name: Amplify Platform Platform.Org.Idp.Domain.Associate Structure
  property_count: 3
  slug: amplify-platform-platform.org.idp.domain.associate-structure
- name: Amplify Platform Platform.Org.Idp.Domain.Confirm Structure
  property_count: 0
  slug: amplify-platform-platform.org.idp.domain.confirm-structure
- name: Amplify Platform Platform.Org.Idp.Domain.Create Structure
  property_count: 2
  slug: amplify-platform-platform.org.idp.domain.create-structure
- name: Amplify Platform Platform.Org.Idp.Domain.Dissociate Structure
  property_count: 0
  slug: amplify-platform-platform.org.idp.domain.dissociate-structure
- name: Amplify Platform Platform.Org.Idp.Domain.Remove Structure
  property_count: 0
  slug: amplify-platform-platform.org.idp.domain.remove-structure
- name: Amplify Platform Platform.Org.Idp.Remove Structure
  property_count: 0
  slug: amplify-platform-platform.org.idp.remove-structure
- name: Amplify Platform Platform.Org.Idp.Update Structure
  property_count: 1
  slug: amplify-platform-platform.org.idp.update-structure
- name: Amplify Platform Platform.Org.Inactive Structure
  property_count: 0
  slug: amplify-platform-platform.org.inactive-structure
- name: Amplify Platform Platform.Org.Security.Update Structure
  property_count: 3
  slug: amplify-platform-platform.org.security.update-structure
- name: Amplify Platform Platform.Org.Update Structure
  property_count: 3
  slug: amplify-platform-platform.org.update-structure
- name: Amplify Platform Platform.Org.User.Idp.Update Structure
  property_count: 2
  slug: amplify-platform-platform.org.user.idp.update-structure
- name: Amplify Platform Platform.Org.User.Primary Structure
  property_count: 1
  slug: amplify-platform-platform.org.user.primary-structure
- name: Amplify Platform Platform.Org.User.Resent Structure
  property_count: 1
  slug: amplify-platform-platform.org.user.resent-structure
- name: Amplify Platform Platform.Org.User.Role.Update Structure
  property_count: 5
  slug: amplify-platform-platform.org.user.role.update-structure
- name: Amplify Platform Platform.Session.Create Structure
  property_count: 5
  slug: amplify-platform-platform.session.create-structure
- name: Amplify Platform Platform.Subscription.Create Structure
  property_count: 2
  slug: amplify-platform-platform.subscription.create-structure
- name: Amplify Platform Platform.Subscription.Delete Structure
  property_count: 2
  slug: amplify-platform-platform.subscription.delete-structure
- name: Amplify Platform Platform.Subscription.Expired Structure
  property_count: 2
  slug: amplify-platform-platform.subscription.expired-structure
- name: Amplify Platform Platform.Subscription.Update Structure
  property_count: 3
  slug: amplify-platform-platform.subscription.update-structure
- name: Amplify Platform Platform.Team.App.Add Structure
  property_count: 4
  slug: amplify-platform-platform.team.app.add-structure
- name: Amplify Platform Platform.Team.App.Remove Structure
  property_count: 4
  slug: amplify-platform-platform.team.app.remove-structure
- name: Amplify Platform Platform.Team.Create Structure
  property_count: 1
  slug: amplify-platform-platform.team.create-structure
- name: Amplify Platform Platform.Team.Default Structure
  property_count: 1
  slug: amplify-platform-platform.team.default-structure
- name: Amplify Platform Platform.Team.Remove Structure
  property_count: 2
  slug: amplify-platform-platform.team.remove-structure
- name: Amplify Platform Platform.Team.Update Structure
  property_count: 2
  slug: amplify-platform-platform.team.update-structure
- name: Amplify Platform Platform.Team.User.Add Structure
  property_count: 3
  slug: amplify-platform-platform.team.user.add-structure
- name: Amplify Platform Platform.Team.User.Remove Structure
  property_count: 2
  slug: amplify-platform-platform.team.user.remove-structure
- name: Amplify Platform Platform.Team.User.Role.Update Structure
  property_count: 3
  slug: amplify-platform-platform.team.user.role.update-structure
- name: Amplify Platform Platform.Terms.Accept Structure
  property_count: 0
  slug: amplify-platform-platform.terms.accept-structure
- name: Amplify Platform Platform.Usage.Report Structure
  property_count: 10
  slug: amplify-platform-platform.usage.report-structure
- name: Amplify Platform Platform.User.Impersonate Structure
  property_count: 0
  slug: amplify-platform-platform.user.impersonate-structure
- name: Amplify Platform Platform.User.Mfa.App.Add Structure
  property_count: 0
  slug: amplify-platform-platform.user.mfa.app.add-structure
- name: Amplify Platform Platform.User.Mfa.App.Remove Structure
  property_count: 0
  slug: amplify-platform-platform.user.mfa.app.remove-structure
- name: Amplify Platform Platform.User.Mfa.Disabled Structure
  property_count: 0
  slug: amplify-platform-platform.user.mfa.disabled-structure
- name: Amplify Platform Platform.User.Mfa.Enabled Structure
  property_count: 0
  slug: amplify-platform-platform.user.mfa.enabled-structure
- name: Amplify Platform Platform.User.Password.Change Structure
  property_count: 1
  slug: amplify-platform-platform.user.password.change-structure
- name: Amplify Platform Platform.User.Password.Reset Structure
  property_count: 0
  slug: amplify-platform-platform.user.password.reset-structure
- name: Amplify Platform Platform.User.Remove Structure
  property_count: 1
  slug: amplify-platform-platform.user.remove-structure
- name: Amplify Platform Platform.User.Social.Disable Structure
  property_count: 0
  slug: amplify-platform-platform.user.social.disable-structure
- name: Amplify Platform Platform.User.Social.Enable Structure
  property_count: 2
  slug: amplify-platform-platform.user.social.enable-structure
- name: Amplify Platform Platform.User.Unimpersonate Structure
  property_count: 0
  slug: amplify-platform-platform.user.unimpersonate-structure
- name: Amplify Platform Platform.User.Update Structure
  property_count: 1
  slug: amplify-platform-platform.user.update-structure
- name: Amplify Platform Provider Structure
  property_count: 40
  slug: amplify-platform-provider-structure
- name: Amplify Platform Response Metadata Structure
  property_count: 6
  slug: amplify-platform-response-metadata-structure
- name: Amplify Platform Role List Structure
  property_count: 0
  slug: amplify-platform-role-list-structure
- name: Amplify Platform Role Structure
  property_count: 16
  slug: amplify-platform-role-structure
- name: Amplify Platform Session Info Structure
  property_count: 25
  slug: amplify-platform-session-info-structure
- name: Amplify Platform Subscription List Structure
  property_count: 0
  slug: amplify-platform-subscription-list-structure
- name: Amplify Platform Subscription Structure
  property_count: 11
  slug: amplify-platform-subscription-structure
- name: Amplify Platform Team List Structure
  property_count: 0
  slug: amplify-platform-team-list-structure
- name: Amplify Platform Team Structure
  property_count: 10
  slug: amplify-platform-team-structure
- name: Amplify Platform Usage Entry List Structure
  property_count: 0
  slug: amplify-platform-usage-entry-list-structure
- name: Amplify Platform Usage Entry Structure
  property_count: 13
  slug: amplify-platform-usage-entry-structure
- name: Amplify Platform User Device List Structure
  property_count: 0
  slug: amplify-platform-user-device-list-structure
- name: Amplify Platform User Device Structure
  property_count: 9
  slug: amplify-platform-user-device-structure
- name: Amplify Platform User Structure
  property_count: 32
  slug: amplify-platform-user-structure
- name: Amplify Platform User Teams Structure
  property_count: 0
  slug: amplify-platform-user-teams-structure
- name: Axway Structure
  property_count: 0
  slug: axway-structure
jsonld:
- class_count: 38
  name: Axway Amplify Platform Context
  property_count: 686
  slug: axway-amplify-platform-context
- class_count: 106
  name: Axway Context
  property_count: 388
  slug: axway-context
layout: provider
modified: '2026-05-30'
name: Axway
nav: Providers
network: true
overview: 'Axway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Aca API, Activity API, Analytics API, and 30 more. Tagged areas include API Management, Enterprise, Integration, Security, and Managed File Transfer.


  The Axway catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Axway''s developer surface includes changelog, signup flow, authentication, developer portal, documentation, getting-started guide, developer console, and 45 more developer resources.'
plans:
- name: Axway Plans Pricing
  plan_count: 3
  slug: axway-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Axway Rate Limits
  slug: axway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Axway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: axway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Axway API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: axway-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Axway API Rules
  rule_count: 40
  severity_counts:
    error: 13
    hint: 0
    info: 9
    warn: 18
  slug: axway-spectral-rules
scopes:
- name: Axway Scopes
  scope_count: 1
  slug: axway-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode/implicit
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.0
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 76.7
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/axway/axway-2026-06-20T172828.png
security:
- kind: authentication
  name: Axway Authentication
  slug: axway-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Axway Domain Security
  slug: axway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Axway Trust Center
  slug: axway-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 1
skills:
- name: axway-delete-session
  slug: axway-delete-session
  url: https://artifacts.apis.io/axway/skills/axway-delete-session.md
slug: axway
solutions:
- description: Open banking, PSD2 compliance, and secure API-driven banking ecosystems.
  name: Financial Services
- description: Secure data exchange and API governance for healthcare providers and payers.
  name: Healthcare
- description: B2B integration, EDI, and trading partner automation for retail and logistics.
  name: Retail And Supply Chain
- description: Secure file transfer and API management for government agencies and compliance.
  name: Government
tags:
- API Management
- Enterprise
- Integration
- Security
- Managed File Transfer
- B2B Integration
- Financial Accounting
- Enterprise Integration
use_cases:
- description: Govern and manage APIs across distributed enterprise teams and environments.
  name: Enterprise API Management
- description: Automate partner data exchange with secure MFT and EDI workflows.
  name: B2B Integration
- description: Publish APIs to a marketplace with tiered subscription plans and usage billing.
  name: API Monetization
- description: Deliver live data updates to clients using event streaming APIs.
  name: Real-Time Data Streaming
- description: Implement open banking APIs compliant with PSD2 and regulatory requirements.
  name: Open Banking
- description: Securely integrate LLMs and AI models into enterprise workflows with policy-based governance.
  name: AI Integration
- description: Exchange mission-critical files across cloud and on-premises environments with compliance and audit trails.
  name: Managed File Transfer
- description: Connect trading partners with EDI, eInvoicing, and track-and-trace capabilities.
  name: Supply Chain Integration
website: https://www.axway.com/
---
