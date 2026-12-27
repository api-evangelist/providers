---
access_model:
  confidence: medium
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
  - '{''url'': ''https://www.root.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.aikido.dev/cloud/hardened-images — a different registrable domain (root.io -> aikido.dev), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Root (fka Slim.ai) Agentic Access
  operation_count: 69
  slug: root-fka-slimai-agentic-access
  summary_line: 69 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Accounts API from Root (fka Slim.ai) — 3 operation(s) for accounts.
  name: Root (fka Slim.ai) Accounts API
  phrasing_intents:
  - id: getV3Accounts
    intent: List accounts in the organization
    question: Who are the members of my Root organization?
  - id: deleteV3AccountsByAccountId
    intent: Delete an account from the organization
    question: How do I remove a member from my organization?
  - id: patchV3AccountsByAccountId
    intent: Change an account's role
    question: How do I promote a member to admin?
  - id: getV3Me
    intent: Get my own account with org details
    question: What role do I have in the organization?
  phrasing_ops: 4
  slug: root-fka-slimai-accounts-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The API Keys API from Root (fka Slim.ai) — 2 operation(s) for api keys.
  name: Root (fka Slim.ai) API Keys API
  phrasing_intents:
  - id: getV3ApiKeys
    intent: List API keys
    question: Which API keys exist for my account?
  - id: postV3ApiKeys
    intent: Create an API key
    question: How do I generate a new API key for my user?
  - id: getV3ApiKeysByApiKeyId
    intent: Get an API key
    question: What role and expiry does a specific API key have?
  - id: deleteV3ApiKeysByApiKeyId
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: patchV3ApiKeysByApiKeyId
    intent: Rename an API key
    question: Can I rename an existing API key?
  phrasing_ops: 5
  slug: root-fka-slimai-api-keys-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Authentication API from Root (fka Slim.ai) — 1 operation(s) for authentication.
  name: Root (fka Slim.ai) Authentication API
  phrasing_intents:
  - id: postV3AuthDirect
    intent: Authenticate a user with SSO groups
    question: How do I authenticate a user through a SSO provider and assign them to groups?
  phrasing_ops: 1
  slug: root-fka-slimai-authentication-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The AVR API from Root (fka Slim.ai) — 6 operation(s) for avr.
  name: Root (fka Slim.ai) AVR API
  phrasing_intents:
  - id: getV3Avrs
    intent: List automated vulnerability remediation runs
    question: Which automated vulnerability remediation runs have been run?
  - id: postV3Avrs
    intent: Create an automated vulnerability remediation run
    question: How do I trigger a new automated remediation run for a container image?
  - id: getV3AvrsByAvrId
    intent: Get an automated vulnerability remediation run
    question: What is the status of a particular automated remediation run?
  - id: getV3AvrsByAvrIdArtifactsDockerfile
    intent: Get the Dockerfile used in an AVR
    question: Where can I see the Dockerfile that an automated remediation run used?
  - id: getV3AvrsByAvrIdArtifactsProvenance
    intent: Get the SLSA provenance file of an AVR
    question: Where is the SLSA provenance file for an automated remediation run?
  - id: getV3AvrsByAvrIdArtifactsSbom
    intent: Get the SBOM of an AVR
    question: What software components were in an automated remediation run?
  - id: getV3AvrsByAvrIdArtifactsVex
    intent: Get the VEX file of an AVR
    question: Which vulnerabilities were found to be not exploitable in an automated remediation run?
  phrasing_ops: 7
  slug: root-fka-slimai-avr-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Billing API from Root (fka Slim.ai) — 1 operation(s) for billing.
  name: Root (fka Slim.ai) Billing API
  phrasing_intents:
  - id: getV3Billing
    intent: Get the current organization's billing record
    question: What is the current billing record for my organization?
  phrasing_ops: 1
  slug: root-fka-slimai-billing-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Core - Discovered Packages V3 API from Root (fka Slim.ai) — 1 operation(s) for core - discovered packages v3.
  name: Root (fka Slim.ai) Core - Discovered Packages V3 API
  phrasing_intents:
  - id: getV3DiscoveredPackages
    intent: List discovered packages with vulnerability tracking
    question: Which open source packages have Root.io discovered in my repositories?
  phrasing_ops: 1
  slug: root-fka-slimai-core-discovered-packages-v3-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The CveFeed API from Root (fka Slim.ai) — 1 operation(s) for cvefeed.
  name: Root (fka Slim.ai) CveFeed API
  phrasing_intents:
  - id: getExternalCveFeed
    intent: Download the CVE feed
    question: Where do I get the full CVE feed for my integrations?
  phrasing_ops: 1
  slug: root-fka-slimai-cvefeed-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Discovery API from Root (fka Slim.ai) — 2 operation(s) for discovery.
  name: Root (fka Slim.ai) Discovery API
  phrasing_intents:
  - id: postV3Discovery
    intent: Record a discovered CVE for a package
    question: How do I record a CVE found in a package during discovery?
  - id: postV3DiscoveryBulk
    intent: Bulk discover CVEs for many packages
    question: Can I submit a batch of discovered packages with CVEs asynchronously?
  phrasing_ops: 2
  slug: root-fka-slimai-discovery-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Invitations API from Root (fka Slim.ai) — 3 operation(s) for invitations.
  name: Root (fka Slim.ai) Invitations API
  phrasing_intents:
  - id: getV3Invites
    intent: List organization invitations
    question: Who has been invited to my organization?
  - id: postV3Invites
    intent: Invite someone to the organization
    question: How do I invite a teammate to my organization?
  - id: postV3InvitesByInviteIDAccept
    intent: Accept an organization invitation
    question: How do I accept an invitation to join an organization?
  - id: postV3InvitesByInviteIDEmail
    intent: Resend an organization invitation email
    question: Can I resend the invitation email for an invite I already created?
  phrasing_ops: 4
  slug: root-fka-slimai-invitations-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Notifications API from Root (fka Slim.ai) — 4 operation(s) for notifications.
  name: Root (fka Slim.ai) Notifications API
  phrasing_intents:
  - id: getV3Notifications
    intent: List notifications
    question: What security alerts and notifications have I received?
  - id: postV3NotificationsReadAll
    intent: Mark all notifications as seen
    question: How do I mark every unread notification as seen at once?
  - id: getV3NotificationsUnreadCount
    intent: Count unread notifications
    question: How many notifications have I not seen?
  - id: patchV3NotificationsByNotificationID
    intent: Mark a notification seen or unseen
    question: How do I mark a single notification as seen?
  phrasing_ops: 4
  slug: root-fka-slimai-notifications-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Organizations API from Root (fka Slim.ai) — 1 operation(s) for organizations.
  name: Root (fka Slim.ai) Organizations API
  phrasing_intents:
  - id: getV3Orgs
    intent: Get my organization
    question: Which organization is my account part of?
  - id: postV3Orgs
    intent: Create an organization
    question: How do I create a new organization?
  phrasing_ops: 2
  slug: root-fka-slimai-organizations-api
- baseURL: https://api.root.io
  baseurl_source: declared
  conformant_ops: 2
  description: The OSVFeed API from Root (fka Slim.ai) — 3 operation(s) for osvfeed.
  name: Root (fka Slim.ai) OSVFeed API
  phrasing_intents:
  - id: getExternalOsvAllJson
    intent: Get the OSV feed index
    question: Is there a lightweight index of all OSV vulnerabilities with modified timestamps?
  - id: headExternalOsvAllJson
    intent: Check the OSV feed index for updates
    question: Has the OSV feed index changed since my last check?
  - id: getExternalOsvAllZip
    intent: Download all OSV advisories in one zip
    question: Can I get every OSV advisory as a separate JSON file in one archive?
  - id: getExternalOsv{id}Json
    intent: Get one OSV advisory record
    question: What does a single OSV advisory contain?
  - id: headExternalOsv{id}Json
    intent: Check one OSV advisory for updates
    question: Has a specific OSV advisory been updated?
  phrasing_ops: 5
  slug: root-fka-slimai-osvfeed-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Package API from Root (fka Slim.ai) — 4 operation(s) for package.
  name: Root (fka Slim.ai) Package API
  phrasing_intents:
  - id: getV3Packages
    intent: List packages with CVEs from scans
    question: Which packages in my image catalog have CVEs?
  - id: getV3PackagesByPkgId
    intent: Get a package by ID
    question: What CVEs are found on a specific package?
  - id: getV3PackagesByPkgIdArtifactsPatches
    intent: Get patch files for a package
    question: Where do I download the patches for a package?
  - id: getV3PackagesByPkgIdArtifactsProvenance
    intent: Get a package's SLSA provenance file
    question: How do I verify the build provenance of a package?
  phrasing_ops: 4
  slug: root-fka-slimai-package-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Patches API from Root (fka Slim.ai) — 3 operation(s) for patches.
  name: Root (fka Slim.ai) Patches API
  phrasing_intents:
  - id: getV3Patches
    intent: List CVE tickets and patch status
    question: Which CVE tickets are open and still being patched?
  - id: getV3PatchesByTicketIDArtifacts
    intent: List research artifacts for a CVE ticket
    question: Where are the research artifacts for a CVE ticket?
  - id: getV3PatchesByTicketIDArtifactsByDownloadKey
    intent: Download a CVE ticket research artifact
    question: How do I download one research artifact from a CVE ticket?
  phrasing_ops: 3
  slug: root-fka-slimai-patches-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The PatchFeed API from Root (fka Slim.ai) — 1 operation(s) for patchfeed.
  name: Root (fka Slim.ai) PatchFeed API
  phrasing_intents:
  - id: getExternalPatchFeed
    intent: Get the public patch feed
    question: What CVE tickets have been patched and are ready for public consumption?
  phrasing_ops: 1
  slug: root-fka-slimai-patchfeed-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Remediation API from Root (fka Slim.ai) — 10 operation(s) for remediation.
  name: Root (fka Slim.ai) Remediation API
  phrasing_intents:
  - id: postV3AnalyzeApk
    intent: Get APK package remediation recommendations
    question: Which patched APK versions fix the packages on my Android device?
  - id: postV3AnalyzeApt
    intent: Get Debian package patch recommendations
    question: Which patched versions of my Debian packages are recommended?
  - id: postV3AnalyzeComposer
    intent: Get Composer package remediation recommendations
    question: Which patched Composer versions fix my PHP packages?
  - id: postV3AnalyzeGolang
    intent: Get Go module remediation recommendations
    question: Which patched Go module versions fix my Go packages?
  - id: postV3AnalyzeMaven
    intent: Get Maven package remediation recommendations
    question: Which patched Maven versions fix my Java packages?
  - id: postV3AnalyzeNpm
    intent: Get NPM package remediation recommendations
    question: Which patched NPM versions fix my JavaScript packages?
  - id: postV3AnalyzeNuget
    intent: Get NuGet package remediation recommendations
    question: Which patched NuGet versions fix my .NET packages?
  - id: postV3AnalyzePypi
    intent: Get PyPI package remediation recommendations
    question: Which patched PyPI versions fix my Python packages?
  phrasing_ops: 10
  slug: root-fka-slimai-remediation-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Security Findings API from Root (fka Slim.ai) — 4 operation(s) for security findings.
  name: Root (fka Slim.ai) Security Findings API
  phrasing_intents:
  - id: getV3SecurityFindings
    intent: List security findings
    question: Which CVEs are found in my images and libraries?
  - id: postV3SecurityFindingsRemediationCounts
    intent: Count vulnerabilities before and after remediation
    question: How many vulnerabilities were fixed per image tag in my remediation workflow?
  - id: getV3SecurityFindingsSummary
    intent: Summarize security findings by status and severity
    question: What is the total count of open security findings by severity?
  - id: getV3SecurityFindingsSummaryDaily
    intent: Summarize security findings by day
    question: How have my security findings changed day by day over the last three months?
  phrasing_ops: 4
  slug: root-fka-slimai-security-findings-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Subscriptions API from Root (fka Slim.ai) — 2 operation(s) for subscriptions.
  name: Root (fka Slim.ai) Subscriptions API
  phrasing_intents:
  - id: getV3Subscriptions
    intent: List image subscriptions
    question: Which image tags are subscribed to in my organization?
  - id: postV3Subscriptions
    intent: Subscribe image tags
    question: How do I subscribe a set of image tags to a registry?
  - id: deleteV3Subscriptions
    intent: Unsubscribe image tags
    question: How do I unsubscribe image tags from a registry?
  - id: getV3SubscriptionsBySubscriptionID
    intent: Get an image subscription
    question: What tag and image data does one subscription hold?
  phrasing_ops: 4
  slug: root-fka-slimai-subscriptions-api
- baseURL: https://api.root.io
  baseurl_source: declared
  conformant_ops: 2
  description: The System Matrix API from Root (fka Slim.ai) — 2 operation(s) for system matrix.
  name: Root (fka Slim.ai) System Matrix API
  phrasing_intents:
  - id: getExternalGlobalsSysMatrix
    intent: Get the supported system matrix (legacy)
    question: Which operating systems and distro versions does the older system matrix endpoint support?
  - id: getV3SysMatrix
    intent: List supported system remediation matrices
    question: Which operating systems, distro versions and ecosystems does Root remediation support?
  phrasing_ops: 2
  slug: root-fka-slimai-system-matrix-api
- baseURL: https://api.root.io
  baseurl_source: declared
  description: The Webhooks API from Root (fka Slim.ai) — 3 operation(s) for webhooks.
  name: Root (fka Slim.ai) Webhooks API
  phrasing_intents:
  - id: getV3SettingsWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions does my organization have?
  - id: postV3SettingsWebhooks
    intent: Create a webhook subscription
    question: How do I get Root to send events to my own endpoint?
  - id: deleteV3SettingsWebhooksByWebhookSubscriptionID
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending events?
  - id: postV3SettingsWebhooksByWebhookSubscriptionIDTestTagCreated
    intent: Test a tag-created webhook
    question: Can I test that a webhook receives image.created events?
  phrasing_ops: 4
  slug: root-fka-slimai-webhooks-api
artifact_total: 51
asyncapis:
- description: ''
  name: Root Fka Slimai Webhooks
  slug: root-fka-slimai-webhooks
collections:
- collection_type: open
  name: Root.io Accounts API
  slug: open-root-fka-slimai-accounts-api
- collection_type: open
  name: Root.io Accounts API Keys API
  slug: open-root-fka-slimai-api-keys-api
- collection_type: open
  name: Root.io Accounts Authentication API
  slug: open-root-fka-slimai-authentication-api
- collection_type: open
  name: Root.io Accounts AVR API
  slug: open-root-fka-slimai-avr-api
- collection_type: open
  name: Root.io Accounts Billing API
  slug: open-root-fka-slimai-billing-api
- collection_type: open
  name: Root.io Accounts Core - Discovered Packages V3 API
  slug: open-root-fka-slimai-core-discovered-packages-v3-api
- collection_type: open
  name: Root.io Accounts CveFeed API
  slug: open-root-fka-slimai-cvefeed-api
- collection_type: open
  name: Root.io Accounts Discovery API
  slug: open-root-fka-slimai-discovery-api
- collection_type: open
  name: Root.io Accounts Invitations API
  slug: open-root-fka-slimai-invitations-api
- collection_type: open
  name: Root.io Accounts Notifications API
  slug: open-root-fka-slimai-notifications-api
- collection_type: open
  name: Root.io Accounts Organizations API
  slug: open-root-fka-slimai-organizations-api
- collection_type: open
  name: Root.io Accounts OSVFeed API
  slug: open-root-fka-slimai-osvfeed-api
- collection_type: open
  name: Root.io Accounts Package API
  slug: open-root-fka-slimai-package-api
- collection_type: open
  name: Root.io Accounts Patches API
  slug: open-root-fka-slimai-patches-api
- collection_type: open
  name: Root.io Accounts PatchFeed API
  slug: open-root-fka-slimai-patchfeed-api
- collection_type: open
  name: Root.io Accounts Remediation API
  slug: open-root-fka-slimai-remediation-api
- collection_type: open
  name: Root.io Accounts Security Findings API
  slug: open-root-fka-slimai-security-findings-api
- collection_type: open
  name: Root.io Accounts Subscriptions API
  slug: open-root-fka-slimai-subscriptions-api
- collection_type: open
  name: Root.io Accounts System Matrix API
  slug: open-root-fka-slimai-system-matrix-api
- collection_type: open
  name: Root.io Accounts Webhooks API
  slug: open-root-fka-slimai-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/root-fka-slimai/plans/root-fka-slimai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/root-fka-slimai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/root-fka-slimai/capabilities/root-fka-slimai-capability-edges.yml
  title: Root (fka Slim.ai) Business Capability Map
  type: CapabilityMap
  url: capabilities/root-fka-slimai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/root-fka-slimai/overlays/root-fka-slimai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/root-fka-slimai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/root-fka-slimai/agentic-access/root-fka-slimai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/root-fka-slimai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/root-fka-slimai/security/root-fka-slimai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/root-fka-slimai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/root-fka-slimai/authentication/root-fka-slimai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/root-fka-slimai-authentication.yml
- group: build
  href: https://artifacts.apis.io/root-fka-slimai/packages/root-fka-slimai-packages.yml
  title: ''
  type: Packages
  url: packages/root-fka-slimai-packages.yml
- group: agent
  href: https://artifacts.apis.io/root-fka-slimai/mcp/root-fka-slimai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/root-fka-slimai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/root-fka-slimai/llms/root-fka-slimai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/root-fka-slimai-llms.txt
- group: design
  href: https://artifacts.apis.io/root-fka-slimai/conformance/root-fka-slimai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/root-fka-slimai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.root.io/compliance/certifications
- group: design
  href: https://artifacts.apis.io/root-fka-slimai/errors/root-fka-slimai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/root-fka-slimai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/root-fka-slimai/lifecycle/root-fka-slimai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/root-fka-slimai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/root-fka-slimai/conventions/root-fka-slimai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/root-fka-slimai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/root-fka-slimai/conventions/root-fka-slimai-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/root-fka-slimai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/root-fka-slimai/changelog/root-fka-slimai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/root-fka-slimai-changelog.yml
- group: build
  href: https://artifacts.apis.io/root-fka-slimai/cli/root-fka-slimai-cli.yml
  title: ''
  type: CLI
  url: cli/root-fka-slimai-cli.yml
- group: design
  href: https://artifacts.apis.io/root-fka-slimai/data-model/root-fka-slimai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/root-fka-slimai-data-model.yml
- group: design
  href: https://artifacts.apis.io/root-fka-slimai/asyncapi/root-fka-slimai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/root-fka-slimai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/root-fka-slimai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/root-fka-slimai/security/root-fka-slimai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/root-fka-slimai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.root.io/compliance/security-posture
- group: auth
  href: https://artifacts.apis.io/root-fka-slimai/security/root-fka-slimai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/root-fka-slimai-trust-center.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.root.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.root.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.root.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://start-chat.com/slack/Root/ghdO0t
- group: company
  title: ''
  type: Blog
  url: https://www.root.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rootio-avr
- group: start
  title: ''
  type: SignUp
  url: https://app.root.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.root.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.root.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.root.io/
- group: other
  href: https://artifacts.apis.io/root-fka-slimai/compliance/root-fka-slimai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/root-fka-slimai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rootio-avr/root-ai
created: '2026-07-17'
description: 'Root (formerly Slim.ai) is a container and dependency security company backed by Insight Partners. Its "secure supply" platform delivers end-to-end, autonomous vulnerability remediation for container images and application packages: a fleet of AI agents (Agentic Vulnerability Remediation, AVR) researches, patches, tests, and ships Root Patches within minutes of CVE publication, without base-image changes or forced version upgrades. Root operates the Root Image Catalog (cr.root.io), Library Catalog, and OS-package registry (pkg.root.io), and exposes a REST API (api.root.io) for querying patch status, security findings, subscriptions, and pulling SBOM, VEX, and provenance artifacts, plus Standard-Webhooks notifications and a first-party CLI (rootio_patcher).'
finops:
- has_sources: true
  method: derived
  name: Root (fka Slim.ai) Finops
  primary_unit: total fee (incl. 10 users)
  service_category: ''
  slug: root-fka-slimai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/root-fka-slimai.png
layout: provider
modified: '2026-07-21'
name: Root (fka Slim.ai)
nav: Providers
network: true
overview: 'Root (fka Slim.ai) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, API Keys API, Authentication API, and 17 more. Tagged areas include Company, Security, Vulnerability Management, Container Security, and DevSecOps.


  The Root (fka Slim.ai) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Root (fka Slim.ai)''s developer surface includes authentication, changelog, CLI, documentation, getting-started guide, support, engineering blog, and 28 more developer resources.'
plans:
- name: Root (fka Slim.ai) Plans Pricing
  plan_count: 9
  slug: root-fka-slimai-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Root (fka Slim.ai) API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 12
  slug: root-fka-slimai-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.38
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.3
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/root-fka-slimai/root-fka-slimai-2026-08-17T081633.png
security:
- kind: authentication
  name: Root (fka Slim.ai) Authentication
  slug: root-fka-slimai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Root (fka Slim.ai) Domain Security
  slug: root-fka-slimai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Root (fka Slim.ai) Vulnerability Disclosure
  slug: root-fka-slimai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Root (fka Slim.ai) Trust Center
  slug: root-fka-slimai-trust-center
  summary_line: SOC 2 Type II, Cyber Essentials, SLSA, FIPS 140-3, STIG
skill_count: 2
skills:
- name: Monitor security findings and subscribe to remediated images
  slug: root-fka-slimai-monitor-and-subscribe
  url: https://artifacts.apis.io/root-fka-slimai/skills/root-fka-slimai-monitor-and-subscribe.md
- name: Remediate application dependencies with Root
  slug: root-fka-slimai-remediate-dependencies
  url: https://artifacts.apis.io/root-fka-slimai/skills/root-fka-slimai-remediate-dependencies.md
slug: root-fka-slimai
tags:
- Company
- Security
- Vulnerability Management
- Container Security
- DevSecOps
- Software Supply Chain
- CVE
- SBOM
- Open Source
- Patching
website: https://www.root.io/
---
