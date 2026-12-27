---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 121
  human_in_the_loop: 14
  name: KnoxCall Agentic Access
  operation_count: 192
  slug: knoxcall-agentic-access
  summary_line: 192 operations · 121 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Retrieve account information and usage metrics.
  name: KnoxCall Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account and subscription details
    question: What subscription plan is my account on?
  - id: getAccountUsage
    intent: Get my current usage and limits
    question: How many API calls have I used this billing period?
  phrasing_ops: 2
  slug: knoxcall-account-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage BYO server agents (self-hosted data-plane / tunnel agents).
  name: KnoxCall Agents API
  phrasing_intents:
  - id: listAgents
    intent: List BYO server agents
    question: Which BYO server agents are registered on my account?
  - id: createAgent
    intent: Register a BYO server agent
    question: How do I register my own server as an agent?
  - id: revokeAgent
    intent: Revoke a BYO server agent
    question: How do I stop an agent from authenticating?
  - id: listAgentTamperEvents
    intent: List tamper events for an agent
    question: Has my agent's build been tampered with?
  phrasing_ops: 4
  slug: knoxcall-agents-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage AI egress gateways, their agents, and capability (phantom) tokens, plus cost/token spend rollups and FinOps exports.
  name: KnoxCall AI Gateway API
  phrasing_intents:
  - id: listGateways
    intent: List AI gateways
    question: Which AI gateways does my tenant have?
  - id: createGateway
    intent: Create an AI gateway
    question: How do I create a container for my agents?
  - id: getGateway
    intent: Get an AI gateway
    question: What are the details of one AI gateway?
  - id: updateGateway
    intent: Update an AI gateway
    question: Can I change the daily budget on an existing gateway?
  - id: deleteGateway
    intent: Archive an AI gateway
    question: Can I archive an AI gateway I no longer use?
  - id: listGatewayAgents
    intent: List the agents under a gateway
    question: Which agents live under a particular AI gateway?
  - id: createGatewayAgent
    intent: Create an agent under a gateway
    question: How do I create an agent that routes through a provider?
  - id: getAgent
    intent: Get an agent
    question: What are the details of a specific agent?
  phrasing_ops: 49
  slug: knoxcall-ai-gateway-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Create and revoke API keys for programmatic access.
  name: KnoxCall API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys does my tenant have?
  - id: createApiKey
    intent: Create an API key
    question: How do I mint a new API key for my integration?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: listRoles
    intent: List permission roles
    question: What permission roles can I attach to an API key?
  phrasing_ops: 4
  slug: knoxcall-api-keys-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Query the immutable audit trail of all API actions.
  name: KnoxCall Audit Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: List API audit log entries
    question: Who changed what in my API gateway and when?
  - id: streamAuditEvents
    intent: Stream audit events by cursor
    question: Can I get audit events in a feed that resumes from a cursor?
  phrasing_ops: 2
  slug: knoxcall-audit-logs-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Single-use client-side capability tokens (`kct_` prefix) that let a browser exchange one bound ciphertext or vault token for its plaintext.
  name: KnoxCall Client Tokens API
  phrasing_intents:
  - id: mintClientToken
    intent: Mint a single-use capability token
    question: How does my backend hand a browser a one-time token to decrypt vault data?
  - id: consumeClientTokenDecrypt
    intent: Decrypt a ciphertext with a capability token
    question: How does a browser exchange a capability token for the plaintext of a ciphertext?
  - id: consumeClientTokenDetokenize
    intent: Detokenize a vault token with a capability token
    question: How does a browser get the original value of a vault token?
  - id: consumeClientTokenTokenize
    intent: Tokenize a value in the browser
    question: How does a browser put a sensitive value into a vault without my servers seeing it?
  phrasing_ops: 4
  slug: knoxcall-client-tokens-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage authorized clients (users or servers) with IP-based access control.
  name: KnoxCall Clients API
  phrasing_intents:
  - id: listClients
    intent: List authorized clients
    question: Which clients are authorized to call my routes?
  - id: createClient
    intent: Authorize a new client
    question: How do I let a new server call my routes?
  - id: getClient
    intent: Get a client's details
    question: What IP ranges and route assignments does a client have?
  - id: updateClient
    intent: Update a client's settings
    question: Can I change an existing client's IP range or description?
  - id: deleteClient
    intent: Delete a client
    question: How do I permanently remove a client and its route assignments?
  - id: listClientCredentials
    intent: List a client's credentials
    question: Which credentials are attached to a client?
  - id: createClientCredential
    intent: Attach a credential to a client
    question: How do I attach an IP or mTLS thumbprint credential to a client?
  - id: updateClientCredential
    intent: Disable or relabel a client credential
    question: Can I disable a credential on a client without removing it?
  phrasing_ops: 9
  slug: knoxcall-clients-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Transit encryption keys — encrypt, decrypt, rewrap, sign, verify, and issue JWTs without key material ever leaving KnoxCall.
  name: KnoxCall Crypto Keys API
  phrasing_intents:
  - id: listCryptoKeys
    intent: List all transit keys
    question: Which transit keys have I created?
  - id: createCryptoKey
    intent: Create a transit key
    question: How do I create a new transit key for encrypting data?
  - id: getCryptoKey
    intent: Get a transit key's details
    question: What are the details of one of my transit keys?
  - id: updateCryptoKey
    intent: Set a transit key's deletion safety latch
    question: How do I allow a transit key to be destroyed?
  - id: rotateCryptoKey
    intent: Rotate a transit key to a new version
    question: How do I mint a new version of a transit key?
  - id: destroyCryptoKeyVersion
    intent: Cryptographically erase a transit key version
    question: How do I permanently erase one version of a transit key?
  - id: transitEncrypt
    intent: Encrypt plaintext with a transit key
    question: Can I encrypt a UTF-8 plaintext with my transit key?
  - id: transitDecrypt
    intent: Decrypt data with a transit key
    question: How do I decrypt a ciphertext produced by a transit key?
  phrasing_ops: 15
  slug: knoxcall-crypto-keys-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Just-in-time database credentials — register connections and roles, then mint short-lived leased users on demand.
  name: KnoxCall Dynamic DB Credentials API
  phrasing_intents:
  - id: listDbConnections
    intent: List registered database connections
    question: Which database connections have I registered for short-lived credentials?
  - id: createDbConnection
    intent: Register a database connection
    question: How do I register a database so KnoxCall can mint short-lived credentials against it?
  - id: listDbLeases
    intent: List live credential leases
    question: Which short-lived database credentials are still active on my account?
  - id: revokeDbLease
    intent: Revoke a short-lived credential lease
    question: How do I drop a database user immediately after revoking its lease?
  - id: getDbConnection
    intent: Get a database connection's details
    question: What host, port and settings does a registered database connection use?
  - id: updateDbConnection
    intent: Update a database connection
    question: Can I change the host or port of an existing database connection?
  - id: deleteDbConnection
    intent: Delete a database connection
    question: How do I remove a database connection and its roles?
  - id: listDbRoles
    intent: List roles on a database connection
    question: Which roles are defined on a database connection?
  phrasing_ops: 13
  slug: knoxcall-dynamic-db-credentials-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Portable structure-preserving encryption — encrypt any JSON into storable `kc:` ciphertext strings and decrypt them later.
  name: KnoxCall Encryption API
  phrasing_intents:
  - id: portableEncrypt
    intent: Encrypt JSON with portable ciphertexts
    question: 'How do I encrypt a JSON object so every scalar leaf becomes a portable kc: ciphertext?'
  - id: portableDecrypt
    intent: Decrypt JSON with portable ciphertexts
    question: 'How do I decrypt JSON that was encrypted with portable kc: ciphertexts?'
  - id: getSealingBundle
    intent: Get the client-side sealing bundle
    question: What public material does a browser need to seal values client-side?
  - id: inspectCiphertext
    intent: Inspect a portable ciphertext without decrypting it
    question: 'Can I read the metadata of a kc: ciphertext without decrypting it?'
  phrasing_ops: 4
  slug: knoxcall-encryption-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage deployment environments (e.g. production, staging) for route configuration overrides.
  name: KnoxCall Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments
    question: Which environments exist for my account?
  - id: createEnvironment
    intent: Create an environment
    question: How do I create a new environment?
  - id: updateEnvironment
    intent: Update an environment
    question: Can I change an environment's color or description?
  - id: deleteEnvironment
    intent: Delete an environment
    question: Can I delete the default environment?
  phrasing_ops: 4
  slug: knoxcall-environments-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: One-shot proxy that resolves vault-token template expressions on the wire — no pre-configured route required.
  name: KnoxCall Ephemeral Proxy API
  phrasing_intents:
  - id: ephemeralProxyGet
    intent: Proxy a GET request to an upstream URL
    question: How do I fetch a resource from an external HTTPS site through the ephemeral proxy?
  - id: ephemeralProxyPost
    intent: Proxy a POST request to an upstream URL
    question: How do I post data to an external HTTPS site through the ephemeral proxy?
  - id: ephemeralProxyPut
    intent: Proxy a PUT request to an upstream URL
    question: How do I send a PUT request to an external site through the ephemeral proxy?
  - id: ephemeralProxyPatch
    intent: Proxy a PATCH request to an upstream URL
    question: How do I partially update a resource on an external site through the ephemeral proxy?
  - id: ephemeralProxyDelete
    intent: Proxy a DELETE request to an upstream URL
    question: How do I delete a resource on an external site through the ephemeral proxy?
  phrasing_ops: 5
  slug: knoxcall-ephemeral-proxy-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage OAuth 2.1 clients used to mint access tokens for the API.
  name: KnoxCall OAuth Clients API
  phrasing_intents:
  - id: listOAuthClients
    intent: List OAuth clients
    question: Which OAuth clients have I registered?
  - id: createOAuthClient
    intent: Create an OAuth client
    question: How do I register a new OAuth client?
  - id: getOAuthClient
    intent: Get an OAuth client
    question: What redirect URIs and scopes does a given OAuth client have?
  - id: updateOAuthClient
    intent: Update an OAuth client
    question: Can I change the redirect URIs of an existing OAuth client?
  - id: revokeOAuthClient
    intent: Revoke an OAuth client
    question: How do I permanently disable an OAuth client?
  - id: rotateOAuthClientSecret
    intent: Rotate an OAuth client's secret
    question: How do I rotate a confidential client's secret?
  - id: oauthToken
    intent: Request an OAuth 2.1 access token
    question: How do I mint an access token with the client credentials grant?
  - id: oauthIntrospect
    intent: Introspect a token
    question: Is a given access token still active?
  phrasing_ops: 11
  slug: knoxcall-oauth-clients-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Suggestions to turn detected outbound API usage (agent-observed or gateway-traffic) into a durable route; accept promotes to a route + secret binding.
  name: KnoxCall Opportunities API
  phrasing_intents:
  - id: listOpportunities
    intent: List promotion opportunities
    question: Which API calls are my agent monitor or gateway traffic suggesting I promote to a route?
  - id: acceptOpportunity
    intent: Promote a promotion opportunity to a route
    question: How do I turn a detected API call into a durable route?
  - id: dismissOpportunity
    intent: Dismiss a promotion opportunity
    question: Can I dismiss a promotion suggestion I don't want to act on?
  phrasing_ops: 3
  slug: knoxcall-opportunities-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Private certificate authority — roots, issuing roles, leaf certificates, revocation, and CRLs.
  name: KnoxCall PKI API
  phrasing_intents:
  - id: listCARoots
    intent: List private CA roots
    question: Which private certificate authorities have I set up?
  - id: createCARoot
    intent: Create a private CA root
    question: How do I create a private certificate authority root?
  - id: getCARootCert
    intent: Download a CA root certificate
    question: How do I install my CA root certificate into trust stores?
  - id: rotateCAIntermediate
    intent: Rotate a CA root's issuing intermediate
    question: How do I rotate the issuing intermediate under a private CA root?
  - id: listCARoles
    intent: List issuing roles on a CA root
    question: Which issuing roles are configured under a private CA root?
  - id: createCARole
    intent: Create an issuing role for a CA root
    question: How do I restrict what certificates a private CA root can issue?
  - id: issueCertificate
    intent: Issue a leaf certificate from a CA root
    question: How do I issue a leaf certificate from a private CA root?
  - id: revokeCertificate
    intent: Revoke a certificate by serial number
    question: How do I revoke a certificate I issued?
  phrasing_ops: 9
  slug: knoxcall-pki-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: The per-call proxy request log, and Merkle inclusion proofs that make an anchored entry provable to a third party.
  name: KnoxCall Request Logs API
  phrasing_intents:
  - id: listRequestLogs
    intent: List proxied API requests
    question: Which requests did my proxy route over the last hour?
  - id: getRequestLog
    intent: Get one proxied request
    question: What did my proxy return for a specific request?
  - id: getRequestLogProof
    intent: Get a Merkle proof for a request
    question: Can I cryptographically prove a request was logged at a given time?
  phrasing_ops: 3
  slug: knoxcall-request-logs-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage proxy routes that forward API requests to upstream targets.
  name: KnoxCall Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List proxy routes
    question: Which proxy routes are configured in my account?
  - id: createRoute
    intent: Create a proxy route
    question: How do I proxy requests to an upstream service?
  - id: getRoute
    intent: Get a proxy route
    question: What target URL and configuration does a specific route have?
  - id: updateRoute
    intent: Update a proxy route
    question: Can I change the target URL of an existing route?
  - id: deleteRoute
    intent: Delete a proxy route
    question: How do I permanently remove a route and its environment overrides?
  - id: getRouteLogs
    intent: Get a route's request logs
    question: What requests has a proxy route received?
  - id: listRouteEnvironments
    intent: List a route's environment overrides
    question: Which environment-specific overrides exist on a route?
  - id: setRouteEnvironment
    intent: Set an environment override on a route
    question: How do I point a route's staging environment at a different target URL?
  phrasing_ops: 12
  slug: knoxcall-routes-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage encrypted secrets injected into route headers and bodies.
  name: KnoxCall Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List encrypted secrets
    question: Which encrypted secrets are stored in my KnoxCall account?
  - id: createSecret
    intent: Create an encrypted secret
    question: How do I store a new API key as an encrypted secret?
  phrasing_ops: 2
  slug: knoxcall-secrets-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Headless account creation — the only unauthenticated endpoint, designed so scripts and AI agents can onboard without a browser.
  name: KnoxCall Signup API
  phrasing_intents:
  - id: createAccount
    intent: Start a headless account signup
    question: How do I create a KnoxCall account without a browser?
  - id: claimSignup
    intent: Collect starter credentials for a signup
    question: How do I get the test API key after clicking the sign-in link?
  phrasing_ops: 2
  slug: knoxcall-signup-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Data tokenization vaults — swap sensitive values for format-preserving tokens and detokenize them under audit.
  name: KnoxCall Vaults API
  phrasing_intents:
  - id: listVaults
    intent: List token vaults
    question: Which token vaults do I have?
  - id: createVault
    intent: Create a token vault
    question: How do I create a vault to tokenize card numbers?
  - id: getVault
    intent: Get a vault's details and token stats
    question: How many tokens are in a vault right now?
  - id: updateVault
    intent: Update a vault's settings
    question: Can I change the default lifetime of tokens in a vault?
  - id: deleteVault
    intent: Delete a vault and its tokens
    question: How do I permanently delete a vault and everything in it?
  - id: rotateVault
    intent: Rotate a vault's encryption key
    question: How do I rotate a vault's encryption key without losing existing tokens?
  - id: listVaultTokens
    intent: List tokens in a vault
    question: Which tokens are stored in a vault?
  - id: tokenizeValue
    intent: Tokenize a sensitive value
    question: How do I turn a card number into a token?
  phrasing_ops: 12
  slug: knoxcall-vaults-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: The Webhook Events API from KnoxCall — 0 operation(s) for webhook events.
  name: KnoxCall Webhook Events API
  slug: knoxcall-webhook-events-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Manage webhook subscriptions for real-time event notifications.
  name: KnoxCall Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: createWebhook
    intent: Create a webhook subscription
    question: How do I get KnoxCall events sent to a URL of mine?
  - id: getWebhook
    intent: Get a webhook's details and stats
    question: What URL and events is a particular webhook sending to?
  - id: updateWebhook
    intent: Update a webhook's configuration
    question: Can I change the URL a webhook sends to?
  - id: deleteWebhook
    intent: Delete a webhook and its logs
    question: How do I permanently remove a webhook I no longer need?
  - id: getWebhookLogs
    intent: List a webhook's delivery attempts
    question: Did my webhook deliveries succeed, and how long did they take?
  - id: listWebhookEventTypes
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: testWebhook
    intent: Send a test delivery to a webhook
    question: Can I check that my webhook URL is receiving events before I go live?
  phrasing_ops: 8
  slug: knoxcall-webhooks-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Create, manage, and run workflows. Executions are asynchronous; poll executions or subscribe a webhook to workflow.execution.completed|failed.
  name: KnoxCall Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows
    question: Which workflows are defined in my tenant?
  - id: createWorkflow
    intent: Create a workflow
    question: How do I define a new workflow from a graph?
  - id: getWorkflow
    intent: Get a workflow
    question: What does a particular workflow contain?
  - id: updateWorkflow
    intent: Update a workflow's name, description or definition
    question: Can I rename a workflow or change its description?
  - id: deleteWorkflow
    intent: Delete a workflow and its executions
    question: How do I delete a workflow and all of its runs?
  - id: executeWorkflow
    intent: Run a workflow asynchronously
    question: How do I kick off a workflow run by id?
  - id: listWorkflowExecutions
    intent: List a workflow's execution history
    question: What runs has a workflow had?
  - id: getWorkflowExecution
    intent: Get a workflow execution
    question: What is the status of a workflow run?
  phrasing_ops: 9
  slug: knoxcall-workflows-api
- baseURL: https://api.knoxcall.com/v1
  baseurl_source: declared
  description: Escrow a third-party provider key into KnoxCall custody so it leaves your codebase, host-pinned; the ephemeral proxy injects it under X-Knox-Upstream-Auth-Secret.
  name: KnoxCall Wrap Credentials API
  phrasing_intents:
  - id: escrowWrapCredential
    intent: Escrow a third-party provider key
    question: How do I move a Stripe secret out of my codebase into KnoxCall custody?
  - id: mintWrapToken
    intent: Mint a base-URL gateway token
    question: How does a third-party SDK get a base-URL override that pins an escrowed secret to one host?
  - id: listWrapTokens
    intent: List base-URL gateway tokens
    question: Which base-URL gateway tokens have been minted for my space?
  - id: getInterceptManifest
    intent: Get the intercept manifest for an environment
    question: Which upstream hosts does my intercept-enabled Route cover?
  - id: reportEgressObservations
    intent: Report uncovered egress from the SDK interceptor
    question: How does the SDK interceptor report outbound requests that weren't intercepted?
  - id: revokeWrapToken
    intent: Revoke a base-URL gateway token
    question: How do I invalidate a base-URL gateway token immediately?
  phrasing_ops: 6
  slug: knoxcall-wrap-credentials-api
artifact_total: 100
asyncapis:
- description: ''
  name: Knoxcall Webhooks
  slug: knoxcall-webhooks
common:
- group: other
  href: https://artifacts.apis.io/knoxcall/capabilities/knoxcall-capability-edges.yml
  title: KnoxCall Business Capability Map
  type: CapabilityMap
  url: capabilities/knoxcall-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/knoxcall/agentic-access/knoxcall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knoxcall-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/knoxcall/rate-limits/knoxcall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knoxcall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/knoxcall/plans/knoxcall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knoxcall-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/rules/knoxcall-rules.yml
  title: ''
  type: Spectral
  url: rules/knoxcall-rules.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/json-ld/knoxcall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knoxcall-context.jsonld
- group: design
  href: https://artifacts.apis.io/knoxcall/vocabulary/knoxcall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knoxcall-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/knoxcall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/asyncapi/knoxcall-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/knoxcall-webhooks.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/data-model/knoxcall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knoxcall-data-model.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/conventions/knoxcall-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/knoxcall-conventions.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/conventions/knoxcall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knoxcall-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://knoxcall.com/trust
- group: auth
  href: https://artifacts.apis.io/knoxcall/authentication/knoxcall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knoxcall-authentication.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/errors/knoxcall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knoxcall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knoxcall/conformance/knoxcall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knoxcall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knoxcall/llms/knoxcall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knoxcall-llms.txt
- group: other
  href: https://artifacts.apis.io/knoxcall/a2a/knoxcall-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/knoxcall-a2a.yml
- group: auth
  href: https://artifacts.apis.io/knoxcall/well-known/knoxcall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knoxcall-security.txt
- group: auth
  href: https://artifacts.apis.io/knoxcall/well-known/knoxcall-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knoxcall-api-security.txt
- group: agent
  href: https://artifacts.apis.io/knoxcall/well-known/knoxcall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knoxcall-well-known.yml
- group: other
  href: https://artifacts.apis.io/knoxcall/hosts/knoxcall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knoxcall-hosts.yml
- group: other
  href: https://artifacts.apis.io/knoxcall/vendors/knoxcall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knoxcall-vendors.yml
- group: build
  href: https://artifacts.apis.io/knoxcall/packages/knoxcall-packages.yml
  title: ''
  type: Packages
  url: packages/knoxcall-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://knoxcall.com/security
- group: build
  title: ''
  type: SDKs
  url: https://knoxcall.com/sdk
- group: auth
  href: https://artifacts.apis.io/knoxcall/scopes/knoxcall-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/knoxcall-scopes.yml
- group: auth
  href: https://artifacts.apis.io/knoxcall/security/knoxcall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knoxcall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/knoxcall/security/knoxcall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knoxcall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knoxcall/security/knoxcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knoxcall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knoxcall.com/
- group: company
  title: ''
  type: Blog
  url: https://knoxcall.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://knoxcall.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knoxcall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knoxcall.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.knoxcall.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.knoxcall.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.knoxcall.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.knoxcall.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.knoxcall.com/support
- group: operate
  title: ''
  type: Roadmap
  url: https://knoxcall.com/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://knoxcall.com/register
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/knoxcall/workspace
- group: commercial
  href: https://artifacts.apis.io/knoxcall/terms/knoxcall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/knoxcall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/knoxcall/privacy/knoxcall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knoxcall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/knoxcall/compliance/knoxcall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/knoxcall-compliance.yml
- group: other
  href: https://artifacts.apis.io/knoxcall/eligibility/knoxcall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/knoxcall-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/knoxcall/data-license/knoxcall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/knoxcall-data-license.yml
created: '2026-10-18'
description: KnoxCall provides a secure API key management platform that stores third‑party API keys (such as Stripe, OpenAI, and many others) and injects them at egress. This enables applications, CI pipelines, and AI agents to use revocable tokens instead of permanent credentials, reducing risk of key leakage. The service offers features like token revocation, usage monitoring, and integration with popular developer tools, helping teams protect their secret keys while maintaining seamless access to external services.
finops:
- has_sources: true
  method: derived
  name: KnoxCall Finops
  primary_unit: subscription
  service_category: ''
  slug: knoxcall-finops
  template: false
image: https://knoxcall.com/og-image.png
json_schemas:
- name: Account
  property_count: 12
  slug: knoxcall-account
- name: AccountUsage
  property_count: 5
  slug: knoxcall-account-usage
- name: AgentCreated
  property_count: 7
  slug: knoxcall-agent-created
- name: Agent
  property_count: 9
  slug: knoxcall-agent
- name: AgentTamperEvent
  property_count: 6
  slug: knoxcall-agent-tamper-event
- name: AiGatewayAgent
  property_count: 48
  slug: knoxcall-ai-gateway-agent
- name: AiGatewayMcpServer
  property_count: 24
  slug: knoxcall-ai-gateway-mcp-server
- name: ApiKeyCreated
  property_count: 9
  slug: knoxcall-api-key-created
- name: ApiKey
  property_count: 11
  slug: knoxcall-api-key
- name: AuditLog
  property_count: 8
  slug: knoxcall-audit-log
- name: CARole
  property_count: 9
  slug: knoxcall-carole
- name: CARoot
  property_count: 11
  slug: knoxcall-caroot
- name: CertificateSecretCreated
  property_count: 7
  slug: knoxcall-certificate-secret-created
- name: ClientCredentialCreated
  property_count: 12
  slug: knoxcall-client-credential-created
- name: ClientCredential
  property_count: 11
  slug: knoxcall-client-credential
- name: Client
  property_count: 10
  slug: knoxcall-client
- name: CreateAiGatewayAgentRequest
  property_count: 41
  slug: knoxcall-create-ai-gateway-agent-request
- name: CreateApiKeyRequest
  property_count: 7
  slug: knoxcall-create-api-key-request
- name: CreateClientCredentialRequest
  property_count: 3
  slug: knoxcall-create-client-credential-request
- name: CreateClientRequest
  property_count: 4
  slug: knoxcall-create-client-request
- name: CreateDbConnectionRequest
  property_count: 20
  slug: knoxcall-create-db-connection-request
- name: CreateEnvironmentRequest
  property_count: 5
  slug: knoxcall-create-environment-request
- name: CreateOAuthClientRequest
  property_count: 8
  slug: knoxcall-create-oauth-client-request
- name: CreateSecretRequest
  property_count: 0
  slug: knoxcall-create-secret-request
- name: CreateTransitKeyRequest
  property_count: 4
  slug: knoxcall-create-transit-key-request
- name: CreateVaultRequest
  property_count: 7
  slug: knoxcall-create-vault-request
- name: CreateWebhookRequest
  property_count: 19
  slug: knoxcall-create-webhook-request
- name: CreateWorkflowRequest
  property_count: 6
  slug: knoxcall-create-workflow-request
- name: DbConnection
  property_count: 20
  slug: knoxcall-db-connection
- name: DbLease
  property_count: 8
  slug: knoxcall-db-lease
- name: DbRole
  property_count: 8
  slug: knoxcall-db-role
- name: DeletedResponse
  property_count: 2
  slug: knoxcall-deleted-response
- name: EgressObservationBatch
  property_count: 2
  slug: knoxcall-egress-observation-batch
- name: EgressObservationReceipt
  property_count: 4
  slug: knoxcall-egress-observation-receipt
- name: Environment
  property_count: 7
  slug: knoxcall-environment
- name: InspectResult
  property_count: 6
  slug: knoxcall-inspect-result
- name: InterceptManifest
  property_count: 5
  slug: knoxcall-intercept-manifest
- name: IssuedCertificate
  property_count: 6
  slug: knoxcall-issued-certificate
- name: MintedDbCredential
  property_count: 6
  slug: knoxcall-minted-db-credential
- name: OAuthClientDetail
  property_count: 16
  slug: knoxcall-oauth-client-detail
- name: OAuthClient
  property_count: 17
  slug: knoxcall-oauth-client
- name: OAuthIntrospectionResponse
  property_count: 9
  slug: knoxcall-oauth-introspection-response
- name: OAuthServerMetadata
  property_count: 11
  slug: knoxcall-oauth-server-metadata
- name: OAuthTokenRequest
  property_count: 9
  slug: knoxcall-oauth-token-request
- name: Opportunity
  property_count: 12
  slug: knoxcall-opportunity
- name: PaginationMeta
  property_count: 5
  slug: knoxcall-pagination-meta
- name: RequestLog
  property_count: 23
  slug: knoxcall-request-log
- name: RequestMeta
  property_count: 1
  slug: knoxcall-request-meta
- name: Role
  property_count: 6
  slug: knoxcall-role
- name: SealingBundle
  property_count: 2
  slug: knoxcall-sealing-bundle
- name: Secret
  property_count: 10
  slug: knoxcall-secret
- name: TransitKey
  property_count: 12
  slug: knoxcall-transit-key
- name: UpdateAiGatewayAgentRequest
  property_count: 38
  slug: knoxcall-update-ai-gateway-agent-request
- name: UpdateEnvironmentRequest
  property_count: 5
  slug: knoxcall-update-environment-request
- name: Vault
  property_count: 15
  slug: knoxcall-vault
- name: VaultTokenCreated
  property_count: 7
  slug: knoxcall-vault-token-created
- name: VaultTokenDetail
  property_count: 8
  slug: knoxcall-vault-token-detail
- name: VaultToken
  property_count: 9
  slug: knoxcall-vault-token
- name: WorkflowExecution
  property_count: 11
  slug: knoxcall-workflow-execution
- name: Workflow
  property_count: 13
  slug: knoxcall-workflow
jsonld:
- class_count: 120
  name: Knoxcall Context
  property_count: 404
  slug: knoxcall-context
layout: provider
modified: '2026-10-18'
name: KnoxCall
nav: Providers
network: true
overview: 'KnoxCall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, Agents API, AI Gateway API, and 21 more. Tagged areas include Company, API Management, Security, DevOps, and AI Agents.


  The KnoxCall catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  KnoxCall''s developer surface includes authentication, engineering blog, pricing, documentation, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: KnoxCall Plans Pricing
  plan_count: 4
  slug: knoxcall-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 9
  name: KnoxCall Rate Limits
  slug: knoxcall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: KnoxCall API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: knoxcall-rules
scopes:
- name: KnoxCall Scopes
  scope_count: 13
  slug: knoxcall-scopes
  summary_line: 13 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 75.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 69.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.43
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 80.4
    developer_ergonomics: 66.9
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 75.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/knoxcall/knoxcall-2026-11-03T134454.png
security:
- kind: authentication
  name: KnoxCall Authentication
  slug: knoxcall-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: KnoxCall Domain Security
  slug: knoxcall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KnoxCall Vulnerability Disclosure
  slug: knoxcall-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: KnoxCall Trust Center
  slug: knoxcall-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: knoxcall-create-and-test-webhook
  slug: knoxcall-create-and-test-webhook
  url: https://artifacts.apis.io/knoxcall/skills/knoxcall-create-and-test-webhook.md
- name: knoxcall-create-client
  slug: knoxcall-create-client
  url: https://artifacts.apis.io/knoxcall/skills/knoxcall-create-client.md
- name: knoxcall-process-opportunities
  slug: knoxcall-process-opportunities
  url: https://artifacts.apis.io/knoxcall/skills/knoxcall-process-opportunities.md
- name: knoxcall-signup
  slug: knoxcall-signup
  url: https://artifacts.apis.io/knoxcall/skills/knoxcall-signup.md
slug: knoxcall
tags:
- Company
- API Management
- Security
- DevOps
- AI Agents
website: https://knoxcall.com/
---
