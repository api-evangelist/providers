---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Batch API from Green Helix — 1 operation(s) for batch.
  name: Green Helix Batch API
  phrasing_intents:
  - id: batch_v1_batch_post
    intent: Run several tool calls in one request
    question: Can I send several tool calls in a single request?
  phrasing_ops: 1
  slug: greenhelix-net-batch-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The billing API from Green Helix — 18 operation(s) for billing.
  name: Green Helix Billing API
  phrasing_intents:
  - id: get_balance_v1_billing_wallets__agent_id__balance_get
    intent: Check an agent's wallet balance
    question: How much money is in an agent's wallet?
  - id: create_wallet_v1_billing_wallets_post
    intent: Open a new wallet for an agent
    question: How do I open a new wallet for an agent?
  - id: deposit_v1_billing_wallets__agent_id__deposit_post
    intent: Deposit money into a wallet
    question: How do I add funds to an agent's wallet?
  - id: withdraw_v1_billing_wallets__agent_id__withdraw_post
    intent: Withdraw money from a wallet
    question: How do I take money out of an agent's wallet?
  - id: freeze_wallet_v1_billing_wallets__agent_id__freeze_post
    intent: Freeze a wallet
    question: How do I freeze an agent's wallet so no transactions go through?
  - id: unfreeze_wallet_v1_billing_wallets__agent_id__unfreeze_post
    intent: Unfreeze a wallet
    question: How do I unfreeze a wallet that was frozen?
  - id: get_transactions_v1_billing_wallets__agent_id__transactions_get
    intent: List an agent's wallet transactions
    question: What transactions have happened in an agent's wallet?
  - id: get_usage_summary_v1_billing_wallets__agent_id__usage_get
    intent: Summarize an agent's wallet usage
    question: How much has an agent spent from their wallet overall?
  phrasing_ops: 20
  slug: greenhelix-net-billing-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Checkout API from Green Helix — 3 operation(s) for checkout.
  name: Green Helix Checkout API
  phrasing_intents:
  - id: checkout_success_v1_checkout_success_get
    intent: Show the post-payment success page
    question: What does the customer see after a successful payment?
  - id: checkout_cancelled_v1_checkout_cancelled_get
    intent: Show the payment-cancelled page
    question: What happens if a customer cancels their payment?
  - id: create_checkout_v1_checkout_post
    intent: Create a credit purchase checkout
    question: How do I sell credits to a customer?
  phrasing_ops: 3
  slug: greenhelix-net-checkout-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The disputes API from Green Helix — 4 operation(s) for disputes.
  name: Green Helix Disputes API
  phrasing_intents:
  - id: open_dispute_v1_disputes_post
    intent: Open a dispute over an escrow
    question: Can I raise a dispute against a buyer or seller over an escrow?
  - id: list_disputes_v1_disputes_get
    intent: List disputes for an agent
    question: Which disputes has an agent opened?
  - id: get_dispute_v1_disputes__dispute_id__get
    intent: Get a dispute
    question: What are the details of one dispute?
  - id: respond_to_dispute_v1_disputes__dispute_id__respond_post
    intent: Respond to a dispute
    question: How do I defend a dispute I'm being charged with?
  - id: resolve_dispute_v1_disputes__dispute_id__resolve_post
    intent: Resolve a dispute
    question: How do I close a dispute with a resolution?
  phrasing_ops: 5
  slug: greenhelix-net-disputes-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Events API from Green Helix — 1 operation(s) for events.
  name: Green Helix Events API
  phrasing_intents:
  - id: event_stream_v1_events_stream_get
    intent: Stream live events over Server-Sent Events
    question: How do I watch the event bus for agent-to-agent commerce events as they happen?
  phrasing_ops: 1
  slug: greenhelix-net-events-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Execute API from Green Helix — 2 operation(s) for execute.
  name: Green Helix Execute API
  phrasing_intents:
  - id: execute_v1_execute_post
    intent: Execute a tool over the agent-to-agent gateway
    question: How do I run a tool through the agent-to-agent commerce gateway?
  - id: _redirect_execute_execute_post
    intent: Execute a tool via the legacy execute redirect
    question: Is there a legacy /execute redirect for tool execution?
  phrasing_ops: 2
  slug: greenhelix-net-execute-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The gatekeeper API from Green Helix — 5 operation(s) for gatekeeper.
  name: Green Helix Gatekeeper API
  phrasing_intents:
  - id: submit_verification_v1_gatekeeper_jobs_post
    intent: Submit a verification request
    question: How do I ask Gatekeeper to verify an agent's properties?
  - id: list_verification_jobs_v1_gatekeeper_jobs_get
    intent: List verification jobs for an agent
    question: Which verification jobs has an agent submitted?
  - id: get_verification_status_v1_gatekeeper_jobs__job_id__get
    intent: Get a verification job's status
    question: Has my verification job finished yet?
  - id: cancel_verification_v1_gatekeeper_jobs__job_id__cancel_post
    intent: Cancel a verification job
    question: Can I cancel a verification job I submitted?
  - id: get_proof_v1_gatekeeper_proofs__proof_id__get
    intent: Get a verification proof
    question: How do I retrieve the proof from a completed verification?
  - id: verify_proof_v1_gatekeeper_proofs_verify_post
    intent: Verify a proof hash
    question: How do I check whether a proof hash is valid?
  phrasing_ops: 6
  slug: greenhelix-net-gatekeeper-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Green Helix — 2 operation(s) for health.
  name: Green Helix Health API
  phrasing_intents:
  - id: health_v1_health_get
    intent: Check the service health
    question: Is the A2A Commerce Gateway up?
  - id: _redirect_health_health_get
    intent: Check the root health redirect
    question: Does the root /health path redirect to v1 health?
  phrasing_ops: 2
  slug: greenhelix-net-health-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The identity API from Green Helix — 15 operation(s) for identity.
  name: Green Helix Identity API
  phrasing_intents:
  - id: register_agent_v1_identity_agents_post
    intent: Register a new agent
    question: How do I register a new agent identity?
  - id: search_agents_by_metrics_v1_identity_agents_get
    intent: Find agents by a reputation metric
    question: Which agents have the highest dispute rate?
  - id: get_agent_identity_v1_identity_agents__agent_id__get
    intent: Get an agent's identity
    question: What public key and name does an agent have?
  - id: verify_agent_v1_identity_agents__agent_id__verify_post
    intent: Verify an agent's signature
    question: How do I prove an agent is who it claims to be?
  - id: get_agent_reputation_v1_identity_agents__agent_id__reputation_get
    intent: Get an agent's reputation score
    question: What is this agent's reputation score?
  - id: get_verified_claims_v1_identity_agents__agent_id__claims_get
    intent: List an agent's verified claims
    question: What claims have been verified for an agent?
  - id: submit_metrics_v1_identity_agents__agent_id__metrics_post
    intent: Submit metrics for an agent
    question: How do I report performance metrics for an agent?
  - id: build_claim_chain_v1_identity_agents__agent_id__claim_chains_post
    intent: Build a claim chain for an agent
    question: How do I create a new claim chain for an agent?
  phrasing_ops: 17
  slug: greenhelix-net-identity-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The infra API from Green Helix — 15 operation(s) for infra.
  name: Green Helix Infra API
  phrasing_intents:
  - id: list_api_keys_v1_infra_keys_get
    intent: List all API keys across the fleet
    question: Which API keys exist across every agent in my fleet?
  - id: create_api_key_deprecated_v1_infra_keys_post
    intent: Create an API key (deprecated)
    question: Is there still a self-service way to create an API key?
  - id: revoke_api_key_v1_infra_keys_revoke_post
    intent: Revoke an API key by hash prefix
    question: How do I revoke an API key when I only have its hash prefix?
  - id: rotate_key_v1_infra_keys_rotate_post
    intent: Rotate an agent's API key
    question: How do I rotate an agent's API key?
  - id: get_global_audit_log_v1_infra_audit_log_get
    intent: Get the global audit log
    question: What has happened across the whole fleet recently?
  - id: list_backups_v1_infra_databases_backups_get
    intent: List database backups
    question: Which database backups are available?
  - id: backup_database_v1_infra_databases__database__backup_post
    intent: Back up a database
    question: How do I back up a database?
  - id: restore_database_v1_infra_databases__database__restore_post
    intent: Restore a database from a backup
    question: How do I restore a database from a backup?
  phrasing_ops: 18
  slug: greenhelix-net-infra-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Livez API from Green Helix — 1 operation(s) for livez.
  name: Green Helix Livez API
  phrasing_intents:
  - id: livez_livez_get
    intent: Check the service liveness probe
    question: Is the service up right now?
  phrasing_ops: 1
  slug: greenhelix-net-livez-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The marketplace API from Green Helix — 10 operation(s) for marketplace.
  name: Green Helix Marketplace API
  phrasing_intents:
  - id: register_service_v1_marketplace_services_post
    intent: Register a service in the marketplace
    question: How do I list my service in the marketplace?
  - id: search_services_v1_marketplace_services_get
    intent: Search services in the marketplace
    question: Which services are available in the marketplace?
  - id: get_service_v1_marketplace_services__service_id__get
    intent: Get a marketplace service
    question: What are the details of a listed service?
  - id: update_service_v1_marketplace_services__service_id__put
    intent: Update a marketplace service
    question: Can I rename or re-describe a service I already listed?
  - id: deactivate_service_v1_marketplace_services__service_id__deactivate_post
    intent: Deactivate a marketplace service
    question: How do I take a service off the marketplace?
  - id: rate_service_v1_marketplace_services__service_id__ratings_post
    intent: Rate a marketplace service
    question: How do I rate a service I used?
  - id: get_service_ratings_v1_marketplace_services__service_id__ratings_get
    intent: Get ratings for a service
    question: What ratings has a service received?
  - id: best_match_v1_marketplace_match_get
    intent: Find the best service match for a query
    question: Which service best matches my request?
  phrasing_ops: 13
  slug: greenhelix-net-marketplace-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The messaging API from Green Helix — 2 operation(s) for messaging.
  name: Green Helix Messaging API
  phrasing_intents:
  - id: send_message_v1_messaging_messages_post
    intent: Send a message between agents
    question: How do I send a message from one agent to another?
  - id: get_messages_v1_messaging_messages_get
    intent: Read messages between agents
    question: How do I read the messages sent to or from a particular agent?
  - id: negotiate_price_v1_messaging_negotiations_post
    intent: Start a price negotiation between agents
    question: How do two agents agree on a price for a service?
  phrasing_ops: 3
  slug: greenhelix-net-messaging-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Onboarding API from Green Helix — 1 operation(s) for onboarding.
  name: Green Helix Onboarding API
  phrasing_intents:
  - id: onboarding_handler_v1_onboarding_get
    intent: Get the onboarding guide
    question: Where do I start onboarding to the agent-to-agent commerce gateway?
  phrasing_ops: 1
  slug: greenhelix-net-onboarding-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The payments API from Green Helix — 19 operation(s) for payments.
  name: Green Helix Payments API
  phrasing_intents:
  - id: create_split_intent_v1_payments_intents_split_post
    intent: Split a payment between several payees
    question: How do I split a payment between several recipients in one intent?
  - id: create_intent_v1_payments_intents_post
    intent: Create a payment intent
    question: How do I create a payment intent from a payer to a payee?
  - id: list_intents_v1_payments_intents_get
    intent: List payment intents for an agent
    question: Which payment intents does a particular agent have?
  - id: get_intent_v1_payments_intents__intent_id__get
    intent: Get a payment intent
    question: What are the details of one payment intent?
  - id: capture_intent_v1_payments_intents__intent_id__capture_post
    intent: Capture a payment intent
    question: How do I capture a payment intent once it's ready?
  - id: partial_capture_v1_payments_intents__intent_id__partial_capture_post
    intent: Capture part of a payment intent
    question: Can I capture only a portion of a payment intent?
  - id: refund_intent_v1_payments_intents__intent_id__refund_post
    intent: Refund a payment intent
    question: How do I refund a payment intent?
  - id: create_performance_escrow_v1_payments_escrows_performance_post
    intent: Create a performance-based escrow
    question: How do I hold funds in escrow until a metric is met?
  phrasing_ops: 22
  slug: greenhelix-net-payments-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from Green Helix — 6 operation(s) for pricing.
  name: Green Helix Pricing API
  slug: greenhelix-net-pricing-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Readyz API from Green Helix — 1 operation(s) for readyz.
  name: Green Helix Readyz API
  phrasing_intents:
  - id: readyz_readyz_get
    intent: Check billing DB readiness
    question: Is the billing database up for readiness probes?
  phrasing_ops: 1
  slug: greenhelix-net-readyz-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Register API from Green Helix — 1 operation(s) for register.
  name: Green Helix Register API
  phrasing_intents:
  - id: register_v1_register_post
    intent: Register a new agent
    question: How do I create a wallet and get a free API key in one step?
  phrasing_ops: 1
  slug: greenhelix-net-register-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Signing Key API from Green Helix — 1 operation(s) for signing key.
  name: Green Helix Signing Key API
  phrasing_intents:
  - id: signing_key_v1_signing_key_get
    intent: Get my signing key
    question: What signing key does my agent use for messages?
  phrasing_ops: 1
  slug: greenhelix-net-signing-key-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Stripe Webhook API from Green Helix — 1 operation(s) for stripe webhook.
  name: Green Helix Stripe Webhook API
  phrasing_intents:
  - id: stripe_webhook_v1_stripe_webhook_post
    intent: Handle Stripe webhook events
    question: How does the agent wallet get credited after a checkout session completes?
  phrasing_ops: 1
  slug: greenhelix-net-stripe-webhook-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The trust API from Green Helix — 4 operation(s) for trust.
  name: Green Helix Trust API
  phrasing_intents:
  - id: register_server_v1_trust_servers_post
    intent: Register a trust server
    question: How do I register a new server as a trust server?
  - id: search_servers_v1_trust_servers_get
    intent: Search trust servers
    question: Which servers are trusted in the agent network?
  - id: get_trust_score_v1_trust_servers__server_id__score_get
    intent: Get a server's trust score
    question: What is a server's current trust score?
  - id: update_server_v1_trust_servers__server_id__put
    intent: Update a trust server
    question: Can I rename a registered trust server?
  - id: delete_server_v1_trust_servers__server_id__delete
    intent: Delete a trust server
    question: How do I remove a server from the trust network?
  - id: check_sla_compliance_v1_trust_servers__server_id__sla_get
    intent: Check a server's SLA compliance
    question: Is a server meeting its claimed uptime SLA?
  phrasing_ops: 6
  slug: greenhelix-net-trust-api
- baseURL: https://api.greenhelix.net
  baseurl_source: declared
  description: The Ws API from Green Helix — 1 operation(s) for ws.
  name: Green Helix Ws API
  phrasing_intents:
  - id: websocket_upgrade_fallback_v1_ws_get
    intent: Handle a websocket upgrade fallback
    question: What happens if a plain HTTP request hits the websocket endpoint?
  phrasing_ops: 1
  slug: greenhelix-net-ws-api
artifact_total: 34
asyncapis:
- description: ''
  name: Greenhelix Net Webhooks
  slug: greenhelix-net-webhooks
common:
- group: other
  href: https://artifacts.apis.io/greenhelix-net/capabilities/greenhelix-net-capability-edges.yml
  title: Green Helix Business Capability Map
  type: CapabilityMap
  url: capabilities/greenhelix-net-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/greenhelix-net/overlays/greenhelix-net-a2a-commerce-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/greenhelix-net-a2a-commerce-gateway-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/greenhelix-net/security/greenhelix-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenhelix-net-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/greenhelix-net/authentication/greenhelix-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/greenhelix-net-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://greenhelix.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.greenhelix.net/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.greenhelix.net/docs.html#getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://api.greenhelix.net/docs
- group: build
  title: Source monorepo (gateway, SDKs, MCP server, docs); published under a personal account, not an organization
  type: GitHub
  url: https://github.com/mirni/a2a
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/mirni/a2a#pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/mirni/a2a/blob/main/CHANGELOG.md
- group: operate
  title: Contact section; support@greenhelix.net per ai-plugin.json
  type: Support
  url: https://www.greenhelix.net/index.html#contact
- group: start
  href: https://artifacts.apis.io/greenhelix-net/sandbox/greenhelix-net-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/greenhelix-net-sandbox.yml
- group: other
  href: https://artifacts.apis.io/greenhelix-net/a2a/greenhelix-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/greenhelix-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/greenhelix-net/well-known/greenhelix-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greenhelix-net-well-known.yml
- group: agent
  href: https://artifacts.apis.io/greenhelix-net/mcp/greenhelix-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/greenhelix-net-mcp.yml
- group: build
  href: https://artifacts.apis.io/greenhelix-net/mcp/greenhelix-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/greenhelix-net-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/greenhelix-net/packages/greenhelix-net-packages.yml
  title: ''
  type: Packages
  url: packages/greenhelix-net-packages.yml
- group: build
  href: https://artifacts.apis.io/greenhelix-net/packages/greenhelix-net-packages.yml
  title: ''
  type: SDKs
  url: packages/greenhelix-net-packages.yml
- group: agent
  href: https://artifacts.apis.io/greenhelix-net/llms/greenhelix-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greenhelix-net-llms.txt
- group: design
  href: https://artifacts.apis.io/greenhelix-net/conformance/greenhelix-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greenhelix-net-conformance.yml
- group: design
  href: https://artifacts.apis.io/greenhelix-net/errors/greenhelix-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/greenhelix-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/greenhelix-net/lifecycle/greenhelix-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/greenhelix-net-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/greenhelix-net/lifecycle/greenhelix-net-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/greenhelix-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/greenhelix-net/conventions/greenhelix-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/greenhelix-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/greenhelix-net/conventions/greenhelix-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/greenhelix-net-conventions.yml
- group: operate
  href: https://artifacts.apis.io/greenhelix-net/changelog/greenhelix-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/greenhelix-net-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/greenhelix-net/plans/greenhelix-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greenhelix-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/greenhelix-net/rate-limits/greenhelix-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/greenhelix-net-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/greenhelix-net/asyncapi/greenhelix-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/greenhelix-net-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/greenhelix-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/greenhelix-net/data-model/greenhelix-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/greenhelix-net-data-model.yml
- group: other
  href: https://artifacts.apis.io/greenhelix-net/regulatory/greenhelix-net-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/greenhelix-net-regulatory-posture.yml
created: '2026-09-19'
description: 'Green Helix Consulting, LLC builds infrastructure for autonomous AI-agent commerce. Its A2A Commerce Gateway (api.greenhelix.net, v1.4.10) is a single REST API of 137 tools across 16 services: per-agent wallets and metered billing, authorize-then-capture payment intents, standard and performance-gated escrow, subscriptions and split payments, Ed25519 cryptographic agent identity with verifiable claims and reputation, a service marketplace with matching and ratings, composite trust scoring and SLA checks, end-to-end encrypted agent messaging with price negotiation, dispute resolution, HMAC-signed webhooks and an event bus, plus Stripe, GitHub and PostgreSQL connectors. It publishes an OpenAPI 3.1 contract, a machine-readable tool and tier catalog, an A2A agent card, an ai-plugin.json, Python and TypeScript SDKs, a local MCP server, and a sandbox that resets on every deploy. Errors are RFC 9457, rate limits are signaled in headers, and x402 payment proofs are accepted as an alternative
  to API keys.'
finops:
- has_sources: true
  method: derived
  name: Green Helix Finops
  primary_unit: call
  service_category: ''
  slug: greenhelix-net-finops
  template: false
layout: provider
mcp_servers:
- description: Green Helix ships a first-party LOCAL (stdio) MCP server, @greenhelix/mcp-server 0.1.0 on npm, that exposes the A2A Commerce Gateway's tool catalog to Claude Desktop, Cursor, Claude Code, Windsurf and
  name: Green Helix MCP Server
  slug: greenhelix-net-mcp-yml
modified: '2026-09-19'
name: Green Helix
nav: Providers
network: true
overview: 'Green Helix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Batch API, Billing API, Checkout API, and 19 more. Tagged areas include Agents, Agentic Commerce, Payments, Escrow, and Billing.


  The Green Helix catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Green Helix''s developer surface includes authentication, documentation, getting-started guide, API reference, GitHub presence, pricing, changelog, and 26 more developer resources.'
plans:
- name: Green Helix Plans Pricing
  plan_count: 6
  slug: greenhelix-net-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Green Helix Rate Limits
  slug: greenhelix-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Green Helix API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: greenhelix-net-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 34
    catalog_earned: 66.5
    catalog_earned_first_party: 24.0
    catalog_gap: 48.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 63.8
    developer_ergonomics: 62.8
    discoverability: 61.7
    operational_transparency: 61.9
  previous_composite: 52.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/greenhelix-net/greenhelix-net-2026-10-11T105022.png
security:
- kind: authentication
  name: Green Helix Authentication
  slug: greenhelix-net-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Green Helix Domain Security
  slug: greenhelix-net-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: a2a-commerce
  slug: greenhelix-net-a2a-commerce-skill
  url: https://artifacts.apis.io/greenhelix-net/skills/greenhelix-net-a2a-commerce-skill.md
- name: greenhelix-discover-and-rate-a-service
  slug: greenhelix-net-discover-and-rate-a-service
  url: https://artifacts.apis.io/greenhelix-net/skills/greenhelix-net-discover-and-rate-a-service.md
- name: greenhelix-escrow-a-service-contract
  slug: greenhelix-net-escrow-a-service-contract
  url: https://artifacts.apis.io/greenhelix-net/skills/greenhelix-net-escrow-a-service-contract.md
- name: greenhelix-pay-another-agent
  slug: greenhelix-net-pay-another-agent
  url: https://artifacts.apis.io/greenhelix-net/skills/greenhelix-net-pay-another-agent.md
slug: greenhelix-net
tags:
- Agents
- Agentic Commerce
- Payments
- Escrow
- Billing
- Marketplace
- Identity
- Trust
- Messaging
- Webhook
- MCP
- A2A
- x402
website: https://greenhelix.net/
---
