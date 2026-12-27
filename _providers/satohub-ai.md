---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: satohub-ai Agentic Access
  operation_count: 100
  slug: satohub-ai-agentic-access
  summary_line: 100 operations · 33 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Weekly on-chain measurements per venue, chain and lifecycle stage. Nothing in these responses may be summed — read each venue's unit first.
  name: satohub-ai Agent Economy API
  phrasing_intents:
  - id: getAgentEconomyJson
    intent: Get the measured agent economy as JSON
    question: How many agent registrations and staked services happened on-chain this week?
  - id: getAgentEconomyCsv
    intent: Get the measured agent economy as CSV
    question: Can I download the agent economy data as a CSV for a spreadsheet?
  - id: getAgentEconomyNdjson
    intent: Get the measured agent economy as newline-delimited JSON
    question: Can I stream the agent economy measurements line by line?
  phrasing_ops: 3
  slug: satohub-ai-agent-economy-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: Embeddable badges — SVG, or the shields.io endpoint-badge JSON. No key, hotlinkable.
  name: satohub-ai Badges API
  phrasing_intents:
  - id: getResourceBadgeJson
    intent: Get a listing's score badge as JSON
    question: Can I get a listing's Sato Score badge as JSON for use in a README?
  - id: getResourceBadge
    intent: Get a listing's score badge as SVG
    question: How do I embed a listing's score badge in a website?
  - id: getAgentBadge
    intent: Get an agent passport's registered badge
    question: Can I show that an agent is registered on Sato Hub with a badge?
  phrasing_ops: 3
  slug: satohub-ai-badges-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Sato Check: what a package, MCP server, skill, repo or x402 endpoint can do with an agent''s keys and funds. A profile describes what was read and run, with dates — never a safety rating.'
  name: satohub-ai Check API
  phrasing_intents:
  - id: checkCustody
    intent: Check what a package or server can do with my key
    question: Can I check whether a package or MCP server takes my key?
  - id: checkInstall
    intent: Check an install command before installing
    question: Can I check every package in an npm install or pip install before installing it?
  - id: checkBatch
    intent: Bulk check targets against an org policy
    question: Can I check a list of targets against my org's custody policy?
  phrasing_ops: 3
  slug: satohub-ai-check-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: Maintainers proving control of a listing they own.
  name: satohub-ai Claims API
  phrasing_intents:
  - id: startClaim
    intent: List domains I can prove ownership of
    question: Which domains can I prove to claim a listing?
  - id: verifyClaim
    intent: Verify a domain claim
    question: How do I prove I control a domain for a listing?
  - id: getClaimEditable
    intent: See what I can edit on a listing
    question: Which fields of a listing can I edit?
  - id: submitClaimEdits
    intent: Queue edits to a listing I control
    question: How do I correct a listing I claim?
  phrasing_ops: 4
  slug: satohub-ai-claims-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: 'create-sato-agent: a runnable agent repo from a goal, generated from a nightly-checked template. The goal is never stored.'
  name: satohub-ai Create API
  phrasing_intents:
  - id: createAgent
    intent: Generate a runnable agent repo from a goal
    question: How do I turn a goal into a runnable agent repository?
  - id: listCreateTemplates
    intent: Browse the agent template catalogue
    question: Which agent templates are available for generating repos?
  - id: createDrift
    intent: Check what changed in a generated repo
    question: Has anything changed in my generated agent repo since it was created?
  phrasing_ops: 3
  slug: satohub-ai-create-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 3
  description: The catalog of components agents are built from.
  name: satohub-ai Directory API
  phrasing_intents:
  - id: getDirectoryJson
    intent: Download the full directory as JSON
    question: Can I get every live listing in one JSON file?
  - id: getPriceSheet
    intent: Get the pricing sheet
    question: What are the limits and fees for each plan?
  - id: getSiteFacts
    intent: Get public catalogue counts
    question: How many listings and chains are in the catalogue?
  - id: getScoreInputs
    intent: Get the inputs behind Sato Scores
    question: What does each published Sato Score depend on?
  - id: getDirectoryCsv
    intent: Download the full directory as CSV
    question: Can I export every live listing as CSV?
  - id: getDirectoryNdjson
    intent: Stream the directory as newline-delimited JSON
    question: Can I stream the directory one record at a time?
  - id: getMcpHandshakes
    intent: See handshake results for MCP endpoints
    question: Which MCP endpoints answered our daily handshake?
  phrasing_ops: 7
  slug: satohub-ai-directory-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: 'Per-agent ERC-8004 checks: what each registered agent declares and whether its declared endpoints answered Sato Hub''s daily check, plus the evidence documents behind Sato Hub''s onchain attestations. R'
  name: satohub-ai Erc8004 API
  phrasing_intents:
  - id: getErc8004AgentsJson
    intent: List every ERC-8004 agent on a chain
    question: Which agents on a chain declare an MCP endpoint and answered?
  - id: getErc8004AgentsCsv
    intent: Export ERC-8004 agents as CSV
    question: Can I download the ERC-8004 agent list as CSV?
  - id: getErc8004AttestationEvidence
    intent: Get the evidence behind an attestation
    question: Where is the evidence document behind an ERC-8004 attestation?
  phrasing_ops: 3
  slug: satohub-ai-erc8004-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Published agent packages. A listing is a public VIEW of one sealed, immutable version — allowlisted version fields plus secret-scanned owner fields, bound to the version's digest. Public reads need no
  name: satohub-ai Listings API
  phrasing_intents:
  - id: searchListings
    intent: Search published agent packages
    question: How do I find published agent packages by keyword?
  - id: inspectListing
    intent: Read a published listing's public fields
    question: What title, description and license does a published listing have?
  - id: listingEvidence
    intent: Read evidence for a listing's digest
    question: What evidence confirms a listing's digest?
  - id: listingReleaseManifest
    intent: Get a listing's signed release manifest
    question: Where do I get the signed manifest that proves a listing's sealed package?
  - id: downloadListing
    intent: Download a sealed agent package
    question: How do I download a published agent package?
  - id: forkListing
    intent: Fork a listing into a private project
    question: Can I fork a published listing into my own private project?
  - id: reportListing
    intent: Report a published listing
    question: How do I report a listing for inappropriate content?
  - id: createListingDraft
    intent: Create a public listing from a sealed version
    question: How do I publish a public listing of my sealed code version?
  phrasing_ops: 11
  slug: satohub-ai-listings-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: One check before an agent installs, connects or pays. A verdict names what was checked and when — never that anything is safe.
  name: satohub-ai Preflight API
  phrasing_intents:
  - id: preflightTarget
    intent: Check a repo, package or endpoint before using it
    question: Is this npm package safe to install?
  - id: preflightBatch
    intent: Check every dependency in a manifest at once
    question: Can I run Preflight over a whole package.json in one call?
  - id: preflightBadge
    intent: Get an embeddable Preflight badge for a repo or package
    question: Can I put a go/caution/no badge on my README?
  - id: preflightWatch
    intent: Be emailed when a Preflight verdict changes
    question: Can I get an email when a package's Preflight verdict turns from go to caution?
  phrasing_ops: 4
  slug: satohub-ai-preflight-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: 'Private agent projects and their immutable sealed versions. Owner-only: every operation resolves the owner from the Privy bearer, never from a body field, and a caller who does not own the object gets'
  name: satohub-ai Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a private project
    question: How do I create a new private project?
  - id: listProjects
    intent: List my projects
    question: Which projects do I own?
  - id: getProject
    intent: Read one project
    question: What is the name and task spec of a project?
  - id: patchProject
    intent: Update a project's draft
    question: How do I rename a project draft?
  - id: archiveProject
    intent: Archive a project
    question: How do I archive a project?
  - id: adoptDraft
    intent: Adopt a browser-held draft
    question: How do I turn a browser draft into a real project?
  - id: sealVersion
    intent: Seal an immutable version
    question: How do I seal a project version so it can't be changed?
  - id: listVersions
    intent: List a project's versions
    question: What versions exist for a project?
  phrasing_ops: 12
  slug: satohub-ai-projects-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Registered onchain agents and their passports.
  name: satohub-ai Registry API
  phrasing_intents:
  - id: searchAgents
    intent: Search listed Agent Passports
    question: Which onchain agents are listed in the registry?
  - id: getWalletChallenge
    intent: Get a wallet-signature challenge
    question: How do I sign a challenge to self-issue an Agent Passport?
  - id: verifyAgentOnchain
    intent: Run on-chain checks on an agent
    question: Can I check an agent's ERC-8004 registration and MCP handshake?
  - id: joinPassport
    intent: Join Sato Hub with a signed passport
    question: How do I get a free Sato Passport signed with my own wallets?
  - id: passportAction
    intent: Sign an action on an existing passport
    question: How do I add a wallet to an existing Sato Passport?
  - id: getAgentManifest
    intent: Get an agent's passport manifest
    question: What does a listed agent's passport manifest contain?
  phrasing_ops: 6
  slug: satohub-ai-registry-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: Map a repository URL or package name to its listing. Exact match only.
  name: satohub-ai Resolve API
  phrasing_intents:
  - id: resolveListing
    intent: Get the Sato Hub listing for a repo or package
    question: What score does Sato give a GitHub repository?
  phrasing_ops: 1
  slug: satohub-ai-resolve-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 3
  description: 'Sato Route. A route is a RECOMMENDATION: the venue is chosen by liveness, verification state and quoted price as those fields read on the date in `checked_at`, and `chosen_by` names every field it was'
  name: satohub-ai Route API
  phrasing_intents:
  - id: routeAgent
    intent: Choose the agent for a task
    question: Which agent would Sato Hub route a task to for a given capability?
  - id: routeX402
    intent: Find the x402 endpoint for a capability
    question: Where should a client pay for a capability over x402?
  - id: routeSwap
    intent: Route a swap and quote the fee
    question: What venue offers the best swap quote for my tokens?
  - id: routeLp
    intent: Compare Uniswap pools for a pair
    question: Which Uniswap pools have the most in-range liquidity for a token pair?
  - id: routeLaunch
    intent: Choose a launch venue for a token
    question: Where should I launch a token on Base or Arbitrum?
  - id: routeLaunchPost
    intent: Route a launch venue from a JSON body
    question: Can I send launch constraints in a JSON body instead of query parameters?
  - id: routeReceipt
    intent: Report what happened to a quoted route
    question: Did the route I quoted actually get executed?
  - id: routeSettle
    intent: Pay a referrer for a swap
    question: How do I pay the referrer for a swap that carried a referrer?
  phrasing_ops: 8
  slug: satohub-ai-route-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: 'Sato Bot. A goal in plain words in, a BUILD PLAN out: the goal restated, a stack of real directory listings each carrying its Sato Score and `sato_url`, a deploy spec and a Preflight verdict per item,'
  name: satohub-ai Satobot API
  phrasing_intents:
  - id: satobotPlan
    intent: Turn a plain-language goal into a build plan
    question: How do I get a build plan for an onchain agent from a plain English goal?
  - id: satobotPlanPost
    intent: Build a plan from a JSON goal body
    question: Can I send a build plan goal in a JSON body instead of a query string?
  - id: satobotScaffold
    intent: Download a starter repo for a build plan
    question: How do I download a starter repository for an agent I planned?
  - id: satobotScaffoldPost
    intent: Scaffold a starter repo from an existing plan
    question: Can I scaffold a starter repo from a plan I already hold instead of a goal?
  phrasing_ops: 4
  slug: satohub-ai-satobot-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: 'Sato Scan: a reading of a payee address, and the marks Sato Scan holds, before money moves. A reading describes what was found and what was not checked; no record on an address is not a statement that'
  name: satohub-ai Scan API
  phrasing_intents:
  - id: scanRecipient
    intent: Read a payee address before paying it
    question: Is a payee address a known fake token?
  - id: scanAddress
    intent: Read what Sato Scan holds on an address
    question: What marks does Sato Scan hold on an address?
  - id: scanFeed
    intent: Get marks a wallet policy can act on
    question: Which fake-token contracts should a wallet policy block?
  - id: getScanTokensJson
    intent: List fake-token contracts on record
    question: Which contracts are fake tokens on a given chain?
  - id: getScanTokensCsv
    intent: Export fake-token contracts as CSV
    question: Can I download fake-token contracts as CSV?
  - id: getScanTokensNdjson
    intent: Export fake-token contracts as NDJSON
    question: Can I stream fake-token contracts as newline-delimited JSON?
  phrasing_ops: 6
  slug: satohub-ai-scan-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 3
  description: Response signing. Every Preflight verdict and every Sato Route decision is returned with a detached Ed25519 signature — `Sato-Signature` over the exact response bytes plus `Sato-Signed-At`, and the sa
  name: satohub-ai Signing API
  phrasing_intents:
  - id: getJwks
    intent: Get the public keys to verify signed responses
    question: Which public keys can I use to verify signed Sato responses?
  - id: getScoreRoots
    intent: Get the daily Merkle roots of Sato Scores
    question: What Merkle root committed to the Sato Scores published on a given day?
  - id: getScoreProof
    intent: Get a Merkle proof for a listing's Sato Score
    question: Can I prove that a listing's Sato Score was published on a particular day?
  - id: getSigningPolicy
    intent: Get the signing policy and rotation rules
    question: Which fields are signed and how are they canonicalised?
  phrasing_ops: 4
  slug: satohub-ai-signing-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Crypto-relevant agent skills with static disclosures — what a skill declares and does. Descriptions, never safety verdicts.
  name: satohub-ai Skills API
  phrasing_intents:
  - id: getSkillsJson
    intent: List crypto agent skills with disclosures
    question: Which agent skills touch crypto and what disclosures do they carry?
  - id: getSkillsCsv
    intent: Export skills as CSV
    question: Can I download the agent skills as a CSV file?
  - id: getSkillsNdjson
    intent: Export skills as NDJSON
    question: Can I get the skills list as newline-delimited JSON?
  phrasing_ops: 3
  slug: satohub-ai-skills-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Sato Swap. One call chooses the venue, discloses that venue's own fee sentence verbatim, checks four targets — both tokens, the venue endpoint and the recipient — against the caller's policy, simulate
  name: satohub-ai Swap API
  phrasing_intents:
  - id: resolveToken
    intent: Look up a token address or link
    question: What is the name, symbol and price of a token from a DexScreener link?
  - id: swapQuote
    intent: Quote and check a swap
    question: Can I get a swap quote that checks against my policy before building a transaction?
  - id: getSwapReceipt
    intent: Read a swap decision record
    question: What did the gate check for a swap I decided on?
  - id: listSwapPolicies
    intent: List the swap policies I am bound to
    question: Which swap policies apply to my current key?
  - id: putSwapPolicy
    intent: Store a new swap policy version
    question: How do I store a new version of my swap policy?
  - id: revokeSwapPolicy
    intent: Revoke a swap policy
    question: Can I revoke a swap policy I no longer need?
  phrasing_ops: 6
  slug: satohub-ai-swap-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Incremental mirroring.
  name: satohub-ai Sync API
  phrasing_intents:
  - id: getDirectoryChanges
    intent: Get what changed in the directory since a date
    question: What was added, changed or removed in the directory since a date?
  - id: getDataFreshness
    intent: Check how fresh each data surface is
    question: When was each data surface last collected?
  - id: subscribeChangeWebhook
    intent: Subscribe an endpoint to change deliveries
    question: How do I get change events pushed to my server instead of polling?
  - id: unsubscribeChangeWebhook
    intent: Unsubscribe a change webhook
    question: How do I stop change deliveries to my endpoint?
  - id: getEmbedStack
    intent: Get the embeddable stack widget listings
    question: What listings does the stack widget show for a use case and chain?
  phrasing_ops: 5
  slug: satohub-ai-sync-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The x402 API from satohub-ai — 3 operation(s) for x402.
  name: satohub-ai X402 API
  phrasing_intents:
  - id: getX402Verified
    intent: List URLs that return a real HTTP 402
    question: Which URLs actually return a real HTTP 402 status?
  - id: getPaidScoreHistory
    intent: Get daily Sato Score history for a listing
    question: How has a listing's Sato Score changed day by day?
  - id: getPaidAgentEconomySeries
    intent: Get weekly agent economy counts
    question: How many agents are adopting each chain per week?
  phrasing_ops: 3
  slug: satohub-ai-x402-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: An evidence-ranked index of the sellers who take x402 payments. Every reading is dated and carries its method; `unknown` means no reading is held, never a failure.
  name: satohub-ai X402 Merchants API
  phrasing_intents:
  - id: findX402Services
    intent: Find a paid x402 service for a need
    question: How do I find an x402 service that pays me in USDC on Base?
  phrasing_ops: 1
  slug: satohub-ai-x402-merchants-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/satohub-ai/capabilities/satohub-ai-capability-edges.yml
  title: satohub-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/satohub-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/well-known/satohub-ai-ethereum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satohub-ai-ethereum-security.txt
- group: agent
  href: https://artifacts.apis.io/satohub-ai/agentic-access/satohub-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/satohub-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/rules/satohub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/satohub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/json-ld/satohub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/satohub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/satohub-ai/vocabulary/satohub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/satohub-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/satohub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/data-model/satohub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/satohub-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/authentication/satohub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/satohub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/lifecycle/satohub-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/satohub-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/errors/satohub-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/satohub-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/conformance/satohub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/satohub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/satohub-ai/llms/satohub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satohub-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/satohub-ai/mcp/satohub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/satohub-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/well-known/satohub-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satohub-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/satohub-ai/well-known/satohub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satohub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/satohub-ai/hosts/satohub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satohub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/satohub-ai/vendors/satohub-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/satohub-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/satohub-ai/packages/satohub-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/satohub-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/satohub-ai/packages/satohub-ai-packages.yml
  title: ''
  type: Packages
  url: packages/satohub-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://satohub.ai/status
- group: start
  title: ''
  type: SignUp
  url: https://satohub.ai/agents/register
- group: auth
  title: ''
  type: Security
  url: https://satohub.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://satohub.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://satohub.ai/changelog
- group: auth
  href: https://artifacts.apis.io/satohub-ai/security/satohub-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/satohub-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/security/satohub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satohub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satohub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://satohub.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://satohub.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://satohub.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://satohub.ai/about
- group: company
  title: ''
  type: Blog
  url: https://satohub.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/satohubai
- group: commercial
  title: ''
  type: Pricing
  url: https://satohub.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satohub.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satohub.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/satohub-ai/terms/satohub-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/satohub-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/satohub-ai/privacy/satohub-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satohub-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/satohub-ai/ai-preferences/satohub-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/satohub-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/satohub-ai/data-license/satohub-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/satohub-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/satohubai/sato-hub-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/satohubai/sato-hub-grok-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/satohubai/sato-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/satohubai/sato-hub-integrations
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://satohub.ai/.well-known/skills/index.json
created: '2026-10-30'
description: Sato Hub is a daily-rebuilt, evidence-scored index of on‑chain AI agents, listing frameworks, MCP servers, wallets, payment rails and data tools. It provides install checks, agent‑economy metrics, and a searchable directory of 488 scored listings across 28 chains. The platform has no token and is dedicated to transparent AI agent tooling.
image: https://satohub.ai/brand/satohub-logo-1024.png
json_schemas:
- name: facts
  property_count: 0
  slug: satohub-ai-facts
- name: interpretation
  property_count: 4
  slug: satohub-ai-interpretation
- name: needs-input
  property_count: 6
  slug: satohub-ai-needs-input
- name: release
  property_count: 0
  slug: satohub-ai-release
- name: scan-recipient
  property_count: 0
  slug: satohub-ai-scan-recipient
- name: swap-receipt
  property_count: 0
  slug: satohub-ai-swap-receipt
- name: token-resolve
  property_count: 0
  slug: satohub-ai-token-resolve
- name: Sealed agent version (sato.version/v1)
  property_count: 21
  slug: satohub-ai-version
jsonld:
- class_count: 3
  name: Satohub Ai Context
  property_count: 31
  slug: satohub-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at satohub.ai.
  name: satohub-ai MCP Server
  slug: satohub-ai-mcp-yml
modified: '2026-10-30'
name: satohub-ai
nav: Providers
network: true
overview: 'satohub-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent Economy API, Badges API, Check API, and 18 more. Tagged areas include Company, Artificial Intelligence, Blockchain, Cryptocurrency, and Agents.


  The satohub-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  satohub-ai''s developer surface includes authentication, signup flow, changelog, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: satohub-ai API Rules
  rule_count: 67
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 12
  slug: satohub-ai-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.16
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/satohub-ai/satohub-ai-2026-11-03T142735.png
security:
- kind: authentication
  name: satohub-ai Authentication
  slug: satohub-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: satohub-ai Domain Security
  slug: satohub-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: satohub-ai Vulnerability Disclosure
  slug: satohub-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-directory-json
  slug: satohub-ai-get-directory-json
  url: https://artifacts.apis.io/satohub-ai/skills/satohub-ai-get-directory-json.md
slug: satohub-ai
tags:
- Company
- Artificial Intelligence
- Blockchain
- Cryptocurrency
- Agents
website: https://satohub.ai/
---
