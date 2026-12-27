---
access_model:
  confidence: high
  label: Freemium product, paid API · Self-serve signup · 14-day trial
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - https://umami.is/pricing
  - plans/umami-plans-pricing.yml
  - authentication/umami-authentication.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 3
  name: Umami Agentic Access
  operation_count: 185
  slug: umami-agentic-access
  summary_line: 185 operations · 66 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server for Umami Cloud at https://cloud.umami.is/mcp (Bearer api_ Cloud API key, Pro plan and above), also available on self-hosted v3.4.0+ at /mcp with MCP_ENABLED=1, an
  name: Umami MCP Server
  slug: umami-mcp-server
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: Login and token verification
  name: Umami Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to Umami
    question: How do I authenticate a user with a username and password?
  - id: logout
    intent: Log out of Umami
    question: How do I end my current authentication session?
  - id: sso
    intent: Create a single sign-on token
    question: How do I get a single sign-on token valid for 24 hours?
  - id: getSubscription
    intent: Get my subscription and feature access
    question: What subscription plan is my user on?
  - id: verify
    intent: Verify my current sign-in
    question: How do I check that my current credentials are still valid?
  phrasing_ops: 5
  slug: umami-authentication-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: Team and access management
  name: Umami Teams API
  phrasing_intents:
  - id: getTeams
    intent: List the teams I belong to
    question: Which teams do I belong to?
  - id: createTeam
    intent: Create a team
    question: How do I create a team with an access code?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team I no longer need?
  - id: getTeam
    intent: Get a team's details
    question: Who are the members of a particular team?
  - id: updateTeam
    intent: Rename or change a team's access code
    question: Can I change the access code a team uses to invite people?
  - id: getTeamBoards
    intent: List a team's boards
    question: What boards belong to a team?
  - id: getTeamLinks
    intent: List a team's tracked links
    question: Which tracked links are in a team?
  - id: getTeamPixels
    intent: List a team's tracking pixels
    question: What tracking pixels does a team have?
  phrasing_ops: 15
  slug: umami-teams-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: User account management
  name: Umami Users API
  phrasing_intents:
  - id: createUser
    intent: Create a user account
    question: How do I create a new user account with a username and role?
  - id: deleteUser
    intent: Delete a user account
    question: How do I delete a user account?
  - id: getUser
    intent: Get a user's account details
    question: What role and username does a given user have?
  - id: updateUser
    intent: Update a user's password or role
    question: How do I change a user's password?
  - id: getUserTeams
    intent: List the teams a user belongs to
    question: Which teams does a user belong to?
  - id: getUserWebsites
    intent: List a user's websites
    question: What websites does a user own or have access to?
  phrasing_ops: 6
  slug: umami-users-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: Website management and configuration
  name: Umami Websites API
  phrasing_intents:
  - id: listWebsites
    intent: List websites
    question: Which websites do I have access to in Umami?
  - id: createWebsite
    intent: Create a website
    question: How do I add a new website to Umami?
  - id: deleteWebsite
    intent: Delete a website
    question: How do I delete a website I no longer track?
  - id: getWebsite
    intent: Get a website's details
    question: What are the details and configuration of one website?
  - id: updateWebsite
    intent: Update a website
    question: How do I change a website's domain or name?
  - id: getWebsiteActive
    intent: Count active visitors on a website
    question: How many visitors are on my website right now?
  - id: getWebsiteAnnotations
    intent: List a website's annotations
    question: What notes have I added to a website?
  - id: createWebsiteAnnotation
    intent: Add a note to a website
    question: How do I annotate a website with a note?
  phrasing_ops: 94
  slug: umami-websites-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Account API from Umami — 6 operation(s) for account.
  name: Umami Account API
  phrasing_intents:
  - id: getMe
    intent: Get my authentication context
    question: Who am I authenticated as in Umami?
  - id: getMyApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: createMyApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: deleteMyApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: updateMyPassword
    intent: Change my password
    question: How do I change my account password?
  - id: getMyTeams
    intent: List my team memberships
    question: Which teams am I a member of?
  - id: getMyWebsites
    intent: List my websites
    question: Which websites do I own?
  phrasing_ops: 7
  slug: umami-account-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Administration API from Umami — 6 operation(s) for administration.
  name: Umami Administration API
  phrasing_intents:
  - id: postAdmin2faGlobal
    intent: Require two-factor for all users
    question: How do I make two-factor authentication mandatory for every user?
  - id: getAdminTeams
    intent: List teams with member counts
    question: Which teams exist and how many members and websites does each have?
  - id: postAdminTeamsTeamId2fa
    intent: Require two-factor for a team
    question: How do I require two-factor authentication for one team?
  - id: getAdminUsers
    intent: List users and their website counts
    question: Who are all the users and how many websites does each manage?
  - id: deleteAdminUsersUserId2fa
    intent: Reset a user's two-factor setup
    question: How do I clear a user's two-factor authentication so they can set it up again?
  - id: getAdminUsersUserId2fa
    intent: Check a user's two-factor status
    question: Is two-factor authentication enabled for a particular user?
  - id: postAdminUsersUserId2fa
    intent: Require two-factor for a user
    question: How do I require a single user to set up two-factor authentication?
  - id: getAdminWebsites
    intent: List all websites
    question: Which websites exist across all users and teams?
  phrasing_ops: 8
  slug: umami-administration-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Boards API from Umami — 4 operation(s) for boards.
  name: Umami Boards API
  phrasing_intents:
  - id: getBoards
    intent: List my boards
    question: Which boards have I created?
  - id: createBoard
    intent: Create a board
    question: How do I create a new board?
  - id: deleteBoard
    intent: Delete a board
    question: How do I delete a board I no longer use?
  - id: getBoard
    intent: Get a board
    question: What are the settings of one board?
  - id: updateBoard
    intent: Update a board
    question: Can I rename a board or change its settings?
  - id: cloneBoard
    intent: Clone a board
    question: Can I copy a board with a new name?
  - id: getBoardShares
    intent: List shares of a board
    question: Who has shared my board?
  - id: createBoardShare
    intent: Create a share for a board
    question: How do I create a share link for a board?
  phrasing_ops: 8
  slug: umami-boards-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Collection API from Umami — 3 operation(s) for collection.
  name: Umami Collection API
  phrasing_intents:
  - id: batch
    intent: Send up to 500 tracking payloads at once
    question: How do I send many tracking payloads in one request?
  - id: record
    intent: Record a session replay or heatmap
    question: How do I store session replay events for a visit?
  - id: send
    intent: Send a pageview, event or performance payload
    question: How do I collect a pageview or custom event?
  phrasing_ops: 3
  slug: umami-collection-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Dashboard API from Umami — 1 operation(s) for dashboard.
  name: Umami Dashboard API
  phrasing_intents:
  - id: getDashboard
    intent: Get my personal dashboard
    question: What does my personal dashboard currently show?
  - id: postDashboard
    intent: Save or update my personal dashboard
    question: How do I save a new personal dashboard with a name and description?
  phrasing_ops: 2
  slug: umami-dashboard-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Links API from Umami — 4 operation(s) for links.
  name: Umami Links API
  phrasing_intents:
  - id: getLinks
    intent: List my tracked links
    question: Which tracked links do I have set up?
  - id: createLink
    intent: Create a tracked link
    question: How do I create a tracked link with a destination URL and slug?
  - id: deleteLink
    intent: Delete a tracked link
    question: How do I delete a tracked link I no longer need?
  - id: getLink
    intent: Get a tracked link
    question: What destination URL and slug does a tracked link have?
  - id: updateLink
    intent: Update a tracked link
    question: How do I change the destination URL of an existing tracked link?
  - id: getLinkShares
    intent: List visits to a tracked link
    question: Where are the visits to one of my tracked links coming from?
  - id: createLinkShare
    intent: Create a share for a tracked link
    question: How do I create a shareable link for a tracked link?
  - id: getLinksCharts
    intent: Get visitor charts for tracked links
    question: How many visitors did my tracked links get?
  phrasing_ops: 8
  slug: umami-links-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Pixels API from Umami — 4 operation(s) for pixels.
  name: Umami Pixels API
  phrasing_intents:
  - id: getPixels
    intent: List my tracking pixels
    question: Which tracking pixels do I have set up?
  - id: createPixel
    intent: Create a tracking pixel
    question: How do I add a new tracking pixel to my site?
  - id: deletePixel
    intent: Delete a tracking pixel
    question: How do I remove a tracking pixel I no longer use?
  - id: getPixel
    intent: Get a tracking pixel
    question: What are the settings of one tracking pixel?
  - id: updatePixel
    intent: Rename or relabel a tracking pixel
    question: Can I change the name or slug of an existing tracking pixel?
  - id: getPixelShares
    intent: List shares for a tracking pixel
    question: Who has been given access to a tracking pixel?
  - id: createPixelShare
    intent: Create a share for a tracking pixel
    question: How do I share a tracking pixel with someone?
  - id: getPixelsCharts
    intent: Get visitor charts for tracking pixels
    question: How many visitors did my tracking pixels get?
  phrasing_ops: 8
  slug: umami-pixels-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Realtime API from Umami — 1 operation(s) for realtime.
  name: Umami Realtime API
  phrasing_intents:
  - id: getRealtime
    intent: Get real-time website activity
    question: How many visitors are on my site right now?
  phrasing_ops: 1
  slug: umami-realtime-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Scripts API from Umami — 1 operation(s) for scripts.
  name: Umami Scripts API
  phrasing_intents:
  - id: getScriptsTelemetry
    intent: Get the installation telemetry script
    question: What JavaScript sends the app version to Umami for telemetry?
  phrasing_ops: 1
  slug: umami-scripts-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Shares API from Umami — 3 operation(s) for shares.
  name: Umami Shares API
  phrasing_intents:
  - id: createShare
    intent: Create a share for a website or pixel
    question: How do I share a website or pixel so others can view it?
  - id: getShareBySlug
    intent: Open a share by its slug
    question: How do I open a share when I only have its slug?
  - id: deleteShare
    intent: Delete a share
    question: How do I delete a share?
  - id: getShare
    intent: Get a share's configuration
    question: What name, slug and parameters does a share have?
  - id: updateShare
    intent: Update a share's name, slug and parameters
    question: How do I rename a share or change its slug?
  phrasing_ops: 5
  slug: umami-shares-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The System API from Umami — 1 operation(s) for system.
  name: Umami System API
  phrasing_intents:
  - id: getHeartbeat
    intent: Check that the application is up
    question: Is the Umami application responding to requests right now?
  phrasing_ops: 1
  slug: umami-system-api
- baseURL: https://api.umami.is/v1
  baseurl_source: declared
  description: The Two-factor authentication API from Umami — 6 operation(s) for two-factor authentication.
  name: Umami Two-factor authentication API
  phrasing_intents:
  - id: disableTwoFactor
    intent: Turn off two-factor authentication
    question: How do I turn off 2FA on my account?
  - id: cancelTwoFactorSetup
    intent: Cancel pending two-factor setup
    question: How do I cancel the 2FA setup I started but never finished?
  - id: confirmTwoFactorSetup
    intent: Confirm and finish two-factor setup
    question: How do I finish setting up two-factor authentication?
  - id: initiateTwoFactorSetup
    intent: Start two-factor authentication setup
    question: How do I set up two-factor authentication with an authenticator app?
  - id: getTwoFactorStatus
    intent: Check two-factor authentication status
    question: Is two-factor authentication enabled on my account?
  - id: verifyTwoFactor
    intent: Complete the two-factor sign-in
    question: How do I finish signing in with my authenticator code?
  phrasing_ops: 6
  slug: umami-two-factor-authentication-api
- baseURL: https://api.umami.is
  baseurl_source: declared
  description: Custom event tracking
  name: Umami Events API
  phrasing_intents:
  - id: getEventSeries
    intent: Get custom event counts over time
    question: How many custom events did my site get each day last month?
  phrasing_ops: 1
  slug: umami-events-api
- baseURL: https://api.umami.is
  baseurl_source: declared
  description: Visitor session data
  name: Umami Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List sessions for a website
    question: How many sessions did my website have last month?
  - id: getSessionStats
    intent: Get session statistics for a website
    question: What are the total sessions and bounce rate for my site?
  phrasing_ops: 2
  slug: umami-sessions-api
- baseURL: https://api.umami.is
  baseurl_source: declared
  description: Analytics metrics, pageviews, and statistics
  name: Umami Website Statistics API
  phrasing_intents:
  - id: getWebsiteStats
    intent: Summarize a website's stats over a time range
    question: How many sessions and pageviews did my website get last month?
  - id: getWebsitePageviews
    intent: Get pageviews over time
    question: How did my pageviews trend over time?
  - id: getWebsiteMetrics
    intent: Get a metric broken down by dimension
    question: What are my top pages or countries by pageviews?
  - id: getActiveVisitors
    intent: Count active visitors right now
    question: How many visitors are on my site right now?
  phrasing_ops: 4
  slug: umami-website-statistics-api
artifact_total: 135
collections:
- collection_type: postman
  name: Umami Analytics Authentication API
  slug: postman-umami-authentication-api
- collection_type: postman
  name: Umami Analytics Authentication Events API
  slug: postman-umami-events-api
- collection_type: postman
  name: Umami Analytics Authentication Sessions API
  slug: postman-umami-sessions-api
- collection_type: postman
  name: Umami Analytics Authentication Teams API
  slug: postman-umami-teams-api
- collection_type: postman
  name: Umami Analytics Authentication Users API
  slug: postman-umami-users-api
- collection_type: postman
  name: Umami Analytics Authentication Website Statistics API
  slug: postman-umami-website-statistics-api
- collection_type: postman
  name: Umami Analytics Authentication Websites API
  slug: postman-umami-websites-api
- collection_type: open
  name: Umami Analytics Authentication API
  slug: open-umami-authentication-api
- collection_type: open
  name: Umami Analytics Authentication Events API
  slug: open-umami-events-api
- collection_type: open
  name: Umami Analytics Authentication Sessions API
  slug: open-umami-sessions-api
- collection_type: open
  name: Umami Analytics Authentication Teams API
  slug: open-umami-teams-api
- collection_type: open
  name: Umami Analytics Authentication Users API
  slug: open-umami-users-api
- collection_type: open
  name: Umami Analytics Authentication Website Statistics API
  slug: open-umami-website-statistics-api
- collection_type: open
  name: Umami Analytics Authentication Websites API
  slug: open-umami-websites-api
- collection_type: open
  name: Umami Analytics API
  slug: open-umami
common:
- group: other
  href: https://artifacts.apis.io/umami/capabilities/umami-capability-edges.yml
  title: Umami Business Capability Map
  type: CapabilityMap
  url: capabilities/umami-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/umami/overlays/umami-events-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/umami-events-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/umami/overlays/umami-sessions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/umami-sessions-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/umami/overlays/umami-website-statistics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/umami-website-statistics-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/umami/mcp/umami-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/umami-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/umami/mcp/umami-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/umami-mcp.yml
- group: design
  href: https://artifacts.apis.io/umami/rules/umami-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/umami-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/umami/rules/umami-rules.yml
  title: ''
  type: Spectral
  url: rules/umami-rules.yml
- group: design
  href: https://artifacts.apis.io/umami/rules/umami-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/umami-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/umami/json-ld/umami-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/umami-context.jsonld
- group: design
  href: https://artifacts.apis.io/umami/vocabulary/umami-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/umami-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/umami/lifecycle/umami-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/umami-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/umami/hosts/umami-hosts.yml
  title: ''
  type: Hosts
  url: hosts/umami-hosts.yml
- group: build
  href: https://artifacts.apis.io/umami/integrations/umami-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/umami-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/umami/vendors/umami-vendors.yml
  title: ''
  type: Vendors
  url: vendors/umami-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://umami.is/product/developers
- group: auth
  href: https://artifacts.apis.io/umami/security/umami-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/umami-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/umami/security/umami-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/umami-vulnerability-disclosure.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/umami/overview
- group: agent
  href: https://artifacts.apis.io/umami/agentic-access/umami-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/umami-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/umami/security/umami-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umami-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/umami/authentication/umami-authentication.yml
  title: ''
  type: Authentication
  url: authentication/umami-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/umami-software
- group: company
  title: ''
  type: Website
  url: https://umami.is
- group: docs
  title: ''
  type: Documentation
  url: https://docs.umami.is
- group: company
  title: ''
  type: Blog
  url: https://umami.is/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://umami.is/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/umami-software/umami
- group: start
  title: ''
  type: Login
  url: https://cloud.umami.is
- group: start
  title: ''
  type: Signup
  url: https://cloud.umami.is
- group: other
  title: ''
  type: SelfHosting
  url: https://umami.is/docs/install
- group: operate
  title: ''
  type: Support
  url: https://umami.is/contact
- group: design
  href: https://artifacts.apis.io/umami/rules/umami-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/umami-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/umami/packages/umami-packages.yml
  title: ''
  type: Packages
  url: packages/umami-packages.yml
- group: build
  href: https://artifacts.apis.io/umami/packages/umami-packages.yml
  title: ''
  type: SDKs
  url: packages/umami-packages.yml
- group: build
  href: https://artifacts.apis.io/umami/cli/umami-cli.yml
  title: ''
  type: CLI
  url: cli/umami-cli.yml
- group: design
  href: https://artifacts.apis.io/umami/components/umami-components.yml
  title: ''
  type: Components
  url: components/umami-components.yml
- group: design
  href: https://artifacts.apis.io/umami/conventions/umami-conventions.yml
  title: ''
  type: Conventions
  url: conventions/umami-conventions.yml
- group: design
  href: https://artifacts.apis.io/umami/data-model/umami-data-model.yml
  title: ''
  type: DataModel
  url: data-model/umami-data-model.yml
- group: design
  href: https://artifacts.apis.io/umami/errors/umami-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/umami-problem-types.yml
- group: design
  href: https://artifacts.apis.io/umami/lifecycle/umami-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/umami-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://umami.statuspage.io
- group: operate
  href: https://artifacts.apis.io/umami/changelog/umami-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/umami-changelog.yml
- group: design
  href: https://artifacts.apis.io/umami/conformance/umami-conformance.yml
  title: ''
  type: Conformance
  url: conformance/umami-conformance.yml
- group: auth
  href: https://artifacts.apis.io/umami/security/umami-trust-center.yml
  title: ''
  type: Compliance
  url: security/umami-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/umami/security/umami-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/umami-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/umami/plans/umami-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/umami-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/umami/rate-limits/umami-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/umami-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/umami/finops/umami-finops.yml
  title: ''
  type: FinOps
  url: finops/umami-finops.yml
- group: agent
  href: https://artifacts.apis.io/umami/llms/umami-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/umami-llms.txt
- group: agent
  href: https://artifacts.apis.io/umami/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.umami.is/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.umami.is/docs/collect-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/umami-software
- group: operate
  title: ''
  type: ChangeLogPage
  url: https://docs.umami.is/docs/cloud/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://umami.is/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://umami.is/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://umami.is/dpa
- group: auth
  title: ''
  type: SecurityPage
  url: https://umami.is/security
- group: operate
  title: ''
  type: Contact
  url: https://umami.is/contact
- group: docs
  title: ''
  type: Guides
  url: https://docs.umami.is/docs/guides
- group: design
  href: https://artifacts.apis.io/umami/vocabulary/umami-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/umami-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/umami/terms/umami-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/umami-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/umami/privacy/umami-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/umami-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/umami/eligibility/umami-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/umami-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/umami/ai-preferences/umami-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/umami-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/umami/data-license/umami-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/umami-data-license.yml
created: '2026-03-26'
description: Umami is an open source, privacy-first web analytics platform that provides website traffic insights without cookies or personal data collection, serving as a simple and fast alternative to Google Analytics. The Umami API provides full programmatic access to analytics data, website management, session tracking, event data, and team collaboration features for both self-hosted and cloud instances.
examples:
- key_count: 1
  name: Umami Active Visitors Example
  slug: umami-active-visitors-example
- key_count: 2
  name: Umami Login Request Example
  slug: umami-login-request-example
- key_count: 2
  name: Umami Login Response Example
  slug: umami-login-response-example
- key_count: 2
  name: Umami Metric Example
  slug: umami-metric-example
- key_count: 1
  name: Umami Ok Response Example
  slug: umami-ok-response-example
- key_count: 2
  name: Umami Pageview Data Example
  slug: umami-pageview-data-example
- key_count: 9
  name: Umami Session Example
  slug: umami-session-example
- key_count: 4
  name: Umami Session List Example
  slug: umami-session-list-example
- key_count: 5
  name: Umami Session Stats Example
  slug: umami-session-stats-example
- key_count: 8
  name: Umami Team Example
  slug: umami-team-example
- key_count: 4
  name: Umami Team List Example
  slug: umami-team-list-example
- key_count: 6
  name: Umami Team Member Example
  slug: umami-team-member-example
- key_count: 2
  name: Umami Team Request Example
  slug: umami-team-request-example
- key_count: 6
  name: Umami User Example
  slug: umami-user-example
- key_count: 3
  name: Umami User Request Example
  slug: umami-user-request-example
- key_count: 10
  name: Umami Website Example
  slug: umami-website-example
- key_count: 4
  name: Umami Website List Example
  slug: umami-website-list-example
- key_count: 4
  name: Umami Website Request Example
  slug: umami-website-request-example
- key_count: 5
  name: Umami Website Stats Example
  slug: umami-website-stats-example
features:
- description: Tracks website traffic without cookies or personal data, fully GDPR compliant without consent banners.
  name: Privacy-First Analytics
- description: Live visitor counts and real-time pageview tracking for immediate traffic insights.
  name: Real-Time Data
- description: Track custom user interactions and conversions with a simple JavaScript API.
  name: Custom Events
- description: Share analytics access across teams with role-based access control.
  name: Team Collaboration
- description: Deploy on your own infrastructure for complete data ownership and control.
  name: Self-Hosting Support
- description: MIT-licensed open source software with active community development and full transparency.
  name: Open Source
- description: Manage and analyze multiple websites from a single Umami instance.
  name: Multi-Site Support
- description: Full REST API for programmatic access to all analytics data and management functions.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Umami Finops
  primary_unit: events
  service_category: ''
  slug: umami-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/umami.png
integrations:
- description: First-class integration with Next.js via the @umami/nextjs package for page view tracking.
  name: Next.js
- description: Track WordPress sites by adding the Umami tracking script via plugin or manual installation.
  name: WordPress
- description: Deploy Umami on Vercel with a one-click deployment for managed self-hosting.
  name: Vercel
- description: Run Umami in any environment using the official Docker container image.
  name: Docker
- description: Deploy tracking scripts behind Cloudflare for performance and abuse prevention.
  name: Cloudflare
json_schemas:
- name: ActiveVisitors
  property_count: 1
  slug: umami-active-visitors
- name: CreateWebsiteRequest
  property_count: 5
  slug: umami-create-website-request
- name: LoginRequest
  property_count: 2
  slug: umami-login-request
- name: LoginResponse
  property_count: 2
  slug: umami-login-response
- name: Metric
  property_count: 2
  slug: umami-metric
- name: OkResponse
  property_count: 1
  slug: umami-ok-response
- name: PageviewData
  property_count: 2
  slug: umami-pageview-data
- name: SessionList
  property_count: 4
  slug: umami-session-list
- name: Session
  property_count: 9
  slug: umami-session
- name: SessionStats
  property_count: 5
  slug: umami-session-stats
- name: TeamList
  property_count: 4
  slug: umami-team-list
- name: TeamMember
  property_count: 6
  slug: umami-team-member
- name: TeamRequest
  property_count: 2
  slug: umami-team-request
- name: Team
  property_count: 8
  slug: umami-team
- name: UserRequest
  property_count: 3
  slug: umami-user-request
- name: User
  property_count: 6
  slug: umami-user
- name: WebsiteList
  property_count: 4
  slug: umami-website-list
- name: WebsitePage
  property_count: 6
  slug: umami-website-page
- name: WebsitePageviews
  property_count: 5
  slug: umami-website-pageviews
- name: WebsiteRequest
  property_count: 4
  slug: umami-website-request
- name: Website
  property_count: 10
  slug: umami-website
- name: WebsiteSessionPage
  property_count: 5
  slug: umami-website-session-page
- name: WebsiteStats
  property_count: 5
  slug: umami-website-stats
json_structures:
- name: Umami Active Visitors Structure
  property_count: 1
  slug: umami-active-visitors-structure
- name: Umami Login Request Structure
  property_count: 2
  slug: umami-login-request-structure
- name: Umami Login Response Structure
  property_count: 2
  slug: umami-login-response-structure
- name: Umami Metric Structure
  property_count: 2
  slug: umami-metric-structure
- name: Umami Ok Response Structure
  property_count: 1
  slug: umami-ok-response-structure
- name: Umami Pageview Data Structure
  property_count: 2
  slug: umami-pageview-data-structure
- name: Umami Session List Structure
  property_count: 4
  slug: umami-session-list-structure
- name: Umami Session Stats Structure
  property_count: 5
  slug: umami-session-stats-structure
- name: Umami Session Structure
  property_count: 9
  slug: umami-session-structure
- name: Umami Team List Structure
  property_count: 4
  slug: umami-team-list-structure
- name: Umami Team Member Structure
  property_count: 6
  slug: umami-team-member-structure
- name: Umami Team Request Structure
  property_count: 2
  slug: umami-team-request-structure
- name: Umami Team Structure
  property_count: 8
  slug: umami-team-structure
- name: Umami User Request Structure
  property_count: 3
  slug: umami-user-request-structure
- name: Umami User Structure
  property_count: 6
  slug: umami-user-structure
- name: Umami Website List Structure
  property_count: 4
  slug: umami-website-list-structure
- name: Umami Website Request Structure
  property_count: 4
  slug: umami-website-request-structure
- name: Umami Website Stats Structure
  property_count: 5
  slug: umami-website-stats-structure
- name: Umami Website Structure
  property_count: 10
  slug: umami-website-structure
jsonld:
- class_count: 0
  name: Umami Context
  property_count: 0
  slug: umami-context
layout: provider
mcp_servers:
- description: 'Umami ships an official MCP server: a remote endpoint on Umami Cloud (https://cloud.umami.is/mcp), the same /mcp endpoint on self-hosted v3.4.0+ (MCP_ENABLED=1), and the @umami/mcp stdio package. All '
  name: Umami MCP Server
  slug: umami-mcp-server
modified: '2026-08-13'
name: Umami
nav: Providers
network: true
overview: 'Umami publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Authentication API, Teams API, Users API, and 17 more. Tagged areas include Cookieless Tracking, Open Source, Privacy, Web Analytics, and Website Analytics.


  The Umami catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Umami''s developer surface includes authentication, documentation, engineering blog, pricing, GitHub presence, signup flow, support, and 60 more developer resources.'
plans:
- name: Umami Plans Pricing
  plan_count: 4
  slug: umami-plans-pricing
- name: Umami Price Estimates
  plan_count: 0
  slug: umami-price-estimates
random_paper: 17
rate_limits:
- limit_count: 1
  name: Umami Rate Limits
  slug: umami-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Umami — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: umami-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Umami API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: umami-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Umami API Rules
  rule_count: 37
  severity_counts:
    error: 13
    hint: 0
    info: 9
    warn: 15
  slug: umami-spectral-rules
score:
  band: exemplar
  composite: 75.6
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
    base: 73.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.63
  coverage:
    artifact_dirs: 47
    catalog_earned: 83.0
    catalog_earned_first_party: 20.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 45.5
    contract_quality: 68.1
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 75.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 20.0
      total: 20
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/umami/umami-2026-06-20T200011.png
security:
- kind: authentication
  name: Umami Authentication
  slug: umami-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Umami Domain Security
  slug: umami-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Umami Vulnerability Disclosure
  slug: umami-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Umami Trust Center
  slug: umami-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: umami-manage-teams-and-access
  slug: umami-manage-teams-and-access
  url: https://artifacts.apis.io/umami/skills/umami-manage-teams-and-access.md
- name: umami-onboard-a-website
  slug: umami-onboard-a-website
  url: https://artifacts.apis.io/umami/skills/umami-onboard-a-website.md
- name: umami-send-server-side-events
  slug: umami-send-server-side-events
  url: https://artifacts.apis.io/umami/skills/umami-send-server-side-events.md
- name: umami-website-traffic-report
  slug: umami-website-traffic-report
  url: https://artifacts.apis.io/umami/skills/umami-website-traffic-report.md
slug: umami
solutions:
- description: Hosted Umami instance at cloud.umami.is with managed infrastructure and API key authentication.
  name: Umami Cloud
- description: Run your own Umami instance on any infrastructure with full data ownership and JWT authentication.
  name: Umami Self-Hosted
tags:
- Cookieless Tracking
- Open Source
- Privacy
- Web Analytics
- Website Analytics
- Product Analytics
- Event Tracking
- Self-Hosted
- GDPR
- Session Replay
- Heatmaps
- Marketing Attribution
use_cases:
- description: Track pageviews, unique visitors, bounce rates, and session duration for website optimization.
  name: Website Performance Monitoring
- description: Replace Google Analytics with a cookieless solution that requires no consent banners under GDPR.
  name: Privacy-Compliant Analytics
- description: Analyze traffic sources, referrers, and UTM campaign data to measure marketing effectiveness.
  name: Marketing Analytics
- description: Track button clicks, form submissions, and custom conversions using the Umami event API.
  name: Custom Event Tracking
- description: Build custom analytics dashboards using the REST API to display site metrics in your own apps.
  name: Developer Dashboards
- description: Provide analytics access to multiple clients or teams with shared infrastructure and access controls.
  name: Multi-Tenant Analytics
website: https://umami.is
---
