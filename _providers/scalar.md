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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 227
  human_in_the_loop: 4
  name: Scalar Agentic Access
  operation_count: 301
  slug: scalar-agentic-access
  summary_line: 301 operations · 227 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Core services for Scalar as defined in the OpenAPI spec.
  name: Scalar Core API
  slug: scalar-core
- description: Scalar API References renders modern, interactive API documentation from OpenAPI and Swagger specifications. Features include multiple themes, custom styling, dark mode, mobile responsiveness, built-i
  name: Scalar API References
  slug: scalar-api-references
- description: Scalar API Client is a fully open-source, offline-first REST API client built on the OpenAPI standard. Supports collections, environments, pre/post-response scripting, test results, and collection run
  name: Scalar API Client
  slug: scalar-api-client
- description: Scalar Docs enables teams to create and publish developer documentation that stays in sync with their API and code. Supports writing with a WYSIWYG editor, pulling Markdown and MDX files from reposito
  name: Scalar Docs
  slug: scalar-docs
- description: Scalar Registry provides centralized management and versioning of OpenAPI Documents, JSON Schemas, and Spectral Rules with deep Git integration. Serves as the single source of truth for API definition
  name: Scalar Registry
  slug: scalar-registry
- description: 'Scalar SDKs generates type-safe client libraries from OpenAPI specifications. Supported languages include TypeScript, Python, Golang, PHP, Java, and Ruby. Features include automated GitHub workflows, '
  name: Scalar SDKs
  slug: scalar-sdks
- description: The Scalar CLI is a command-line interface for managing OpenAPI files, generating documentation, running mock servers, validating specs, and publishing to the Scalar Registry. Enables CI/CD integratio
  name: Scalar CLI
  slug: scalar-cli
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The access-groups API from Scalar — 5 operation(s) for access-groups.
  name: Scalar Access Groups API
  phrasing_intents:
  - id: getv1AccessGroupsSlug
    intent: Get an access group by slug
    question: How do I look up an access group when I know its slug?
  - id: postv1AccessGroups
    intent: Create an access group
    question: How do I create a new access group?
  - id: getV1AccessGroups
    intent: List access groups
    question: Which access groups exist for my team?
  - id: deletev1AccessGroupsUid
    intent: Delete an access group
    question: How do I delete an access group?
  - id: patchv1AccessGroupsUid
    intent: Update an access group
    question: How do I rename an access group?
  - id: postv1AccessGroupsUidEmails
    intent: Add an email to an access group
    question: How do I add an email address to an access group?
  - id: deletev1AccessGroupsUidEmails
    intent: Remove an email from an access group
    question: How do I remove an email from an access group?
  - id: postv1AccessGroupsUidDomains
    intent: Add a domain to an access group
    question: How do I let everyone at a company domain into an access group?
  phrasing_ops: 9
  slug: scalar-access-groups-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The analytics API from Scalar — 4 operation(s) for analytics.
  name: Scalar Analytics API
  phrasing_intents:
  - id: getanalyticsProjectsProjectUidOverview
    intent: Get a docs project's analytics overview
    question: What are the KPI totals and timeseries for my docs project?
  - id: getanalyticsProjectsProjectUidPages
    intent: List a docs project's most viewed pages
    question: Which pages on my docs site get the most views?
  - id: getanalyticsProjectsProjectUidReferrers
    intent: List a docs project's top referrers
    question: Where are visitors to my docs site coming from?
  - id: getanalyticsProjectsProjectUidConsumers
    intent: Break down a docs project's visitors by type
    question: What share of my docs traffic comes from bots versus llms?
  phrasing_ops: 4
  slug: scalar-analytics-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The api-docs API from Scalar — 13 operation(s) for api-docs.
  name: Scalar API Docs API
  phrasing_intents:
  - id: postmanagedDocAccessGroup
    intent: Add an access group to a managed doc
    question: How do I grant a team group access to a managed API document?
  - id: deletemanagedDocAccessGroup
    intent: Remove an access group from a managed doc
    question: How do I revoke a team group's access to a managed API document?
  - id: postmanagedDocAvailable
    intent: Check if a managed doc slug is available
    question: Is a registry slug still available for a new managed API document?
  - id: getmanagedDocNamespace
    intent: List managed documents in a namespace
    question: What managed API documents exist in a given namespace?
  - id: postmanagedDocNamespace
    intent: Create a managed API document
    question: How do I create a new managed API document in a namespace?
  - id: patchmanagedDocNamespaceSlug
    intent: Update metadata on a managed API document
    question: How do I rename a managed API document or change its ruleset?
  - id: deletemanagedDocNamespaceSlug
    intent: Delete a managed API document and all its versions
    question: How do I delete a managed API document and every version of it?
  - id: getmanagedDocNamespaceSlug
    intent: Get a managed API document
    question: What is the current version and ruleset of a managed API document?
  phrasing_ops: 26
  slug: scalar-api-docs-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The auth API from Scalar — 27 operation(s) for auth.
  name: Scalar Auth API
  phrasing_intents:
  - id: getme
    intent: Get my own user profile
    question: How do I see my own user profile?
  - id: postloginEmail
    intent: Log in with email and password
    question: How do I sign in to my Scalar account with an email and password?
  - id: postloginEmailSignup
    intent: Register a new account with email and password
    question: How do I sign up for a new Scalar account with an email and password?
  - id: postloginEmailOtp
    intent: Send an email verification code
    question: How do I get a one-time code sent to my email for login?
  - id: postloginEmailOtpVerify
    intent: Verify an email verification code
    question: How do I confirm the one-time code I received by email?
  - id: postloginRefresh
    intent: Refresh an access token
    question: How do I get a new access token using my refresh token?
  - id: postloginExchange
    intent: Exchange a short-lived URL token for tokens
    question: How do I turn a short-lived URL token into access and refresh tokens?
  - id: postloginGetExchange
    intent: Get an exchange token for another domain
    question: How do I get a token I can redirect a user to a different domain with?
  phrasing_ops: 30
  slug: scalar-auth-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The docs API from Scalar — 6 operation(s) for docs.
  name: Scalar Docs API
  phrasing_intents:
  - id: postdocsVersion
    intent: Create a new docs version
    question: How do I publish a new version of my documentation?
  - id: postdocsCreateProject
    intent: Create a WYSIWYG docs project
    question: How do I start a new documentation project with a guide and reference?
  - id: deletedocsDeleteProject
    intent: Delete a docs project
    question: How do I delete a documentation project?
  - id: postdocsDuplicate
    intent: Duplicate a docs page
    question: How do I copy a page into a different version of my docs?
  - id: postprojectUpdate
    intent: Update a docs project
    question: How do I change the theme or privacy of a docs project?
  - id: postdocsProjectChangePrivacy
    intent: Switch a docs project between private and public
    question: Can I flip a documentation project from public to private and back again?
  phrasing_ops: 6
  slug: scalar-docs-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The Docs Projects API from Scalar — 9 operation(s) for docs projects.
  name: Scalar Docs Projects API
  phrasing_intents:
  - id: postdocsProjectsCreate
    intent: Create a unified docs project
    question: How do I create a unified docs project backed by GitHub or Bitbucket?
  - id: deletedocsProjectsDelete
    intent: Delete a unified docs project
    question: How do I delete a docs project and tear down its deploys and cached builds?
  - id: getdocsProjectsSlug
    intent: Get a unified docs project by slug
    question: How do I look up a docs project by its slug?
  - id: postdocsProjectsUpdateRepoSettings
    intent: Update a docs project's tracked branch and config path
    question: How do I change which branch a docs project tracks?
  - id: postdocsProjectsProjectUidLinkGithub
    intent: Convert a Forgejo docs project to GitHub
    question: How do I move a Forgejo-backed docs project to GitHub?
  - id: postdocsProjectsProjectUidUnlinkGithub
    intent: Convert a GitHub-backed docs project to Forgejo
    question: Is it possible to stop hosting my docs project on GitHub and go back to Forgejo?
  - id: postdocsProjectsProjectUidLinkBitbucket
    intent: Link a Bitbucket repo to a docs project
    question: How do I take the content from a Forgejo docs project and push it into a Bitbucket repo?
  - id: postdocsProjectsProjectUidUnlinkBitbucket
    intent: Convert a Bitbucket-backed docs project to Forgejo
    question: Can I get my Bitbucket-backed docs project back as a Forgejo project?
  phrasing_ops: 14
  slug: scalar-docs-projects-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The Forgejo API from Scalar — 1 operation(s) for forgejo.
  name: Scalar Forgejo API
  phrasing_intents:
  - id: getforgejoGitCredentials
    intent: Get Forgejo git credentials
    question: What git credentials does Forgejo use for the authenticated user?
  phrasing_ops: 1
  slug: scalar-forgejo-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The github API from Scalar — 16 operation(s) for github.
  name: Scalar Github API
  phrasing_intents:
  - id: getgithubAuthorize
    intent: Save a GitHub token for a user
    question: How do I save a GitHub OAuth code so I can query a user's repos?
  - id: getgithubLinkInitiate
    intent: Start linking a GitHub account
    question: How do I start the GitHub authorization flow for a user?
  - id: getgithubRepos
    intent: List repos a user can link
    question: Which repositories can I link to a project?
  - id: getgithubReposId
    intent: Get a GitHub repository's info
    question: What are the details of a specific GitHub repository?
  - id: postgithubLinkRepo
    intent: Link a GitHub repo to a project
    question: How do I link an existing GitHub repository to a project?
  - id: getgithubDocsProjectUidCommits
    intent: List commits on a docs project's repo
    question: How do I see the commit history of a docs project's GitHub repo?
  - id: getgithubDocsProjectUidBranches
    intent: List branches of a docs project's repo
    question: Which branches exist on a docs project's GitHub repo?
  - id: postgithubDocsProjectUidPullRequest
    intent: Open a PR on a docs project's repo
    question: How do I open a pull request on a docs project's GitHub repo?
  phrasing_ops: 19
  slug: scalar-github-api
- description: The Internal API from Scalar — 1 operation(s) for internal.
  name: Scalar Internal API
  phrasing_intents:
  - id: postinternalSdkAuthorizeGithub
    intent: Get a GitHub token for an SDK repository
    question: How do I get a GitHub token for a linked SDK repository?
  phrasing_ops: 1
  slug: scalar-internal-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The login-portals API from Scalar — 3 operation(s) for login-portals.
  name: Scalar Login Portals API
  phrasing_intents:
  - id: getloginPortalsSlug
    intent: Get a login portal
    question: How do I look up one login portal by its slug?
  - id: getloginPortals
    intent: List login portals
    question: Which login portals exist for my team?
  - id: postloginPortals
    intent: Create a login portal
    question: How do I create a new login portal for my team?
  - id: deleteloginPortals
    intent: Delete a login portal
    question: How do I delete one login portal by its slug?
  - id: postloginPortalsUpdate
    intent: Update a login portal's metadata
    question: Can I rename an existing login portal?
  phrasing_ops: 5
  slug: scalar-login-portals-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The payment API from Scalar — 6 operation(s) for payment.
  name: Scalar Payment API
  phrasing_intents:
  - id: poststripe
    intent: Handle Stripe webhooks
    question: How do I process a Stripe webhook event through Scalar?
  - id: postpaymentStart
    intent: Start a checkout or redirect to billing portal
    question: How do I send a customer to the Stripe checkout for a plan?
  - id: postpaymentBillingStart
    intent: Start a billing management session
    question: How do I open a Stripe management session for a team's billing?
  - id: postinternalBillingSyncSubscription
    intent: Sync a team's billable resources with Stripe
    question: How do I sync a team's billable resources with Stripe?
  - id: postinternalBillingIncrementAgentMessages
    intent: Increment a team's agent message usage
    question: How do I bill a team for the messages their agents sent?
  - id: postinternalBillingIncrementAgentTokens
    intent: Increment a team's agent token usage
    question: How do I bill a team for the tokens their agents used?
  phrasing_ops: 6
  slug: scalar-payment-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The publish API from Scalar — 11 operation(s) for publish.
  name: Scalar Publish API
  phrasing_intents:
  - id: postpublishDnsCheck
    intent: Check DNS records for a subdomain
    question: How do I validate the DNS records for a subdomain before publishing?
  - id: deleteunpublish
    intent: Remove the active deploy without deleting cached assets
    question: How do I remove the current live deploy but keep the cached assets?
  - id: deletepublish
    intent: Delete a publish record and its cached assets
    question: How do I delete a published site record and its cached assets?
  - id: postpubsubPublishDeleted
    intent: Delete a cached build from the GCP bucket
    question: How do I remove a cached build from the GCP bucket?
  - id: postpublishRedeploy
    intent: Redeploy a previous publish
    question: How do I redeploy an earlier publish instead of a new one?
  - id: deletepublishBulk
    intent: Bulk delete non-deployed publish records
    question: How do I bulk delete all non-deployed publish records?
  - id: postpublishCancel
    intent: Cancel an in-flight publish
    question: How do I cancel a publish that hasn't gone live yet?
  - id: getpublishLogsPublishUid
    intent: Get logs for a CLI publish
    question: How do I check the logs for a CLI publish?
  phrasing_ops: 11
  slug: scalar-publish-api
- description: The pubsub API from Scalar — 7 operation(s) for pubsub.
  name: Scalar Pubsub API
  phrasing_intents:
  - id: postpubsubSdkBuildComplete
    intent: Report a successful SDK build
    question: How do I tell Scalar that an SDK generation build succeeded?
  - id: postpubsubSdkBuildFailed
    intent: Report a failed SDK build
    question: What do I send when an SDK generation build fails?
  - id: postpubsubApiVersionCreatedCreateSdkVersion
    intent: Create an SDK version when an API version is created
    question: How do I generate an SDK version when a new API version is released?
  - id: postpubsubSdkVersionCreated
    intent: Report a new SDK version
    question: How do I notify Scalar that a new SDK version was created?
  - id: postpubsubSdkRepositoryLinked
    intent: Link a repository to an SDK
    question: How do I connect a Git repository to an SDK?
  - id: postpubsubSdkGitComplete
    intent: Report a successful SDK git sync
    question: How do I confirm an SDK git sync succeeded?
  - id: postpubsubSdkGitFailed
    intent: Report a failed SDK git sync
    question: What do I send when an SDK git sync fails?
  phrasing_ops: 7
  slug: scalar-pubsub-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The rules API from Scalar — 6 operation(s) for rules.
  name: Scalar Rules API
  phrasing_intents:
  - id: getrulesetsNamespaceSlug
    intent: Get a ruleset by namespace and slug
    question: How do I read the document behind a ruleset with a namespace and slug?
  - id: patchrulesetsNamespaceSlug
    intent: Update a ruleset's metadata
    question: How do I rename a ruleset or mark it private?
  - id: deleterulesetsNamespaceSlug
    intent: Delete a ruleset
    question: How do I delete a ruleset by its namespace and slug?
  - id: getrulesetsGetByIdUid
    intent: Get a rule set document
    question: How do I load the rule document for a given uid?
  - id: getrulesetsNamespace
    intent: List all rulesets in a namespace
    question: Which rulesets exist in a given namespace?
  - id: postrulesetsNamespace
    intent: Create a ruleset in a namespace
    question: How do I create a new rule in a namespace?
  - id: postrulesetsUpload
    intent: Update a ruleset's content
    question: How do I replace the content of an existing ruleset?
  - id: postrulesAccessGroup
    intent: Grant an access group to a ruleset
    question: How do I give a group access to a ruleset?
  phrasing_ops: 10
  slug: scalar-rules-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The schemas API from Scalar — 7 operation(s) for schemas.
  name: Scalar Schemas API
  phrasing_intents:
  - id: postschemasCheckSlug
    intent: Check if a schema slug is available
    question: Is the slug I want for a schema still free?
  - id: postschemasAccessGroup
    intent: Add an access group to a schema
    question: How do I grant a team access to a managed schema?
  - id: deleteschemasAccessGroup
    intent: Remove an access group from a schema
    question: How do I revoke a team's access to a managed schema?
  - id: getschemasNamespace
    intent: List schemas in a namespace
    question: What schemas exist in a namespace?
  - id: postschemasNamespace
    intent: Create a managed schema
    question: How do I create a new managed schema?
  - id: patchschemasNamespaceSlug
    intent: Update a schema's metadata
    question: How do I rename a managed schema or change its description?
  - id: deleteschemasNamespaceSlug
    intent: Delete a schema and all its versions
    question: How do I delete a managed schema and every version of it?
  - id: getschemasNamespaceSlugVersionSemver
    intent: Get a schema version's document
    question: What does a particular version of a schema contain?
  phrasing_ops: 12
  slug: scalar-schemas-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The share API from Scalar — 1 operation(s) for share.
  name: Scalar Share API
  phrasing_intents:
  - id: postshareUploadNamespace
    intent: Upload a document to the share namespace
    question: How do I upload a document to the share namespace?
  phrasing_ops: 1
  slug: scalar-share-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The signup API from Scalar — 1 operation(s) for signup.
  name: Scalar Signup API
  phrasing_intents:
  - id: postsignupData
    intent: Save signup documents
    question: How do I save the documents a user uploaded during signup?
  phrasing_ops: 1
  slug: scalar-signup-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The team API from Scalar — 36 operation(s) for team.
  name: Scalar Team API
  phrasing_intents:
  - id: getmeTeams
    intent: List teams I belong to
    question: Which teams am I a member of?
  - id: postteamSlug
    intent: Update a team's slug
    question: How do I change a team's URL slug?
  - id: postteamSlugAvailable
    intent: Check if a team slug is free
    question: Is a team slug already taken?
  - id: postteamCreate
    intent: Create a new team
    question: How do I create a new team?
  - id: postteamInvite
    intent: Invite a member to a team
    question: How do I add a new person to my team?
  - id: deleteteamInvite
    intent: Cancel a team invite
    question: How do I withdraw an invitation I sent to a team?
  - id: patchteamInvite
    intent: Resend a team invite
    question: How do I resend an invitation to someone on my team?
  - id: getteamAcceptInvite
    intent: Accept a team invite
    question: How do I join a team from an invitation email?
  phrasing_ops: 45
  slug: scalar-team-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The themes API from Scalar — 4 operation(s) for themes.
  name: Scalar Themes API
  phrasing_intents:
  - id: getthemesSlug
    intent: Get a theme by slug
    question: How do I fetch the document behind a theme slug?
  - id: patchthemesSlug
    intent: Update a theme's metadata
    question: Can I rename a theme without touching its document?
  - id: putthemesSlug
    intent: Replace a theme document
    question: Can I overwrite a theme's entire document?
  - id: deletethemesSlug
    intent: Delete a theme
    question: How do I delete a theme?
  - id: getthemes
    intent: List all team themes
    question: Which themes does my team have?
  - id: postthemes
    intent: Create a theme
    question: How do I create a new theme for my team?
  - id: postpubsubThemeUpdated
    intent: Publish a theme update
    question: How do I publish that a theme was updated?
  - id: postpubsubThemeDeleted
    intent: Publish a theme deletion
    question: How do I publish that a theme was deleted?
  phrasing_ops: 8
  slug: scalar-themes-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The utility API from Scalar — 3 operation(s) for utility.
  name: Scalar Utility API
  phrasing_intents:
  - id: postfeedback
    intent: Submit app feedback
    question: How do I send feedback about the app?
  - id: postsignupData
    intent: Save signup documents
    question: How do I save the documents a user uploaded during signup?
  - id: postwaitlist
    intent: Join the waitlist
    question: How do I sign up for the waitlist?
  phrasing_ops: 3
  slug: scalar-utility-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The vcs API from Scalar — 6 operation(s) for vcs.
  name: Scalar VCS API
  phrasing_intents:
  - id: getvcsBitbucketAuthorize
    intent: Exchange a Bitbucket OAuth code for a token
    question: How do I save a Bitbucket OAuth code to my user record?
  - id: getvcsBitbucketLinkInitiate
    intent: Start linking a Bitbucket account
    question: How do I get the Bitbucket authorize URL for linking?
  - id: getvcsBitbucketWorkspaces
    intent: List Bitbucket workspaces I can write to
    question: Which Bitbucket workspaces can I write to?
  - id: getvcsBitbucketDocsProjectUidBranches
    intent: List branches of a Bitbucket DocsProject repo
    question: What branches exist on the Bitbucket repo backing a DocsProject?
  - id: postvcsBitbucketDisconnectAccount
    intent: Disconnect my Bitbucket account
    question: How do I unlink my Bitbucket account and lose its tokens?
  - id: postvcsGithubDisconnectAccount
    intent: Disconnect my GitHub account
    question: How do I unlink my GitHub account?
  phrasing_ops: 6
  slug: scalar-vcs-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The waitlist API from Scalar — 1 operation(s) for waitlist.
  name: Scalar Waitlist API
  phrasing_intents:
  - id: postwaitlist
    intent: Join the waitlist for products
    question: How do I get on the waitlist for Scalar products?
  phrasing_ops: 1
  slug: scalar-waitlist-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The workspace API from Scalar — 6 operation(s) for workspace.
  name: Scalar Workspace API
  phrasing_intents:
  - id: postworkspacesNamespace
    intent: Create a team workspace
    question: How do I create a new workspace for my team?
  - id: patchworkspacesNamespaceSlug
    intent: Update a team workspace's metadata
    question: How do I rename an existing workspace?
  - id: deleteworkspacesNamespaceSlug
    intent: Delete a team workspace
    question: How do I delete a workspace my team no longer uses?
  - id: postworkspacesNamespaceSlugVersion
    intent: Create or update a workspace JSON version
    question: How do I save a new version of a workspace's JSON?
  - id: postworkspacesNamespaceSlugAccessGroup
    intent: Add an access group to a workspace
    question: How do I grant an access group permission to a workspace?
  - id: deleteworkspacesNamespaceSlugAccessGroup
    intent: Remove an access group from a workspace
    question: How do I revoke an access group's permission on a workspace?
  - id: getworkspacesNamespaceSlugAvailable
    intent: Check if a workspace namespace and slug are available
    question: Is a workspace slug still free to use?
  - id: deleteworkspacesNamespaceSlugVersionVersion
    intent: Delete a workspace version
    question: How do I delete an old version of a workspace?
  phrasing_ops: 8
  slug: scalar-workspace-api
- description: Open-source (MIT) renderer that turns an OpenAPI/Swagger or AsyncAPI document into an interactive API reference with a built-in request-testing panel and multi-language code samples. Embeds from a sin
  name: Scalar API Reference
  provenance: unpublished
  slug: scalar-api-reference
- description: 'Hosted developer-portal product that combines Markdown/MDX guides with generated API references, custom domains and subdomains, themes, versions, and two-way Git Sync from GitHub. Content is deployed '
  name: Scalar Docs Platform
  provenance: unpublished
  slug: scalar-docs-platform
- description: Hosted SDK generation that produces type-safe client libraries from an OpenAPI document for TypeScript, Python, Go, Java, PHP, C#, and Ruby, kept in sync with the registry. Paid add-on on the hosted p
  name: Scalar SDK Generation
  provenance: unpublished
  slug: scalar-sdk-generation
- description: AI layer that lets developers chat with an API inside the docs and exposes hosted MCP (Model Context Protocol) servers generated from an OpenAPI document so agents can call the API. Metered in Agent S
  name: Scalar Agent and MCP
  provenance: modeled
  slug: scalar-agent-mcp
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The sdks API from Scalar — 18 operation(s) for sdks.
  name: Scalar SDKS API
  phrasing_intents:
  - id: postv1SdksSync
    intent: Trigger a git sync for an SDK build
    question: How do I kick off a git sync to rebuild an SDK?
  - id: postv1Sdks
    intent: Generate an SDK from an API registry
    question: How do I generate a client SDK from an API registry?
  - id: getV1Sdks
    intent: List the team's SDKs
    question: Which SDKs has my team generated?
  - id: postv1SdksVersion
    intent: Create a new version of an SDK
    question: How do I release a new version of an existing SDK?
  - id: deleteV1SdksVersion
    intent: Delete an SDK version
    question: How do I delete an old version of an SDK?
  - id: patchv1SdksUid
    intent: Update an SDK
    question: How do I rename an SDK or change its namespace?
  - id: deletev1SdksUid
    intent: Delete an SDK
    question: How do I delete an entire SDK?
  - id: getV1SdksUid
    intent: Get an SDK by UID
    question: What are the details of one SDK?
  phrasing_ops: 31
  slug: scalar-sdks-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The mcp-servers API from Scalar — 5 operation(s) for mcp-servers.
  name: Scalar MCP Servers API
  phrasing_intents:
  - id: postV1McpServers
    intent: Create an MCP server
    question: How do I create an MCP server with its own identity and agent?
  - id: postV1McpServersInstant
    intent: Create an MCP server with one API document
    question: Can I create an MCP server and install it with one API document in a single call?
  - id: patchV1McpServersUid
    intent: Rename or relabel an MCP server
    question: Can I rename an MCP server after it's created?
  - id: deleteV1McpServersUid
    intent: Delete an MCP server
    question: How do I delete an MCP server by its UID?
  - id: putV1McpServersUidDomain
    intent: Claim a custom domain for an MCP server
    question: How do I claim a custom domain for my MCP server?
  - id: deleteV1McpServersUidDomain
    intent: Release a custom domain from an MCP server
    question: How do I free up a custom domain I no longer use on an MCP server?
  - id: postV1McpServersUidDomainCheck
    intent: Check a custom domain's DNS and certificate
    question: How do I verify that my custom domain's DNS and certificate are correct?
  phrasing_ops: 7
  slug: scalar-mcp-servers-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The OAuth API from Scalar — 7 operation(s) for oauth.
  name: Scalar OAuth API
  phrasing_intents:
  - id: postOauthRequests
    intent: Start an OAuth authorization request
    question: How do I begin an OAuth flow for a client?
  - id: getOauthRequestsUid
    intent: Read a pending OAuth request
    question: What scopes is a pending OAuth request asking for?
  - id: postOauthRequestsUidDecision
    intent: Approve or deny an OAuth request
    question: How do I approve a client's OAuth request?
  - id: postOauthToken
    intent: Exchange a code or rotate a refresh token
    question: How do I exchange an authorization code for an access token?
  - id: postOauthRevoke
    intent: Revoke a refresh token
    question: How do I revoke a refresh token?
  - id: postTeamsOauthClients
    intent: Register an OAuth app for the team
    question: How do I register a new OAuth app for my team?
  - id: getTeamsOauthClients
    intent: List OAuth apps registered to the team
    question: Which OAuth apps has my team registered?
  - id: deleteTeamsOauthClientsUid
    intent: Delete an OAuth app and revoke its grants
    question: How do I delete an OAuth app and revoke all user grants?
  phrasing_ops: 8
  slug: scalar-oauth-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The registry-git API from Scalar — 11 operation(s) for registry-git.
  name: Scalar Registry Git API
  phrasing_intents:
  - id: patchRegistryGitAssetNamespaceSlugConfig
    intent: Change a registry resource's git publish settings
    question: How do I make a registry resource publish automatically when its git branch is pushed to?
  - id: getRegistryGitAssetNamespaceSlugHistory
    intent: Get raw git history of a registry resource
    question: What git commits have been made to a registry resource over time?
  - id: getRegistryGitAssetNamespaceSlugPublishes
    intent: List a registry resource's git publishes
    question: Which git commits have been published to a registry resource?
  - id: getRegistryGitAssetNamespaceSlugSource
    intent: Get a registry resource's authoring source
    question: Where is the authoring source of a registry resource, with its linked repo resolved?
  - id: getRegistryGitAssetNamespaceSlugBranches
    intent: List branches of a registry resource's repo
    question: Which branches exist in the linked repository of a registry resource?
  - id: postRegistryGitAssetNamespaceSlugBranches
    intent: Create a branch on a registry resource's repo
    question: How do I create a new branch in the linked repository of a registry resource?
  - id: getRegistryGitAssetNamespaceSlugFile
    intent: Read a registry resource's canonical file
    question: What does the canonical file of a registry resource contain at a given commit?
  - id: postRegistryGitAssetNamespaceSlugPublish
    intent: Publish a registry resource from a git commit
    question: How do I publish a registry resource from a specific git commit?
  phrasing_ops: 12
  slug: scalar-registry-git-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: The user-info-hooks API from Scalar — 2 operation(s) for user-info-hooks.
  name: Scalar User Info Hooks API
  phrasing_intents:
  - id: getDocsProjectUidUserInfoHook
    intent: Check personalization status for a docs project
    question: Is personalization enabled for a docs project?
  - id: postDocsProjectUserInfoHookRotateSecret
    intent: Rotate the user info hook signing secret
    question: How do I rotate the user info hook signing secret for a docs project?
  phrasing_ops: 2
  slug: scalar-user-info-hooks-api
- baseURL: https://api.scalar.com/core
  baseurl_source: spec
  description: Register endpoints for platform events, and inspect what was delivered to them.
  name: Scalar Webhooks API
  phrasing_intents:
  - id: postV1Webhooks
    intent: Subscribe a URL to receive events
    question: How do I get webhook events delivered to my server?
  - id: patchV1WebhooksUid
    intent: Update a webhook subscription
    question: How do I change the URL a webhook posts to?
  - id: deleteV1WebhooksUid
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending events?
  - id: postV1WebhooksUidSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: getV1WebhooksDeliveryCounts
    intent: Count successful webhook deliveries
    question: Which of my webhooks have delivered successfully?
  - id: getV1WebhooksUidDeliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook deliver recently?
  - id: postV1WebhooksUidTest
    intent: Send a test event to a webhook
    question: How do I check that a webhook is working?
  phrasing_ops: 7
  slug: scalar-webhooks-api
artifact_total: 138
asyncapis:
- description: ''
  name: Scalar Webhooks
  slug: scalar-webhooks
collections:
- collection_type: open
  name: Core access-groups API
  slug: open-scalar-access-groups-api
- collection_type: open
  name: Core access-groups analytics API
  slug: open-scalar-analytics-api
- collection_type: open
  name: Core access-groups api-docs API
  slug: open-scalar-api-docs-api
- collection_type: open
  name: Core access-groups auth API
  slug: open-scalar-auth-api
- collection_type: open
  name: Core
  slug: open-scalar-core
- collection_type: open
  name: Core access-groups docs API
  slug: open-scalar-docs-api
- collection_type: open
  name: Core access-groups Docs Projects API
  slug: open-scalar-docs-projects-api
- collection_type: open
  name: Core access-groups Forgejo API
  slug: open-scalar-forgejo-api
- collection_type: open
  name: Core access-groups github API
  slug: open-scalar-github-api
- collection_type: open
  name: Core access-groups Internal API
  slug: open-scalar-internal-api
- collection_type: open
  name: Core access-groups login-portals API
  slug: open-scalar-login-portals-api
- collection_type: open
  name: Core access-groups payment API
  slug: open-scalar-payment-api
- collection_type: open
  name: Core access-groups publish API
  slug: open-scalar-publish-api
- collection_type: open
  name: Core access-groups pubsub API
  slug: open-scalar-pubsub-api
- collection_type: open
  name: Core access-groups rules API
  slug: open-scalar-rules-api
- collection_type: open
  name: Core access-groups schemas API
  slug: open-scalar-schemas-api
- collection_type: open
  name: Core access-groups sdks API
  slug: open-scalar-sdks-api
- collection_type: open
  name: Core access-groups share API
  slug: open-scalar-share-api
- collection_type: open
  name: Core access-groups signup API
  slug: open-scalar-signup-api
- collection_type: open
  name: Core access-groups team API
  slug: open-scalar-team-api
- collection_type: open
  name: Core access-groups themes API
  slug: open-scalar-themes-api
- collection_type: open
  name: Core access-groups utility API
  slug: open-scalar-utility-api
- collection_type: open
  name: Core access-groups vcs API
  slug: open-scalar-vcs-api
- collection_type: open
  name: Core access-groups waitlist API
  slug: open-scalar-waitlist-api
- collection_type: open
  name: Core access-groups workspace API
  slug: open-scalar-workspace-api
common:
- group: design
  href: https://artifacts.apis.io/scalar/rules/scalar-scalar-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/scalar-scalar-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/scalar/integrations/scalar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scalar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scalar/capabilities/scalar-capability-edges.yml
  title: Scalar Business Capability Map
  type: CapabilityMap
  url: capabilities/scalar-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/scalar/packages/scalar-packages.yml
  title: ''
  type: Packages
  url: packages/scalar-packages.yml
- group: commercial
  href: https://artifacts.apis.io/scalar/finops/scalar-finops.yml
  title: ''
  type: FinOps
  url: finops/scalar-finops.yml
- group: operate
  href: https://artifacts.apis.io/scalar/rate-limits/scalar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scalar/plans/scalar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scalar/rules/scalar-rules.yml
  title: ''
  type: Spectral
  url: rules/scalar-rules.yml
- group: design
  href: https://artifacts.apis.io/scalar/rules/scalar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/scalar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/scalar/json-ld/scalar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scalar-context.jsonld
- group: design
  href: https://artifacts.apis.io/scalar/vocabulary/scalar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scalar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scalar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scalar/asyncapi/scalar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scalar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scalar/data-model/scalar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scalar-data-model.yml
- group: build
  href: https://artifacts.apis.io/scalar/cli/scalar-cli.yml
  title: ''
  type: CLI
  url: cli/scalar-cli.yml
- group: operate
  href: https://artifacts.apis.io/scalar/changelog/scalar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scalar-changelog.yml
- group: design
  href: https://artifacts.apis.io/scalar/conventions/scalar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scalar-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://scalar.com/security
- group: design
  href: https://artifacts.apis.io/scalar/errors/scalar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scalar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scalar/conformance/scalar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scalar/llms/scalar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalar-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalar/mcp/scalar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scalar-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scalar/well-known/scalar-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scalar-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/scalar/well-known/scalar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalar-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalar/hosts/scalar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scalar-hosts.yml
- group: other
  href: https://artifacts.apis.io/scalar/vendors/scalar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scalar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalar.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://scalar.com/tools/api/tag/scalar-docs/get/v1/docs/slug/domain/status
- group: auth
  title: ''
  type: Security
  url: https://scalar.com/security
- group: build
  title: ''
  type: SDKs
  url: https://scalar.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalar.com/legal/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://scalar.com/tools/api/models/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scalar.com/solutions/developer-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://scalar.com/products/docs/getting-started/index
- group: docs
  title: ''
  type: APIReference
  url: https://scalar.com/llms.txt
- group: other
  href: https://artifacts.apis.io/scalar/vendor-facets/scalar-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/scalar-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/scalar/agentic-access/scalar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scalar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scalar/security/scalar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scalar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scalar/security/scalar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scalar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scalar/security/scalar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scalar/authentication/scalar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalar-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scalar
- group: company
  title: Scalar Website
  type: Website
  url: https://scalar.com/
- group: docs
  title: Scalar Documentation
  type: Documentation
  url: https://guides.scalar.com/scalar/introduction
- group: commercial
  title: Scalar Pricing
  type: Pricing
  url: https://guides.scalar.com/scalar/pricing
- group: build
  title: Scalar GitHub Repository
  type: GitHub
  url: https://github.com/scalar/scalar
- group: operate
  title: Scalar Discord Community
  type: Discord
  url: https://discord.gg/scalar
- group: company
  title: Scalar Blog
  type: Blog
  url: https://scalar.com/blog
- group: operate
  title: Scalar Changelog
  type: ChangeLog
  url: https://github.com/scalar/scalar/releases
- group: operate
  title: Scalar Support
  type: Support
  url: mailto:support@scalar.com
- group: other
  title: Scalar Dashboard
  type: Dashboard
  url: https://dashboard.scalar.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.scalar.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scalar
- group: docs
  title: ''
  type: Documentation
  url: https://guides.scalar.com
- group: commercial
  href: https://artifacts.apis.io/scalar/terms/scalar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scalar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scalar/privacy/scalar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scalar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scalar/compliance/scalar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scalar-compliance.yml
- group: other
  href: https://artifacts.apis.io/scalar/eligibility/scalar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scalar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scalar/ai-preferences/scalar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scalar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scalar/data-license/scalar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scalar-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://scalar.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://guides.scalar.com/.well-known/agent-skills/index.json
created: '2025-01-08'
description: Scalar is an open-source API platform built around the OpenAPI standard. It provides API documentation (API References), an offline-first API client, a centralized API registry for managing OpenAPI documents, JSON schemas and Spectral rules, and automated SDK generation for TypeScript, Python, Go, PHP, Java, and Ruby. Used by teams at SmartBear, Microsoft ASP.NET, and 30+ framework ecosystems including Express, FastAPI, NestJS, and Spring Boot. The platform has 14.9k GitHub stars and is MIT licensed. Scalar is backed by a strong open-source community and positions itself as the modern, open alternative to Swagger UI and Postman.
examples:
- key_count: 1
  name: Scalar Api Reference Config Example
  slug: scalar-api-reference-config-example
- key_count: 1
  name: Scalar Registry Publish Example
  slug: scalar-registry-publish-example
- key_count: 1
  name: Scalar Sdk Generation Example
  slug: scalar-sdk-generation-example
finops:
- has_sources: true
  method: derived
  name: Scalar Finops
  primary_unit: subscription
  service_category: ''
  slug: scalar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalar.png
json_schemas:
- name: access-group-name
  property_count: 0
  slug: scalar-access-group-name
- name: access-group
  property_count: 7
  slug: scalar-access-group
- name: custom-project-icon
  property_count: 7
  slug: scalar-custom-project-icon
- name: doc-source
  property_count: 0
  slug: scalar-doc-source
- name: docs-project
  property_count: 18
  slug: scalar-docs-project
- name: email-domain
  property_count: 0
  slug: scalar-email-domain
- name: email
  property_count: 0
  slug: scalar-email
- name: feature-flag
  property_count: 14
  slug: scalar-feature-flag
- name: github-install
  property_count: 4
  slug: scalar-github-install
- name: github-project
  property_count: 18
  slug: scalar-github-project
- name: identity-provider-record
  property_count: 11
  slug: scalar-identity-provider-record
- name: linked-repository
  property_count: 6
  slug: scalar-linked-repository
- name: login-portal-email
  property_count: 11
  slug: scalar-login-portal-email
- name: login-portal-page
  property_count: 14
  slug: scalar-login-portal-page
- name: login-portal
  property_count: 5
  slug: scalar-login-portal
- name: managed-doc
  property_count: 22
  slug: scalar-managed-doc
- name: managed-doc-version
  property_count: 10
  slug: scalar-managed-doc-version
- name: managed-schema-format
  property_count: 0
  slug: scalar-managed-schema-format
- name: managed-schema-version
  property_count: 4
  slug: scalar-managed-schema-version
- name: mcp-installation
  property_count: 12
  slug: scalar-mcp-installation
- name: mcp-server
  property_count: 10
  slug: scalar-mcp-server
- name: method
  property_count: 0
  slug: scalar-method
- name: namespace
  property_count: 0
  slug: scalar-namespace
- name: nanoid
  property_count: 0
  slug: scalar-nanoid
- name: oauth-authorization-request-view
  property_count: 4
  slug: scalar-oauth-authorization-request-view
- name: oauth-authorize-result
  property_count: 0
  slug: scalar-oauth-authorize-result
- name: oauth-client-create
  property_count: 4
  slug: scalar-oauth-client-create
- name: oauth-client-created
  property_count: 9
  slug: scalar-oauth-client-created
- name: oauth-client-list-item
  property_count: 8
  slug: scalar-oauth-client-list-item
- name: oauth-token-request
  property_count: 8
  slug: scalar-oauth-token-request
- name: object
  property_count: 0
  slug: scalar-object
- name: Scalar OpenAPI Document Reference
  property_count: 12
  slug: scalar-openapi-document
- name: project
  property_count: 20
  slug: scalar-project
- name: project-version
  property_count: 12
  slug: scalar-project-version
- name: publish-record
  property_count: 16
  slug: scalar-publish-record
- name: registry-git-binding
  property_count: 8
  slug: scalar-registry-git-binding
- name: registry-publish
  property_count: 13
  slug: scalar-registry-publish
- name: sdk-preview
  property_count: 5
  slug: scalar-sdk-preview
- name: slug
  property_count: 0
  slug: scalar-slug
- name: team-billing-summary
  property_count: 4
  slug: scalar-team-billing-summary
- name: team-list-mine-entry
  property_count: 5
  slug: scalar-team-list-mine-entry
- name: theme
  property_count: 5
  slug: scalar-theme
- name: timestamp
  property_count: 0
  slug: scalar-timestamp
- name: token-response
  property_count: 2
  slug: scalar-token-response
- name: user
  property_count: 11
  slug: scalar-user
- name: version
  property_count: 0
  slug: scalar-version
- name: webhook-delivery-status
  property_count: 0
  slug: scalar-webhook-delivery-status
- name: webhook-disabled-reason
  property_count: 0
  slug: scalar-webhook-disabled-reason
- name: webhook-event
  property_count: 0
  slug: scalar-webhook-event
- name: workspace
  property_count: 14
  slug: scalar-workspace
- name: workspace-version
  property_count: 4
  slug: scalar-workspace-version
json_structures:
- name: Scalar Openapi Document Structure
  property_count: 0
  slug: scalar-openapi-document-structure
jsonld:
- class_count: 34
  name: Scalar Context
  property_count: 1
  slug: scalar-context
layout: provider
mcp_servers:
- description: Remote MCP server at scalar.com over HTTP; 1 tool listed.
  name: Scalar MCP Server
  slug: scalar
modified: '2026-05-02'
name: Scalar
nav: Providers
network: true
overview: 'Scalar publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Access Groups API, Analytics API, and API Docs API. Tagged areas include API Client, API Documentation, API Reference, Code Generation, and Developer Tools.


  The Scalar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Scalar''s developer surface includes CLI, changelog, getting-started guide, API reference, authentication, documentation, pricing, and 55 more developer resources.'
plans:
- name: Scalar Plans Pricing
  plan_count: 6
  slug: scalar-plans-pricing
- name: Scalar Price Estimates
  plan_count: 0
  slug: scalar-price-estimates
random_paper: 30
rate_limits:
- limit_count: 5
  name: Scalar Rate Limits
  slug: scalar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scalar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scalar-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Scalar API Rules
  rule_count: 16
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 12
  slug: scalar-rules
- authorship: provider
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: Scalar — scalar rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: scalar-scalar-spectral-rules
score:
  band: exemplar
  composite: 77.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.14
  coverage:
    artifact_dirs: 50
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 45.5
    contract_quality: 77.2
    developer_ergonomics: 73.8
    discoverability: 78.3
    operational_transparency: 57.1
  previous_composite: 77.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 93.1
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scalar/scalar-2026-06-20T193504.png
security:
- kind: authentication
  name: Scalar Authentication
  slug: scalar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scalar Domain Security
  slug: scalar-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Scalar Vulnerability Disclosure
  slug: scalar-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Scalar Trust Center
  slug: scalar-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: scalar-access-groups-create
  slug: scalar-access-groups-create
  url: https://artifacts.apis.io/scalar/skills/scalar-access-groups-create.md
- name: scalar-payment-start-flow
  slug: scalar-payment-start-flow
  url: https://artifacts.apis.io/scalar/skills/scalar-payment-start-flow.md
- name: scalar-webhook-create-test-fetch
  slug: scalar-webhook-create-test-fetch
  url: https://artifacts.apis.io/scalar/skills/scalar-webhook-create-test-fetch.md
slug: scalar
tags:
- API Client
- API Documentation
- API Reference
- Code Generation
- Developer Tools
- OpenAPI
- Registry
- SDK
- Swagger
website: https://scalar.com/
---
