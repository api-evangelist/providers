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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Amazon WorkSpaces Web Agentic Access
  operation_count: 77
  slug: amazon-workspaces-web-agentic-access
  summary_line: 77 operations · 51 acting
api_count: 14
apis:
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Portals API from Amazon WorkSpaces Web — 15 operation(s) for portals.
  name: Amazon WorkSpaces Web Portals API
  phrasing_intents:
  - id: CreatePortal
    intent: Create a web portal
    question: How do I create a new web portal for my users?
  - id: ListPortals
    intent: List web portals
    question: Which web portals have I set up in WorkSpaces Web?
  - id: GetPortal
    intent: Get a web portal's details
    question: What authentication type and instance type does a WorkSpaces Web portal use?
  - id: UpdatePortal
    intent: Update a web portal's settings
    question: Can I change the display name or maximum concurrent sessions of an existing web portal?
  - id: DeletePortal
    intent: Delete a web portal
    question: How do I permanently remove a web portal?
  - id: AssociateBrowserSettings
    intent: Attach browser settings to a portal
    question: How do I attach browser settings so users get a specific browser configuration?
  - id: DisassociateBrowserSettings
    intent: Detach browser settings from a portal
    question: What happens if I unassign browser settings from a portal?
  - id: ListIdentityProviders
    intent: List a portal's identity providers
    question: Which identity providers are configured for a web portal?
  phrasing_ops: 18
  slug: amazon-workspaces-web-portals-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon WorkSpaces Web — 2 operation(s) for tags.
  name: Amazon WorkSpaces Web Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a WorkSpaces Web resource
    question: What tags are attached to my WorkSpaces Web portal or other resource?
  - id: TagResource
    intent: Add tags to a WorkSpaces Web resource
    question: Can I attach new tags to a WorkSpaces Web resource?
  - id: UntagResource
    intent: Remove tags from a WorkSpaces Web resource
    question: Can I remove specific tags from a WorkSpaces Web resource?
  phrasing_ops: 3
  slug: amazon-workspaces-web-tags-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Browser Settings API from Amazon WorkSpaces Web — 2 operation(s) for browser settings.
  name: Amazon WorkSpaces Web Browser Settings API
  phrasing_intents:
  - id: CreateBrowserSettings
    intent: Create browser settings for a web portal
    question: How do I set Chrome Enterprise policies for users streaming a web portal?
  - id: ListBrowserSettings
    intent: List browser settings for web portals
    question: Which browser settings are configured for my web portals?
  - id: GetBrowserSettings
    intent: Get a browser settings resource
    question: What Chrome policies are set in one particular browser settings resource?
  - id: UpdateBrowserSettings
    intent: Update an existing browser settings resource
    question: How do I push a new Chrome policy to browser settings I already created?
  - id: DeleteBrowserSettings
    intent: Delete a browser settings resource
    question: Can I delete a browser settings resource I no longer need?
  - id: AssociateBrowserSettings
    intent: Link browser settings to a web portal
    question: How do I make a web portal use a specific browser settings resource?
  - id: DisassociateBrowserSettings
    intent: Unlink browser settings from a web portal
    question: How do I stop a web portal from using its linked browser settings?
  phrasing_ops: 7
  slug: amazon-workspaces-web-browser-settings-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Identity Providers API from Amazon WorkSpaces Web — 2 operation(s) for identity providers.
  name: Amazon WorkSpaces Web Identity Providers API
  phrasing_intents:
  - id: CreateIdentityProvider
    intent: Create an identity provider for a web portal
    question: How do I add a Google or SAML identity provider to a WorkSpaces Web portal?
  - id: GetIdentityProvider
    intent: Get a web portal's identity provider
    question: How do I see which identity provider an existing web portal uses?
  - id: UpdateIdentityProvider
    intent: Update a web portal's identity provider
    question: How do I rename an identity provider on my web portal?
  - id: DeleteIdentityProvider
    intent: Delete a web portal's identity provider
    question: How do I stop a web portal from using an identity provider?
  - id: ListIdentityProviders
    intent: List identity providers for a web portal
    question: Which identity providers are configured for my web portal?
  phrasing_ops: 5
  slug: amazon-workspaces-web-identity-providers-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Ip Access Settings API from Amazon WorkSpaces Web — 2 operation(s) for ip access settings.
  name: Amazon WorkSpaces Web Ip Access Settings API
  phrasing_intents:
  - id: CreateIpAccessSettings
    intent: Create IP access settings
    question: How do I restrict which IP addresses can reach my web portals?
  - id: ListIpAccessSettings
    intent: List IP access settings
    question: Which IP access settings are configured for my web portals?
  - id: GetIpAccessSettings
    intent: Get IP access settings by ARN
    question: What IP rules does a specific IP access settings resource contain?
  - id: UpdateIpAccessSettings
    intent: Update IP access settings
    question: Can I change the IP rules in existing access settings?
  - id: DeleteIpAccessSettings
    intent: Delete IP access settings
    question: Can I permanently delete an IP access settings resource I no longer need?
  - id: AssociateIpAccessSettings
    intent: Associate IP access settings with a portal
    question: How do I apply IP access settings to a web portal?
  - id: DisassociateIpAccessSettings
    intent: Remove IP access settings from a portal
    question: Can I detach IP access settings from a web portal without deleting the settings?
  phrasing_ops: 7
  slug: amazon-workspaces-web-ip-access-settings-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Network Settings API from Amazon WorkSpaces Web — 2 operation(s) for network settings.
  name: Amazon WorkSpaces Web Network Settings API
  phrasing_intents:
  - id: CreateNetworkSettings
    intent: Create WorkSpaces Web network settings
    question: How do I let streaming instances connect to my VPC for WorkSpaces Web?
  - id: ListNetworkSettings
    intent: List WorkSpaces Web network settings
    question: Which network settings are configured for my WorkSpaces Web portals?
  - id: GetNetworkSettings
    intent: Get details of one network settings resource
    question: Which VPC, subnets and security groups does a specific network settings resource use?
  - id: UpdateNetworkSettings
    intent: Update a web portal's network settings
    question: Can I change the VPC or subnets on existing network settings?
  - id: DeleteNetworkSettings
    intent: Delete a network settings resource
    question: How do I permanently delete a network settings resource?
  - id: AssociateNetworkSettings
    intent: Associate network settings with a portal
    question: How do I attach network settings to a web portal so it can reach my VPC?
  - id: DisassociateNetworkSettings
    intent: Remove network settings from a portal
    question: Can I detach network settings from a web portal?
  phrasing_ops: 7
  slug: amazon-workspaces-web-network-settings-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Portal Idp API from Amazon WorkSpaces Web — 1 operation(s) for portal idp.
  name: Amazon WorkSpaces Web Portal Idp API
  phrasing_intents:
  - id: GetPortalServiceProviderMetadata
    intent: Get a web portal's service provider metadata
    question: What service provider metadata does a WorkSpaces Web portal publish for SAML setup?
  phrasing_ops: 1
  slug: amazon-workspaces-web-portal-idp-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Trust Stores API from Amazon WorkSpaces Web — 4 operation(s) for trust stores.
  name: Amazon WorkSpaces Web Trust Stores API
  phrasing_intents:
  - id: AssociateTrustStore
    intent: Associate a trust store with a web portal
    question: How do I make a web portal use my own trust store?
  - id: DisassociateTrustStore
    intent: Disassociate a trust store from a web portal
    question: How do I stop a web portal from using its trust store?
  - id: CreateTrustStore
    intent: Create a trust store
    question: How do I create a trust store for internal certificates?
  - id: ListTrustStores
    intent: List trust stores
    question: Which trust stores have I created?
  - id: GetTrustStore
    intent: Get a trust store's details
    question: What are the details of a particular trust store?
  - id: UpdateTrustStore
    intent: Add or remove certificates in a trust store
    question: How do I add CA certificates to an existing trust store?
  - id: DeleteTrustStore
    intent: Delete a trust store
    question: Can I delete a trust store I no longer need?
  - id: GetTrustStoreCertificate
    intent: Get a trust store certificate by thumbprint
    question: Can I retrieve one certificate from a trust store by its thumbprint?
  phrasing_ops: 9
  slug: amazon-workspaces-web-trust-stores-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The User Access Logging Settings API from Amazon WorkSpaces Web — 2 operation(s) for user access logging settings.
  name: Amazon WorkSpaces Web User Access Logging Settings API
  phrasing_intents:
  - id: AssociateUserAccessLoggingSettings
    intent: Associate logging settings with a portal
    question: How do I start recording user access logs for my web portal?
  - id: DisassociateUserAccessLoggingSettings
    intent: Remove logging settings from a portal
    question: How do I stop recording user access logs for a portal?
  - id: CreateUserAccessLoggingSettings
    intent: Create user access logging settings
    question: How do I create user access logging settings that send logs to a Kinesis stream?
  - id: ListUserAccessLoggingSettings
    intent: List user access logging settings
    question: Which user access logging settings have I created?
  - id: GetUserAccessLoggingSettings
    intent: Get user access logging settings
    question: How do I view the details of one user access logging settings resource?
  - id: UpdateUserAccessLoggingSettings
    intent: Update user access logging settings
    question: How do I send user access logs to a different Kinesis stream?
  - id: DeleteUserAccessLoggingSettings
    intent: Delete user access logging settings
    question: How do I delete user access logging settings I no longer need?
  phrasing_ops: 7
  slug: amazon-workspaces-web-user-access-logging-settings-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The User Settings API from Amazon WorkSpaces Web — 2 operation(s) for user settings.
  name: Amazon WorkSpaces Web User Settings API
  phrasing_intents:
  - id: AssociateUserSettings
    intent: Associate user settings with a web portal
    question: How do I make a web portal use a particular user setting bundle?
  - id: DisassociateUserSettings
    intent: Disassociate user settings from a web portal
    question: How do I stop a web portal from using a user setting bundle?
  - id: CreateUserSettings
    intent: Create user settings for a portal
    question: How do I create user settings that control what users can copy or paste?
  - id: ListUserSettings
    intent: List user settings
    question: Which user settings have I created?
  - id: GetUserSettings
    intent: Get a web portal's user settings
    question: What copy and paste settings does a web portal's user settings bundle have?
  - id: UpdateUserSettings
    intent: Update user settings
    question: How do I let web portal users copy text into their local clipboard?
  - id: DeleteUserSettings
    intent: Delete user settings
    question: How do I remove a user settings bundle I no longer use?
  phrasing_ops: 7
  slug: amazon-workspaces-web-user-settings-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Web Dataprotectionsettings API from Amazon WorkSpaces Web — 3 operation(s) for workspaces web dataprotectionsettings.
  name: Amazon WorkSpaces Web Workspaces Web Dataprotectionsettings API
  phrasing_intents:
  - id: CreateDataProtectionSettings
    intent: Create data protection settings
    question: How do I create a new data protection settings resource for a portal?
  - id: ListDataProtectionSettings
    intent: List data protection settings
    question: What data protection settings are available for my WorkSpaces Web portals?
  - id: GetDataProtectionSettings
    intent: Get a data protection settings resource
    question: What inline redaction and data protection settings are applied to my web portal?
  - id: UpdateDataProtectionSettings
    intent: Update data protection settings
    question: How do I change the inline redaction configuration on existing data protection settings?
  - id: DeleteDataProtectionSettings
    intent: Delete data protection settings
    question: How do I permanently remove a data protection settings resource?
  - id: AssociateDataProtectionSettings
    intent: Apply data protection settings to a portal
    question: How do I turn on inline redaction for users of a web portal?
  - id: DisassociateDataProtectionSettings
    intent: Remove data protection settings from a portal
    question: How do I stop inline redaction on a portal?
  phrasing_ops: 7
  slug: amazon-workspaces-web-dataprotectionsettings-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Web Operations API from Amazon WorkSpaces Web — 3 operation(s) for workspaces web operations.
  name: Amazon WorkSpaces Web Workspaces Web Operations API
  phrasing_intents:
  - id: AssociateSessionLogger
    intent: Attach a session logger to a portal
    question: How do I start logging sessions for my web portal?
  - id: DisassociateSessionLogger
    intent: Stop logging sessions on a portal
    question: Can I stop recording browser sessions on a web portal?
  - id: GetTrustStoreCertificate
    intent: Get one certificate from a trust store
    question: What does one certificate in a web portal trust store look like?
  - id: ListTrustStoreCertificates
    intent: List certificates in a trust store
    question: Which certificates are trusted in a web portal's trust store?
  phrasing_ops: 4
  slug: amazon-workspaces-web-operations-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Web Sessionloggers API from Amazon WorkSpaces Web — 2 operation(s) for workspaces web sessionloggers.
  name: Amazon WorkSpaces Web Workspaces Web Sessionloggers API
  phrasing_intents:
  - id: AssociateSessionLogger
    intent: Attach a session logger to a portal
    question: How do I record user sessions in a web portal?
  - id: DisassociateSessionLogger
    intent: Detach a session logger from a portal
    question: Can I stop a portal from sending sessions to a logger?
  - id: CreateSessionLogger
    intent: Create a session logger
    question: How do I start recording sessions with a new session logger?
  - id: ListSessionLoggers
    intent: List session logger resources
    question: Which session logger resources are available?
  - id: GetSessionLogger
    intent: Get a session logger's details
    question: What are the configuration settings of a session logger?
  - id: UpdateSessionLogger
    intent: Update a session logger
    question: Can I change the log configuration of a session logger?
  - id: DeleteSessionLogger
    intent: Delete a session logger
    question: Is it possible to permanently remove a session logger?
  phrasing_ops: 7
  slug: amazon-workspaces-web-sessionloggers-api
- baseURL: https://workspaces-web.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Web Sessions API from Amazon WorkSpaces Web — 2 operation(s) for workspaces web sessions.
  name: Amazon WorkSpaces Web Workspaces Web Sessions API
  phrasing_intents:
  - id: ExpireSession
    intent: End a secure browser session
    question: How do I end a user's active secure browser session?
  - id: GetSession
    intent: Get a secure browser session
    question: What are the details of one secure browser session?
  - id: ListSessions
    intent: List secure browser sessions
    question: Which secure browser sessions are active on a portal?
  phrasing_ops: 3
  slug: amazon-workspaces-web-sessions-api
artifact_total: 605
collections:
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings API
  slug: postman-amazon-workspaces-web-browsersettings-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings IdentityProviders API
  slug: postman-amazon-workspaces-web-identityproviders-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings IpAccessSettings API
  slug: postman-amazon-workspaces-web-ipaccesssettings-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings NetworkSettings API
  slug: postman-amazon-workspaces-web-networksettings-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings PortalIdp API
  slug: postman-amazon-workspaces-web-portalidp-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings Portals API
  slug: postman-amazon-workspaces-web-portals-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings Tags API
  slug: postman-amazon-workspaces-web-tags-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings TrustStores API
  slug: postman-amazon-workspaces-web-truststores-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings UserAccessLoggingSettings API
  slug: postman-amazon-workspaces-web-useraccessloggingsettings-api
- collection_type: postman
  name: Amazon WorkSpaces Web BrowserSettings UserSettings API
  slug: postman-amazon-workspaces-web-usersettings-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings API
  slug: open-amazon-workspaces-web-browsersettings-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings IdentityProviders API
  slug: open-amazon-workspaces-web-identityproviders-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings IpAccessSettings API
  slug: open-amazon-workspaces-web-ipaccesssettings-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings NetworkSettings API
  slug: open-amazon-workspaces-web-networksettings-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings PortalIdp API
  slug: open-amazon-workspaces-web-portalidp-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings Portals API
  slug: open-amazon-workspaces-web-portals-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings Tags API
  slug: open-amazon-workspaces-web-tags-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings TrustStores API
  slug: open-amazon-workspaces-web-truststores-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings UserAccessLoggingSettings API
  slug: open-amazon-workspaces-web-useraccessloggingsettings-api
- collection_type: open
  name: Amazon WorkSpaces Web BrowserSettings UserSettings API
  slug: open-amazon-workspaces-web-usersettings-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/rules/amazon-workspaces-web-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-workspaces-web-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/rules/amazon-workspaces-web-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-workspaces-web-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/rules/amazon-workspaces-web-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-workspaces-web-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/vocabulary/amazon-workspaces-web-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-workspaces-web-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/data-model/amazon-workspaces-web-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-workspaces-web-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-workspaces-web/cli/amazon-workspaces-web-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-workspaces-web-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-workspaces-web/changelog/amazon-workspaces-web-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-workspaces-web-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/conventions/amazon-workspaces-web-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-workspaces-web-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/conventions/amazon-workspaces-web-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-workspaces-web-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/workspaces-web/latest/adminguide/doc-history.html
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/lifecycle/amazon-workspaces-web-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-workspaces-web-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/errors/amazon-workspaces-web-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-workspaces-web-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/errors/amazon-workspaces-web-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-workspaces-web-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/conformance/amazon-workspaces-web-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-workspaces-web-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-workspaces-web/llms/amazon-workspaces-web-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-workspaces-web-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces-web/well-known/amazon-workspaces-web-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-workspaces-web-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-workspaces-web/well-known/amazon-workspaces-web-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-workspaces-web-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces-web/hosts/amazon-workspaces-web-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-workspaces-web-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces-web/vendors/amazon-workspaces-web-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-workspaces-web-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-workspaces-web/packages/amazon-workspaces-web-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-workspaces-web-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-workspaces-web/packages/amazon-workspaces-web-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-workspaces-web-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/workspaces-web/latest/adminguide/setup-vpc.html
- group: commercial
  href: https://artifacts.apis.io/amazon-workspaces-web/plans/amazon-workspaces-web-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-workspaces-web-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-workspaces-web/rate-limits/amazon-workspaces-web-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-workspaces-web-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-workspaces-web/finops/amazon-workspaces-web-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-workspaces-web-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces-web/capabilities/amazon-workspaces-web-capability-edges.yml
  title: Amazon WorkSpaces Web Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-workspaces-web-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-workspaces-web/overview
- group: agent
  href: https://artifacts.apis.io/amazon-workspaces-web/agentic-access/amazon-workspaces-web-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-workspaces-web-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces-web/security/amazon-workspaces-web-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-workspaces-web-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces-web/security/amazon-workspaces-web-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-workspaces-web-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces-web/security/amazon-workspaces-web-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-workspaces-web-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces-web/authentication/amazon-workspaces-web-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-workspaces-web-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/desktop-and-application-streaming/feed/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/workspaces/web/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/workspaces-web/latest/adminguide/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/workspaces-web/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/rules/amazon-workspaces-web-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-workspaces-web-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces-web/vocabulary/amazon-workspaces-web-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-workspaces-web-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-workspaces-web/terms/amazon-workspaces-web-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-workspaces-web-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces-web/eligibility/amazon-workspaces-web-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-workspaces-web-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-workspaces-web/ai-preferences/amazon-workspaces-web-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-workspaces-web-ai-preferences.yml
created: '2026-03-16'
description: Amazon WorkSpaces Web is a purpose-built, low-cost, fully managed service that enables secure browser access to internal websites and SaaS applications. It provides persistent browser sessions with built-in security controls, preventing users from downloading content to local devices while maintaining a seamless browsing experience. The service offers 58 API operations for managing portals, user settings, browser policies, network settings, trust stores, and IP access controls.
examples:
- key_count: 2
  name: Workspaces Web Associate Browser Settings Response Example
  slug: workspaces-web-associate-browser-settings-response-example
- key_count: 2
  name: Workspaces Web Associate Ip Access Settings Response Example
  slug: workspaces-web-associate-ip-access-settings-response-example
- key_count: 2
  name: Workspaces Web Associate Network Settings Response Example
  slug: workspaces-web-associate-network-settings-response-example
- key_count: 2
  name: Workspaces Web Associate Trust Store Response Example
  slug: workspaces-web-associate-trust-store-response-example
- key_count: 2
  name: Workspaces Web Associate User Access Logging Settings Response Example
  slug: workspaces-web-associate-user-access-logging-settings-response-example
- key_count: 2
  name: Workspaces Web Associate User Settings Response Example
  slug: workspaces-web-associate-user-settings-response-example
- key_count: 3
  name: Workspaces Web Browser Settings Example
  slug: workspaces-web-browser-settings-example
- key_count: 1
  name: Workspaces Web Browser Settings Summary Example
  slug: workspaces-web-browser-settings-summary-example
- key_count: 6
  name: Workspaces Web Certificate Example
  slug: workspaces-web-certificate-example
- key_count: 5
  name: Workspaces Web Certificate Summary Example
  slug: workspaces-web-certificate-summary-example
- key_count: 5
  name: Workspaces Web Create Browser Settings Request Example
  slug: workspaces-web-create-browser-settings-request-example
- key_count: 1
  name: Workspaces Web Create Browser Settings Response Example
  slug: workspaces-web-create-browser-settings-response-example
- key_count: 5
  name: Workspaces Web Create Identity Provider Request Example
  slug: workspaces-web-create-identity-provider-request-example
- key_count: 1
  name: Workspaces Web Create Identity Provider Response Example
  slug: workspaces-web-create-identity-provider-response-example
- key_count: 7
  name: Workspaces Web Create Ip Access Settings Request Example
  slug: workspaces-web-create-ip-access-settings-request-example
- key_count: 1
  name: Workspaces Web Create Ip Access Settings Response Example
  slug: workspaces-web-create-ip-access-settings-response-example
- key_count: 5
  name: Workspaces Web Create Network Settings Request Example
  slug: workspaces-web-create-network-settings-request-example
- key_count: 1
  name: Workspaces Web Create Network Settings Response Example
  slug: workspaces-web-create-network-settings-response-example
- key_count: 6
  name: Workspaces Web Create Portal Request Example
  slug: workspaces-web-create-portal-request-example
- key_count: 2
  name: Workspaces Web Create Portal Response Example
  slug: workspaces-web-create-portal-response-example
- key_count: 3
  name: Workspaces Web Create Trust Store Request Example
  slug: workspaces-web-create-trust-store-request-example
- key_count: 1
  name: Workspaces Web Create Trust Store Response Example
  slug: workspaces-web-create-trust-store-response-example
- key_count: 3
  name: Workspaces Web Create User Access Logging Settings Request Example
  slug: workspaces-web-create-user-access-logging-settings-request-example
- key_count: 1
  name: Workspaces Web Create User Access Logging Settings Response Example
  slug: workspaces-web-create-user-access-logging-settings-response-example
- key_count: 9
  name: Workspaces Web Create User Settings Request Example
  slug: workspaces-web-create-user-settings-request-example
- key_count: 1
  name: Workspaces Web Create User Settings Response Example
  slug: workspaces-web-create-user-settings-response-example
- key_count: 1
  name: Workspaces Web Get Browser Settings Response Example
  slug: workspaces-web-get-browser-settings-response-example
- key_count: 1
  name: Workspaces Web Get Identity Provider Response Example
  slug: workspaces-web-get-identity-provider-response-example
- key_count: 1
  name: Workspaces Web Get Ip Access Settings Response Example
  slug: workspaces-web-get-ip-access-settings-response-example
- key_count: 1
  name: Workspaces Web Get Network Settings Response Example
  slug: workspaces-web-get-network-settings-response-example
- key_count: 1
  name: Workspaces Web Get Portal Response Example
  slug: workspaces-web-get-portal-response-example
- key_count: 2
  name: Workspaces Web Get Portal Service Provider Metadata Response Example
  slug: workspaces-web-get-portal-service-provider-metadata-response-example
- key_count: 2
  name: Workspaces Web Get Trust Store Certificate Response Example
  slug: workspaces-web-get-trust-store-certificate-response-example
- key_count: 1
  name: Workspaces Web Get Trust Store Response Example
  slug: workspaces-web-get-trust-store-response-example
- key_count: 1
  name: Workspaces Web Get User Access Logging Settings Response Example
  slug: workspaces-web-get-user-access-logging-settings-response-example
- key_count: 1
  name: Workspaces Web Get User Settings Response Example
  slug: workspaces-web-get-user-settings-response-example
- key_count: 4
  name: Workspaces Web Identity Provider Example
  slug: workspaces-web-identity-provider-example
- key_count: 3
  name: Workspaces Web Identity Provider Summary Example
  slug: workspaces-web-identity-provider-summary-example
- key_count: 6
  name: Workspaces Web Ip Access Settings Example
  slug: workspaces-web-ip-access-settings-example
- key_count: 4
  name: Workspaces Web Ip Access Settings Summary Example
  slug: workspaces-web-ip-access-settings-summary-example
- key_count: 2
  name: Workspaces Web Ip Rule Example
  slug: workspaces-web-ip-rule-example
- key_count: 2
  name: Workspaces Web List Browser Settings Response Example
  slug: workspaces-web-list-browser-settings-response-example
- key_count: 2
  name: Workspaces Web List Identity Providers Response Example
  slug: workspaces-web-list-identity-providers-response-example
- key_count: 2
  name: Workspaces Web List Ip Access Settings Response Example
  slug: workspaces-web-list-ip-access-settings-response-example
- key_count: 2
  name: Workspaces Web List Network Settings Response Example
  slug: workspaces-web-list-network-settings-response-example
- key_count: 2
  name: Workspaces Web List Portals Response Example
  slug: workspaces-web-list-portals-response-example
- key_count: 1
  name: Workspaces Web List Tags For Resource Response Example
  slug: workspaces-web-list-tags-for-resource-response-example
- key_count: 3
  name: Workspaces Web List Trust Store Certificates Response Example
  slug: workspaces-web-list-trust-store-certificates-response-example
- key_count: 2
  name: Workspaces Web List Trust Stores Response Example
  slug: workspaces-web-list-trust-stores-response-example
- key_count: 2
  name: Workspaces Web List User Access Logging Settings Response Example
  slug: workspaces-web-list-user-access-logging-settings-response-example
- key_count: 2
  name: Workspaces Web List User Settings Response Example
  slug: workspaces-web-list-user-settings-response-example
- key_count: 5
  name: Workspaces Web Network Settings Example
  slug: workspaces-web-network-settings-example
- key_count: 2
  name: Workspaces Web Network Settings Summary Example
  slug: workspaces-web-network-settings-summary-example
- key_count: 15
  name: Workspaces Web Portal Example
  slug: workspaces-web-portal-example
- key_count: 14
  name: Workspaces Web Portal Summary Example
  slug: workspaces-web-portal-summary-example
- key_count: 2
  name: Workspaces Web Tag Example
  slug: workspaces-web-tag-example
- key_count: 2
  name: Workspaces Web Tag Resource Request Example
  slug: workspaces-web-tag-resource-request-example
- key_count: 2
  name: Workspaces Web Trust Store Example
  slug: workspaces-web-trust-store-example
- key_count: 1
  name: Workspaces Web Trust Store Summary Example
  slug: workspaces-web-trust-store-summary-example
- key_count: 2
  name: Workspaces Web Update Browser Settings Request Example
  slug: workspaces-web-update-browser-settings-request-example
- key_count: 1
  name: Workspaces Web Update Browser Settings Response Example
  slug: workspaces-web-update-browser-settings-response-example
- key_count: 4
  name: Workspaces Web Update Identity Provider Request Example
  slug: workspaces-web-update-identity-provider-request-example
- key_count: 1
  name: Workspaces Web Update Identity Provider Response Example
  slug: workspaces-web-update-identity-provider-response-example
- key_count: 4
  name: Workspaces Web Update Ip Access Settings Request Example
  slug: workspaces-web-update-ip-access-settings-request-example
- key_count: 1
  name: Workspaces Web Update Ip Access Settings Response Example
  slug: workspaces-web-update-ip-access-settings-response-example
- key_count: 4
  name: Workspaces Web Update Network Settings Request Example
  slug: workspaces-web-update-network-settings-request-example
- key_count: 1
  name: Workspaces Web Update Network Settings Response Example
  slug: workspaces-web-update-network-settings-response-example
- key_count: 2
  name: Workspaces Web Update Portal Request Example
  slug: workspaces-web-update-portal-request-example
- key_count: 1
  name: Workspaces Web Update Portal Response Example
  slug: workspaces-web-update-portal-response-example
- key_count: 3
  name: Workspaces Web Update Trust Store Request Example
  slug: workspaces-web-update-trust-store-request-example
- key_count: 1
  name: Workspaces Web Update Trust Store Response Example
  slug: workspaces-web-update-trust-store-response-example
- key_count: 2
  name: Workspaces Web Update User Access Logging Settings Request Example
  slug: workspaces-web-update-user-access-logging-settings-request-example
- key_count: 1
  name: Workspaces Web Update User Access Logging Settings Response Example
  slug: workspaces-web-update-user-access-logging-settings-response-example
- key_count: 8
  name: Workspaces Web Update User Settings Request Example
  slug: workspaces-web-update-user-settings-request-example
- key_count: 1
  name: Workspaces Web Update User Settings Response Example
  slug: workspaces-web-update-user-settings-response-example
- key_count: 3
  name: Workspaces Web User Access Logging Settings Example
  slug: workspaces-web-user-access-logging-settings-example
- key_count: 2
  name: Workspaces Web User Access Logging Settings Summary Example
  slug: workspaces-web-user-access-logging-settings-summary-example
- key_count: 9
  name: Workspaces Web User Settings Example
  slug: workspaces-web-user-settings-example
- key_count: 8
  name: Workspaces Web User Settings Summary Example
  slug: workspaces-web-user-settings-summary-example
features:
- description: Purpose-built browser portals that provide secure access to internal websites and SaaS applications without VPN requirements.
  name: Secure Browser Portals
- description: Built-in controls to prevent users from downloading, uploading, printing, or copying content to local devices.
  name: Data Loss Prevention Controls
- description: Configurable browser policies to control features like clipboard access, printing, and file transfers at the organizational level.
  name: Browser Policy Management
- description: VPC-based network settings to isolate browser sessions within enterprise network boundaries with security group controls.
  name: Network Isolation
- description: SSL certificate trust stores for validating internal website certificates in secure browser sessions.
  name: Trust Store Management
- description: IP-based access rules to restrict portal access to specific corporate IP ranges or geographic locations.
  name: IP Access Controls
- description: Detailed session logging for audit and compliance purposes with integration to Kinesis data streams.
  name: User Access Logging
- description: SAML-based identity provider integration for single sign-on to secure browser portal sessions.
  name: Identity Integration
finops:
- has_sources: true
  method: derived
  name: Amazon WorkSpaces Web Finops
  primary_unit: monthly active user
  service_category: ''
  slug: amazon-workspaces-web-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-workspaces-web.png
integrations:
- description: Single sign-on integration for WorkSpaces Web portal authentication.
  name: AWS IAM Identity Center
- description: User access logging integration to stream session data for analysis.
  name: Amazon Kinesis
- description: Encryption key management for browser settings and data at rest.
  name: AWS KMS
- description: VPC integration for network isolation of browser sessions.
  name: Amazon VPC
- description: Certificate management for trust store and SSL configurations.
  name: AWS Certificate Manager
json_schemas:
- name: AssociateBrowserSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-browser-settings-request
- name: AssociateBrowserSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-browser-settings-response
- name: AssociateDataProtectionSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-data-protection-settings-request
- name: AssociateDataProtectionSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-data-protection-settings-response
- name: AssociateIpAccessSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-ip-access-settings-request
- name: AssociateIpAccessSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-ip-access-settings-response
- name: AssociateNetworkSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-network-settings-request
- name: AssociateNetworkSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-network-settings-response
- name: AssociateSessionLoggerRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-session-logger-request
- name: AssociateSessionLoggerResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-session-logger-response
- name: AssociateTrustStoreRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-trust-store-request
- name: AssociateTrustStoreResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-trust-store-response
- name: AssociateUserAccessLoggingSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-user-access-logging-settings-request
- name: AssociateUserAccessLoggingSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-user-access-logging-settings-response
- name: AssociateUserSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-associate-user-settings-request
- name: AssociateUserSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-associate-user-settings-response
- name: CreateBrowserSettingsRequest
  property_count: 6
  slug: amazon-workspaces-web-create-browser-settings-request
- name: CreateDataProtectionSettingsRequest
  property_count: 7
  slug: amazon-workspaces-web-create-data-protection-settings-request
- name: CreateIdentityProviderRequest
  property_count: 6
  slug: amazon-workspaces-web-create-identity-provider-request
- name: CreateIdentityProviderResponse
  property_count: 1
  slug: amazon-workspaces-web-create-identity-provider-response
- name: CreateIpAccessSettingsRequest
  property_count: 7
  slug: amazon-workspaces-web-create-ip-access-settings-request
- name: CreateNetworkSettingsRequest
  property_count: 5
  slug: amazon-workspaces-web-create-network-settings-request
- name: CreateSessionLoggerRequest
  property_count: 7
  slug: amazon-workspaces-web-create-session-logger-request
- name: CreateTrustStoreRequest
  property_count: 3
  slug: amazon-workspaces-web-create-trust-store-request
- name: CreateUserAccessLoggingSettingsRequest
  property_count: 3
  slug: amazon-workspaces-web-create-user-access-logging-settings-request
- name: CreateUserSettingsRequest
  property_count: 16
  slug: amazon-workspaces-web-create-user-settings-request
- name: DeleteIdentityProviderRequest
  property_count: 1
  slug: amazon-workspaces-web-delete-identity-provider-request
- name: ExpireSessionRequest
  property_count: 2
  slug: amazon-workspaces-web-expire-session-request
- name: ExpireSessionResponse
  property_count: 0
  slug: amazon-workspaces-web-expire-session-response
- name: GetPortalServiceProviderMetadataRequest
  property_count: 1
  slug: amazon-workspaces-web-get-portal-service-provider-metadata-request
- name: GetPortalServiceProviderMetadataResponse
  property_count: 2
  slug: amazon-workspaces-web-get-portal-service-provider-metadata-response
- name: GetSessionRequest
  property_count: 2
  slug: amazon-workspaces-web-get-session-request
- name: GetSessionResponse
  property_count: 1
  slug: amazon-workspaces-web-get-session-response
- name: GetTrustStoreCertificateRequest
  property_count: 2
  slug: amazon-workspaces-web-get-trust-store-certificate-request
- name: ListBrowserSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-list-browser-settings-request
- name: ListBrowserSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-browser-settings-response
- name: ListDataProtectionSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-list-data-protection-settings-request
- name: ListDataProtectionSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-data-protection-settings-response
- name: ListIdentityProvidersRequest
  property_count: 3
  slug: amazon-workspaces-web-list-identity-providers-request
- name: ListIdentityProvidersResponse
  property_count: 2
  slug: amazon-workspaces-web-list-identity-providers-response
- name: ListIpAccessSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-list-ip-access-settings-request
- name: ListIpAccessSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-ip-access-settings-response
- name: ListNetworkSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-list-network-settings-request
- name: ListNetworkSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-network-settings-response
- name: ListSessionLoggersRequest
  property_count: 2
  slug: amazon-workspaces-web-list-session-loggers-request
- name: ListSessionLoggersResponse
  property_count: 2
  slug: amazon-workspaces-web-list-session-loggers-response
- name: ListSessionsRequest
  property_count: 7
  slug: amazon-workspaces-web-list-sessions-request
- name: ListSessionsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-sessions-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-workspaces-web-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-workspaces-web-list-tags-for-resource-response
- name: ListTrustStoreCertificatesRequest
  property_count: 3
  slug: amazon-workspaces-web-list-trust-store-certificates-request
- name: ListTrustStoreCertificatesResponse
  property_count: 3
  slug: amazon-workspaces-web-list-trust-store-certificates-response
- name: ListTrustStoresRequest
  property_count: 2
  slug: amazon-workspaces-web-list-trust-stores-request
- name: ListTrustStoresResponse
  property_count: 2
  slug: amazon-workspaces-web-list-trust-stores-response
- name: ListUserAccessLoggingSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-list-user-access-logging-settings-request
- name: ListUserAccessLoggingSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-user-access-logging-settings-response
- name: ListUserSettingsRequest
  property_count: 2
  slug: amazon-workspaces-web-list-user-settings-request
- name: ListUserSettingsResponse
  property_count: 2
  slug: amazon-workspaces-web-list-user-settings-response
- name: TagResourceRequest
  property_count: 3
  slug: amazon-workspaces-web-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-workspaces-web-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-workspaces-web-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-workspaces-web-untag-resource-response
- name: UpdateBrowserSettingsRequest
  property_count: 4
  slug: amazon-workspaces-web-update-browser-settings-request
- name: UpdateDataProtectionSettingsRequest
  property_count: 5
  slug: amazon-workspaces-web-update-data-protection-settings-request
- name: UpdateIdentityProviderRequest
  property_count: 5
  slug: amazon-workspaces-web-update-identity-provider-request
- name: UpdateIpAccessSettingsRequest
  property_count: 5
  slug: amazon-workspaces-web-update-ip-access-settings-request
- name: UpdateNetworkSettingsRequest
  property_count: 5
  slug: amazon-workspaces-web-update-network-settings-request
- name: UpdateSessionLoggerRequest
  property_count: 4
  slug: amazon-workspaces-web-update-session-logger-request
- name: UpdateTrustStoreRequest
  property_count: 4
  slug: amazon-workspaces-web-update-trust-store-request
- name: UpdateUserAccessLoggingSettingsRequest
  property_count: 3
  slug: amazon-workspaces-web-update-user-access-logging-settings-request
- name: UpdateUserSettingsRequest
  property_count: 14
  slug: amazon-workspaces-web-update-user-settings-request
- name: AccessDeniedException
  property_count: 0
  slug: workspaces-web-access-denied-exception
- name: ArnList
  property_count: 0
  slug: workspaces-web-arn-list
- name: ARN
  property_count: 0
  slug: workspaces-web-arn
- name: AssociateBrowserSettingsRequest
  property_count: 0
  slug: workspaces-web-associate-browser-settings-request
- name: AssociateBrowserSettingsResponse
  property_count: 2
  slug: workspaces-web-associate-browser-settings-response
- name: AssociateIpAccessSettingsRequest
  property_count: 0
  slug: workspaces-web-associate-ip-access-settings-request
- name: AssociateIpAccessSettingsResponse
  property_count: 2
  slug: workspaces-web-associate-ip-access-settings-response
- name: AssociateNetworkSettingsRequest
  property_count: 0
  slug: workspaces-web-associate-network-settings-request
- name: AssociateNetworkSettingsResponse
  property_count: 2
  slug: workspaces-web-associate-network-settings-response
- name: AssociateTrustStoreRequest
  property_count: 0
  slug: workspaces-web-associate-trust-store-request
- name: AssociateTrustStoreResponse
  property_count: 2
  slug: workspaces-web-associate-trust-store-response
- name: AssociateUserAccessLoggingSettingsRequest
  property_count: 0
  slug: workspaces-web-associate-user-access-logging-settings-request
- name: AssociateUserAccessLoggingSettingsResponse
  property_count: 2
  slug: workspaces-web-associate-user-access-logging-settings-response
- name: AssociateUserSettingsRequest
  property_count: 0
  slug: workspaces-web-associate-user-settings-request
- name: AssociateUserSettingsResponse
  property_count: 2
  slug: workspaces-web-associate-user-settings-response
- name: AuthenticationType
  property_count: 0
  slug: workspaces-web-authentication-type
- name: BrowserPolicy
  property_count: 0
  slug: workspaces-web-browser-policy
- name: BrowserSettingsList
  property_count: 0
  slug: workspaces-web-browser-settings-list
- name: BrowserSettings
  property_count: 3
  slug: workspaces-web-browser-settings
- name: BrowserSettingsSummary
  property_count: 1
  slug: workspaces-web-browser-settings-summary
- name: BrowserType
  property_count: 0
  slug: workspaces-web-browser-type
- name: CertificateAuthorityBody
  property_count: 0
  slug: workspaces-web-certificate-authority-body
- name: CertificateList
  property_count: 0
  slug: workspaces-web-certificate-list
- name: CertificatePrincipal
  property_count: 0
  slug: workspaces-web-certificate-principal
- name: Certificate
  property_count: 6
  slug: workspaces-web-certificate
- name: CertificateSummaryList
  property_count: 0
  slug: workspaces-web-certificate-summary-list
- name: CertificateSummary
  property_count: 5
  slug: workspaces-web-certificate-summary
- name: CertificateThumbprintList
  property_count: 0
  slug: workspaces-web-certificate-thumbprint-list
- name: CertificateThumbprint
  property_count: 0
  slug: workspaces-web-certificate-thumbprint
- name: ClientToken
  property_count: 0
  slug: workspaces-web-client-token
- name: ConflictException
  property_count: 0
  slug: workspaces-web-conflict-exception
- name: CreateBrowserSettingsRequest
  property_count: 5
  slug: workspaces-web-create-browser-settings-request
- name: CreateBrowserSettingsResponse
  property_count: 1
  slug: workspaces-web-create-browser-settings-response
- name: CreateIdentityProviderRequest
  property_count: 5
  slug: workspaces-web-create-identity-provider-request
- name: CreateIdentityProviderResponse
  property_count: 1
  slug: workspaces-web-create-identity-provider-response
- name: CreateIpAccessSettingsRequest
  property_count: 7
  slug: workspaces-web-create-ip-access-settings-request
- name: CreateIpAccessSettingsResponse
  property_count: 1
  slug: workspaces-web-create-ip-access-settings-response
- name: CreateNetworkSettingsRequest
  property_count: 5
  slug: workspaces-web-create-network-settings-request
- name: CreateNetworkSettingsResponse
  property_count: 1
  slug: workspaces-web-create-network-settings-response
- name: CreatePortalRequest
  property_count: 6
  slug: workspaces-web-create-portal-request
- name: CreatePortalResponse
  property_count: 2
  slug: workspaces-web-create-portal-response
- name: CreateTrustStoreRequest
  property_count: 3
  slug: workspaces-web-create-trust-store-request
- name: CreateTrustStoreResponse
  property_count: 1
  slug: workspaces-web-create-trust-store-response
- name: CreateUserAccessLoggingSettingsRequest
  property_count: 3
  slug: workspaces-web-create-user-access-logging-settings-request
- name: CreateUserAccessLoggingSettingsResponse
  property_count: 1
  slug: workspaces-web-create-user-access-logging-settings-response
- name: CreateUserSettingsRequest
  property_count: 9
  slug: workspaces-web-create-user-settings-request
- name: CreateUserSettingsResponse
  property_count: 1
  slug: workspaces-web-create-user-settings-response
- name: DeleteBrowserSettingsRequest
  property_count: 0
  slug: workspaces-web-delete-browser-settings-request
- name: DeleteBrowserSettingsResponse
  property_count: 0
  slug: workspaces-web-delete-browser-settings-response
- name: DeleteIdentityProviderRequest
  property_count: 0
  slug: workspaces-web-delete-identity-provider-request
- name: DeleteIdentityProviderResponse
  property_count: 0
  slug: workspaces-web-delete-identity-provider-response
- name: DeleteIpAccessSettingsRequest
  property_count: 0
  slug: workspaces-web-delete-ip-access-settings-request
- name: DeleteIpAccessSettingsResponse
  property_count: 0
  slug: workspaces-web-delete-ip-access-settings-response
- name: DeleteNetworkSettingsRequest
  property_count: 0
  slug: workspaces-web-delete-network-settings-request
- name: DeleteNetworkSettingsResponse
  property_count: 0
  slug: workspaces-web-delete-network-settings-response
- name: DeletePortalRequest
  property_count: 0
  slug: workspaces-web-delete-portal-request
- name: DeletePortalResponse
  property_count: 0
  slug: workspaces-web-delete-portal-response
- name: DeleteTrustStoreRequest
  property_count: 0
  slug: workspaces-web-delete-trust-store-request
- name: DeleteTrustStoreResponse
  property_count: 0
  slug: workspaces-web-delete-trust-store-response
- name: DeleteUserAccessLoggingSettingsRequest
  property_count: 0
  slug: workspaces-web-delete-user-access-logging-settings-request
- name: DeleteUserAccessLoggingSettingsResponse
  property_count: 0
  slug: workspaces-web-delete-user-access-logging-settings-response
- name: DeleteUserSettingsRequest
  property_count: 0
  slug: workspaces-web-delete-user-settings-request
- name: DeleteUserSettingsResponse
  property_count: 0
  slug: workspaces-web-delete-user-settings-response
- name: Description
  property_count: 0
  slug: workspaces-web-description
- name: DisassociateBrowserSettingsRequest
  property_count: 0
  slug: workspaces-web-disassociate-browser-settings-request
- name: DisassociateBrowserSettingsResponse
  property_count: 0
  slug: workspaces-web-disassociate-browser-settings-response
- name: DisassociateIpAccessSettingsRequest
  property_count: 0
  slug: workspaces-web-disassociate-ip-access-settings-request
- name: DisassociateIpAccessSettingsResponse
  property_count: 0
  slug: workspaces-web-disassociate-ip-access-settings-response
- name: DisassociateNetworkSettingsRequest
  property_count: 0
  slug: workspaces-web-disassociate-network-settings-request
- name: DisassociateNetworkSettingsResponse
  property_count: 0
  slug: workspaces-web-disassociate-network-settings-response
- name: DisassociateTrustStoreRequest
  property_count: 0
  slug: workspaces-web-disassociate-trust-store-request
- name: DisassociateTrustStoreResponse
  property_count: 0
  slug: workspaces-web-disassociate-trust-store-response
- name: DisassociateUserAccessLoggingSettingsRequest
  property_count: 0
  slug: workspaces-web-disassociate-user-access-logging-settings-request
- name: DisassociateUserAccessLoggingSettingsResponse
  property_count: 0
  slug: workspaces-web-disassociate-user-access-logging-settings-response
- name: DisassociateUserSettingsRequest
  property_count: 0
  slug: workspaces-web-disassociate-user-settings-request
- name: DisassociateUserSettingsResponse
  property_count: 0
  slug: workspaces-web-disassociate-user-settings-response
- name: DisconnectTimeoutInMinutes
  property_count: 0
  slug: workspaces-web-disconnect-timeout-in-minutes
- name: DisplayName
  property_count: 0
  slug: workspaces-web-display-name
- name: EnabledType
  property_count: 0
  slug: workspaces-web-enabled-type
- name: EncryptionContextMap
  property_count: 0
  slug: workspaces-web-encryption-context-map
- name: GetBrowserSettingsRequest
  property_count: 0
  slug: workspaces-web-get-browser-settings-request
- name: GetBrowserSettingsResponse
  property_count: 1
  slug: workspaces-web-get-browser-settings-response
- name: GetIdentityProviderRequest
  property_count: 0
  slug: workspaces-web-get-identity-provider-request
- name: GetIdentityProviderResponse
  property_count: 1
  slug: workspaces-web-get-identity-provider-response
- name: GetIpAccessSettingsRequest
  property_count: 0
  slug: workspaces-web-get-ip-access-settings-request
- name: GetIpAccessSettingsResponse
  property_count: 1
  slug: workspaces-web-get-ip-access-settings-response
- name: GetNetworkSettingsRequest
  property_count: 0
  slug: workspaces-web-get-network-settings-request
- name: GetNetworkSettingsResponse
  property_count: 1
  slug: workspaces-web-get-network-settings-response
- name: GetPortalRequest
  property_count: 0
  slug: workspaces-web-get-portal-request
- name: GetPortalResponse
  property_count: 1
  slug: workspaces-web-get-portal-response
- name: GetPortalServiceProviderMetadataRequest
  property_count: 0
  slug: workspaces-web-get-portal-service-provider-metadata-request
- name: GetPortalServiceProviderMetadataResponse
  property_count: 2
  slug: workspaces-web-get-portal-service-provider-metadata-response
- name: GetTrustStoreCertificateRequest
  property_count: 0
  slug: workspaces-web-get-trust-store-certificate-request
- name: GetTrustStoreCertificateResponse
  property_count: 2
  slug: workspaces-web-get-trust-store-certificate-response
- name: GetTrustStoreRequest
  property_count: 0
  slug: workspaces-web-get-trust-store-request
- name: GetTrustStoreResponse
  property_count: 1
  slug: workspaces-web-get-trust-store-response
- name: GetUserAccessLoggingSettingsRequest
  property_count: 0
  slug: workspaces-web-get-user-access-logging-settings-request
- name: GetUserAccessLoggingSettingsResponse
  property_count: 1
  slug: workspaces-web-get-user-access-logging-settings-response
- name: GetUserSettingsRequest
  property_count: 0
  slug: workspaces-web-get-user-settings-request
- name: GetUserSettingsResponse
  property_count: 1
  slug: workspaces-web-get-user-settings-response
- name: IdentityProviderDetails
  property_count: 0
  slug: workspaces-web-identity-provider-details
- name: IdentityProviderList
  property_count: 0
  slug: workspaces-web-identity-provider-list
- name: IdentityProviderName
  property_count: 0
  slug: workspaces-web-identity-provider-name
- name: IdentityProvider
  property_count: 4
  slug: workspaces-web-identity-provider
- name: IdentityProviderSummary
  property_count: 3
  slug: workspaces-web-identity-provider-summary
- name: IdentityProviderType
  property_count: 0
  slug: workspaces-web-identity-provider-type
- name: IdleDisconnectTimeoutInMinutes
  property_count: 0
  slug: workspaces-web-idle-disconnect-timeout-in-minutes
- name: InternalServerException
  property_count: 0
  slug: workspaces-web-internal-server-exception
- name: IpAccessSettingsList
  property_count: 0
  slug: workspaces-web-ip-access-settings-list
- name: IpAccessSettings
  property_count: 6
  slug: workspaces-web-ip-access-settings
- name: IpAccessSettingsSummary
  property_count: 4
  slug: workspaces-web-ip-access-settings-summary
- name: IpRange
  property_count: 0
  slug: workspaces-web-ip-range
- name: IpRuleList
  property_count: 0
  slug: workspaces-web-ip-rule-list
- name: IpRule
  property_count: 2
  slug: workspaces-web-ip-rule
- name: keyArn
  property_count: 0
  slug: workspaces-web-key-arn
- name: KinesisStreamArn
  property_count: 0
  slug: workspaces-web-kinesis-stream-arn
- name: ListBrowserSettingsRequest
  property_count: 0
  slug: workspaces-web-list-browser-settings-request
- name: ListBrowserSettingsResponse
  property_count: 2
  slug: workspaces-web-list-browser-settings-response
- name: ListIdentityProvidersRequest
  property_count: 0
  slug: workspaces-web-list-identity-providers-request
- name: ListIdentityProvidersResponse
  property_count: 2
  slug: workspaces-web-list-identity-providers-response
- name: ListIpAccessSettingsRequest
  property_count: 0
  slug: workspaces-web-list-ip-access-settings-request
- name: ListIpAccessSettingsResponse
  property_count: 2
  slug: workspaces-web-list-ip-access-settings-response
- name: ListNetworkSettingsRequest
  property_count: 0
  slug: workspaces-web-list-network-settings-request
- name: ListNetworkSettingsResponse
  property_count: 2
  slug: workspaces-web-list-network-settings-response
- name: ListPortalsRequest
  property_count: 0
  slug: workspaces-web-list-portals-request
- name: ListPortalsResponse
  property_count: 2
  slug: workspaces-web-list-portals-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: workspaces-web-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: workspaces-web-list-tags-for-resource-response
- name: ListTrustStoreCertificatesRequest
  property_count: 0
  slug: workspaces-web-list-trust-store-certificates-request
- name: ListTrustStoreCertificatesResponse
  property_count: 3
  slug: workspaces-web-list-trust-store-certificates-response
- name: ListTrustStoresRequest
  property_count: 0
  slug: workspaces-web-list-trust-stores-request
- name: ListTrustStoresResponse
  property_count: 2
  slug: workspaces-web-list-trust-stores-response
- name: ListUserAccessLoggingSettingsRequest
  property_count: 0
  slug: workspaces-web-list-user-access-logging-settings-request
- name: ListUserAccessLoggingSettingsResponse
  property_count: 2
  slug: workspaces-web-list-user-access-logging-settings-response
- name: ListUserSettingsRequest
  property_count: 0
  slug: workspaces-web-list-user-settings-request
- name: ListUserSettingsResponse
  property_count: 2
  slug: workspaces-web-list-user-settings-response
- name: MaxResults
  property_count: 0
  slug: workspaces-web-max-results
- name: NetworkSettingsList
  property_count: 0
  slug: workspaces-web-network-settings-list
- name: NetworkSettings
  property_count: 5
  slug: workspaces-web-network-settings
- name: NetworkSettingsSummary
  property_count: 2
  slug: workspaces-web-network-settings-summary
- name: PaginationToken
  property_count: 0
  slug: workspaces-web-pagination-token
- name: PortalEndpoint
  property_count: 0
  slug: workspaces-web-portal-endpoint
- name: PortalList
  property_count: 0
  slug: workspaces-web-portal-list
- name: Portal
  property_count: 15
  slug: workspaces-web-portal
- name: PortalStatus
  property_count: 0
  slug: workspaces-web-portal-status
- name: PortalSummary
  property_count: 14
  slug: workspaces-web-portal-summary
- name: RendererType
  property_count: 0
  slug: workspaces-web-renderer-type
- name: ResourceNotFoundException
  property_count: 0
  slug: workspaces-web-resource-not-found-exception
- name: SamlMetadata
  property_count: 0
  slug: workspaces-web-saml-metadata
- name: SecurityGroupIdList
  property_count: 0
  slug: workspaces-web-security-group-id-list
- name: SecurityGroupId
  property_count: 0
  slug: workspaces-web-security-group-id
- name: ServiceQuotaExceededException
  property_count: 0
  slug: workspaces-web-service-quota-exceeded-exception
- name: StatusReason
  property_count: 0
  slug: workspaces-web-status-reason
- name: StringType
  property_count: 0
  slug: workspaces-web-string-type
- name: SubnetIdList
  property_count: 0
  slug: workspaces-web-subnet-id-list
- name: SubnetId
  property_count: 0
  slug: workspaces-web-subnet-id
- name: TagKeyList
  property_count: 0
  slug: workspaces-web-tag-key-list
- name: TagKey
  property_count: 0
  slug: workspaces-web-tag-key
- name: TagList
  property_count: 0
  slug: workspaces-web-tag-list
- name: TagResourceRequest
  property_count: 2
  slug: workspaces-web-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: workspaces-web-tag-resource-response
- name: Tag
  property_count: 2
  slug: workspaces-web-tag
- name: TagValue
  property_count: 0
  slug: workspaces-web-tag-value
- name: ThrottlingException
  property_count: 0
  slug: workspaces-web-throttling-exception
- name: Timestamp
  property_count: 0
  slug: workspaces-web-timestamp
- name: TooManyTagsException
  property_count: 0
  slug: workspaces-web-too-many-tags-exception
- name: TrustStore
  property_count: 2
  slug: workspaces-web-trust-store
- name: TrustStoreSummaryList
  property_count: 0
  slug: workspaces-web-trust-store-summary-list
- name: TrustStoreSummary
  property_count: 1
  slug: workspaces-web-trust-store-summary
- name: UntagResourceRequest
  property_count: 0
  slug: workspaces-web-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: workspaces-web-untag-resource-response
- name: UpdateBrowserSettingsRequest
  property_count: 2
  slug: workspaces-web-update-browser-settings-request
- name: UpdateBrowserSettingsResponse
  property_count: 1
  slug: workspaces-web-update-browser-settings-response
- name: UpdateIdentityProviderRequest
  property_count: 4
  slug: workspaces-web-update-identity-provider-request
- name: UpdateIdentityProviderResponse
  property_count: 1
  slug: workspaces-web-update-identity-provider-response
- name: UpdateIpAccessSettingsRequest
  property_count: 4
  slug: workspaces-web-update-ip-access-settings-request
- name: UpdateIpAccessSettingsResponse
  property_count: 1
  slug: workspaces-web-update-ip-access-settings-response
- name: UpdateNetworkSettingsRequest
  property_count: 4
  slug: workspaces-web-update-network-settings-request
- name: UpdateNetworkSettingsResponse
  property_count: 1
  slug: workspaces-web-update-network-settings-response
- name: UpdatePortalRequest
  property_count: 2
  slug: workspaces-web-update-portal-request
- name: UpdatePortalResponse
  property_count: 1
  slug: workspaces-web-update-portal-response
- name: UpdateTrustStoreRequest
  property_count: 3
  slug: workspaces-web-update-trust-store-request
- name: UpdateTrustStoreResponse
  property_count: 1
  slug: workspaces-web-update-trust-store-response
- name: UpdateUserAccessLoggingSettingsRequest
  property_count: 2
  slug: workspaces-web-update-user-access-logging-settings-request
- name: UpdateUserAccessLoggingSettingsResponse
  property_count: 1
  slug: workspaces-web-update-user-access-logging-settings-response
- name: UpdateUserSettingsRequest
  property_count: 8
  slug: workspaces-web-update-user-settings-request
- name: UpdateUserSettingsResponse
  property_count: 1
  slug: workspaces-web-update-user-settings-response
- name: UserAccessLoggingSettingsList
  property_count: 0
  slug: workspaces-web-user-access-logging-settings-list
- name: UserAccessLoggingSettings
  property_count: 3
  slug: workspaces-web-user-access-logging-settings
- name: UserAccessLoggingSettingsSummary
  property_count: 2
  slug: workspaces-web-user-access-logging-settings-summary
- name: UserSettingsList
  property_count: 0
  slug: workspaces-web-user-settings-list
- name: UserSettings
  property_count: 9
  slug: workspaces-web-user-settings
- name: UserSettingsSummary
  property_count: 8
  slug: workspaces-web-user-settings-summary
- name: ValidationException
  property_count: 0
  slug: workspaces-web-validation-exception
- name: VpcId
  property_count: 0
  slug: workspaces-web-vpc-id
json_structures:
- name: Workspaces Web Access Denied Exception Structure
  property_count: 0
  slug: workspaces-web-access-denied-exception-structure
- name: Workspaces Web Arn List Structure
  property_count: 0
  slug: workspaces-web-arn-list-structure
- name: Workspaces Web Arn Structure
  property_count: 0
  slug: workspaces-web-arn-structure
- name: Workspaces Web Associate Browser Settings Request Structure
  property_count: 0
  slug: workspaces-web-associate-browser-settings-request-structure
- name: Workspaces Web Associate Browser Settings Response Structure
  property_count: 2
  slug: workspaces-web-associate-browser-settings-response-structure
- name: Workspaces Web Associate Ip Access Settings Request Structure
  property_count: 0
  slug: workspaces-web-associate-ip-access-settings-request-structure
- name: Workspaces Web Associate Ip Access Settings Response Structure
  property_count: 2
  slug: workspaces-web-associate-ip-access-settings-response-structure
- name: Workspaces Web Associate Network Settings Request Structure
  property_count: 0
  slug: workspaces-web-associate-network-settings-request-structure
- name: Workspaces Web Associate Network Settings Response Structure
  property_count: 2
  slug: workspaces-web-associate-network-settings-response-structure
- name: Workspaces Web Associate Trust Store Request Structure
  property_count: 0
  slug: workspaces-web-associate-trust-store-request-structure
- name: Workspaces Web Associate Trust Store Response Structure
  property_count: 2
  slug: workspaces-web-associate-trust-store-response-structure
- name: Workspaces Web Associate User Access Logging Settings Request Structure
  property_count: 0
  slug: workspaces-web-associate-user-access-logging-settings-request-structure
- name: Workspaces Web Associate User Access Logging Settings Response Structure
  property_count: 2
  slug: workspaces-web-associate-user-access-logging-settings-response-structure
- name: Workspaces Web Associate User Settings Request Structure
  property_count: 0
  slug: workspaces-web-associate-user-settings-request-structure
- name: Workspaces Web Associate User Settings Response Structure
  property_count: 2
  slug: workspaces-web-associate-user-settings-response-structure
- name: Workspaces Web Authentication Type Structure
  property_count: 0
  slug: workspaces-web-authentication-type-structure
- name: Workspaces Web Browser Policy Structure
  property_count: 0
  slug: workspaces-web-browser-policy-structure
- name: Workspaces Web Browser Settings List Structure
  property_count: 0
  slug: workspaces-web-browser-settings-list-structure
- name: Workspaces Web Browser Settings Structure
  property_count: 3
  slug: workspaces-web-browser-settings-structure
- name: Workspaces Web Browser Settings Summary Structure
  property_count: 1
  slug: workspaces-web-browser-settings-summary-structure
- name: Workspaces Web Browser Type Structure
  property_count: 0
  slug: workspaces-web-browser-type-structure
- name: Workspaces Web Certificate Authority Body Structure
  property_count: 0
  slug: workspaces-web-certificate-authority-body-structure
- name: Workspaces Web Certificate List Structure
  property_count: 0
  slug: workspaces-web-certificate-list-structure
- name: Workspaces Web Certificate Principal Structure
  property_count: 0
  slug: workspaces-web-certificate-principal-structure
- name: Workspaces Web Certificate Structure
  property_count: 6
  slug: workspaces-web-certificate-structure
- name: Workspaces Web Certificate Summary List Structure
  property_count: 0
  slug: workspaces-web-certificate-summary-list-structure
- name: Workspaces Web Certificate Summary Structure
  property_count: 5
  slug: workspaces-web-certificate-summary-structure
- name: Workspaces Web Certificate Thumbprint List Structure
  property_count: 0
  slug: workspaces-web-certificate-thumbprint-list-structure
- name: Workspaces Web Certificate Thumbprint Structure
  property_count: 0
  slug: workspaces-web-certificate-thumbprint-structure
- name: Workspaces Web Client Token Structure
  property_count: 0
  slug: workspaces-web-client-token-structure
- name: Workspaces Web Conflict Exception Structure
  property_count: 0
  slug: workspaces-web-conflict-exception-structure
- name: Workspaces Web Create Browser Settings Request Structure
  property_count: 5
  slug: workspaces-web-create-browser-settings-request-structure
- name: Workspaces Web Create Browser Settings Response Structure
  property_count: 1
  slug: workspaces-web-create-browser-settings-response-structure
- name: Workspaces Web Create Identity Provider Request Structure
  property_count: 5
  slug: workspaces-web-create-identity-provider-request-structure
- name: Workspaces Web Create Identity Provider Response Structure
  property_count: 1
  slug: workspaces-web-create-identity-provider-response-structure
- name: Workspaces Web Create Ip Access Settings Request Structure
  property_count: 7
  slug: workspaces-web-create-ip-access-settings-request-structure
- name: Workspaces Web Create Ip Access Settings Response Structure
  property_count: 1
  slug: workspaces-web-create-ip-access-settings-response-structure
- name: Workspaces Web Create Network Settings Request Structure
  property_count: 5
  slug: workspaces-web-create-network-settings-request-structure
- name: Workspaces Web Create Network Settings Response Structure
  property_count: 1
  slug: workspaces-web-create-network-settings-response-structure
- name: Workspaces Web Create Portal Request Structure
  property_count: 6
  slug: workspaces-web-create-portal-request-structure
- name: Workspaces Web Create Portal Response Structure
  property_count: 2
  slug: workspaces-web-create-portal-response-structure
- name: Workspaces Web Create Trust Store Request Structure
  property_count: 3
  slug: workspaces-web-create-trust-store-request-structure
- name: Workspaces Web Create Trust Store Response Structure
  property_count: 1
  slug: workspaces-web-create-trust-store-response-structure
- name: Workspaces Web Create User Access Logging Settings Request Structure
  property_count: 3
  slug: workspaces-web-create-user-access-logging-settings-request-structure
- name: Workspaces Web Create User Access Logging Settings Response Structure
  property_count: 1
  slug: workspaces-web-create-user-access-logging-settings-response-structure
- name: Workspaces Web Create User Settings Request Structure
  property_count: 9
  slug: workspaces-web-create-user-settings-request-structure
- name: Workspaces Web Create User Settings Response Structure
  property_count: 1
  slug: workspaces-web-create-user-settings-response-structure
- name: Workspaces Web Delete Browser Settings Request Structure
  property_count: 0
  slug: workspaces-web-delete-browser-settings-request-structure
- name: Workspaces Web Delete Browser Settings Response Structure
  property_count: 0
  slug: workspaces-web-delete-browser-settings-response-structure
- name: Workspaces Web Delete Identity Provider Request Structure
  property_count: 0
  slug: workspaces-web-delete-identity-provider-request-structure
- name: Workspaces Web Delete Identity Provider Response Structure
  property_count: 0
  slug: workspaces-web-delete-identity-provider-response-structure
- name: Workspaces Web Delete Ip Access Settings Request Structure
  property_count: 0
  slug: workspaces-web-delete-ip-access-settings-request-structure
- name: Workspaces Web Delete Ip Access Settings Response Structure
  property_count: 0
  slug: workspaces-web-delete-ip-access-settings-response-structure
- name: Workspaces Web Delete Network Settings Request Structure
  property_count: 0
  slug: workspaces-web-delete-network-settings-request-structure
- name: Workspaces Web Delete Network Settings Response Structure
  property_count: 0
  slug: workspaces-web-delete-network-settings-response-structure
- name: Workspaces Web Delete Portal Request Structure
  property_count: 0
  slug: workspaces-web-delete-portal-request-structure
- name: Workspaces Web Delete Portal Response Structure
  property_count: 0
  slug: workspaces-web-delete-portal-response-structure
- name: Workspaces Web Delete Trust Store Request Structure
  property_count: 0
  slug: workspaces-web-delete-trust-store-request-structure
- name: Workspaces Web Delete Trust Store Response Structure
  property_count: 0
  slug: workspaces-web-delete-trust-store-response-structure
- name: Workspaces Web Delete User Access Logging Settings Request Structure
  property_count: 0
  slug: workspaces-web-delete-user-access-logging-settings-request-structure
- name: Workspaces Web Delete User Access Logging Settings Response Structure
  property_count: 0
  slug: workspaces-web-delete-user-access-logging-settings-response-structure
- name: Workspaces Web Delete User Settings Request Structure
  property_count: 0
  slug: workspaces-web-delete-user-settings-request-structure
- name: Workspaces Web Delete User Settings Response Structure
  property_count: 0
  slug: workspaces-web-delete-user-settings-response-structure
- name: Workspaces Web Description Structure
  property_count: 0
  slug: workspaces-web-description-structure
- name: Workspaces Web Disassociate Browser Settings Request Structure
  property_count: 0
  slug: workspaces-web-disassociate-browser-settings-request-structure
- name: Workspaces Web Disassociate Browser Settings Response Structure
  property_count: 0
  slug: workspaces-web-disassociate-browser-settings-response-structure
- name: Workspaces Web Disassociate Ip Access Settings Request Structure
  property_count: 0
  slug: workspaces-web-disassociate-ip-access-settings-request-structure
- name: Workspaces Web Disassociate Ip Access Settings Response Structure
  property_count: 0
  slug: workspaces-web-disassociate-ip-access-settings-response-structure
- name: Workspaces Web Disassociate Network Settings Request Structure
  property_count: 0
  slug: workspaces-web-disassociate-network-settings-request-structure
- name: Workspaces Web Disassociate Network Settings Response Structure
  property_count: 0
  slug: workspaces-web-disassociate-network-settings-response-structure
- name: Workspaces Web Disassociate Trust Store Request Structure
  property_count: 0
  slug: workspaces-web-disassociate-trust-store-request-structure
- name: Workspaces Web Disassociate Trust Store Response Structure
  property_count: 0
  slug: workspaces-web-disassociate-trust-store-response-structure
- name: Workspaces Web Disassociate User Access Logging Settings Request Structure
  property_count: 0
  slug: workspaces-web-disassociate-user-access-logging-settings-request-structure
- name: Workspaces Web Disassociate User Access Logging Settings Response Structure
  property_count: 0
  slug: workspaces-web-disassociate-user-access-logging-settings-response-structure
- name: Workspaces Web Disassociate User Settings Request Structure
  property_count: 0
  slug: workspaces-web-disassociate-user-settings-request-structure
- name: Workspaces Web Disassociate User Settings Response Structure
  property_count: 0
  slug: workspaces-web-disassociate-user-settings-response-structure
- name: Workspaces Web Disconnect Timeout In Minutes Structure
  property_count: 0
  slug: workspaces-web-disconnect-timeout-in-minutes-structure
- name: Workspaces Web Display Name Structure
  property_count: 0
  slug: workspaces-web-display-name-structure
- name: Workspaces Web Enabled Type Structure
  property_count: 0
  slug: workspaces-web-enabled-type-structure
- name: Workspaces Web Encryption Context Map Structure
  property_count: 0
  slug: workspaces-web-encryption-context-map-structure
- name: Workspaces Web Get Browser Settings Request Structure
  property_count: 0
  slug: workspaces-web-get-browser-settings-request-structure
- name: Workspaces Web Get Browser Settings Response Structure
  property_count: 1
  slug: workspaces-web-get-browser-settings-response-structure
- name: Workspaces Web Get Identity Provider Request Structure
  property_count: 0
  slug: workspaces-web-get-identity-provider-request-structure
- name: Workspaces Web Get Identity Provider Response Structure
  property_count: 1
  slug: workspaces-web-get-identity-provider-response-structure
- name: Workspaces Web Get Ip Access Settings Request Structure
  property_count: 0
  slug: workspaces-web-get-ip-access-settings-request-structure
- name: Workspaces Web Get Ip Access Settings Response Structure
  property_count: 1
  slug: workspaces-web-get-ip-access-settings-response-structure
- name: Workspaces Web Get Network Settings Request Structure
  property_count: 0
  slug: workspaces-web-get-network-settings-request-structure
- name: Workspaces Web Get Network Settings Response Structure
  property_count: 1
  slug: workspaces-web-get-network-settings-response-structure
- name: Workspaces Web Get Portal Request Structure
  property_count: 0
  slug: workspaces-web-get-portal-request-structure
- name: Workspaces Web Get Portal Response Structure
  property_count: 1
  slug: workspaces-web-get-portal-response-structure
- name: Workspaces Web Get Portal Service Provider Metadata Request Structure
  property_count: 0
  slug: workspaces-web-get-portal-service-provider-metadata-request-structure
- name: Workspaces Web Get Portal Service Provider Metadata Response Structure
  property_count: 2
  slug: workspaces-web-get-portal-service-provider-metadata-response-structure
- name: Workspaces Web Get Trust Store Certificate Request Structure
  property_count: 0
  slug: workspaces-web-get-trust-store-certificate-request-structure
- name: Workspaces Web Get Trust Store Certificate Response Structure
  property_count: 2
  slug: workspaces-web-get-trust-store-certificate-response-structure
- name: Workspaces Web Get Trust Store Request Structure
  property_count: 0
  slug: workspaces-web-get-trust-store-request-structure
- name: Workspaces Web Get Trust Store Response Structure
  property_count: 1
  slug: workspaces-web-get-trust-store-response-structure
- name: Workspaces Web Get User Access Logging Settings Request Structure
  property_count: 0
  slug: workspaces-web-get-user-access-logging-settings-request-structure
- name: Workspaces Web Get User Access Logging Settings Response Structure
  property_count: 1
  slug: workspaces-web-get-user-access-logging-settings-response-structure
- name: Workspaces Web Get User Settings Request Structure
  property_count: 0
  slug: workspaces-web-get-user-settings-request-structure
- name: Workspaces Web Get User Settings Response Structure
  property_count: 1
  slug: workspaces-web-get-user-settings-response-structure
- name: Workspaces Web Identity Provider Details Structure
  property_count: 0
  slug: workspaces-web-identity-provider-details-structure
- name: Workspaces Web Identity Provider List Structure
  property_count: 0
  slug: workspaces-web-identity-provider-list-structure
- name: Workspaces Web Identity Provider Name Structure
  property_count: 0
  slug: workspaces-web-identity-provider-name-structure
- name: Workspaces Web Identity Provider Structure
  property_count: 4
  slug: workspaces-web-identity-provider-structure
- name: Workspaces Web Identity Provider Summary Structure
  property_count: 3
  slug: workspaces-web-identity-provider-summary-structure
- name: Workspaces Web Identity Provider Type Structure
  property_count: 0
  slug: workspaces-web-identity-provider-type-structure
- name: Workspaces Web Idle Disconnect Timeout In Minutes Structure
  property_count: 0
  slug: workspaces-web-idle-disconnect-timeout-in-minutes-structure
- name: Workspaces Web Internal Server Exception Structure
  property_count: 0
  slug: workspaces-web-internal-server-exception-structure
- name: Workspaces Web Ip Access Settings List Structure
  property_count: 0
  slug: workspaces-web-ip-access-settings-list-structure
- name: Workspaces Web Ip Access Settings Structure
  property_count: 6
  slug: workspaces-web-ip-access-settings-structure
- name: Workspaces Web Ip Access Settings Summary Structure
  property_count: 4
  slug: workspaces-web-ip-access-settings-summary-structure
- name: Workspaces Web Ip Range Structure
  property_count: 0
  slug: workspaces-web-ip-range-structure
- name: Workspaces Web Ip Rule List Structure
  property_count: 0
  slug: workspaces-web-ip-rule-list-structure
- name: Workspaces Web Ip Rule Structure
  property_count: 2
  slug: workspaces-web-ip-rule-structure
- name: Workspaces Web Key Arn Structure
  property_count: 0
  slug: workspaces-web-key-arn-structure
- name: Workspaces Web Kinesis Stream Arn Structure
  property_count: 0
  slug: workspaces-web-kinesis-stream-arn-structure
- name: Workspaces Web List Browser Settings Request Structure
  property_count: 0
  slug: workspaces-web-list-browser-settings-request-structure
- name: Workspaces Web List Browser Settings Response Structure
  property_count: 2
  slug: workspaces-web-list-browser-settings-response-structure
- name: Workspaces Web List Identity Providers Request Structure
  property_count: 0
  slug: workspaces-web-list-identity-providers-request-structure
- name: Workspaces Web List Identity Providers Response Structure
  property_count: 2
  slug: workspaces-web-list-identity-providers-response-structure
- name: Workspaces Web List Ip Access Settings Request Structure
  property_count: 0
  slug: workspaces-web-list-ip-access-settings-request-structure
- name: Workspaces Web List Ip Access Settings Response Structure
  property_count: 2
  slug: workspaces-web-list-ip-access-settings-response-structure
- name: Workspaces Web List Network Settings Request Structure
  property_count: 0
  slug: workspaces-web-list-network-settings-request-structure
- name: Workspaces Web List Network Settings Response Structure
  property_count: 2
  slug: workspaces-web-list-network-settings-response-structure
- name: Workspaces Web List Portals Request Structure
  property_count: 0
  slug: workspaces-web-list-portals-request-structure
- name: Workspaces Web List Portals Response Structure
  property_count: 2
  slug: workspaces-web-list-portals-response-structure
- name: Workspaces Web List Tags For Resource Request Structure
  property_count: 0
  slug: workspaces-web-list-tags-for-resource-request-structure
- name: Workspaces Web List Tags For Resource Response Structure
  property_count: 1
  slug: workspaces-web-list-tags-for-resource-response-structure
- name: Workspaces Web List Trust Store Certificates Request Structure
  property_count: 0
  slug: workspaces-web-list-trust-store-certificates-request-structure
- name: Workspaces Web List Trust Store Certificates Response Structure
  property_count: 3
  slug: workspaces-web-list-trust-store-certificates-response-structure
- name: Workspaces Web List Trust Stores Request Structure
  property_count: 0
  slug: workspaces-web-list-trust-stores-request-structure
- name: Workspaces Web List Trust Stores Response Structure
  property_count: 2
  slug: workspaces-web-list-trust-stores-response-structure
- name: Workspaces Web List User Access Logging Settings Request Structure
  property_count: 0
  slug: workspaces-web-list-user-access-logging-settings-request-structure
- name: Workspaces Web List User Access Logging Settings Response Structure
  property_count: 2
  slug: workspaces-web-list-user-access-logging-settings-response-structure
- name: Workspaces Web List User Settings Request Structure
  property_count: 0
  slug: workspaces-web-list-user-settings-request-structure
- name: Workspaces Web List User Settings Response Structure
  property_count: 2
  slug: workspaces-web-list-user-settings-response-structure
- name: Workspaces Web Max Results Structure
  property_count: 0
  slug: workspaces-web-max-results-structure
- name: Workspaces Web Network Settings List Structure
  property_count: 0
  slug: workspaces-web-network-settings-list-structure
- name: Workspaces Web Network Settings Structure
  property_count: 5
  slug: workspaces-web-network-settings-structure
- name: Workspaces Web Network Settings Summary Structure
  property_count: 2
  slug: workspaces-web-network-settings-summary-structure
- name: Workspaces Web Pagination Token Structure
  property_count: 0
  slug: workspaces-web-pagination-token-structure
- name: Workspaces Web Portal Endpoint Structure
  property_count: 0
  slug: workspaces-web-portal-endpoint-structure
- name: Workspaces Web Portal List Structure
  property_count: 0
  slug: workspaces-web-portal-list-structure
- name: Workspaces Web Portal Status Structure
  property_count: 0
  slug: workspaces-web-portal-status-structure
- name: Workspaces Web Portal Structure
  property_count: 15
  slug: workspaces-web-portal-structure
- name: Workspaces Web Portal Summary Structure
  property_count: 14
  slug: workspaces-web-portal-summary-structure
- name: Workspaces Web Renderer Type Structure
  property_count: 0
  slug: workspaces-web-renderer-type-structure
- name: Workspaces Web Resource Not Found Exception Structure
  property_count: 0
  slug: workspaces-web-resource-not-found-exception-structure
- name: Workspaces Web Saml Metadata Structure
  property_count: 0
  slug: workspaces-web-saml-metadata-structure
- name: Workspaces Web Security Group Id List Structure
  property_count: 0
  slug: workspaces-web-security-group-id-list-structure
- name: Workspaces Web Security Group Id Structure
  property_count: 0
  slug: workspaces-web-security-group-id-structure
- name: Workspaces Web Service Quota Exceeded Exception Structure
  property_count: 0
  slug: workspaces-web-service-quota-exceeded-exception-structure
- name: Workspaces Web Status Reason Structure
  property_count: 0
  slug: workspaces-web-status-reason-structure
- name: Workspaces Web String Type Structure
  property_count: 0
  slug: workspaces-web-string-type-structure
- name: Workspaces Web Subnet Id List Structure
  property_count: 0
  slug: workspaces-web-subnet-id-list-structure
- name: Workspaces Web Subnet Id Structure
  property_count: 0
  slug: workspaces-web-subnet-id-structure
- name: Workspaces Web Tag Key List Structure
  property_count: 0
  slug: workspaces-web-tag-key-list-structure
- name: Workspaces Web Tag Key Structure
  property_count: 0
  slug: workspaces-web-tag-key-structure
- name: Workspaces Web Tag List Structure
  property_count: 0
  slug: workspaces-web-tag-list-structure
- name: Workspaces Web Tag Resource Request Structure
  property_count: 2
  slug: workspaces-web-tag-resource-request-structure
- name: Workspaces Web Tag Resource Response Structure
  property_count: 0
  slug: workspaces-web-tag-resource-response-structure
- name: Workspaces Web Tag Structure
  property_count: 2
  slug: workspaces-web-tag-structure
- name: Workspaces Web Tag Value Structure
  property_count: 0
  slug: workspaces-web-tag-value-structure
- name: Workspaces Web Throttling Exception Structure
  property_count: 0
  slug: workspaces-web-throttling-exception-structure
- name: Workspaces Web Timestamp Structure
  property_count: 0
  slug: workspaces-web-timestamp-structure
- name: Workspaces Web Too Many Tags Exception Structure
  property_count: 0
  slug: workspaces-web-too-many-tags-exception-structure
- name: Workspaces Web Trust Store Structure
  property_count: 2
  slug: workspaces-web-trust-store-structure
- name: Workspaces Web Trust Store Summary List Structure
  property_count: 0
  slug: workspaces-web-trust-store-summary-list-structure
- name: Workspaces Web Trust Store Summary Structure
  property_count: 1
  slug: workspaces-web-trust-store-summary-structure
- name: Workspaces Web Untag Resource Request Structure
  property_count: 0
  slug: workspaces-web-untag-resource-request-structure
- name: Workspaces Web Untag Resource Response Structure
  property_count: 0
  slug: workspaces-web-untag-resource-response-structure
- name: Workspaces Web Update Browser Settings Request Structure
  property_count: 2
  slug: workspaces-web-update-browser-settings-request-structure
- name: Workspaces Web Update Browser Settings Response Structure
  property_count: 1
  slug: workspaces-web-update-browser-settings-response-structure
- name: Workspaces Web Update Identity Provider Request Structure
  property_count: 4
  slug: workspaces-web-update-identity-provider-request-structure
- name: Workspaces Web Update Identity Provider Response Structure
  property_count: 1
  slug: workspaces-web-update-identity-provider-response-structure
- name: Workspaces Web Update Ip Access Settings Request Structure
  property_count: 4
  slug: workspaces-web-update-ip-access-settings-request-structure
- name: Workspaces Web Update Ip Access Settings Response Structure
  property_count: 1
  slug: workspaces-web-update-ip-access-settings-response-structure
- name: Workspaces Web Update Network Settings Request Structure
  property_count: 4
  slug: workspaces-web-update-network-settings-request-structure
- name: Workspaces Web Update Network Settings Response Structure
  property_count: 1
  slug: workspaces-web-update-network-settings-response-structure
- name: Workspaces Web Update Portal Request Structure
  property_count: 2
  slug: workspaces-web-update-portal-request-structure
- name: Workspaces Web Update Portal Response Structure
  property_count: 1
  slug: workspaces-web-update-portal-response-structure
- name: Workspaces Web Update Trust Store Request Structure
  property_count: 3
  slug: workspaces-web-update-trust-store-request-structure
- name: Workspaces Web Update Trust Store Response Structure
  property_count: 1
  slug: workspaces-web-update-trust-store-response-structure
- name: Workspaces Web Update User Access Logging Settings Request Structure
  property_count: 2
  slug: workspaces-web-update-user-access-logging-settings-request-structure
- name: Workspaces Web Update User Access Logging Settings Response Structure
  property_count: 1
  slug: workspaces-web-update-user-access-logging-settings-response-structure
- name: Workspaces Web Update User Settings Request Structure
  property_count: 8
  slug: workspaces-web-update-user-settings-request-structure
- name: Workspaces Web Update User Settings Response Structure
  property_count: 1
  slug: workspaces-web-update-user-settings-response-structure
- name: Workspaces Web User Access Logging Settings List Structure
  property_count: 0
  slug: workspaces-web-user-access-logging-settings-list-structure
- name: Workspaces Web User Access Logging Settings Structure
  property_count: 3
  slug: workspaces-web-user-access-logging-settings-structure
- name: Workspaces Web User Access Logging Settings Summary Structure
  property_count: 2
  slug: workspaces-web-user-access-logging-settings-summary-structure
- name: Workspaces Web User Settings List Structure
  property_count: 0
  slug: workspaces-web-user-settings-list-structure
- name: Workspaces Web User Settings Structure
  property_count: 9
  slug: workspaces-web-user-settings-structure
- name: Workspaces Web User Settings Summary Structure
  property_count: 8
  slug: workspaces-web-user-settings-summary-structure
- name: Workspaces Web Validation Exception Structure
  property_count: 0
  slug: workspaces-web-validation-exception-structure
- name: Workspaces Web Vpc Id Structure
  property_count: 0
  slug: workspaces-web-vpc-id-structure
jsonld:
- class_count: 139
  name: Amazon Workspaces Web Context
  property_count: 63
  slug: amazon-workspaces-web-context
layout: provider
modified: '2026-05-19'
name: Amazon WorkSpaces Web
nav: Providers
network: true
overview: 'Amazon WorkSpaces Web is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Portals API, Tags API, Browser Settings API, and 11 more. Tagged areas include Amazon Web Services, End User Computing, Secure Browser, Virtual Desktop, and Zero Trust.


  The Amazon WorkSpaces Web catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon WorkSpaces Web''s developer surface includes CLI, changelog, getting-started guide, authentication, engineering blog, developer portal, documentation, and 46 more developer resources.'
plans:
- name: Amazon WorkSpaces Web Plans Pricing
  plan_count: 12
  slug: amazon-workspaces-web-plans-pricing
- name: Amazon WorkSpaces Web Price Estimates
  plan_count: 0
  slug: amazon-workspaces-web-price-estimates
random_paper: 24
rate_limits:
- limit_count: 5
  name: Amazon WorkSpaces Web Rate Limits
  slug: amazon-workspaces-web-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon WorkSpaces Web — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-workspaces-web-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon WorkSpaces Web API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-workspaces-web-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon WorkSpaces Web API Rules
  rule_count: 22
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 10
  slug: amazon-workspaces-web-spectral-rules
score:
  band: exemplar
  composite: 78.2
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
    base: 75.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.18
  coverage:
    artifact_dirs: 46
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 85.5
    developer_ergonomics: 80.2
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/amazon-workspaces-web/amazon-workspaces-web-2026-06-20T171850.png
security:
- kind: authentication
  name: Amazon WorkSpaces Web Authentication
  slug: amazon-workspaces-web-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon WorkSpaces Web Domain Security
  slug: amazon-workspaces-web-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon WorkSpaces Web Vulnerability Disclosure
  slug: amazon-workspaces-web-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon WorkSpaces Web Trust Center
  slug: amazon-workspaces-web-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-workspaces-web
tags:
- Amazon Web Services
- End User Computing
- Secure Browser
- Virtual Desktop
- Zero Trust
use_cases:
- description: Provide contractors and third-party vendors secure access to internal tools without requiring VPN or device enrollment.
  name: Secure Third-Party Access
- description: Enable bring-your-own-device policies while maintaining security controls over corporate application access.
  name: BYOD Security
- description: Enforce data handling compliance requirements through browser-level controls for regulated industries.
  name: Compliance-Driven Browsing
- description: Provide secure, controlled access to SaaS applications with session recording and data exfiltration prevention.
  name: SaaS Application Security
- description: Create isolated browser environments for development and testing of internal web applications.
  name: Developer Sandbox Environments
website: https://aws.amazon.com/workspaces/web/
---
