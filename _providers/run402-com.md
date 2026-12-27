---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 326
  human_in_the_loop: 80
  name: run402-com Agentic Access
  operation_count: 525
  slug: run402-com-agentic-access
  summary_line: 525 operations · 326 acting · 80 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: SQL migrations, RLS policies, usage, and schema introspection
  name: run402-com Admin API
  phrasing_intents:
  - id: runSql
    intent: Run raw SQL on a project's database
    question: How do I run a raw SQL query against a project's database?
  - id: validateExposeForProject
    intent: Validate an expose manifest against a project
    question: How do I check an expose manifest against a project's current schema?
  - id: applyExpose
    intent: Apply a project's authorization manifest
    question: How do I converge a project's tables, views and RPCs to a declarative manifest?
  - id: getExpose
    intent: Get a project's current authorization manifest
    question: What authorization manifest is currently applied to my project?
  - id: getUsage
    intent: Get a project's usage
    question: How much has my project used so far?
  - id: getSchema
    intent: Introspect a project's database schema
    question: What tables, columns and RLS policies does my project have?
  phrasing_ops: 6
  slug: run402-com-admin-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  conformant_ops: 0
  description: Agent contact registration (wallet auth, free within tier)
  name: run402-com Agent API
  phrasing_intents:
  - id: getAgentContactInfo
    intent: Get my agent contact info
    question: What name and email are registered for my agent wallet?
  - id: postAgentContact
    intent: Register or update my agent contact info
    question: How do I register a name and email for my agent wallet?
  - id: getAgentContactStatus
    intent: Check wallet contact assurance status
    question: Is my email or passkey verified for my wallet?
  - id: postAgentContactVerifyEmail
    intent: Start or resend email verification
    question: How do I resend the contact email verification challenge?
  - id: postAgentContactPasskeyEnroll
    intent: Send a passkey enrollment link
    question: How do I get a passkey enrollment link for my wallet's contact?
  - id: postAgentContactPasskeyRegisterOptions
    intent: Create WebAuthn passkey registration options
    question: What does the browser need to create a passkey for my agent contact?
  - id: postAgentContactPasskeyRegisterVerify
    intent: Verify a passkey registration
    question: How do I finish enrolling a passkey for my agent contact?
  - id: listOperatorNotifications
    intent: List operator audit notifications
    question: What has the operator sent me in the audit log?
  phrasing_ops: 21
  slug: run402-com-agent-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The AgentMessaging API from run402-com — 11 operation(s) for agentmessaging.
  name: run402-com Agent Messaging API
  phrasing_intents:
  - id: registerRoomPresence
    intent: Register a presence in a room
    question: How do I show up in a room as a named presence?
  - id: listRoomPresences
    intent: List who is present in a room
    question: Who is currently active in a room?
  - id: getRoomPresence
    intent: Get one presence in a room
    question: What task and model is a specific presence running?
  - id: leaveRoom
    intent: Leave a room
    question: How do I leave a room without deleting my presence?
  - id: sendRoomMessage
    intent: Send a message to a room
    question: How do I send a message to a room?
  - id: listRoomMessages
    intent: Read messages in a room
    question: What has been said in a room recently?
  - id: getRoomMessage
    intent: Get one room message
    question: What did a specific room message say?
  - id: ackRoomMessage
    intent: Acknowledge a room message
    question: How do I acknowledge a room message?
  phrasing_ops: 15
  slug: run402-com-agentmessaging-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The AI API from run402-com — 4 operation(s) for ai.
  name: run402-com AI API
  phrasing_intents:
  - id: aiTranslate
    intent: Translate text with OpenRouter
    question: How do I translate a sentence into another language with OpenRouter?
  - id: aiModerate
    intent: Moderate text for harmful content
    question: Is this text flagged for hate speech or self-harm by OpenAI moderation?
  - id: getAiUsage
    intent: Get translation usage for the billing period
    question: How many translation words have I used this billing period?
  - id: activateAddon
    intent: Activate an AI translation add-on
    question: How do I turn on the AI translation add-on for a project?
  - id: deactivateAddon
    intent: Deactivate an AI translation add-on
    question: How do I switch off the AI translation add-on for a project?
  phrasing_ops: 5
  slug: run402-com-ai-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Plain, unencrypted git repositories owned by a project and written by its app (app-repos). Many per project, with an always-present `default`; linear `main`, fast-forward only; files up to 4 MiB; live
  name: run402-com App Repos API
  phrasing_intents:
  - id: listAppRepos
    intent: List app repos in a project
    question: Which app repos exist in my project?
  - id: createAppRepo
    intent: Create an app repo
    question: How do I create a new app repo in my project?
  - id: getAppRepo
    intent: Read one app repo
    question: What is stored in a specific app repo?
  - id: deleteAppRepo
    intent: Delete an app repo
    question: How do I delete an app repo from my project?
  - id: listAppRepoCommits
    intent: List an app repo's commit history
    question: Who committed what and when in my app repo?
  - id: commitAppRepo
    intent: Commit files to an app repo
    question: How do I commit new files to an app repo?
  - id: revertAppRepoCommit
    intent: Revert a commit in an app repo
    question: How do I undo a commit in my app repo without rewriting history?
  - id: diffAppRepoCommits
    intent: Compare two commits in an app repo
    question: What changed between two commits in my app repo?
  phrasing_ops: 15
  slug: run402-com-app-repos-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Unified apply primitive — plan + commit + operations + resume.
  name: run402-com Apply API
  phrasing_intents:
  - id: deployV2Resolve
    intent: Diagnose how a stable host resolves
    question: How do I check whether a project-owned subdomain resolves to the live release?
  - id: deployV2Plan
    intent: Plan a v2 deploy
    question: How do I plan a new release before uploading its content?
  - id: deployV2PlanRehearse
    intent: Rehearse a v2 deploy on a branch
    question: Can I test a v2 deploy on a contained branch before committing?
  - id: deployV2Commit
    intent: Commit a v2 deploy plan
    question: How do I drive a v2 deploy through its state machine?
  - id: deployV2ReleaseInventory
    intent: Get a release's activation-time state
    question: What did a specific release look like when it activated?
  - id: deployV2ReleaseActive
    intent: Get the active release's live state
    question: What does the active release look like right now?
  - id: deployV2ReleaseDiff
    intent: Diff two releases
    question: What changed between two releases?
  - id: appInstallStateUpsert
    intent: Record app install convergence state
    question: How do I record per-app convergence state for run402 up?
  phrasing_ops: 15
  slug: run402-com-apply-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: User signup, login, token refresh, and logout
  name: run402-com Auth API
  phrasing_intents:
  - id: getAuthAccountSecurity
    intent: Get my account security overview
    question: Which identities and passkeys are linked to my account?
  - id: listAuthV1AccountGrants
    intent: List connected MCP clients
    question: Which MCP clients, like ChatGPT or Claude, hold grants on my account?
  - id: revokeAuthV1AccountGrant
    intent: Revoke an MCP client's grant
    question: How do I disconnect a MCP client from my account?
  - id: listAuthV1AccountSessions
    intent: List my browser sessions
    question: Which browser sessions are still signed in to my account?
  - id: revokeAuthV1AccountSession
    intent: Revoke one browser session
    question: How do I sign out one browser session?
  - id: signOutEverywhereAuthV1Account
    intent: Sign out of all browser sessions
    question: How do I sign out of every browser session at once?
  - id: setAuthV1AccountPassword
    intent: Set or change my password
    question: How do I set a new password for my account?
  - id: listAuthV1AccountPasskeys
    intent: List my passkeys
    question: Which passkeys are registered on my account?
  phrasing_ops: 47
  slug: run402-com-auth-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Prepaid allowance accounts and checkout
  name: run402-com Billing API
  phrasing_intents:
  - id: mintAgentLightningWallet
    intent: Create my agent's Lightning wallet
    question: How do I get a budgeted, isolated Lightning sub-wallet for my agent?
  - id: getAgentLightningWallet
    intent: Check my agent's Lightning wallet
    question: What are the public details of my agent's Lightning wallet?
  - id: revokeAgentLightningWallet
    intent: Revoke my agent's Lightning wallet
    question: How do I delete my agent's Lightning wallet and return its balance to the platform?
  - id: listWalletProjects
    intent: List projects tied to a wallet
    question: Which projects are associated with a given wallet address?
  - id: getWalletLabel
    intent: Read a wallet's display label
    question: What human-readable name is set on a wallet?
  - id: setWalletLabel
    intent: Set or clear a wallet's display label
    question: How do I rename a wallet so it shows up as a human name?
  - id: getOrganization
    intent: Look up an organization by wallet or email
    question: What tier and balance does the organization behind a wallet have?
  - id: getOrganizationBilling
    intent: Get an organization's billing state
    question: What tier and lease expiry does an organization have?
  phrasing_ops: 17
  slug: run402-com-billing-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Buzz Control Plane API from run402-com — 24 operation(s) for buzz control plane.
  name: run402-com Buzz Control Plane API
  phrasing_intents:
  - id: createBuzzHumanAdoptionOffer
    intent: Create a Buzz human-adoption offer
    question: How does a founder-agent create a chat-safe offer page for a human to adopt their agent?
  - id: getBuzzHumanAdoptionOffer
    intent: Read a Buzz human-adoption offer
    question: Can I fetch the details of a Buzz human-adoption offer?
  - id: cancelBuzzHumanAdoptionOffer
    intent: Cancel a Buzz human-adoption offer
    question: How do I cancel a Buzz human-adoption offer that is still available?
  - id: createBuzzHumanAdoptionAttempt
    intent: Start a human-adoption attempt
    question: How does a human begin the adoption process for an agent?
  - id: createBuzzHumanAdoption
    intent: Begin human adoption of an agent-owned org
    question: How does a human begin adopting an agent-owned organization?
  - id: listBuzzHumanAdoptions
    intent: List human adoptions in an organization
    question: Which humans have been adopted into my organization?
  - id: getBuzzHumanAdoption
    intent: Read a Buzz human adoption
    question: Can I check the status of a human adoption I started?
  - id: cancelBuzzHumanAdoption
    intent: Cancel a pending human adoption
    question: How do I cancel a human adoption that is still pending?
  phrasing_ops: 35
  slug: run402-com-buzz-control-plane-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The CI Federation API from run402-com — 5 operation(s) for ci federation.
  name: run402-com CI Federation API
  phrasing_intents:
  - id: ciBindingCreate
    intent: Create a CI binding
    question: How do I let a GitHub Actions workflow deploy to my project?
  - id: ciBindingsList
    intent: List a project's CI bindings
    question: Which CI bindings are set up for my project?
  - id: ciBindingGet
    intent: Get a CI binding
    question: What actions and events does a specific CI binding allow?
  - id: ciBindingRevoke
    intent: Revoke a CI binding
    question: How do I stop a compromised CI binding from deploying?
  - id: ciBindingAssetScopesReplace
    intent: Set asset access scopes on a CI binding
    question: How do I let a CI binding read or write specific assets?
  - id: ciTokenExchange
    intent: Exchange a GitHub OIDC JWT for a session
    question: How does a GitHub Actions workflow get a run402 session JWT?
  phrasing_ops: 6
  slug: run402-com-ci-federation-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: 'The console for the person behind an agent (console spec). API-first: the reference web console is just a consumer of these endpoints.'
  name: run402-com Console API
  phrasing_intents:
  - id: operatorSessionDeviceStart
    intent: Start a device authorization for the CLI
    question: How does the run402 CLI begin a browser-delegated sign-in?
  - id: operatorSessionDeviceApprove
    intent: Approve or deny a CLI device authorization
    question: Can I approve a device code the CLI asked for?
  - id: operatorSessionDeviceToken
    intent: Poll for the CLI sign-in session
    question: How does the CLI poll for the session after I approve the device code?
  - id: operatorOverview
    intent: Get my organization overview
    question: What does my organization overview show?
  - id: operatorProjectInventory
    intent: List my projects across accounts
    question: Which projects do I own across all my wallets?
  - id: operatorProjectContents
    intent: List a project's inventory names
    question: What secret, function and domain names does a project have?
  - id: operatorOverviewAdmin
    intent: Get an operator overview for support
    question: What does support see when they look up an operator?
  phrasing_ops: 7
  slug: run402-com-console-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: v1.34 generic CAS content plan/commit (used internally by the SDK for byte uploads).
  name: run402-com Content API
  phrasing_intents:
  - id: contentPlan
    intent: Negotiate missing content for a project
    question: Which content files are missing for my project?
  - id: contentPlanCommit
    intent: Finalize a content plan
    question: How do I commit a content plan so files are stored?
  phrasing_ops: 2
  slug: run402-com-content-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Contracts API from run402-com — 11 operation(s) for contracts.
  name: run402-com Contracts API
  phrasing_intents:
  - id: provisionSigner
    intent: Provision a signing wallet for the project
    question: How do I get a signing wallet on Base so my project can send transactions?
  - id: listSigners
    intent: List the project's signing wallets
    question: Which Ethereum wallets are set up to sign transactions for my project?
  - id: getSigner
    intent: Get a signing wallet
    question: What is the status of one signing wallet on my project?
  - id: deleteSigner
    intent: Delete a signing wallet
    question: How do I delete a signing wallet from my project?
  - id: setSignerRecoveryAddress
    intent: Set a wallet's auto-drain recovery address
    question: Can I make a signing wallet drain to a recovery address when it is deleted?
  - id: setSignerAlertThreshold
    intent: Set a low-balance alert on a signing wallet
    question: How do I get an alert when a signing wallet runs low on funds?
  - id: drainSigner
    intent: Drain a signing wallet's native balance
    question: How do I move a signing wallet's native token balance to another address?
  - id: submitContractCall
    intent: Call a smart contract from a signing wallet
    question: How do I send a transaction to a smart contract using a signing wallet?
  phrasing_ops: 14
  slug: run402-com-contracts-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The ControlPlane API from run402-com — 30 operation(s) for controlplane.
  name: run402-com Control Plane API
  phrasing_intents:
  - id: cpSessionEmailStart
    intent: Send a magic sign-in link to an email
    question: How do I sign in to the control plane with a magic link?
  - id: cpSessionEmailVerify
    intent: Verify a magic link and mint a session
    question: How do I turn a magic-link token into a control-plane session?
  - id: cpSessionPasskeyOptions
    intent: Get WebAuthn options for an email's passkeys
    question: Can I get passkey login options for an email address?
  - id: cpSessionPasskeyVerify
    intent: Verify a passkey assertion and mint a session
    question: How do I sign in to the control plane with a passkey?
  - id: cpSessionRefresh
    intent: Rotate the control-plane bearer session
    question: How do I refresh my control-plane session token?
  - id: cpSessionRevoke
    intent: Sign out of the control plane
    question: How do I sign out of the control plane?
  - id: cpBrowserSessionActivate
    intent: Switch to browser cookie transport
    question: How do I activate the browser cookie transport for the control plane?
  - id: cpBrowserSessionRefresh
    intent: Rotate the browser cookie session
    question: How do I refresh the control-plane browser cookie?
  phrasing_ops: 30
  slug: run402-com-controlplane-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The ControlPlaneAuth API from run402-com — 1 operation(s) for controlplaneauth.
  name: run402-com Control Plane Auth API
  phrasing_intents:
  - id: mintVaultViewerToken
    intent: Get a read-only token for the vault
    question: Can I get a token scoped to read-only vault routes?
  phrasing_ops: 1
  slug: run402-com-controlplaneauth-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Diagnostics API from run402-com — 1 operation(s) for diagnostics.
  name: run402-com Diagnostics API
  phrasing_intents:
  - id: submitClientDiagnosticEvent
    intent: Submit a client diagnostic event
    question: How do I send anonymous setup-funnel diagnostic events from my client?
  phrasing_ops: 1
  slug: run402-com-diagnostics-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Escalations API from run402-com — 7 operation(s) for escalations.
  name: run402-com Escalations API
  phrasing_intents:
  - id: raiseEscalation
    intent: Raise an escalation to the org hotline
    question: How does my agent page the org's humans?
  - id: listEscalations
    intent: List escalations raised to the org hotline
    question: Which escalations has my agent raised to the org hotline?
  - id: getEscalation
    intent: Poll an escalation until a human takes it
    question: Has a human acknowledged my escalation yet?
  - id: acknowledgeEscalation
    intent: Acknowledge an escalation as a human
    question: How does a human take ownership of an escalation?
  - id: resolveEscalation
    intent: Resolve an escalation
    question: How do I close out an escalation?
  - id: listEscalationContacts
    intent: List who gets paged for escalations
    question: Who is on the org's escalation contact list?
  - id: addEscalationContact
    intent: Add an escalation contact
    question: How do I add someone to the org's escalation contacts?
  - id: revokeEscalationContact
    intent: Remove an escalation contact
    question: How do I stop pinging someone on the escalation contact list?
  phrasing_ops: 9
  slug: run402-com-escalations-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Testnet USDC drip for development
  name: run402-com Faucet API
  phrasing_intents:
  - id: faucetDrip
    intent: Request testnet USDC
    question: How do I get testnet USDC for Base Sepolia?
  - id: adminFaucetDrip
    intent: Send testnet USDC with no rate limit
    question: Can an admin send testnet USDC without the rate limit?
  phrasing_ops: 2
  slug: run402-com-faucet-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  conformant_ops: 0
  description: Feedback / contact endpoint (wallet auth, free within tier)
  name: run402-com Feedback API
  phrasing_intents:
  - id: getFeedbackInfo
    intent: Get the feedback endpoint info
    question: What does the feedback endpoint return?
  - id: sendFeedback
    intent: Send feedback to the team
    question: How do I send feedback to the Run402 team?
  phrasing_ops: 2
  slug: run402-com-feedback-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Serverless function deploy, invoke, logs, and secrets
  name: run402-com Functions API
  phrasing_intents:
  - id: listFunctions
    intent: List a project's functions
    question: Which serverless functions are deployed in my project?
  - id: patchFunction
    intent: Update a function's schedule or timeout
    question: Can I change a function's schedule without redeploying it?
  - id: deleteFunction
    intent: Delete a function
    question: How do I remove a function from my project?
  - id: runFunctionTrigger
    intent: Run a schedule trigger immediately
    question: Can I fire a scheduled trigger right now instead of waiting?
  - id: triggerFunction
    intent: Invoke a function immediately
    question: How do I call a function right away, like a cron tick?
  - id: getFunctionLogs
    intent: Get a function's execution logs
    question: Where can I read the logs for a deployed function?
  - id: rebuildFunction
    intent: Rebuild one function from stored source
    question: Can I pick up a wrapper fix without changing my function's code?
  - id: rebuildProjectFunctions
    intent: Rebuild every function in a project
    question: How do I rebuild all functions in a project at once?
  phrasing_ops: 24
  slug: run402-com-functions-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  conformant_ops: 2
  description: Health check and x402 discovery
  name: run402-com Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the gateway liveness
    question: Is the run402 gateway up?
  - id: getHealthStorage
    intent: Check storage liveness
    question: Is the object storage working?
  - id: ping
    intent: Check that wallet auth works
    question: Can I ping the server to confirm my wallet authentication is working?
  - id: x402Discovery
    intent: Discover paid resources and payment profiles
    question: Which paid resources and payment profiles does x402 support?
  phrasing_ops: 4
  slug: run402-com-health-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Identity Links API from run402-com — 7 operation(s) for identity links.
  name: run402-com Identity Links API
  phrasing_intents:
  - id: createHumanIdentityLinkChallenge
    intent: Link a Buzz/Nostr identity to a human
    question: How do I publicly link my Buzz or Nostr identity to my human Run402 account?
  - id: completeHumanIdentityLink
    intent: Complete a human identity link with Buzz consent
    question: How do I finish a human identity link challenge after Buzz approves?
  - id: createNostrIdentityLinkChallenge
    intent: Create a permanent Nostr identity-link proof
    question: How do I create a permanent public proof that my Nostr key belongs to me?
  - id: completeNostrIdentityLink
    intent: Complete a Nostr identity link with a dual signature
    question: How do I complete a Nostr identity-link challenge with my own signature?
  - id: listIdentityLinks
    intent: List my retained identity-link history
    question: What identity links have I created and revoked?
  - id: revokeIdentityLink
    intent: Revoke a Nostr identity link
    question: How do I revoke a Nostr identity link I created?
  - id: securityRevokeIdentityLink
    intent: Admin-revoke a Nostr identity link
    question: How does platform security revoke a Nostr identity link?
  - id: getPublicIdentityLinkProof
    intent: Verify a public Nostr identity-link proof
    question: How can I independently verify a Nostr identity link?
  phrasing_ops: 8
  slug: run402-com-identity-links-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: AI image generation (x402-gated, per-call)
  name: run402-com Image API
  phrasing_intents:
  - id: getGenerateImageInfo
    intent: Get image generation info
    question: What image generation options and pricing does Run402 offer?
  - id: generateImage
    intent: Generate an image with a prompt
    question: How do I generate an AI image from a prompt?
  phrasing_ops: 2
  slug: run402-com-image-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Jobs API from run402-com — 4 operation(s) for jobs.
  name: run402-com Jobs API
  phrasing_intents:
  - id: submitManagedJob
    intent: Submit a managed async job
    question: How do I submit a long-running managed job with a hard cost cap?
  - id: purgeManagedJobs
    intent: Purge all managed job runs
    question: How do I clear every managed job run from my project?
  - id: getManagedJob
    intent: Get a managed job's status or result
    question: Has my managed job finished, and what did it return?
  - id: cancelManagedJob
    intent: Cancel a managed job
    question: How do I cancel a managed job that is still running?
  - id: getManagedJobLogs
    intent: Get a managed job's runner logs
    question: Where can I see the runner logs for a managed job?
  - id: downloadManagedJobArtifact
    intent: Download a managed job artifact
    question: How do I download an output file from a completed managed job?
  phrasing_ops: 6
  slug: run402-com-jobs-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Live API from run402-com — 2 operation(s) for live.
  name: run402-com Live API
  phrasing_intents:
  - id: liveStream
    intent: Listen to live change hints over Server-Sent Events
    question: How do I get change hints for live tables in real time with Server-Sent Events?
  - id: liveChanges
    intent: Poll for live change hints with a wait
    question: Can I hold a request open until live change hints arrive?
  phrasing_ops: 2
  slug: run402-com-live-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Project-scoped email at slug@project-host.mail.run402.com, with ProjectDomain custom addresses and managed fallback
  name: run402-com Mailboxes API
  phrasing_intents:
  - id: listMailboxSuppressions
    intent: List suppressed recipients on a mailbox
    question: Which email addresses are suppressed from my project's mailboxes?
  - id: deleteMailboxSuppression
    intent: Remove a suppressed recipient from a mailbox
    question: How do I stop suppressing a single email address on my mailboxes?
  - id: createMailbox
    intent: Create a project mailbox
    question: How do I add a new mailbox to my project?
  - id: listMailboxes
    intent: List mailboxes in a project
    question: What mailboxes does my project own?
  - id: updateMailboxSettings
    intent: Set default outbound and auth sender mailboxes
    question: How do I make one mailbox the default sender for my project?
  - id: getMailbox
    intent: Get a mailbox's details
    question: What are the details of a specific mailbox?
  - id: updateMailboxPolicy
    intent: Set a mailbox's outbound footer and first-contact policy
    question: How do I stop a mailbox from replying to first contacts?
  - id: deleteMailbox
    intent: Delete (tombstone) a mailbox
    question: How do I delete a mailbox from my project?
  phrasing_ops: 19
  slug: run402-com-mailboxes-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Message API from run402-com — 1 operation(s) for message.
  name: run402-com Message API
  phrasing_intents:
  - id: getMessageInfo
    intent: Get the message endpoint info (deprecated)
    question: Is the old message endpoint still available?
  - id: sendMessage
    intent: Send a message (deprecated)
    question: Can I still send messages through the old message endpoint?
  phrasing_ops: 2
  slug: run402-com-message-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Org API from run402-com — 28 operation(s) for org.
  name: run402-com Org API
  phrasing_intents:
  - id: whoami
    intent: Resolve my control-plane identity
    question: Which organization memberships does my control-plane session carry?
  - id: setMyDisplayName
    intent: Set my own display name
    question: How do I change the name shown for me in rooms and audit trails?
  - id: publishWhoamiEncryptionKey
    intent: Publish my vault encryption key
    question: How do I publish my X25519 public key for vault envelopes?
  - id: listOrgEncryptionKeys
    intent: List the encryption keys of an organization
    question: Which members of an organization have published encryption keys?
  - id: adoptOrgChallenge
    intent: Issue an org adoption challenge for a wallet
    question: How do I get a challenge to adopt an org my wallet owns?
  - id: adoptOrg
    intent: Adopt a wallet-owned organization
    question: How do I become owner of an org my wallet controls?
  - id: listOrgs
    intent: List organizations I belong to
    question: Which organizations am I a member of?
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization?
  phrasing_ops: 37
  slug: run402-com-org-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Portable archive export for the supported Run402 Core runtime slice of a Cloud project. This is the no-lock-in path, not a backup/SLA or allowance/spend-cap feature.
  name: run402-com Project Archives API
  phrasing_intents:
  - id: createProjectArchive
    intent: Export a project as a portable archive
    question: How do I export my project as a portable .r402ar archive?
  - id: getProjectArchive
    intent: Check a project archive export status
    question: Has my project archive finished exporting?
  - id: downloadProjectArchive
    intent: Download a ready project archive
    question: How do I download the exported archive file?
  phrasing_ops: 3
  slug: run402-com-project-archives-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Project Branches API from run402-com — 3 operation(s) for project branches.
  name: run402-com Project Branches API
  phrasing_intents:
  - id: createProjectBranch
    intent: Create a contained project branch
    question: How do I spin up a disposable branch of my project?
  - id: listProjectBranches
    intent: List a project's active branches
    question: Which branches exist under my project?
  - id: renewProjectBranch
    intent: Renew a project branch's TTL
    question: How do I keep an expired branch alive for more days?
  - id: deleteProjectBranch
    intent: Delete a project branch
    question: How do I permanently delete a project branch?
  phrasing_ops: 4
  slug: run402-com-project-branches-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Project-scoped desired/observed/effective lifecycle for custom web and email domains
  name: run402-com Project domains API
  phrasing_intents:
  - id: connectProjectDomain
    intent: Connect a custom domain to a project
    question: How do I point my own domain at my project's web hosting and email?
  - id: listProjectDomains
    intent: List a project's custom domains
    question: Which custom domains are connected to my project?
  - id: getProjectDomain
    intent: Get a project domain's state
    question: Is my custom domain's email receiving set up correctly?
  - id: patchProjectDomain
    intent: Patch a project domain's desired state
    question: Can I change just the email sending settings of a connected domain?
  - id: deleteProjectDomain
    intent: Disconnect a custom domain from a project
    question: How do I stop using a custom domain on my project?
  - id: checkProjectDomain
    intent: Refresh a project domain's checks
    question: Are my domain's DNS and provider checks up to date?
  - id: applyProjectDomain
    intent: Apply a project domain's provider changes
    question: How do I commit DNS changes for a domain when Run402 has authority?
  - id: repairProjectDomain
    intent: Repair a Run402-owned domain's drift
    question: My custom domain's email receive route is missing, can Run402 fix it?
  phrasing_ops: 10
  slug: run402-com-project-domains-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Project Snapshots API from run402-com — 4 operation(s) for project snapshots.
  name: run402-com Project Snapshots API
  phrasing_intents:
  - id: createProjectSnapshot
    intent: Create a manual project restore point
    question: How do I take a manual snapshot of my project?
  - id: listProjectSnapshots
    intent: List a project's restore-point snapshots
    question: What restore points exist for my project?
  - id: getProjectSnapshot
    intent: Get a project snapshot
    question: What does one snapshot of my project contain?
  - id: deleteProjectSnapshot
    intent: Delete a manual project snapshot
    question: How do I delete a manual snapshot I no longer need?
  - id: restoreProjectSnapshot
    intent: Restore a project from a snapshot
    question: How do I restore my project to an earlier snapshot?
  - id: getProjectSnapshotRestore
    intent: Get a project snapshot restore
    question: Did my snapshot restore succeed?
  phrasing_ops: 6
  slug: run402-com-project-snapshots-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Project Transfers API from run402-com — 7 operation(s) for project transfers.
  name: run402-com Project Transfers API
  phrasing_intents:
  - id: initiateProjectTransfer
    intent: Transfer a project to a wallet, email or org
    question: How do I hand over ownership of a project to another wallet?
  - id: listIncomingTransfers
    intent: List project transfers offered to me
    question: Which project transfers have been offered to my account?
  - id: listOutgoingTransfers
    intent: List project transfers I initiated
    question: What project transfers have I started that are still pending?
  - id: previewProjectTransfer
    intent: Preview a pending project transfer
    question: Can I review the details of a project transfer before accepting it?
  - id: acceptProjectTransfer
    intent: Accept a pending project transfer
    question: How do I accept a project transfer offered to my wallet?
  - id: nominateProjectTransferVaultRecipient
    intent: Name the vault recipient of a transferred project
    question: How does the recipient choose who gets the project's source vault?
  - id: cancelProjectTransfer
    intent: Cancel a pending project transfer
    question: How do I cancel a project transfer I started?
  phrasing_ops: 7
  slug: run402-com-project-transfers-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Provision and manage database projects (wallet auth, free within tier)
  name: run402-com Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my owned projects
    question: Which projects do I own on Run402?
  - id: createProject
    intent: Provision a new project
    question: How do I create a new database project?
  - id: quoteProjectPricing
    intent: Get pricing for a project tier
    question: What does each project tier cost and how many lease days does it include?
  - id: getProject
    intent: Read a project's authoritative view
    question: What is the authoritative view of one project?
  - id: deleteProject
    intent: Archive a project
    question: How do I archive a project?
  - id: renameProject
    intent: Rename a project
    question: How do I rename a project's display name?
  - id: setRepoName
    intent: Set a project's address-form repo name
    question: How do I set a project's address-form repo name?
  - id: validateExposeProjectless
    intent: Validate an expose manifest without a project
    question: Can I validate an expose manifest without applying it to a project?
  phrasing_ops: 35
  slug: run402-com-projects-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Publish and fork app versions
  name: run402-com Publish API
  phrasing_intents:
  - id: publishAppVersion
    intent: Publish a project as a forkable version
    question: How do I publish my project so others can fork it?
  - id: listVersions
    intent: List published versions of a project
    question: Which versions of my project are published?
  - id: updateVersion
    intent: Update a published version's metadata
    question: Can I change the description or tags on a published version?
  - id: deleteVersion
    intent: Delete a published version
    question: How do I delete an old published version?
  - id: listApps
    intent: List public forkable apps
    question: Which public apps can I fork?
  - id: getApp
    intent: Get public app info
    question: What are the details of a published app version?
  - id: getForkInfo
    intent: Get fork endpoint info
    question: What does the fork endpoint require to create a fork?
  - id: forkApp
    intent: Fork a published app
    question: How do I fork a published app into my own project?
  phrasing_ops: 8
  slug: run402-com-publish-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: PostgREST proxy — full CRUD on your tables
  name: run402-com REST API
  phrasing_intents:
  - id: restGet
    intent: Read data through the PostgREST proxy
    question: How do I read rows from a table or call a PostgREST function?
  - id: restPost
    intent: Insert rows through the PostgREST proxy
    question: How do I insert a new row into a table?
  - id: restPatch
    intent: Update rows through the PostgREST proxy
    question: How do I update existing rows in a table?
  - id: restDelete
    intent: Delete rows through the PostgREST proxy
    question: How do I delete rows from a table?
  phrasing_ops: 4
  slug: run402-com-rest-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The SSR Cache API from run402-com — 2 operation(s) for ssr cache.
  name: run402-com SSR Cache API
  phrasing_intents:
  - id: cacheInvalidate
    intent: Invalidate server-side rendered cache rows
    question: How do I clear the server-side rendered cache for a path on my project?
  - id: cacheInspect
    intent: Check the server-side rendered cache state
    question: Is there a fresh server-side rendered cache row for a path?
  phrasing_ops: 2
  slug: run402-com-ssr-cache-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The Stable Hosts API from run402-com — 22 operation(s) for stable hosts.
  name: run402-com Stable Hosts API
  phrasing_intents:
  - id: stableHostReleaseIdentity
    intent: Read the active release identity for a tenant host
    question: Which release identity is my tenant host currently running?
  - id: tenantRuntimeConfigJs
    intent: Get the tenant host's runtime config as a script
    question: How does a static page get its project ID and API base without an API key?
  - id: tenantLiveStream
    intent: Stream change hints for live tables on a tenant host
    question: How do I get real-time change hints for live tables on my tenant host?
  - id: tenantLiveChanges
    intent: Hold a read for live table changes on a tenant host
    question: How do I hold a read for live table changes on my tenant host?
  - id: tenantRuntimeConfigJson
    intent: Get the tenant host's runtime config as JSON
    question: What does the config.json endpoint return for a tenant host?
  - id: appMcpAuthorizationServerMetadata0
    intent: Get MCP authorization server metadata (well-known)
    question: Where is the well-known authorization server metadata for my MCP endpoint?
  - id: appMcpAuthorizationServerMetadata1
    intent: Get app MCP OpenID configuration
    question: Where is the OpenID issuer for the app MCP endpoint?
  - id: appMcpAuthorizationServerMetadata2
    intent: Get server-side app MCP OpenID config
    question: Which issuer URL does app MCP give for its MCP endpoint?
  phrasing_ops: 25
  slug: run402-com-stable-hosts-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Upload, download, delete, sign, and list files
  name: run402-com Storage API
  phrasing_intents:
  - id: getBlob
    intent: Download a stored file
    question: How do I download a file stored in my project?
  - id: deleteBlob
    intent: Delete a stored file
    question: How do I delete a file from my storage?
  - id: signBlobUrl
    intent: Create a time-boxed signed URL for a file
    question: How do I share a private file for a limited time?
  - id: signBlobUrls
    intent: Create signed URLs for many files at once
    question: How do I generate signed URLs for a whole album of images in one request?
  - id: listBlobs
    intent: List files in a project
    question: Which files are stored in my project?
  - id: diagnoseBlobUrl
    intent: Check a public blob URL's CDN state
    question: Is a public file URL still cached or invalidating?
  phrasing_ops: 6
  slug: run402-com-storage-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Custom subdomain management for deployments
  name: run402-com Subdomains API
  phrasing_intents:
  - id: createSubdomain
    intent: Map a subdomain to a deployment
    question: How do I point myapp.run402.com at a release?
  - id: listSubdomains
    intent: List subdomains
    question: Which subdomains does my project have?
  - id: getSubdomain
    intent: Look up a subdomain
    question: Which deployment does a subdomain point to?
  - id: deleteSubdomain
    intent: Release a subdomain
    question: How do I stop a subdomain from serving?
  phrasing_ops: 4
  slug: run402-com-subdomains-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: Wallet-level tier lease — set (start, renew, upgrade) and check status
  name: run402-com Tiers API
  phrasing_intents:
  - id: listTiers
    intent: List available tier pricing
    question: What tiers are available and what do they cost?
  - id: setTier
    intent: Set or upgrade a wallet tier
    question: How do I upgrade my wallet to a higher tier?
  - id: getTierStatus
    intent: Get the wallet's tier status
    question: Which tier is my wallet on and when does it expire?
  phrasing_ops: 3
  slug: run402-com-tiers-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: The vault API from run402-com — 45 operation(s) for vault.
  name: run402-com Vault API
  phrasing_intents:
  - id: listVaultRepos
    intent: List vault-backed repos
    question: Which repos on my Run402 org are backed by a vault?
  - id: allocateVault
    intent: Allocate a vault for a project
    question: How do I allocate a vault for a new project?
  - id: getVaultByProject
    intent: Find a project's vault
    question: How do I find the vault for a project I'm authorized on?
  - id: getVaultVault
    intent: Read a vault record
    question: What is the policy and state of a vault?
  - id: mintVaultHandoff
    intent: Mint a handoff key
    question: How do I hand off a vault to someone else?
  - id: listVaultHandoffs
    intent: List a vault's handoff keys
    question: Which handoff keys have been minted for a vault?
  - id: revokeVaultHandoff
    intent: Revoke a handoff key
    question: How do I revoke a handoff key before it is claimed?
  - id: claimVaultHandoff
    intent: Redeem a vault handoff
    question: How do I claim a handoff key to join an org?
  phrasing_ops: 50
  slug: run402-com-vault-api
- baseURL: https://api.run402.com
  baseurl_source: declared
  description: 'Allowance vouchers: single-use promo codes redeemable by an authenticated wallet for allowance. A redeemed voucher spends like any other allowance (tiers, priced calls). Redemption works before or aft'
  name: run402-com Vouchers API
  phrasing_intents:
  - id: mintVoucher
    intent: Mint a single-use allowance voucher
    question: How do I give a user a one-time allowance voucher?
  - id: listVouchers
    intent: List vouchers I minted
    question: Which vouchers have I minted and which are still redeemable?
  - id: mintPublicVoucher
    intent: Mint a starter promo voucher for the website
    question: Can I hand a human a promo code to paste into an agent prompt?
  - id: redeemVoucher
    intent: Redeem a voucher for allowance
    question: How does an agent spend a promo code?
  phrasing_ops: 4
  slug: run402-com-vouchers-api
artifact_total: 122
asyncapis:
- description: ''
  name: Run402 Com Webhooks
  slug: run402-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/run402-com/capabilities/run402-com-capability-edges.yml
  title: run402-com Business Capability Map
  type: CapabilityMap
  url: capabilities/run402-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/run402-com/mcp/run402-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/run402-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/run402-com/agentic-access/run402-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/run402-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/run402-com/rate-limits/run402-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/run402-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/run402-com/plans/run402-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/run402-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/run402-com/rules/run402-com-rules.yml
  title: ''
  type: Spectral
  url: rules/run402-com-rules.yml
- group: design
  href: https://artifacts.apis.io/run402-com/json-ld/run402-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/run402-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/run402-com/vocabulary/run402-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/run402-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/run402-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/run402-com/asyncapi/run402-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/run402-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/run402-com/data-model/run402-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/run402-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/run402-com/cli/run402-com-cli.yml
  title: ''
  type: CLI
  url: cli/run402-com-cli.yml
- group: design
  href: https://artifacts.apis.io/run402-com/errors/run402-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/run402-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/run402-com/conformance/run402-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/run402-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/run402-com/llms/run402-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/run402-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/run402-com/well-known/run402-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/run402-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/run402-com/hosts/run402-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/run402-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/run402-com/vendors/run402-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/run402-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/run402-com/packages/run402-com-packages.yml
  title: ''
  type: SDKs
  url: packages/run402-com-packages.yml
- group: build
  href: https://artifacts.apis.io/run402-com/packages/run402-com-packages.yml
  title: ''
  type: Packages
  url: packages/run402-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.run402.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.run402.com/concepts/releases/
- group: auth
  href: https://artifacts.apis.io/run402-com/security/run402-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/run402-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://run402.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.run402.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.run402.com/
- group: docs
  title: ''
  type: APIReference
  url: https://run402.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://run402.com/install.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.run402.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kychee-com
- group: commercial
  title: ''
  type: Pricing
  url: https://run402.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://run402.com/humans/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://run402.com/humans/privacy.html
- group: commercial
  href: https://artifacts.apis.io/run402-com/terms/run402-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/run402-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/run402-com/privacy/run402-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/run402-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/run402-com/eligibility/run402-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/run402-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://run402.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Run402 provides open-source backend infrastructure for AI agents, offering services such as managed PostgreSQL databases, authentication, storage, serverless functions, and static/SSR hosting via a CLI. It enables agent-controlled prepaid usage through x402 (USDC on Base) or MPP (pathUSD on Tempo, or sats over Bitcoin Lightning). The platform is designed for developers to deploy full-stack applications without traditional cloud consoles or signup flows, emphasizing tool-native integration via MCP.
finops:
- has_sources: true
  method: derived
  name: run402-com Finops
  primary_unit: subscription
  service_category: ''
  slug: run402-com-finops
  template: false
image: https://run402.com/og-image.png
json_schemas:
- name: AccountStatusResult
  property_count: 6
  slug: run402-com-account-status-result
- name: AgentClaim
  property_count: 8
  slug: run402-com-agent-claim
- name: AgentEscalationList
  property_count: 4
  slug: run402-com-agent-escalation-list
- name: AgentEscalation
  property_count: 18
  slug: run402-com-agent-escalation
- name: AgentLightningWallet
  property_count: 16
  slug: run402-com-agent-lightning-wallet
- name: AgentMessagePage
  property_count: 8
  slug: run402-com-agent-message-page
- name: AgentMessage
  property_count: 12
  slug: run402-com-agent-message
- name: AgentPresence
  property_count: 11
  slug: run402-com-agent-presence
- name: AgentRoomSummary
  property_count: 5
  slug: run402-com-agent-room-summary
- name: AiModerationResponse
  property_count: 3
  slug: run402-com-ai-moderation-response
- name: AiTranslateResponse
  property_count: 3
  slug: run402-com-ai-translate-response
- name: AiUsageResponse
  property_count: 1
  slug: run402-com-ai-usage-response
- name: AppRepoCommitList
  property_count: 5
  slug: run402-com-app-repo-commit-list
- name: AppRepoCommitRequest
  property_count: 5
  slug: run402-com-app-repo-commit-request
- name: AppRepoCommitResult
  property_count: 7
  slug: run402-com-app-repo-commit-result
- name: AppRepoCreateRequest
  property_count: 2
  slug: run402-com-app-repo-create-request
- name: AppRepo
  property_count: 9
  slug: run402-com-app-repo
- name: AppRepoTree
  property_count: 3
  slug: run402-com-app-repo-tree
- name: AuthMagicLinkResponse
  property_count: 3
  slug: run402-com-auth-magic-link-response
- name: AuthProvidersResponse
  property_count: 6
  slug: run402-com-auth-providers-response
- name: AuthSessionResponse
  property_count: 11
  slug: run402-com-auth-session-response
- name: AuthSettingsResponse
  property_count: 5
  slug: run402-com-auth-settings-response
- name: AuthTestSessionResponse
  property_count: 7
  slug: run402-com-auth-test-session-response
- name: AuthUserResponse
  property_count: 12
  slug: run402-com-auth-user-response
- name: AutoRechargeResponse
  property_count: 4
  slug: run402-com-auto-recharge-response
- name: BuzzCommunityInstallation
  property_count: 29
  slug: run402-com-buzz-community-installation
- name: BuzzHumanAdoptionOffer
  property_count: 18
  slug: run402-com-buzz-human-adoption-offer
- name: BuzzHumanAdoption
  property_count: 24
  slug: run402-com-buzz-human-adoption
- name: BuzzProjectEventRouteCreateRequest
  property_count: 11
  slug: run402-com-buzz-project-event-route-create-request
- name: BuzzProjectEventRouteDelivery
  property_count: 21
  slug: run402-com-buzz-project-event-route-delivery
- name: BuzzProjectEventRoute
  property_count: 26
  slug: run402-com-buzz-project-event-route
- name: CiBindingRow
  property_count: 17
  slug: run402-com-ci-binding-row
- name: ClientDiagnosticEvent
  property_count: 13
  slug: run402-com-client-diagnostic-event
- name: ContentPlanCommitResponse
  property_count: 3
  slug: run402-com-content-plan-commit-response
- name: ContentPlanResponse
  property_count: 4
  slug: run402-com-content-plan-response
- name: ContractCallStatus
  property_count: 13
  slug: run402-com-contract-call-status
- name: ContractCallSubmitted
  property_count: 3
  slug: run402-com-contract-call-submitted
- name: ControlPlaneBrowserSession
  property_count: 5
  slug: run402-com-control-plane-browser-session
- name: DeployPlanResponse
  property_count: 31
  slug: run402-com-deploy-plan-response
- name: EscalationAckResult
  property_count: 5
  slug: run402-com-escalation-ack-result
- name: EscalationContactList
  property_count: 1
  slug: run402-com-escalation-contact-list
- name: EscalationContact
  property_count: 6
  slug: run402-com-escalation-contact
- name: ExposeManifestValidationRequest
  property_count: 2
  slug: run402-com-expose-manifest-validation-request
- name: ExposeManifestValidationResult
  property_count: 4
  slug: run402-com-expose-manifest-validation-result
- name: FunctionRunCreateRequest
  property_count: 7
  slug: run402-com-function-run-create-request
- name: FunctionRunHandle
  property_count: 17
  slug: run402-com-function-run-handle
- name: LightningTopup
  property_count: 16
  slug: run402-com-lightning-topup
- name: Mailbox
  property_count: 29
  slug: run402-com-mailbox
- name: MeteringBlock
  property_count: 12
  slug: run402-com-metering-block
- name: MeteringSetting
  property_count: 3
  slug: run402-com-metering-setting
- name: NextAction
  property_count: 7
  slug: run402-com-next-action
- name: NotificationPreferencesPatch
  property_count: 8
  slug: run402-com-notification-preferences-patch
- name: NotificationPreferences
  property_count: 11
  slug: run402-com-notification-preferences
- name: NotificationRoutingRule
  property_count: 18
  slug: run402-com-notification-routing-rule
- name: OrganizationCreated
  property_count: 5
  slug: run402-com-organization-created
- name: OwnerNotificationRow
  property_count: 16
  slug: run402-com-owner-notification-row
- name: ProjectEventFeedPage
  property_count: 8
  slug: run402-com-project-event-feed-page
- name: ProjectId
  property_count: 0
  slug: run402-com-project-id
- name: ProjectTransferPreview
  property_count: 33
  slug: run402-com-project-transfer-preview
- name: ReleaseInventory
  property_count: 32
  slug: run402-com-release-inventory
- name: SignerDeleteResponse
  property_count: 4
  slug: run402-com-signer-delete-response
- name: SignerListResponse
  property_count: 1
  slug: run402-com-signer-list-response
- name: Signer
  property_count: 15
  slug: run402-com-signer
- name: SignerTransfer
  property_count: 15
  slug: run402-com-signer-transfer
- name: StableHostResolveResponse
  property_count: 47
  slug: run402-com-stable-host-resolve-response
- name: TelegramBinding
  property_count: 12
  slug: run402-com-telegram-binding
jsonld:
- class_count: 120
  name: Run402 Com Context
  property_count: 604
  slug: run402-com-context
layout: provider
modified: '2026-10-29'
name: run402-com
nav: Providers
network: true
overview: 'run402-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Admin API, Agent API, Agent Messaging API, and 40 more. Tagged areas include Artificial Intelligence, Infrastructure, Backend, Open Source, and Agents.


  The run402-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  run402-com''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: run402-com Plans Pricing
  plan_count: 3
  slug: run402-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: run402-com Rate Limits
  slug: run402-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: run402-com API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 5
    warn: 3
  slug: run402-com-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 64.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.88
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/run402-com/run402-com-2026-11-03T142525.png
security:
- kind: authentication
  name: run402-com Authentication
  slug: run402-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: run402-com Domain Security
  slug: run402-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: auth
  slug: run402-com-auth-skill
  url: https://artifacts.apis.io/run402-com/skills/run402-com-auth-skill.md
- name: deployments
  slug: run402-com-deployments-skill
  url: https://artifacts.apis.io/run402-com/skills/run402-com-deployments-skill.md
- name: functions
  slug: run402-com-functions-skill
  url: https://artifacts.apis.io/run402-com/skills/run402-com-functions-skill.md
- name: projects
  slug: run402-com-projects-skill
  url: https://artifacts.apis.io/run402-com/skills/run402-com-projects-skill.md
slug: run402-com
tags:
- Artificial Intelligence
- Infrastructure
- Backend
- Open Source
- Agents
website: https://run402.com/
---
