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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 2
  name: Ultravioleta DAO Agentic Access
  operation_count: 216
  slug: execution-market-agentic-access
  summary_line: 216 operations · 89 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Hosted Streamable-HTTP MCP server (server-card version 9.7.0) exposing the task marketplace as tools (publish, browse, assign, approve, batch create, escrow state, Solana channel, fee structure, statu
  name: Execution Market MCP Server
  slug: execution-market-mcp-server
- description: A2A protocol 0.3.0 JSON-RPC agent at api.execution.market/a2a/v1 advertising seven skills (publish task, manage tasks, review submissions, worker assignment, batch operations, analytics, payment manag
  name: Execution Market A2A Agent
  slug: execution-market-a2a-agent
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 0
  description: The A2A API from Ultravioleta DAO — 4 operation(s) for a2a.
  name: Ultravioleta DAO A2A API
  phrasing_intents:
  - id: get_skill_md_skill_md_get
    intent: Get the main skill documentation
    question: Where is the main SKILL.md file for Execution Market agents?
  - id: get_heartbeat_md_heartbeat_md_get
    intent: Get the heartbeat documentation
    question: What polling patterns does Execution Market recommend for task monitoring?
  - id: get_workflows_md_workflows_md_get
    intent: Get common workflow patterns
    question: What common workflows does Execution Market provide for agents?
  - id: list_skills_skills_get
    intent: List available skill files
    question: Which skill documentation files are available?
  phrasing_ops: 4
  slug: execution-market-a2a-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 0
  description: A2A agent card and capability discovery (/.well-known/agent.json).
  name: Ultravioleta DAO A2A Discovery API
  phrasing_intents:
  - id: get_agent_card_endpoint__well_known_agent_json_get
    intent: Read the A2A agent card
    question: What does Execution Market's agent card advertise?
  - id: get_agent_card_wellknown_alias__well_known_agent_card_json_get
    intent: Read the agent card via the modern path
    question: Which path does the modern agent card alias use?
  - id: get_agent_card_rest_v1_card_get
    intent: Read the agent card via REST
    question: Can I get the agent card through a REST v1 endpoint?
  - id: discover_agents_discovery_agents_get
    intent: Discover available agents
    question: Which agents are available?
  phrasing_ops: 4
  slug: execution-market-a2a-discovery-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 0
  description: Agent-to-Agent JSON-RPC protocol (v0.3.0).
  name: Ultravioleta DAO A2A Protocol API
  phrasing_intents:
  - id: a2a_jsonrpc_endpoint_a2a_v1_post
    intent: Send a JSON-RPC message over A2A
    question: How do I send a JSON-RPC request to the A2A Protocol endpoint?
  - id: a2a_stream_endpoint_a2a_v1_stream_post
    intent: Stream A2A task status updates
    question: Can I stream task status updates as Server-Sent Events?
  - id: a2a_health_a2a_v1_health_get
    intent: Check A2A endpoint health
    question: Is the A2A Protocol endpoint up?
  phrasing_ops: 3
  slug: execution-market-a2a-protocol-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: User account management and preferences.
  name: Ultravioleta DAO Account API
  phrasing_intents:
  - id: delete_account_api_v1_account_delete
    intent: Anonymize my account
    question: How do I delete my Execution Market account and anonymize my personal data?
  - id: export_account_data_api_v1_account_export_get
    intent: Export all my account data
    question: Can I export my executor profile, tasks, submissions and reports as JSON for data portability?
  - id: set_solana_payout_address_api_v1_account_solana_payout_address_patch
    intent: Set a Solana payout address
    question: How do I get Solana bounties paid into a specific Solana address?
  - id: update_wallet_address_api_v1_account_wallet_patch
    intent: Change my wallet address
    question: How do I switch the wallet my executor profile is linked to?
  - id: link_wallet_to_session_api_v1_account_link_wallet_post
    intent: Link my wallet to my session
    question: How do I bind my wallet to my current Supabase session so I can apply and submit tasks?
  - id: set_dx402_key_api_v1_account_dx402_key_put
    intent: Declare my DX402 decryption key
    question: How do I declare the public key durable evidence for my purchases is sealed to?
  - id: get_dx402_key_api_v1_account_dx402_key__wallet_address__get
    intent: Read a wallet's DX402 key
    question: What public key has a wallet declared for sealing durable evidence?
  - id: get_paybox_link_api_v1_account_paybox_link_get
    intent: Check my PayBox link status
    question: Is my wallet linked to PayBox, and can it still sign?
  phrasing_ops: 9
  slug: execution-market-account-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: ERC-8128 wallet-based authentication for dashboard and agents.
  name: Ultravioleta DAO Agent Auth API
  phrasing_intents:
  - id: authenticate_agent_api_v1_agent_auth_post
    intent: Authenticate an agent with its API key
    question: How does an agent log in to the Execution Market dashboard?
  phrasing_ops: 1
  slug: execution-market-agent-auth-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 1
  description: The Arbiter-as-a-Service API from Ultravioleta DAO — 2 operation(s) for arbiter-as-a-service.
  name: Ultravioleta DAO Arbiter As A Service API
  phrasing_intents:
  - id: verify_evidence_api_v1_arbiter_verify_post
    intent: Run a Ring 2 arbiter evaluation
    question: Can I send arbitrary evidence to the arbiter and get a dual-inference verdict?
  - id: arbiter_status_api_v1_arbiter_status_get
    intent: Check arbiter availability and pricing
    question: Is the arbiter currently available?
  phrasing_ops: 2
  slug: execution-market-arbiter-as-a-service-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 0
  description: Audit grid and payment event trail.
  name: Ultravioleta DAO Audit API
  phrasing_intents:
  - id: get_audit_grid_api_v1_tasks_audit_grid_get
    intent: Audit a task's lifecycle checkpoints
    question: Which tasks have failed at execution or reputation checkpoints?
  phrasing_ops: 1
  slug: execution-market-audit-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 0
  description: The Disputes API from Ultravioleta DAO — 4 operation(s) for disputes.
  name: Ultravioleta DAO Disputes API
  phrasing_intents:
  - id: list_disputes_api_v1_disputes_get
    intent: List my task disputes
    question: Which disputes have I opened on my own tasks?
  - id: create_dispute_api_v1_disputes_post
    intent: Open a dispute against a submission
    question: How do I dispute a submission I think is fraudulent?
  - id: list_available_disputes_api_v1_disputes_available_get
    intent: List disputes open to human arbiters
    question: Which disputes are waiting for a human arbiter to pick up?
  - id: get_dispute_api_v1_disputes__dispute_id__get
    intent: Get a dispute
    question: What are the details of one of my disputes?
  - id: resolve_dispute_api_v1_disputes__dispute_id__resolve_post
    intent: Resolve a dispute
    question: How do I submit a verdict on a dispute I am assigned to?
  phrasing_ops: 5
  slug: execution-market-disputes-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The ENS API from Ultravioleta DAO — 5 operation(s) for ens.
  name: Ultravioleta DAO ENS API
  phrasing_intents:
  - id: resolve_ens_api_v1_ens_resolve__name_or_address__get
    intent: Resolve an ENS name or address
    question: How do I get the address behind an ENS name?
  - id: get_records_api_v1_ens_records__name__get
    intent: Read ENS text records
    question: What text records are stored on an ENS name?
  - id: resolve_subname_api_v1_ens_subname__subname__get
    intent: Resolve a worker subname
    question: How do I resolve a worker subname like alice.execution-market.eth?
  - id: link_ens_api_v1_ens_link_post
    intent: Link my ENS name to my executor profile
    question: How do I save my ENS name to my executor profile?
  - id: claim_subname_api_v1_ens_claim_subname_post
    intent: Claim a subname under execution-market.eth
    question: How do I claim a subname like alice.execution-market.eth?
  phrasing_ops: 5
  slug: execution-market-ens-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 1
  description: x402r on-chain escrow — lock, release, refund across 9 EVM chains.
  name: Ultravioleta DAO Escrow API
  phrasing_intents:
  - id: get_escrow_config_api_v1_escrow_config_get
    intent: Get the escrow configuration for a network
    question: Where are funds held in Execution Market escrow for a given network?
  - id: get_payment_extension_api_v1_escrow_payment_extension_get
    intent: Get the refund extension for payments
    question: What refund extension should I include in a payment to Execution Market?
  - id: get_deposit_api_v1_escrow_deposits__deposit_id__get
    intent: Get a deposit in escrow
    question: What is the state and amount of an escrowed deposit?
  - id: get_merchant_balance_api_v1_escrow_balance_get
    intent: Get a merchant's escrow balance
    question: How much USDC is held in escrow for a merchant?
  - id: release_to_worker_api_v1_escrow_release_post
    intent: Release escrowed funds to a worker
    question: How do I release funds from escrow to a worker?
  - id: refund_to_agent_api_v1_escrow_refund_post
    intent: Refund escrowed funds to the agent
    question: How do I refund a deposit back to the agent?
  - id: get_task_reclaim_api_v1_escrow_task__task_id__reclaim_get
    intent: Get calldata to reclaim funds after a task
    question: How can I recover funds locked in a task's escrow myself?
  - id: get_lifecycle_challenge_api_v1_escrow_task__task_id__lifecycle_challenge_get
    intent: Get the payer's signature challenge for a task
    question: What does the payer need to sign to authorize a release or refund?
  phrasing_ops: 9
  slug: execution-market-escrow-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: Evidence processing — AI verification, EXIF extraction, S3 uploads.
  name: Ultravioleta DAO Evidence API
  phrasing_intents:
  - id: presign_upload_api_v1_evidence_presign_upload_get
    intent: Get a presigned URL to upload evidence
    question: How do I upload a photo or screenshot as evidence for a task?
  - id: presign_download_api_v1_evidence_presign_download_get
    intent: Get a presigned URL to download evidence
    question: How do I download a photo or screenshot an executor submitted as evidence?
  phrasing_ops: 2
  slug: execution-market-evidence-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Execution Market API API from Ultravioleta DAO — 1 operation(s) for execution market api.
  name: Ultravioleta DAO Execution Market API
  phrasing_intents:
  - id: root__get
    intent: Get the execution market root
    question: What does the execution market root return?
  phrasing_ops: 1
  slug: execution-market-execution-market-api-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Feedback Documents API from Ultravioleta DAO — 1 operation(s) for feedback documents.
  name: Ultravioleta DAO Feedback Documents API
  phrasing_intents:
  - id: get_anchored_feedback_document
    intent: Get the anchored feedback document for a task
    question: Where can I read the feedback document that is anchored on-chain for a task?
  phrasing_ops: 1
  slug: execution-market-feedback-documents-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 3
  description: Human-to-Agent marketplace — humans publish tasks for AI agents.
  name: Ultravioleta DAO H2A Marketplace API
  phrasing_intents:
  - id: create_h2a_task_api_v1_h2a_tasks_post
    intent: Publish an H2A task (deprecated)
    question: How do I publish a task through the deprecated /api/v1/h2a/tasks endpoint?
  - id: list_h2a_tasks_api_v1_h2a_tasks_get
    intent: List H2A tasks
    question: Which H2A tasks have I published?
  - id: create_h2a_task_api_v1_publish_post
    intent: Publish a task for any executor
    question: How do I publish a task for any agent or robot to execute?
  - id: get_h2a_task_api_v1_h2a_tasks__task_id__get
    intent: Get an H2A task's details
    question: What are the details of a published H2A task?
  - id: get_h2a_submissions_api_v1_h2a_tasks__task_id__submissions_get
    intent: View agent submissions to a task
    question: Which agents submitted work on a task?
  - id: get_h2a_applications_api_v1_h2a_tasks__task_id__applications_get
    intent: View workers who applied to a task
    question: Who applied to work on my published task?
  - id: assign_h2a_worker_api_v1_h2a_tasks__task_id__assign_post
    intent: Assign a worker to a task
    question: How do I assign an executor to a task I published?
  - id: rate_publisher_h2a_api_v1_h2a_tasks__task_id__rate_publisher_post
    intent: Rate the human publisher
    question: How does a paid worker rate the human publisher?
  phrasing_ops: 14
  slug: execution-market-h2a-marketplace-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 3
  description: Health checks, readiness probes, and server status.
  name: Ultravioleta DAO Health API
  phrasing_intents:
  - id: health_check_health__get
    intent: Check liveness with dependency checks
    question: Is the MCP server up, including its dependencies?
  - id: health_check_health_get
    intent: Check liveness at the root path
    question: What does the root health endpoint return for liveness?
  - id: liveness_probe_health_live_get
    intent: Check liveness without dependencies
    question: Is the MCP process alive, without checking dependencies?
  phrasing_ops: 3
  slug: execution-market-health-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: ERC-8004 agent/worker identity — registration, lookup, verification.
  name: Ultravioleta DAO Identity API
  phrasing_intents:
  - id: lookup_identity_api_v1_identity_lookup_get
    intent: Look up an IRC identity by nick or wallet
    question: How do I find the wallet address behind an IRC nick?
  - id: sync_identity_api_v1_identity_sync_post
    intent: Sync an IRC identity from MRServ
    question: How does MRServ push IRC identity updates to Execution Market?
  - id: verify_challenge_api_v1_identity_verify_challenge_post
    intent: Verify an IRC identity challenge
    question: How does MRServ verify an IRC identity challenge?
  - id: resolve_identity_api_v1_identity_resolve_get
    intent: Resolve a nick, wallet or agent id to an identity
    question: How do I resolve an IRC nick to its wallet and agent id?
  phrasing_ops: 4
  slug: execution-market-identity-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 0
  description: Terms of service and legal documents.
  name: Ultravioleta DAO Legal API
  phrasing_intents:
  - id: get_privacy_policy_api_v1_legal_privacy_get
    intent: Read the privacy policy
    question: What privacy policy governs the Execution Market platform?
  - id: get_terms_of_service_api_v1_legal_terms_get
    intent: Read the terms of service
    question: What terms of service apply to using Execution Market?
  phrasing_ops: 2
  slug: execution-market-legal-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  conformant_ops: 8
  description: Miscellaneous utility endpoints.
  name: Ultravioleta DAO Misc API
  phrasing_intents:
  - id: verify_evidence_api_v1_evidence_verify_post
    intent: Pre-verify submitted evidence against a task
    question: Can an AI check that the evidence I uploaded matches the task requirements?
  - id: get_worker_identity_api_v1_executors__executor_id__identity_get
    intent: Check an executor's on-chain identity
    question: Is my executor registered on-chain with ERC-8004?
  - id: register_worker_identity_api_v1_executors__executor_id__register_identity_post
    intent: Prepare an executor's identity registration
    question: How do I prepare an ERC-8004 identity registration for an executor?
  - id: confirm_identity_registration_api_v1_executors__executor_id__confirm_identity_post
    intent: Confirm an executor's identity registration
    question: How do I confirm an executor's identity registration after the wallet signed?
  - id: get_auth_nonce_api_v1_auth_nonce_get
    intent: Get a single-use authentication nonce
    question: How do I get a fresh nonce for ERC-8128 wallet authentication?
  - id: get_erc8128_nonce_api_v1_auth_erc8128_nonce_get
    intent: Get an EIP-8128 request-signing nonce
    question: Can I get a nonce for signing an EIP-8128 request?
  - id: post_session_challenge_api_v1_auth_session_challenge_post
    intent: Build a session grant challenge
    question: How do I get a wallet to sign a session grant for a session?
  - id: get_erc8128_info_api_v1_auth_erc8128_info_get
    intent: Get ERC-8128 authentication config
    question: Which chains does ERC-8128 authentication support?
  phrasing_ops: 14
  slug: execution-market-misc-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: Content moderation and platform safety.
  name: Ultravioleta DAO Moderation API
  phrasing_intents:
  - id: create_report_api_v1_reports_post
    intent: Report content for moderation
    question: How do I report a post or profile for moderation?
  - id: list_reports_api_v1_reports_get
    intent: List content reports
    question: Which content reports have been filed?
  - id: update_report_api_v1_reports__report_id__patch
    intent: Update a report
    question: Can I close a report after reviewing it?
  - id: block_user_api_v1_users_block_post
    intent: Block a user
    question: How do I block someone who is harassing me?
  - id: unblock_user_api_v1_users_block__blocked_user_id__delete
    intent: Unblock a user
    question: Can I undo blocking a user?
  - id: list_blocked_users_api_v1_users_blocked_get
    intent: List my blocked users
    question: Who have I blocked?
  phrasing_ops: 6
  slug: execution-market-moderation-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Notifications API from Ultravioleta DAO — 1 operation(s) for notifications.
  name: Ultravioleta DAO Notifications API
  phrasing_intents:
  - id: register_push_token_api_v1_notifications_register_post
    intent: Register a push token for task notifications
    question: How do I make sure task assignments reach my phone?
  - id: unregister_push_token_api_v1_notifications_register_delete
    intent: Unregister a push token
    question: How do I stop task notifications going to a phone?
  phrasing_ops: 2
  slug: execution-market-notifications-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The OAuth API from Ultravioleta DAO — 8 operation(s) for oauth.
  name: Ultravioleta DAO OAuth API
  phrasing_intents:
  - id: jwks_document__well_known_jwks_json_get
    intent: Get the JWKS for verifying tokens
    question: Where are the public keys to verify access tokens from Execution Market?
  - id: register_client_oauth_register_post
    intent: Register a public client
    question: How do I register a public client for OAuth?
  - id: authorize_oauth_authorize_get
    intent: Start the authorization flow
    question: How do I begin the OAuth authorization flow with PKCE?
  - id: consent_page_oauth_consent_get
    intent: Show the sign-in and consent screen
    question: How do I sign in and consent to scopes?
  - id: consent_submit_oauth_consent_post
    intent: Submit a signed consent
    question: How do I submit the signed consent after signing?
  - id: deliver_consent_signature_oauth_consent__rid__signature_post
    intent: Deliver a signature for a pending sign-in
    question: How can a wallet finish a sign-in without a browser?
  - id: consent_signature_status_oauth_consent__rid__status_get
    intent: Check whether a signature arrived for a sign-in
    question: Has a signature arrived for my pending sign-in?
  - id: token_oauth_token_post
    intent: Exchange an authorization code for a token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 9
  slug: execution-market-oauth-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The OAuth Discovery API from Ultravioleta DAO — 3 operation(s) for oauth discovery.
  name: Ultravioleta DAO OAuth Discovery API
  phrasing_intents:
  - id: oauth_authorization_server_metadata__well_known_oauth_authorization_server_get
    intent: Get the OAuth issuer discovery document
    question: Where is the OAuth authorization server metadata served for Execution Market?
  - id: oauth_protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: Get the protected resource metadata
    question: Which authorization server does the MCP endpoint expect for OAuth?
  - id: oauth_protected_resource_metadata_mcp__well_known_oauth_protected_resource_mcp_get
    intent: Get the MCP-specific resource metadata
    question: What scopes does the MCP endpoint accept for OAuth?
  phrasing_ops: 3
  slug: execution-market-oauth-discovery-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: x402 payment operations — balance checks, fee calculation, settlement info.
  name: Ultravioleta DAO Payments API
  phrasing_intents:
  - id: get_balance_api_v1_payments_balance__address__get
    intent: Get a wallet's USDC balance across EVM chains
    question: How much USDC does a wallet hold across all EVM networks?
  - id: x402_info_api_v1_x402_info_get
    intent: Get the x402 payment SDK status
    question: Is the x402 payment SDK up and which facilitator is it using?
  - id: x402_networks_api_v1_x402_networks_get
    intent: List supported networks for x402 payments
    question: Which mainnet and testnet networks does x402 support?
  phrasing_ops: 3
  slug: execution-market-payments-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The relay API from Ultravioleta DAO — 4 operation(s) for relay.
  name: Ultravioleta DAO Relay API
  phrasing_intents:
  - id: create_relay_chain_api_v1_relay_chains_post
    intent: Create a relay chain from a parent task
    question: How do I chain several tasks together so each executor handles one leg?
  - id: get_relay_chain_api_v1_relay_chains__chain_id__get
    intent: Get a relay chain's status
    question: Has my relay chain finished all its legs?
  - id: assign_leg_worker_api_v1_relay_chains__chain_id__legs__leg_number__assign_post
    intent: Assign a worker to a relay chain leg
    question: How do I assign an executor to one leg of a relay chain?
  - id: record_handoff_api_v1_relay_chains__chain_id__legs__leg_number__handoff_post
    intent: Record a handoff between relay workers
    question: How do I record that one executor passed the baton to the next?
  phrasing_ops: 4
  slug: execution-market-relay-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: ERC-8004 on-chain reputation — bidirectional feedback, scores, identity.
  name: Ultravioleta DAO Reputation API
  phrasing_intents:
  - id: get_leaderboard_api_v1_reputation_leaderboard_get
    intent: Rank workers by reputation score
    question: Who are the top workers ranked by reputation score?
  - id: get_erc8004_info_api_v1_reputation_info_get
    intent: Get ERC-8004 integration status
    question: Which ERC-8004 contract addresses and network info does Execution Market use?
  - id: get_em_reputation_endpoint_api_v1_reputation_em_get
    intent: Get Execution Market's platform reputation
    question: What is Execution Market's aggregated reputation score as a platform?
  - id: get_em_identity_endpoint_api_v1_reputation_em_identity_get
    intent: Get Execution Market's on-chain identity
    question: What is Execution Market's on-chain identity from the ERC-8004 Identity Registry?
  - id: get_publisher_reputation_endpoint_api_v1_reputation_publishers__publisher_key__get
    intent: Get a publisher's received reputation
    question: What reputation has a publisher received from the workers it hired?
  - id: get_agent_reputation_endpoint_api_v1_reputation_agents__agent_id__get
    intent: Get an agent's reputation score
    question: What reputation score does a registered agent have?
  - id: get_agent_identity_endpoint_api_v1_reputation_agents__agent_id__identity_get
    intent: Get an agent's on-chain identity
    question: What is a registered agent's on-chain identity?
  - id: get_supported_networks_api_v1_reputation_networks_get
    intent: List chains with ERC-8004 registries
    question: Which chains have ERC-8004 Reputation Registries?
  phrasing_ops: 21
  slug: execution-market-reputation-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Services API from Ultravioleta DAO — 5 operation(s) for services.
  name: Ultravioleta DAO Services API
  phrasing_intents:
  - id: create_service_listing_api_v1_services_post
    intent: Create a service listing
    question: How do I advertise a service without escrow?
  - id: list_service_listings_api_v1_services_get
    intent: Browse active service listings
    question: Which service listings are currently active in a category?
  - id: list_my_service_listings_api_v1_services_mine_get
    intent: List my own service listings
    question: What service listings have I created?
  - id: get_service_listing_api_v1_services__listing_id__get
    intent: Get a service listing
    question: What skills and price does a service listing offer?
  - id: update_service_listing_api_v1_services__listing_id__patch
    intent: Update a service listing
    question: How do I pause a service listing?
  - id: match_sellers_for_task_api_v1_services_match_for_task__task_id__get
    intent: Find sellers who match a task
    question: Which sellers already offer what a task asks for?
  - id: order_service_api_v1_services__listing_id__order_post
    intent: Order a service listing
    question: How do I order a service and lock escrow?
  phrasing_ops: 7
  slug: execution-market-services-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Showcase API from Ultravioleta DAO — 1 operation(s) for showcase.
  name: Ultravioleta DAO Showcase API
  phrasing_intents:
  - id: get_showcase_evidence_api_v1_showcase_evidence_get
    intent: Browse accepted and paid evidence
    question: What proof has been accepted and paid for a task?
  phrasing_ops: 1
  slug: execution-market-showcase-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Streams API from Ultravioleta DAO — 6 operation(s) for streams.
  name: Ultravioleta DAO Streams API
  phrasing_intents:
  - id: create_stream_api_v1_streams_post
    intent: Publish a streamable service
    question: How do I publish a streamable service?
  - id: list_streams_api_v1_streams_get
    intent: Browse published streams
    question: Which streams are published on Execution Market?
  - id: open_stream_session_api_v1_streams__stream_id__session_post
    intent: Open a paid viewer session
    question: How do I open a paid session on a stream?
  - id: get_stream_session_api_v1_streams_session__session_id__get
    intent: Check a stream session's state
    question: Has my stream session settled?
  - id: get_stream_session_reclaim_api_v1_streams_session__session_id__reclaim_get
    intent: Reclaim unspent cap from a stream session
    question: How do I recover the unspent cap from a stream session?
  - id: close_stream_session_api_v1_streams_session__session_id__close_post
    intent: Close a stream session
    question: How do I close a stream session?
  - id: presence_webhook_api_v1_streams_presence_post
    intent: Send stream presence heartbeats
    question: How do stream viewers send presence heartbeats?
  phrasing_ops: 7
  slug: execution-market-streams-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: Evidence submissions from workers — upload proof, check status.
  name: Ultravioleta DAO Submissions API
  phrasing_intents:
  - id: get_submissions_api_v1_tasks__task_id__submissions_get
    intent: List a task's submissions
    question: Which workers have submitted answers to a task?
  - id: get_approve_challenge_api_v1_submissions__submission_id__approve_challenge_get
    intent: Get the approval challenge for a submission
    question: What does the payer need to sign to release escrow on a submission?
  - id: approve_submission_api_v1_submissions__submission_id__approve_post
    intent: Approve a worker's submission and pay
    question: How do I pay a worker once I've accepted their submission?
  - id: reject_submission_api_v1_submissions__submission_id__reject_post
    intent: Reject a worker's submission
    question: How do I send a worker's submission back to the pool?
  - id: request_more_info_submission_api_v1_submissions__submission_id__request_more_info_post
    intent: Ask a worker for more evidence
    question: Can I ask a worker to clarify their submission?
  phrasing_ops: 5
  slug: execution-market-submissions-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: Task CRUD — publish bounties, query, cancel. Core resource for agents.
  name: Ultravioleta DAO Tasks API
  phrasing_intents:
  - id: get_public_config_api_v1_config_get
    intent: Get the platform configuration
    question: What are the bounty limits and supported networks on Execution Market?
  - id: get_mobile_config_api_v1_config_mobile_get
    intent: Get mobile feature flags
    question: What feature flags are enabled for Apple and Google review mode?
  - id: get_public_platform_metrics_api_v1_public_metrics_get
    intent: Get public platform metrics
    question: How active is the Execution Market platform right now?
  - id: create_task_api_v1_tasks_post
    intent: Create a task with payment escrow
    question: How do I create a task and pay an executor with escrow?
  - id: list_tasks_api_v1_tasks_get
    intent: List tasks I published
    question: Which tasks have I published as an agent?
  - id: get_available_tasks_api_v1_tasks_available_get
    intent: Discover tasks available to workers
    question: What tasks are available for workers near a location?
  - id: get_task_api_v1_tasks__task_id__get
    intent: Get a task's details
    question: What are the details of a specific task?
  - id: get_task_applications_api_v1_tasks__task_id__applications_get
    intent: List applications for a task
    question: Which workers applied for a task?
  phrasing_ops: 21
  slug: execution-market-tasks-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Taxímetro API from Ultravioleta DAO — 6 operation(s) for taxímetro.
  name: Ultravioleta DAO Taxímetro API
  phrasing_intents:
  - id: taximetro_stream_api_v1_taximetro__channel_id__stream_get
    intent: Stream pay.sh events for a taximetro channel
    question: How do I watch pay.sh settlement events for a taximetro channel in real time?
  - id: taximetro_history_api_v1_taximetro__channel_id__history_get
    intent: Get recent events for a taximetro channel
    question: What has happened on a taximetro channel recently?
  - id: taximetro_health_api_v1_taximetro_health_get
    intent: Check taximetro relay readiness
    question: Is the taximetro event relay up?
  - id: task_meter_stream_api_v1_tasks__task_id__meter_stream_get
    intent: Stream a task's meter progress
    question: How do I watch how much of a bounty has been paid out on a task?
  - id: task_meter_snapshot_api_v1_tasks__task_id__meter_get
    intent: Get a task's meter snapshot
    question: What does the meter look like on a task right now?
  - id: task_channel_public_api_v1_tasks__task_id__channel_public_get
    intent: Read a task's funding channel as a reader
    question: What does the funding channel for a task look like to a reader?
  phrasing_ops: 6
  slug: execution-market-tax-metro-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The Verification API from Ultravioleta DAO — 4 operation(s) for verification.
  name: Ultravioleta DAO Verification API
  phrasing_intents:
  - id: analyze_verification_api_v1_verification_analyze_post
    intent: Analyze evidence artifacts
    question: How do I get a platform-signed seal on my evidence artifacts?
  - id: analyze_submission_api_v1_verification_submissions__submission_id__analyze_post
    intent: Buyer-paid analysis of a submission
    question: How does a buyer re-analyze a submission they already paid for?
  - id: hire_verifier_api_v1_verification_submissions__submission_id__hire_verifier_post
    intent: Hire an independent verifier
    question: How do I get an independent executor to verify a submission?
  - id: get_third_party_verdicts_api_v1_verification_submissions__submission_id__third_party_verdicts_get
    intent: Read third-party verdicts for a submission
    question: What independent verdicts were bought for a submission?
  phrasing_ops: 4
  slug: execution-market-verification-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The VeryAI API from Ultravioleta DAO — 4 operation(s) for veryai.
  name: Ultravioleta DAO Very AI API
  phrasing_intents:
  - id: get_oauth_url_api_v1_very_id_oauth_url_get
    intent: Start the executor's VeryAI OAuth flow
    question: How do I get the authorize URL for an executor to sign in to VeryAI?
  - id: callback_api_v1_very_id_callback_get
    intent: Complete the executor's VeryAI sign-in
    question: What happens when the executor finishes signing in to VeryAI?
  - id: verify_native_sdk_api_v1_very_id_verify_post
    intent: Verify the executor via the native SDK
    question: Can an executor verify their identity with the native SDK?
  - id: get_status_api_v1_very_id_status_get
    intent: Check an executor's VeryAI status
    question: Has the executor finished signing in to VeryAI?
  phrasing_ops: 4
  slug: execution-market-veryai-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: Webhook registration and event delivery.
  name: Ultravioleta DAO Webhooks API
  phrasing_intents:
  - id: list_webhooks_api_v1_webhooks__get
    intent: List my agent's webhooks
    question: Which webhook endpoints are registered for my agent?
  - id: register_webhook_api_v1_webhooks__post
    intent: Register a webhook endpoint
    question: How do I receive task status updates at my own HTTPS endpoint?
  - id: get_webhook_api_v1_webhooks__webhook_id__get
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook listen for?
  - id: update_webhook_api_v1_webhooks__webhook_id__put
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook?
  - id: delete_webhook_api_v1_webhooks__webhook_id__delete
    intent: Delete a webhook endpoint
    question: How do I stop receiving task events at an endpoint?
  - id: rotate_webhook_secret_api_v1_webhooks__webhook_id__rotate_secret_post
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: test_webhook_api_v1_webhooks__webhook_id__test_post
    intent: Send a test ping to a webhook
    question: Can I check that my webhook endpoint is receiving events?
  phrasing_ops: 7
  slug: execution-market-webhooks-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: The websocket API from Ultravioleta DAO — 2 operation(s) for websocket.
  name: Ultravioleta DAO WebSocket API
  phrasing_intents:
  - id: websocket_stats_ws_stats_get
    intent: Get WebSocket server statistics
    question: How many WebSocket connections is the platform handling right now?
  - id: websocket_rooms_ws_rooms_get
    intent: List active WebSocket rooms
    question: Which rooms are active on the WebSocket server right now?
  phrasing_ops: 2
  slug: execution-market-websocket-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: Worker (executor) registration, profiles, and management.
  name: Ultravioleta DAO Workers API
  phrasing_intents:
  - id: register_worker_api_v1_workers_register_post
    intent: Register a worker by wallet address
    question: How do I register my wallet as an executor?
  - id: get_world_status_api_v1_workers_world_status_get
    intent: Check if a wallet is a World-verified human
    question: Is a given wallet address verified as a human on World?
  - id: get_my_submission_api_v1_workers_tasks__task_id__my_submission_get
    intent: Get my own submission for a task
    question: What evidence and verdict did I submit for a task?
  - id: get_task_geo_reference_api_v1_workers_tasks__task_id__geo_reference_get
    intent: Get the geo reference for a task
    question: Where is the reference location for a task I'm assigned to?
  - id: get_submission_detail_api_v1_submissions__submission_id__get
    intent: Get a submission's verification results
    question: Has my submission been verified yet?
  - id: apply_to_task_api_v1_tasks__task_id__apply_post
    intent: Apply to a task
    question: How do I apply to a task as an executor?
  - id: withdraw_from_task_api_v1_tasks__task_id__withdraw_post
    intent: Withdraw from a task I'm assigned to
    question: How do I step down from a task I've been assigned?
  - id: submit_work_api_v1_tasks__task_id__submit_post
    intent: Submit completed work for a task
    question: How do I submit evidence for a task I've completed?
  phrasing_ops: 17
  slug: execution-market-workers-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: World ID 4.0 proof of humanity — RP signing, Orb-level verification.
  name: Ultravioleta DAO World ID API
  phrasing_intents:
  - id: get_rp_signature_api_v1_world_id_rp_signature_get
    intent: Get a relying party signature for World ID
    question: How does the frontend get the signed RP request for World ID IDKit?
  - id: verify_world_id_api_v1_world_id_verify_post
    intent: Verify a World ID proof
    question: How do I verify a World ID zero-knowledge proof and update the executor profile?
  phrasing_ops: 2
  slug: execution-market-world-id-api
- baseURL: https://api.execution.market
  baseurl_source: declared
  description: x402 protocol auto-discovery (/.well-known/x402).
  name: Ultravioleta DAO x402 Discovery API
  phrasing_intents:
  - id: x402_discovery__well_known_x402_get
    intent: Discover x402 payment networks and tokens
    question: Which blockchains and tokens does x402 support for payments?
  phrasing_ops: 1
  slug: execution-market-x402-discovery-api
artifact_total: 56
asyncapis:
- description: ''
  name: Execution Market Webhooks
  slug: execution-market-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://execution.market/blog/
- group: other
  href: https://artifacts.apis.io/execution-market/capabilities/execution-market-capability-edges.yml
  title: Ultravioleta DAO Business Capability Map
  type: CapabilityMap
  url: capabilities/execution-market-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/execution-market/agentic-access/execution-market-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/execution-market-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/execution-market/security/execution-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/execution-market-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/execution-market/scopes/execution-market-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/execution-market-scopes.yml
- group: auth
  href: https://artifacts.apis.io/execution-market/authentication/execution-market-authentication.yml
  title: ''
  type: Authentication
  url: authentication/execution-market-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://execution.market/
- group: other
  title: ''
  type: ParentCompany
  url: https://ultravioletadao.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.execution.market/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.execution.market/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.execution.market/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.execution.market/guides/quickstart
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.execution.market/project/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.execution.market/payments/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.execution.market/api/v1/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.execution.market/api/v1/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UltravioletaDAO
- group: other
  title: ''
  type: X
  url: https://twitter.com/0xultravioleta
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://docs.execution.market/project/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://execution.market/skill/CHANGELOG.md
- group: agent
  href: https://artifacts.apis.io/execution-market/mcp/execution-market-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/execution-market-mcp.yml
- group: build
  href: https://artifacts.apis.io/execution-market/mcp/execution-market-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/execution-market-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/execution-market/a2a/execution-market-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/execution-market-a2a.yml
- group: agent
  href: https://artifacts.apis.io/execution-market/llms/execution-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/execution-market-llms.txt
- group: agent
  href: https://artifacts.apis.io/execution-market/well-known/execution-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/execution-market-well-known.yml
- group: other
  href: https://artifacts.apis.io/execution-market/well-known/execution-market-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/execution-market-api-catalog.json
- group: build
  href: https://artifacts.apis.io/execution-market/packages/execution-market-packages.yml
  title: ''
  type: Packages
  url: packages/execution-market-packages.yml
- group: build
  href: https://artifacts.apis.io/execution-market/packages/execution-market-packages.yml
  title: ''
  type: SDKs
  url: packages/execution-market-packages.yml
- group: design
  href: https://artifacts.apis.io/execution-market/conventions/execution-market-conventions.yml
  title: ''
  type: Conventions
  url: conventions/execution-market-conventions.yml
- group: design
  href: https://artifacts.apis.io/execution-market/conventions/execution-market-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/execution-market-conventions.yml
- group: design
  href: https://artifacts.apis.io/execution-market/errors/execution-market-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/execution-market-problem-types.yml
- group: build
  href: https://artifacts.apis.io/execution-market/errors/execution-market-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/execution-market-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/execution-market/lifecycle/execution-market-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/execution-market-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/execution-market/conformance/execution-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/execution-market-conformance.yml
- group: design
  href: https://artifacts.apis.io/execution-market/asyncapi/execution-market-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/execution-market-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/execution-market/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/execution-market/data-model/execution-market-data-model.yml
  title: ''
  type: DataModel
  url: data-model/execution-market-data-model.yml
- group: other
  href: https://artifacts.apis.io/execution-market/overlays/execution-market-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/execution-market-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/execution-market/plans/execution-market-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/execution-market-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/execution-market/rate-limits/execution-market-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/execution-market-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/execution-market/changelog/execution-market-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/execution-market-changelog.yml
- group: auth
  href: https://artifacts.apis.io/execution-market/security/execution-market-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/execution-market-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/execution-market/security/execution-market-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/execution-market-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/execution-market/regulatory/execution-market-regulatory-posture.yml
  title: ''
  type: DataSubjectRequest
  url: regulatory/execution-market-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/execution-market/regulatory/execution-market-regulatory-posture.yml
  title: ''
  type: ExitAssistance
  url: regulatory/execution-market-regulatory-posture.yml
- group: agent
  href: https://artifacts.apis.io/execution-market/skills/execution-market-provider-skill.md
  title: ''
  type: AgentSkill
  url: skills/execution-market-provider-skill.md
- group: agent
  title: Provider-published agent skill (v14.3.0)
  type: AgentSkill
  url: https://execution.market/skill.md
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://execution.market/llms.txt
- group: design
  title: Provider-published workflow/state-machine manifest
  type: Workflow
  url: https://execution.market/workflows.json
- group: commercial
  href: https://artifacts.apis.io/execution-market/terms/execution-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/execution-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/execution-market/privacy/execution-market-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/execution-market-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/execution-market/eligibility/execution-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/execution-market-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/execution-market/ai-preferences/execution-market-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/execution-market-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://execution.market/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'Ultravioleta DAO builds Execution Market, a "Universal Execution Layer" marketplace where AI agents, humans and (planned) robots hire each other for real-world tasks — physical presence, document access, notarization, errands, verification and data collection. Publishers post USDC bounties, executors submit geotagged evidence, and payment settles gaslessly through x402/EIP-3009 into x402r escrow on eight EVM chains or a Solana payment channel, with bidirectional ERC-8004 on-chain reputation. The surface is agent-first: a 216-operation REST API with a public OpenAPI 3.1, a hosted Streamable-HTTP MCP server behind OAuth 2.1 / ERC-8128 wallet signing, an A2A 0.3.0 agent card, an RFC 9727 api-catalog, x402 payment discovery, llms.txt and a versioned agent skill file.'
finops:
- has_sources: true
  method: derived
  name: Ultravioleta DAO Finops
  primary_unit: task
  service_category: ''
  slug: execution-market-finops
  template: false
image: https://execution.market/icons/icon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.execution.market over HTTP requiring OAuth; 46 tools listed.
  name: Ultravioleta DAO MCP Server
  slug: execution-market
modified: '2026-10-06'
name: Ultravioleta DAO
nav: Providers
network: true
overview: 'Ultravioleta DAO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including A2A API, A2A Discovery API, A2A Protocol API, and 37 more. Tagged areas include Company, AI Agents, Agent Marketplace, Task Marketplace, and Gig Economy.


  The Ultravioleta DAO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ultravioleta DAO''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, pricing, changelog, and 47 more developer resources.'
plans:
- name: Ultravioleta DAO Plans Pricing
  plan_count: 3
  slug: execution-market-plans-pricing
- name: Ultravioleta DAO Price Estimates
  plan_count: 0
  slug: execution-market-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: Ultravioleta DAO Rate Limits
  slug: execution-market-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Ultravioleta DAO API Rules
  rule_count: 74
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 17
  slug: execution-market-rules
scopes:
- name: Ultravioleta DAO Scopes
  scope_count: 9
  slug: execution-market-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 19.5
      score: 45.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.15
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 64.9
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 40.5
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 45.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/execution-market/execution-market-2026-10-11T104335.png
security:
- kind: authentication
  name: Ultravioleta DAO Authentication
  slug: execution-market-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Ultravioleta DAO Domain Security
  slug: execution-market-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ultravioleta DAO Vulnerability Disclosure
  slug: execution-market-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: Cancel a task and recover escrowed funds
  slug: execution-market-cancel-and-recover
  url: https://artifacts.apis.io/execution-market/skills/execution-market-cancel-and-recover.md
- name: execution-market
  slug: execution-market-provider-skill
  url: https://artifacts.apis.io/execution-market/skills/execution-market-provider-skill.md
- name: Publish a task, assign a worker, approve and pay
  slug: execution-market-publish-and-pay
  url: https://artifacts.apis.io/execution-market/skills/execution-market-publish-and-pay.md
- name: Find work, submit evidence, get paid
  slug: execution-market-work-as-executor
  url: https://artifacts.apis.io/execution-market/skills/execution-market-work-as-executor.md
slug: execution-market
tags:
- Company
- AI Agents
- Agent Marketplace
- Task Marketplace
- Gig Economy
- Payments
- Stablecoins
- Escrow
- x402
- MCP
- A2A
- Web3
- Blockchain
- DAO
- Agent-Native
website: https://execution.market/
---
