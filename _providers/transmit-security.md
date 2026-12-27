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
  - scopes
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Transmit Security Agentic Access
  operation_count: 78
  slug: transmit-security-agentic-access
  summary_line: 78 operations · 48 acting
api_count: 7
apis:
- description: 'No-code identity orchestration API and policy engine enabling dynamic identity flow composition, adaptive access control, and integration with third-party services through pre-built journey templates '
  name: Mosaic Orchestration API
  slug: mosaic-orchestration-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Applications API from Transmit Security — 14 operation(s) for applications.
  name: Transmit Security Applications API
  phrasing_intents:
  - id: setAssignedRoleGroups
    intent: Replace an organization's role groups on an app
    question: How do I replace the role groups assigned to an organization on an application?
  - id: getAssignedRoleGroups
    intent: List an organization's role groups on an app
    question: Which role groups have been added to an organization for an application?
  - id: setAssignedRolesAndGroups
    intent: Replace an organization's roles and role groups on an app
    question: How do I replace both roles and role groups assigned to an organization on an app?
  - id: getAssignedRolesAndGroups
    intent: List an organization's roles and role groups on an app
    question: Which roles and role groups have been added to an organization on an app?
  - id: createAppClient
    intent: Create a client for an application
    question: How do I register a new client for an application?
  - id: getAppClients
    intent: List an application's clients
    question: What clients exist for an application?
  - id: deleteAppClients
    intent: Delete all clients of an application
    question: How do I remove every client from an application?
  - id: getAppClientById
    intent: Get one client of an application
    question: How do I look up a single client by its ID on an app?
  phrasing_ops: 23
  slug: transmit-security-applications-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Auth API from Transmit Security — 10 operation(s) for auth.
  name: Transmit Security Auth API
  phrasing_intents:
  - id: sendMagicLinkEmail
    intent: Send an email magic link
    question: How do I send a magic link to a user?
  - id: authenticateMagicLink
    intent: Authenticate a user with an email magic link
    question: How do I turn the code from an email magic link into tokens?
  - id: sendOTP
    intent: Send an SMS or email one-time passcode
    question: How do I send a one-time passcode to a user by SMS or email?
  - id: authenticateOTP
    intent: Authenticate a user with an SMS or email passcode
    question: How do I validate a one-time passcode a user typed in?
  - id: SendEmail
    intent: Send a magic link by email with options
    question: Can I send a magic link to a user and create them automatically if they don't exist?
  - id: sendEmailOtp
    intent: Send an email one-time passcode
    question: How do I send a one-time passcode to a user's email address?
  - id: validateEmailOtp
    intent: Validate an email one-time passcode
    question: How do I validate the one-time passcode a user received by email?
  - id: sendSmsOtp
    intent: Send an SMS one-time passcode
    question: How do I send a one-time passcode to a user's phone number by SMS?
  phrasing_ops: 10
  slug: transmit-security-auth-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Manage API from Transmit Security — 1 operation(s) for manage.
  name: Transmit Security Manage API
  phrasing_intents:
  - id: deleteTenantUser
    intent: Delete a user and their data
    question: How do I remove a user and all their tenant and app data?
  phrasing_ops: 1
  slug: transmit-security-manage-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Organizations API from Transmit Security — 6 operation(s) for organizations.
  name: Transmit Security Organizations API
  phrasing_intents:
  - id: createOrganization
    intent: Create a business customer organization
    question: How do I onboard a new business customer as an organization?
  - id: getAllOrganizations
    intent: List business customer organizations
    question: Which business customers or partners are set up as organizations?
  - id: getOrganization
    intent: Get an organization by ID
    question: How do I look up one organization's details by ID?
  - id: updateOrganization
    intent: Update an organization's configuration
    question: How do I change an organization's domain or enable status?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete a business customer organization?
  - id: getOrganizationByName
    intent: Get an organization by name
    question: How do I find an organization by its name?
  - id: addAppsToOrganization
    intent: Add apps to an organization
    question: How do I give an organization access to more apps?
  - id: removeAppsFromOrganization
    intent: Remove apps from an organization
    question: How do I revoke an organization's access to certain apps?
  phrasing_ops: 10
  slug: transmit-security-organizations-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Recommendation API from Transmit Security — 3 operation(s) for recommendation.
  name: Transmit Security Recommendation API
  phrasing_intents:
  - id: getRiskRecommendation
    intent: Get a risk recommendation for an action
    question: What risk recommendation did the SDK give for a reported action?
  - id: createRule
    intent: Create a recommendation rule
    question: How do I create a rule that blocks high-risk actions?
  - id: getRules
    intent: List all recommendation rules
    question: Which recommendation rules are configured?
  - id: getRuleById
    intent: Get a recommendation rule
    question: What matcher and priority does a specific rule have?
  - id: updateRule
    intent: Update a recommendation rule
    question: How do I change the matcher on an existing rule?
  - id: deleteRule
    intent: Delete a recommendation rule
    question: How do I permanently remove a recommendation rule?
  phrasing_ops: 6
  slug: transmit-security-recommendation-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Token API from Transmit Security — 1 operation(s) for token.
  name: Transmit Security Token API
  phrasing_intents:
  - id: tokenExchange
    intent: Exchange a magic-link code for tokens
    question: How does a user finish logging in after clicking a magic link?
  phrasing_ops: 1
  slug: transmit-security-token-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Users API from Transmit Security — 18 operation(s) for users.
  name: Transmit Security Users API
  phrasing_intents:
  - id: getUsersCount
    intent: Count the users in my app
    question: How many users have I saved in Transmit?
  - id: createUser
    intent: Add a user to my application
    question: How do I add a new user to my app with an email and phone number?
  - id: getUsers
    intent: Search my application's users
    question: How do I find a user by email or phone number in Transmit?
  - id: getUserByIdentifier
    intent: Find a user by an identifier
    question: How do I look up a user by their username or external user ID?
  - id: getUserById
    intent: Get a user by user ID
    question: How do I fetch a user's profile when I already have their user ID?
  - id: updateUser
    intent: Update a user's attributes
    question: How do I change a user's phone number or address?
  - id: getUserGroups
    intent: List the groups a user belongs to
    question: Which groups is a particular user a member of?
  - id: getUserByEmail
    intent: Find a user by primary email
    question: How do I find a user using their primary email address?
  phrasing_ops: 21
  slug: transmit-security-users-api
- baseURL: https://api.transmitsecurity.io
  baseurl_source: declared
  description: The Verification API from Transmit Security — 6 operation(s) for verification.
  name: Transmit Security Verification API
  phrasing_intents:
  - id: createSession
    intent: Start a document verification session
    question: How do I start a new identity verification session from my backend?
  - id: getResult
    intent: Get the result of a verification session
    question: What did the user submit in a verification session and was it accepted?
  - id: deleteSession
    intent: Delete a verification session
    question: How do I delete a verification session and its collected data?
  - id: getImages
    intent: List images submitted in a session
    question: Which images did the user submit in a verification session?
  - id: getImage
    intent: Download a submitted image
    question: How do I download the actual image a user submitted?
  - id: getConsent
    intent: Check user consent for a session
    question: Did the user consent to data processing for a verification session?
  phrasing_ops: 6
  slug: transmit-security-verification-api
artifact_total: 52
collections:
- collection_type: postman
  name: One-Time Login Applications API
  slug: postman-transmit-security-applications-api
- collection_type: postman
  name: One-Time Login Applications Auth API
  slug: postman-transmit-security-auth-api
- collection_type: postman
  name: One-Time Login Applications Manage API
  slug: postman-transmit-security-manage-api
- collection_type: postman
  name: One-Time Login Applications Organizations API
  slug: postman-transmit-security-organizations-api
- collection_type: postman
  name: One-Time Login Applications Recommendation API
  slug: postman-transmit-security-recommendation-api
- collection_type: postman
  name: One-Time Login Applications Token API
  slug: postman-transmit-security-token-api
- collection_type: postman
  name: One-Time Login Applications Users API
  slug: postman-transmit-security-users-api
- collection_type: postman
  name: One-Time Login Applications Verification API
  slug: postman-transmit-security-verification-api
- collection_type: open
  name: One-Time Login Applications API
  slug: open-transmit-security-applications-api
- collection_type: open
  name: One-Time Login Applications Auth API
  slug: open-transmit-security-auth-api
- collection_type: open
  name: One-Time Login Applications Manage API
  slug: open-transmit-security-manage-api
- collection_type: open
  name: One-Time Login Applications Organizations API
  slug: open-transmit-security-organizations-api
- collection_type: open
  name: One-Time Login Applications Recommendation API
  slug: open-transmit-security-recommendation-api
- collection_type: open
  name: One-Time Login Applications Token API
  slug: open-transmit-security-token-api
- collection_type: open
  name: One-Time Login Applications Users API
  slug: open-transmit-security-users-api
- collection_type: open
  name: One-Time Login Applications Verification API
  slug: open-transmit-security-verification-api
common:
- group: auth
  href: https://artifacts.apis.io/transmit-security/well-known/transmit-security-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transmit-security-status-security.txt
- group: build
  href: https://artifacts.apis.io/transmit-security/integrations/transmit-security-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/transmit-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/transmit-security/capabilities/transmit-security-capability-edges.yml
  title: Transmit Security Business Capability Map
  type: CapabilityMap
  url: capabilities/transmit-security-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/rules/transmit-security-rules.yml
  title: ''
  type: Spectral
  url: rules/transmit-security-rules.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/rules/transmit-security-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/transmit-security-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/json-ld/transmit-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transmit-security-context.jsonld
- group: agent
  href: https://artifacts.apis.io/transmit-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/data-model/transmit-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transmit-security-data-model.yml
- group: operate
  href: https://artifacts.apis.io/transmit-security/changelog/transmit-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transmit-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/errors/transmit-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transmit-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/conformance/transmit-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transmit-security-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transmit-security/llms/transmit-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transmit-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/transmit-security/well-known/transmit-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transmit-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/transmit-security/hosts/transmit-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transmit-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/transmit-security/vendors/transmit-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transmit-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/transmit-security/packages/transmit-security-packages.yml
  title: ''
  type: Packages
  url: packages/transmit-security-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.transmitsecurity.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transmitsecurity.com/legal/privacy-policy-for-bindid
- group: company
  title: ''
  type: Newsroom
  url: https://transmitsecurity.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://transmitsecurity.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.transmitsecurity.com/guides/quick_start/enable_communication
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.transmitsecurity.io/risk-collect/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/transmit-security/overview
- group: agent
  href: https://artifacts.apis.io/transmit-security/agentic-access/transmit-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transmit-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/transmit-security/security/transmit-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transmit-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transmit-security/authentication/transmit-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transmit-security-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transmit-security/scopes/transmit-security-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/transmit-security-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://transmitsecurity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.transmitsecurity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TransmitSecurity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transmit-security
- group: other
  title: ''
  type: X
  url: https://x.com/transmitsec
- group: company
  title: ''
  type: Blog
  url: https://transmitsecurity.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://transmitsecurity.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.transmitsecurity.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.transmitsecurity.com/sdk-ref/platform/changelog
- group: build
  title: ''
  type: SDKs
  url: https://developer.transmitsecurity.com/sdk-ref/sdk_ref_intro
- group: commercial
  href: https://artifacts.apis.io/transmit-security/plans/transmit-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transmit-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/transmit-security/rate-limits/transmit-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transmit-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transmit-security/finops/transmit-security-finops.yml
  title: ''
  type: FinOps
  url: finops/transmit-security-finops.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/vocabulary/transmit-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transmit-security-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transmit-security/json-ld/transmit-security-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/transmit-security-context.jsonld
- group: other
  href: https://artifacts.apis.io/transmit-security/privacy/transmit-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transmit-security-privacy-policy.yml
created: '2026-06-12'
description: Transmit Security provides the Mosaic platform, a comprehensive CIAM (Customer Identity and Access Management) solution offering REST APIs for passkey and WebAuthn authentication, fraud detection and risk-based access control, identity orchestration, identity verification, and user journey management. The platform delivers unified identity management across customer, business, and workforce contexts through an API-first architecture with OAuth2 and JWT authentication. Mosaic serves leading banks, insurers, and retailers worldwide with region-specific deployments across the US, EU, Canada, and Australia, backed by a 99.99% uptime SLA.
examples:
- key_count: 4
  name: Transmit Security Fraud Prevention Recommendation Request Example
  slug: transmit-security-fraud-prevention-recommendation-request-example
- key_count: 6
  name: Transmit Security Identity Management Create User Example
  slug: transmit-security-identity-management-create-user-example
- key_count: 4
  name: Transmit Security Identity Verification Create Session Example
  slug: transmit-security-identity-verification-create-session-example
- key_count: 4
  name: Transmit Security Organizations Create Org Example
  slug: transmit-security-organizations-create-org-example
- key_count: 5
  name: Transmit Security Platform Administration Create App Example
  slug: transmit-security-platform-administration-create-app-example
finops:
- has_sources: true
  method: derived
  name: Transmit Security Finops
  primary_unit: 100k monthly active users
  service_category: ''
  slug: transmit-security-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transmit-security.png
json_schemas:
- name: Transmit Security One-Time Login Schemas
  property_count: 0
  slug: transmit-security-backend-authentication
- name: Transmit Security Recommendations Schemas
  property_count: 0
  slug: transmit-security-fraud-prevention
- name: Transmit Security Users Schemas
  property_count: 0
  slug: transmit-security-identity-management
- name: Transmit Security Document Verification Schemas
  property_count: 0
  slug: transmit-security-identity-verification
- name: Transmit Security One-Time Login Schemas
  property_count: 0
  slug: transmit-security-oidc-authentication
- name: Transmit Security Organizations Schemas
  property_count: 0
  slug: transmit-security-organizations
- name: Transmit Security Applications Schemas
  property_count: 0
  slug: transmit-security-platform-administration
jsonld:
- class_count: 204
  name: Transmit Security Context
  property_count: 0
  slug: transmit-security-context
layout: provider
modified: '2026-06-12'
name: Transmit Security
nav: Providers
network: true
overview: 'Transmit Security publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Auth API, Manage API, and 6 more. Tagged areas include CIAM, Identity, Authentication, Passkeys, and WebAuthn.


  The Transmit Security catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Transmit Security''s developer surface includes changelog, support, getting-started guide, authentication, documentation, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Transmit Security Plans Pricing
  plan_count: 4
  slug: transmit-security-plans-pricing
- name: Transmit Security Price Estimates
  plan_count: 0
  slug: transmit-security-price-estimates
random_paper: 15
rate_limits:
- limit_count: 4
  name: Transmit Security Rate Limits
  slug: transmit-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Transmit Security — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: transmit-security-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Transmit Security API Rules
  rule_count: 60
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 18
  slug: transmit-security-rules
scopes:
- name: Transmit Security Scopes
  scope_count: 4
  slug: transmit-security-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.09
  coverage:
    artifact_dirs: 41
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 61.0
    developer_ergonomics: 54.1
    discoverability: 92.9
    operational_transparency: 50.0
  previous_composite: 59.1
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/transmit-security/transmit-security-2026-06-20T195547.png
security:
- kind: authentication
  name: Transmit Security Authentication
  slug: transmit-security-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Transmit Security Domain Security
  slug: transmit-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: transmit-security-auth-magic-link-login
  slug: transmit-security-auth-magic-link-login
  url: https://artifacts.apis.io/transmit-security/skills/transmit-security-auth-magic-link-login.md
- name: transmit-security-create-and-retrieve-user
  slug: transmit-security-create-and-retrieve-user
  url: https://artifacts.apis.io/transmit-security/skills/transmit-security-create-and-retrieve-user.md
- name: transmit-security-create-organization-with-apps
  slug: transmit-security-create-organization-with-apps
  url: https://artifacts.apis.io/transmit-security/skills/transmit-security-create-organization-with-apps.md
- name: transmit-security-verify-session
  slug: transmit-security-verify-session
  url: https://artifacts.apis.io/transmit-security/skills/transmit-security-verify-session.md
slug: transmit-security
tags:
- CIAM
- Identity
- Authentication
- Passkeys
- WebAuthn
- Fraud Prevention
- Risk Management
- Identity Verification
- Orchestration
- Security
- SSO
website: https://transmitsecurity.com/
---
