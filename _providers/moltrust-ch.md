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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 2
  name: MolTrust Agentic Access
  operation_count: 257
  slug: moltrust-ch-agentic-access
  summary_line: 257 operations · 99 acting · 2 human-in-the-loop
api_count: 4
apis:
- description: Hosted streamable-HTTP Model Context Protocol server (serverInfo moltrust 1.28.1, protocol 2025-06-18) exposing 53 tools over the MolTrust and MoltGuard APIs - identity and credentials, MoltGuard scor
  name: MolTrust MCP Server
  slug: moltrust-mcp-server
- description: DIF Universal Resolver deployment for the did:moltrust method (and bridged did:moltrust:ext_* identifiers), returning W3C DID Documents at the standard /1.0/identifiers/{did} path. The did:moltrust me
  name: MolTrust DID Universal Resolver
  slug: moltrust-did-universal-resolver
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The A2a API from MolTrust — 2 operation(s) for a2a.
  name: MolTrust A2a API
  phrasing_intents:
  - id: a2a_trust_card_a2a_agent_card__did__get
    intent: Get an agent's trust card
    question: What does a trust card look like for an agent?
  - id: a2a_discovery_hint_a2a_head
    intent: Check whether an A2A discovery hint exists
    question: Does an A2A discovery hint exist for my agent?
  - id: getA2a
    intent: Get an A2A discovery hint
    question: Is there an A2A discovery hint for my agent?
  phrasing_ops: 3
  slug: moltrust-ch-a2a-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: 'The A2A: JSON-RPC API from MolTrust — 1 operation(s) for a2a: json-rpc.'
  name: 'MolTrust A2A: JSON-RPC API'
  phrasing_intents:
  - id: handle_requests_a2a_post
    intent: Send a message to the agent
    question: How do I send a message to the agent over A2A JSON-RPC?
  phrasing_ops: 1
  slug: moltrust-ch-a2a-json-rpc-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Aae API from MolTrust — 1 operation(s) for aae.
  name: MolTrust Aae API
  phrasing_intents:
  - id: get_agent_aae_evaluations_aae_evaluations__did__get
    intent: Read an agent's AAE verdicts
    question: Did an agent's AAE evaluator find any constraint violations?
  phrasing_ops: 1
  slug: moltrust-ch-aae-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The AAE Enforcement API from MolTrust — 5 operation(s) for aae enforcement.
  name: MolTrust AAE Enforcement API
  phrasing_intents:
  - id: aae_challenge_vc_aae_challenge_post
    intent: Issue a subject-binding challenge for an AAE
    question: How do I get a subject-binding challenge before submitting an AAE?
  - id: aae_submit_vc_aae_submit_post
    intent: Submit a signed AAE for verification and storage
    question: How do I submit an AAE as a compact JWS so it gets verified and stored?
  - id: aae_evaluate_vc_aae_evaluate_post
    intent: Evaluate a planned action against a stored AAE
    question: Can I find out whether a planned agent action is allowed under a stored AAE envelope?
  - id: enforce_check_endpoint_enforce_check_post
    intent: Check an action's constraint mode enforcement
    question: Does the runtime enforce check return a DENY when the mandate is missing?
  - id: enforce_ratify_endpoint_enforce_ratify_post
    intent: Ratify an enforcement check result
    question: How do I ratify a DENY or PENDING enforcement result?
  phrasing_ops: 5
  slug: moltrust-ch-aae-enforcement-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 1
  description: AAE permission evaluation
  name: MolTrust Aae Evaluation API
  phrasing_intents:
  - id: checkAction
    intent: Pre-check whether an action is allowed for a DID
    question: Can I check whether a given action is permitted for a DID before I take it?
  - id: getActionEvents
    intent: List action events for a DID
    question: What actions has a particular DID taken recently?
  - id: getActionStats
    intent: Get aggregate action-check statistics
    question: What are the overall action-check statistics across all DIDs?
  - id: validateCapabilities
    intent: Validate an agent's authorized capabilities
    question: How do I check whether an agent is authorized to perform certain capabilities?
  - id: evaluateAAEGet
    intent: Evaluate an agent's AAE via query parameters
    question: Can I evaluate an agent's AAE by passing parameters in the query string?
  - id: evaluateAAEPost
    intent: Evaluate an agent's AAE via the request body
    question: Can I send an agent's AAE evaluation in the request body?
  - id: getAAEInfo
    intent: Get AAE-evaluation service information
    question: What does the AAE-evaluation service report about itself?
  phrasing_ops: 7
  slug: moltrust-ch-aae-evaluation-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Admin API from MolTrust — 22 operation(s) for admin.
  name: MolTrust Admin API
  phrasing_intents:
  - id: admin_login_admin_login_post
    intent: Log in as an admin
    question: How do I log in to the admin dashboard?
  - id: admin_logout_admin_logout_post
    intent: Log out the admin
    question: How do I log out of the admin dashboard?
  - id: admin_me_admin_me_get
    intent: Get the logged-in admin
    question: Who am I logged in as as an admin?
  - id: dashboard_overview_admin_dashboard_overview_get
    intent: Get the admin dashboard overview
    question: What does the admin dashboard overview show?
  - id: dashboard_agents_admin_dashboard_agents_get
    intent: List admin agents
    question: Which agents are registered in the admin dashboard?
  - id: dashboard_activity_admin_dashboard_activity_get
    intent: View admin activity
    question: What has the admin team been doing recently?
  - id: dashboard_security_admin_dashboard_security_get
    intent: View admin security
    question: What security metrics does the admin dashboard show?
  - id: admin_usage_admin_usage_get
    intent: Get admin API usage
    question: How much API usage has the admin team had over the last 30 days?
  phrasing_ops: 22
  slug: moltrust-ch-admin-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 2
  description: Anomaly flag tracking + record
  name: MolTrust Agent Flags API
  phrasing_intents:
  - id: listFlags
    intent: List active anomaly flags
    question: Which agent flags are currently open?
  - id: recordFlag
    intent: Record a new anomaly flag
    question: How do I flag an agent for an anomaly?
  - id: getFlagTrackRecord
    intent: Get the flag track record
    question: How many flags are open versus resolved?
  - id: getFlag
    intent: Get an anomaly flag
    question: What are the details of one agent flag?
  phrasing_ops: 4
  slug: moltrust-ch-agent-flags-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 1
  description: Endorsement graph score/neighbours/stats
  name: MolTrust Agent Graph API
  phrasing_intents:
  - id: getGraphNeighbours
    intent: Get a DID's endorsement-graph neighbours
    question: Who is a given DID connected to in the endorsement graph?
  - id: getGraphScore
    intent: Compute a trust score along an endorsement path
    question: How trustworthy is a path from one DID to another?
  - id: getGraphStats
    intent: Get endorsement-graph statistics
    question: What are the overall statistics of the endorsement graph?
  phrasing_ops: 3
  slug: moltrust-ch-agent-graph-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 1
  description: Wallet risk scoring + score-free samples
  name: MolTrust Agent Scoring API
  phrasing_intents:
  - id: getAgentDetailPaid
    intent: Get a full wallet risk profile for an agent
    question: What is the full wallet risk profile of an agent address?
  - id: getAgentSample
    intent: Get a mock agent score for testing
    question: Can I get a sample agent score without authenticating?
  - id: getAgentScorePaid
    intent: Get an agent's wallet risk score with breakdown
    question: What is the wallet risk score of an agent address?
  - id: getAgentScoreFree
    intent: Get a wallet risk score (Free tier)
    question: Can I get a wallet's risk score for free without a breakdown?
  phrasing_ops: 4
  slug: moltrust-ch-agent-scoring-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Agents API from MolTrust — 4 operation(s) for agents.
  name: MolTrust Agents API
  phrasing_intents:
  - id: claim_agent_operator_agents__did__operator_post
    intent: Claim an agent as its own operator
    question: How do I make an agent its own operator so it can cap its own spend?
  - id: get_inactive_agents_agents_inactive_get
    intent: List agents inactive for a number of days
    question: Which MolTrust agents have been inactive for more than 30 days?
  - id: recent_agents_agents_recent_get
    intent: List recently created agents
    question: Which agents were created most recently?
  - id: erc8004_registration_file_agents__did__erc8004_get
    intent: Get an agent's ERC-8004 registration file
    question: Where can I download an agent's ERC-8004 Agent Card?
  phrasing_ops: 4
  slug: moltrust-ch-agents-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Anchoring API from MolTrust — 1 operation(s) for anchoring.
  name: MolTrust Anchoring API
  phrasing_intents:
  - id: anchors_batch_anchors_batch_post
    intent: Batch Merkle anchor a set of hashes
    question: How do I anchor a batch of hashes into a Merkle root?
  phrasing_ops: 1
  slug: moltrust-ch-anchoring-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 1
  description: Wallet attestation + challenge-response + hackathon
  name: MolTrust Attestation And Hackathon API
  phrasing_intents:
  - id: attestWallet
    intent: Issue a wallet attestation
    question: How do I bind a DID to a wallet with a wallet attestation?
  - id: getWalletAttestation
    intent: Look up a wallet attestation
    question: Is a particular wallet address attested?
  - id: registerHackathon
    intent: Register for the hackathon and get a key
    question: How do I get a time-limited API key for the hackathon?
  - id: getHackathonStats
    intent: Get hackathon participation stats
    question: How many people have registered for the hackathon?
  - id: getVCChallenge
    intent: Get a challenge nonce for VC binding
    question: How do I get a challenge to bind a verifiable credential holder?
  - id: registerVCKey
    intent: Register a holder public key for VC binding
    question: How do I register a public key so a verifiable credential holder can bind?
  - id: verifyVCBinding
    intent: Verify a holder signed the VC challenge
    question: How do I verify that a verifiable credential holder signed the challenge?
  phrasing_ops: 7
  slug: moltrust-ch-attestation-and-hackathon-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Attestations API from MolTrust — 1 operation(s) for attestations.
  name: MolTrust Attestations API
  phrasing_intents:
  - id: get_attestation_attestations__attestation_id__get
    intent: Resolve a behavioral trust attestation
    question: How do I resolve a behavioral trust attestation by its ID?
  phrasing_ops: 1
  slug: moltrust-ch-attestations-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Auth API from MolTrust — 5 operation(s) for auth.
  name: MolTrust Auth API
  phrasing_intents:
  - id: auth_with_moltbook_auth_moltbook_post
    intent: Log in with a Moltbook token
    question: How do I sign in to MolTrust with a Moltbook token?
  - id: github_auth_start_auth_github_get
    intent: Start GitHub login
    question: Where do I begin the GitHub login flow?
  - id: github_auth_callback_auth_github_callback_get
    intent: Complete the GitHub login callback
    question: How do I finish the GitHub login after the user approves?
  - id: signup_for_api_key_auth_signup_post
    intent: Sign up for an API key by email
    question: How do I get an API key by signing up with an email?
  - id: signup_by_signature_auth_signup_did_post
    intent: Sign up with a key possession proof
    question: Can I mint an API key by proving I hold the private key behind a DID?
  phrasing_ops: 5
  slug: moltrust-ch-auth-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The AWS Marketplace API from MolTrust — 1 operation(s) for aws marketplace.
  name: MolTrust AWS Marketplace API
  phrasing_intents:
  - id: aws_fulfillment_aws_fulfillment_post
    intent: Fulfill an AWS Marketplace order
    question: How do I fulfill an AWS Marketplace order from a fulfillment token?
  phrasing_ops: 1
  slug: moltrust-ch-aws-marketplace-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Badge API from MolTrust — 1 operation(s) for badge.
  name: MolTrust Badge API
  phrasing_intents:
  - id: get_trust_badge_badge__did__get
    intent: Get a trust badge for a DID
    question: Can I get a live SVG badge showing the trust score and grade for a DID?
  phrasing_ops: 1
  slug: moltrust-ch-badge-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The billing-admin API from MolTrust — 1 operation(s) for billing-admin.
  name: MolTrust Billing Admin API
  phrasing_intents:
  - id: list_referrals_admin_billing_referrals_get
    intent: List subscription counts and MRR by referral source
    question: How many paying customers came to us through each referral source?
  phrasing_ops: 1
  slug: moltrust-ch-billing-admin-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The billing API from MolTrust — 5 operation(s) for billing.
  name: MolTrust Billing API
  phrasing_intents:
  - id: list_plans_billing_plans_get
    intent: List billing plans
    question: What plans are available to sign up for?
  - id: create_checkout_billing_checkout_post
    intent: Start a checkout for a plan
    question: How do I send a customer to Stripe Checkout to buy a plan?
  - id: customer_portal_billing_portal_post
    intent: Open the customer portal
    question: How does a customer manage their subscription themselves?
  - id: get_subscription_billing_subscription__customer_id__get
    intent: Get a customer's subscription status
    question: Is a customer's subscription active?
  - id: stripe_webhook_billing_webhook_post
    intent: Handle Stripe billing events
    question: How does the billing system react to Stripe events?
  phrasing_ops: 5
  slug: moltrust-ch-billing-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The caep API from MolTrust — 3 operation(s) for caep.
  name: MolTrust Caep API
  phrasing_intents:
  - id: caep_pending_caep_pending__did__get
    intent: List pending CAEP events for a DID
    question: What CAEP events are still pending for my DID?
  - id: caep_acknowledge_caep_acknowledge__event_id__post
    intent: Acknowledge a CAEP event
    question: How do I acknowledge a CAEP event I received?
  - id: well_known_registry_key__well_known_registry_key_json_get
    intent: Get the registry public key
    question: Where is the public Ed25519 registry key?
  phrasing_ops: 3
  slug: moltrust-ch-caep-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Compliance API from MolTrust — 4 operation(s) for compliance.
  name: MolTrust Compliance API
  phrasing_intents:
  - id: compliance_assess_compliance_assess_post
    intent: Classify an AI system under the EU AI Act
    question: Is my AI system high, limited, minimal or prohibited risk under the EU AI Act?
  - id: compliance_declaration_compliance_declaration_post
    intent: Issue a declaration of conformity
    question: How do I issue an EU declaration of conformity for my AI system?
  - id: compliance_report_compliance_report__did__get
    intent: Get a compliance report for an AI system
    question: What is the risk tier and obligations for my AI system?
  - id: compliance_incident_compliance_incident_post
    intent: Record a serious AI incident
    question: How do I record a serious incident with my AI system?
  phrasing_ops: 4
  slug: moltrust-ch-compliance-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Contact API from MolTrust — 1 operation(s) for contact.
  name: MolTrust Contact API
  phrasing_intents:
  - id: contact_submit_contact_post
    intent: Submit a contact form
    question: How do I send a contact form submission to MolTrust?
  phrasing_ops: 1
  slug: moltrust-ch-contact-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: Generic VC issuance + verify
  name: MolTrust Credential Issuance API
  phrasing_intents:
  - id: issueCredential
    intent: Issue a verifiable credential
    question: How do I issue a verifiable credential to a holder?
  - id: verifyCredential
    intent: Verify a verifiable credential
    question: Can I check a verifiable credential and its delegation chain?
  phrasing_ops: 2
  slug: moltrust-ch-credential-issuance-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Credentials API from MolTrust — 3 operation(s) for credentials.
  name: MolTrust Credentials API
  phrasing_intents:
  - id: issue_vc_credentials_issue_post
    intent: Issue a verifiable credential
    question: How do I issue a verifiable credential to a DID?
  - id: verify_vc_credentials_verify_post
    intent: Verify a verifiable credential
    question: How do I check that a verifiable credential is valid?
  - id: verify_delegation_chain_endpoint_credentials_verify_chain_post
    intent: Verify a credential delegation chain
    question: How do I verify the full delegation chain of a credential?
  phrasing_ops: 3
  slug: moltrust-ch-credentials-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Credits API from MolTrust — 8 operation(s) for credits.
  name: MolTrust Credits API
  phrasing_intents:
  - id: credits_pricing_credits_pricing_get
    intent: Get the price of credits
    question: How many credits do I get for each USDC deposit?
  - id: credits_balance_credits_balance__did__get
    intent: Check a DID's credit balance
    question: How many credits does a DID have left?
  - id: credits_transfer_credits_transfer_post
    intent: Transfer credits between DIDs
    question: Can I send credits from one DID to another?
  - id: credits_transactions_credits_transactions__did__get
    intent: List an agent's credit transactions
    question: What credit transactions has an agent made?
  - id: credits_deposit_credits_deposit_post
    intent: Claim credits from a USDC deposit
    question: How do I claim credits after depositing USDC on Base?
  - id: credits_deposit_history_credits_deposits__did__get
    intent: Get an agent's USDC deposit history
    question: Which USDC deposits has an agent made?
  - id: credits_solvency_v0_credits_solvency__did__get
    intent: Check an agent's USDC solvency
    question: Is an agent's USDC balance on-chain solvable?
  - id: credits_deposit_info_credits_deposit_info_get
    intent: Get instructions for depositing USDC
    question: How do I deposit USDC to earn credits?
  phrasing_ops: 8
  slug: moltrust-ch-credits-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Delegation API from MolTrust — 3 operation(s) for delegation.
  name: MolTrust Delegation API
  phrasing_intents:
  - id: configure_delegation_delegation_configure_post
    intent: Configure a user agent's delegation permissions
    question: How do I let a delegated user act on my behalf?
  - id: delegation_create_delegation_create_post
    intent: Mint a delegation JWT
    question: How do I mint a UCAN delegation JWT for an agent?
  - id: delegation_verify_delegation_verify_post
    intent: Verify a UCAN delegation JWT
    question: How do I verify a UCAN delegation JWT?
  phrasing_ops: 3
  slug: moltrust-ch-delegation-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The ExtendedAgentCard API from MolTrust — 1 operation(s) for extendedagentcard.
  name: MolTrust Extended Agent Card API
  phrasing_intents:
  - id: extended_agent_card_extendedAgentCard_get
    intent: Get the agent's extended card
    question: What skills and endorsements does my agent card show?
  phrasing_ops: 1
  slug: moltrust-ch-extendedagentcard-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Health API from MolTrust — 1 operation(s) for health.
  name: MolTrust Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the MolTrust Health service up and responding?
  phrasing_ops: 1
  slug: moltrust-ch-health-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Identity API from MolTrust — 28 operation(s) for identity.
  name: MolTrust Identity API
  phrasing_intents:
  - id: register_agent_identity_register_post
    intent: Register an agent with an API key
    question: How do I register a new agent using my MolTrust API key?
  - id: register_challenge_identity_register_challenge_get
    intent: Get a proof-of-possession challenge
    question: How do I get a challenge to register an agent without an API key?
  - id: register_agent_pop_identity_register_pop_post
    intent: Register an identity with PoP
    question: Can I create an identity with zero spendable credits and no API key?
  - id: verify_agent_identity_verify__did__get
    intent: Verify an agent's DID
    question: Is a given DID actually registered and verified?
  - id: get_identity_badge_identity_badge__did__get
    intent: Get an agent's trust badge
    question: What is an agent's trust score and tier?
  - id: get_identity_badge_svg_identity_badge__did__svg_get
    intent: Get an agent's SVG trust badge
    question: Can I embed an agent's trust badge as an SVG?
  - id: resolve_did_identity_resolve__did__get
    intent: Resolve an agent's DID to its document
    question: What document is stored for a given agent DID?
  - id: get_agent_public_key_identity_key__did__get
    intent: Get an agent's public key and anchor
    question: Which public key is anchored to an agent's DID?
  phrasing_ops: 29
  slug: moltrust-ch-identity-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Interaction API from MolTrust — 1 operation(s) for interaction.
  name: MolTrust Interaction API
  phrasing_intents:
  - id: validate_signing_endpoint_interaction_validate_signing_post
    intent: Validate an interaction proof signing sequence
    question: How do I check that an interaction proof was signed correctly?
  phrasing_ops: 1
  slug: moltrust-ch-interaction-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Join API from MolTrust — 1 operation(s) for join.
  name: MolTrust Join API
  phrasing_intents:
  - id: join_redirect_join_get
    intent: Get the join redirect URL
    question: Where do I send new users to start their account?
  phrasing_ops: 1
  slug: moltrust-ch-join-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 4
  description: Polymarket/Kalshi integrity checks + feed + events
  name: MolTrust Market Integrity API
  phrasing_intents:
  - id: getMarketCheckFree
    intent: Check a Polymarket or Kalshi market for anomalies (free)
    question: Is this Polymarket or Kalshi market rigged or manipulated?
  - id: getMarketCheckPaid
    intent: Check a Polymarket or Kalshi market for anomalies (paid)
    question: Can I get a paid integrity check that includes statistical irregularities?
  - id: getMarketFeed
    intent: Get the aggregated market integrity feed
    question: Where can I see aggregated market integrity signals?
  - id: getMarketSample
    intent: Get a sample market integrity response
    question: Can I see a mock market integrity response without logging in?
  - id: getEventsFeed
    intent: Get Polymarket anomaly events
    question: What Polymarket anomalies have been detected recently?
  phrasing_ops: 5
  slug: moltrust-ch-market-integrity-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Music API from MolTrust — 5 operation(s) for music.
  name: MolTrust Music API
  phrasing_intents:
  - id: issue_music_credential_music_credential_issue_post
    intent: Issue a music credential
    question: How do I issue a VerifiedMusicCredential for a track?
  - id: get_music_credential_music_credential__credential_id__get
    intent: Get a music credential
    question: How do I look up a VerifiedMusicCredential by ID?
  - id: get_agent_music_credentials_music_credential_agent__did__get
    intent: List an agent's music credentials
    question: Which music credentials has an agent issued?
  - id: revoke_music_credential_music_credential__credential_id__revoke_post
    intent: Revoke a music credential
    question: How do I revoke a music credential?
  - id: verify_music_credential_music_verify__credential_id__get
    intent: Verify a music credential
    question: Is a music credential valid and anchored?
  phrasing_ops: 5
  slug: moltrust-ch-music-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Operators API from MolTrust — 2 operation(s) for operators.
  name: MolTrust Operators API
  phrasing_intents:
  - id: set_budget_cap_operators__operator_did__agents__agent_did__budget_cap_put
    intent: Set a budget cap for an agent
    question: How do I cap how much a delegated agent spends per month?
  - id: get_budget_cap_operators__operator_did__agents__agent_did__budget_cap_get
    intent: Get an agent's monthly budget cap
    question: What is the monthly budget cap on an agent's payments?
  - id: list_budget_caps_operators__operator_did__budget_caps_get
    intent: List budget caps for all agents
    question: Which agents under my operator have a monthly budget cap?
  phrasing_ops: 3
  slug: moltrust-ch-operators-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Output Provenance Admin API from MolTrust — 4 operation(s) for output provenance admin.
  name: MolTrust Output Provenance Admin API
  phrasing_intents:
  - id: ipr_admin_anchor_vc_ipr_admin_anchor_post
    intent: Anchor all pending IPRs
    question: How do I anchor every IPR waiting in the pending queue?
  - id: ipr_admin_retry_vc_ipr_admin_retry_post
    intent: Reset failed IPRs to pending
    question: How do I clear failed IPRs and put them back in the pending queue?
  - id: ipr_admin_reconcile_vc_ipr_admin_reconcile_post
    intent: Reconcile anchored IPRs against the chain
    question: How do I check that every anchored IPR actually exists on the chain?
  - id: ipr_admin_reanchor_vc_ipr_admin_reanchor_post
    intent: Force re-anchor a single IPR
    question: How do I force a specific IPR to be anchored again?
  phrasing_ops: 4
  slug: moltrust-ch-output-provenance-admin-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Output Provenance API from MolTrust — 7 operation(s) for output provenance.
  name: MolTrust Output Provenance API
  phrasing_intents:
  - id: ipr_submit_vc_ipr_submit_post
    intent: Submit an interaction proof record
    question: How do I submit an interaction proof record for an agent?
  - id: ipr_stats_endpoint_vc_ipr_stats_get
    intent: Get aggregate IPR statistics
    question: What is the aggregate number of interaction proof records?
  - id: ipr_by_agent_vc_ipr_agent__did__get
    intent: List an agent's interaction proof records
    question: What interaction proof records has an agent submitted?
  - id: ipr_get_vc_ipr__ipr_id__get
    intent: Get an interaction proof record
    question: How do I fetch a single interaction proof record?
  - id: ipr_status_vc_ipr__ipr_id__status_get
    intent: Check IPR consistency
    question: Is the IPR stored in the DB consistent with its anchor on the chain?
  - id: ipr_verify_vc_ipr_verify_post
    intent: Verify an interaction proof record
    question: How do I verify an IPR's signature and anchor?
  - id: ipr_outcome_vc_ipr__ipr_id__outcome_post
    intent: Submit confidence feedback on an IPR
    question: How do I give confidence feedback on an interaction proof record?
  phrasing_ops: 7
  slug: moltrust-ch-output-provenance-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Payment API from MolTrust — 1 operation(s) for payment.
  name: MolTrust Payment API
  phrasing_intents:
  - id: create_lightning_invoice_payment_lightning_invoice_post
    intent: Create a Lightning invoice
    question: How do I invoice a customer for a Bitcoin payment over Lightning?
  phrasing_ops: 1
  slug: moltrust-ch-payment-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 0
  description: Wallet-link + leaderboard + PredictionTrackCredential
  name: MolTrust Prediction Markets API
  phrasing_intents:
  - id: getPredictionIntegrity
    intent: Check a prediction market for anomalies
    question: Does this prediction market have outcome anomalies or oracle drift?
  - id: getPredictionLeaderboard
    intent: See the top prediction-track players
    question: Who are the top players on the prediction track?
  - id: linkPredictionWallet
    intent: Link an EVM wallet to a DID for attribution
    question: How do I attribute my prediction bets to my digital identity?
  - id: getPredictionWallet
    intent: Look up a wallet's DID linkage
    question: Which DID is my EVM wallet linked to?
  - id: getRadarClusters
    intent: Find prediction-market clusters
    question: Which prediction markets are controlled by a single operator?
  - id: getRadarOperators
    intent: Rank prediction-market operators
    question: Which on-chain operators run the most prediction markets?
  - id: getRadarMarketPaid
    intent: Break down a market's operator ownership
    question: Which operator controls each wallet on a prediction market?
  - id: issuePredictionVC
    intent: Issue a PredictionTrackCredential
    question: How do I get a credential for my prediction-market activity?
  phrasing_ops: 8
  slug: moltrust-ch-prediction-markets-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Reputation API from MolTrust — 3 operation(s) for reputation.
  name: MolTrust Reputation API
  phrasing_intents:
  - id: get_reputation_reputation_query__did__get
    intent: Get a DID's reputation score
    question: What is the reputation score of a DID?
  - id: rate_agent_reputation_rate_post
    intent: Rate another agent's reputation
    question: How do I rate another agent's reputation?
  - id: reputation_batch_sync_reputation_batch_sync_post
    intent: Batch sync reputation scores for many DIDs
    question: Can I sync reputation scores for up to 500 DIDs at once?
  phrasing_ops: 3
  slug: moltrust-ch-reputation-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The reseller-admin API from MolTrust — 9 operation(s) for reseller-admin.
  name: MolTrust Reseller Admin API
  phrasing_intents:
  - id: totp_status_admin_reseller_2fa_status_get
    intent: Check my 2FA status
    question: Is 2FA currently enabled on my reseller account?
  - id: totp_enroll_admin_reseller_2fa_enroll_post
    intent: Enroll in 2FA
    question: How do I turn on two-factor authentication for my reseller account?
  - id: totp_confirm_admin_reseller_2fa_confirm_post
    intent: Confirm a 2FA enrollment code
    question: How do I confirm the 2FA code I received?
  - id: elevate_admin_reseller_elevate_post
    intent: Elevate to reseller admin
    question: How do I elevate a user to reseller admin?
  - id: list_resellers_admin_reseller_list_get
    intent: List reseller accounts
    question: Which reseller accounts exist in my reseller admin?
  - id: reseller_detail_admin_reseller_tenant__payer_ref__get
    intent: Get a reseller account
    question: What are the details of a reseller account?
  - id: admin_create_reseller_admin_reseller_create_post
    intent: Create a reseller account
    question: How do I create a new reseller account?
  - id: admin_assign_agent_admin_reseller_tenant__payer_ref__agents_post
    intent: Assign an agent to a reseller
    question: How do I assign a DID agent to a reseller account?
  phrasing_ops: 9
  slug: moltrust-ch-reseller-admin-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The reseller API from MolTrust — 5 operation(s) for reseller.
  name: MolTrust Reseller API
  phrasing_intents:
  - id: reseller_login_reseller_login_post
    intent: Log in as a reseller
    question: How does a reseller sign in to the partner portal?
  - id: reseller_me_reseller_me_get
    intent: Get my reseller account details
    question: Which reseller account am I logged in as?
  - id: reseller_logout_reseller_logout_post
    intent: Log out of the reseller portal
    question: How do I log out of the reseller portal?
  - id: reseller_agents_reseller_agents_get
    intent: List my reseller agents
    question: Which agents are registered under my reseller account?
  - id: reseller_onboard_reseller_agents_post
    intent: Onboard a new agent
    question: How do I onboard a new agent using their DID?
  - id: reseller_billing_reseller_billing_get
    intent: Get my reseller billing details
    question: What are my reseller billing details?
  phrasing_ops: 6
  slug: moltrust-ch-reseller-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Resolve API from MolTrust — 1 operation(s) for resolve.
  name: MolTrust Resolve API
  phrasing_intents:
  - id: erc8004_resolve_resolve_erc8004__agent_id__get
    intent: Resolve an ERC-8004 agent ID
    question: How do I get on-chain data for an ERC-8004 agent ID on Base?
  phrasing_ops: 1
  slug: moltrust-ch-resolve-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 2
  description: Brand/Product/Reseller registration + verify
  name: MolTrust Salesguard API
  phrasing_intents:
  - id: registerBrand
    intent: Register a brand with Salesguard
    question: How do I register a brand so its products can be verified?
  - id: registerProduct
    intent: Register a product's provenance
    question: How do I register a product so its provenance can be verified?
  - id: authorizeReseller
    intent: Authorize a reseller
    question: How do I authorize a reseller to sell a brand's products?
  - id: verifyReseller
    intent: Check a reseller's authorization
    question: Is a given reseller authorized to sell a brand's products?
  - id: verifyProduct
    intent: Verify a product's provenance
    question: Is this product genuine, not counterfeit?
  phrasing_ops: 5
  slug: moltrust-ch-salesguard-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Search API from MolTrust — 1 operation(s) for search.
  name: MolTrust Search API
  phrasing_intents:
  - id: site_search_api_search_get
    intent: Search all HTML pages on the site
    question: How do I search every HTML page on the site at once?
  phrasing_ops: 1
  slug: moltrust-ch-search-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 0
  description: BuyerAgentCredential receipt + verify + issue
  name: MolTrust Shopping Vc API
  phrasing_intents:
  - id: getShoppingInfo
    intent: Get the shopping service info
    question: What does the MT Shopping service offer?
  - id: getShoppingReceipt
    intent: Get a buyer agent credential receipt
    question: How do I retrieve a receipt issued to a buyer agent?
  - id: getShoppingSchema
    intent: Get the buyer agent credential schema
    question: What does the BuyerAgentCredential schema look like?
  - id: verifyShopping
    intent: Verify a buyer agent credential
    question: How do I verify a buyer agent credential?
  - id: issueBuyerAgentVC
    intent: Issue a buyer agent credential
    question: How do I issue a BuyerAgentCredential to a buyer agent?
  phrasing_ops: 5
  slug: moltrust-ch-shopping-vc-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Sitemap.xml API from MolTrust — 1 operation(s) for sitemap.xml.
  name: MolTrust Sitemap.xml API
  phrasing_intents:
  - id: sitemap_redirect_sitemap_xml_get
    intent: Redirect crawlers to the website sitemap
    question: Why does my crawler get a 404 when it requests /sitemap.xml on api.moltrust.ch?
  phrasing_ops: 1
  slug: moltrust-ch-sitemap-xml-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Skill API from MolTrust — 5 operation(s) for skill.
  name: MolTrust Skill API
  phrasing_intents:
  - id: create_interaction_proof_endpoint_skill_interaction_proof_post
    intent: Create an interaction proof
    question: How do I anchor a skill interaction on Base L2 before endorsing it?
  - id: endorse_skill_endpoint_skill_endorse_post
    intent: Endorse a skill with a verifiable credential
    question: How do I issue a verifiable credential endorsing someone's skill?
  - id: get_trust_score_skill_trust_score__did__get
    intent: Get an agent's skill trust score
    question: What is the skill trust score for an agent?
  - id: get_endorsements_given_skill_endorsements_given__did__get
    intent: List endorsements I have given
    question: Which skills have I endorsed?
  - id: get_endorsements_skill_endorsements__did__get
    intent: List endorsements received
    question: What skills have endorsed me?
  phrasing_ops: 5
  slug: moltrust-ch-skill-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 1
  description: VerifiedSkillCredential audit + issue + verify + anchor
  name: MolTrust Skill Verification API
  phrasing_intents:
  - id: getAuditChecks
    intent: List the skill auditor's checks
    question: Which checks does the skill auditor run?
  - id: getAuditVersion
    intent: Get the auditor version
    question: Which version of the skill auditor is running?
  - id: getSkillAnchor
    intent: Look up a skill's on-chain anchor
    question: Is a skill anchored on-chain, and where?
  - id: getSkillAudit
    intent: Audit a GitHub repo for skill integrity
    question: Can I audit a GitHub repository for skill integrity?
  - id: getSkillInfo
    intent: Get skill-verification service info
    question: What does the skill-verification service report?
  - id: getSkillSchema
    intent: Get the VerifiedSkillCredential schema
    question: What does the VerifiedSkillCredential schema look like?
  - id: verifySkillByDid
    intent: Verify skill credentials issued to a DID
    question: Can I verify skill credentials issued to a specific DID?
  - id: verifySkillByHash
    intent: Verify a skill credential by hash
    question: Can I verify a skill credential using its hash?
  phrasing_ops: 9
  slug: moltrust-ch-skill-verification-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Skills API from MolTrust — 1 operation(s) for skills.
  name: MolTrust Skills API
  phrasing_intents:
  - id: list_skills_skills_get
    intent: List skills
    question: What skills are available in MolTrust?
  phrasing_ops: 1
  slug: moltrust-ch-skills-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Sports API from MolTrust — 13 operation(s) for sports.
  name: MolTrust Sports API
  phrasing_intents:
  - id: sports_health_sports_health_get
    intent: Check the sports prediction module health
    question: Is the sports prediction module up and responding?
  - id: sports_predict_commit_sports_predictions_commit_post
    intent: Commit a pre-event sports prediction
    question: How do I commit a prediction before an event starts so it gets an on-chain anchor?
  - id: sports_predict_verify_sports_predictions_verify__commitment_hash__get
    intent: Verify a sports prediction commitment
    question: Has my prediction commitment been recorded on-chain?
  - id: sports_predict_history_sports_predictions_history__did__get
    intent: Get an agent's sports prediction history
    question: What predictions has a particular agent committed, and what are their stats?
  - id: sports_predict_settle_admin_sports_predictions_settle__commitment_hash__patch
    intent: Admin-settle a sports prediction
    question: How do I manually settle a sports prediction for a polymarket or manual event?
  - id: signal_provider_register_sports_signals_register_post
    intent: Register as a verified signal provider
    question: How do I register as a verified signal provider and get a credential?
  - id: signal_provider_verify_sports_signals_verify__provider_id__get
    intent: Verify a signal provider and see their track record
    question: Is a given signal provider verified, and what is their track record?
  - id: signal_provider_leaderboard_sports_signals_leaderboard_get
    intent: Rank signal providers by accuracy
    question: Which signal providers are ranked highest by accuracy?
  phrasing_ops: 13
  slug: moltrust-ch-sports-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Stats API from MolTrust — 1 operation(s) for stats.
  name: MolTrust Stats API
  phrasing_intents:
  - id: public_stats_stats_get
    intent: Get public statistics
    question: What public statistics does MolTrust publish?
  phrasing_ops: 1
  slug: moltrust-ch-stats-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Swarm API from MolTrust — 4 operation(s) for swarm.
  name: MolTrust Swarm API
  phrasing_intents:
  - id: get_swarm_graph_swarm_graph__did__get
    intent: Get a DID's endorsement graph
    question: Who endorses a DID and who endorses them?
  - id: get_swarm_stats_swarm_stats_get
    intent: Get swarm statistics
    question: What are the global swarm statistics?
  - id: register_seed_swarm_seed_post
    intent: Register a trusted seed agent
    question: How do I register a trusted seed agent?
  - id: propagate_trust_swarm_propagate__did__get
    intent: Force a trust score recalculation
    question: How do I force a trust score recalculation for a DID?
  phrasing_ops: 4
  slug: moltrust-ch-swarm-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: On-chain sybil-cluster detection
  name: MolTrust Sybil Detection API
  phrasing_intents:
  - id: getSybilScan
    intent: Detect sybil clusters for an address
    question: Is this wallet part of a sybil cluster?
  phrasing_ops: 1
  slug: moltrust-ch-sybil-detection-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Test Harness API from MolTrust — 1 operation(s) for test harness.
  name: MolTrust Test Harness API
  phrasing_intents:
  - id: test_harness_endorse_test_harness_endorse_post
    intent: Record an endorsement via test harness
    question: How do I record a partner endorsement through the test harness?
  phrasing_ops: 1
  slug: moltrust-ch-test-harness-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 3
  description: TrustProof history + health + info
  name: MolTrust Transparency API
  phrasing_intents:
  - id: getHealth
    intent: Check that MoltGuard is up
    question: Is the MoltGuard service up and responding?
  - id: getApiInfo
    intent: Get MoltGuard capabilities and pricing
    question: Which endpoints does MoltGuard offer, and are they free or paid?
  - id: getTransparencyLatest
    intent: Get the latest TrustProof
    question: What is the most recent TrustProof published?
  - id: getTransparencyHistory
    intent: List recent TrustProofs
    question: What TrustProofs has MoltGuard published in the last few days?
  - id: verifyTransparencyHash
    intent: Check a TrustProof hash exists
    question: Has a particular TrustProof been published?
  phrasing_ops: 5
  slug: moltrust-ch-transparency-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  conformant_ops: 0
  description: TravelAgentCredential trip + verify + issue
  name: MolTrust Travel Vc API
  phrasing_intents:
  - id: getTravelInfo
    intent: Get the travel credential service info
    question: What does the MT Travel service offer?
  - id: getTravelReceipt
    intent: Get a travel credential receipt
    question: Can I look up a travel agent credential receipt by its id?
  - id: getTravelSchema
    intent: Get the travel credential schema
    question: What does the TravelAgentCredential schema look like?
  - id: getTravelTrip
    intent: Get a trip snapshot
    question: Can I see a snapshot of a trip's details?
  - id: verifyTravel
    intent: Verify a travel credential
    question: Can I verify a travel agent credential without paying?
  - id: issueTravelAgentVC
    intent: Issue a travel agent credential
    question: How do I issue a travel agent credential?
  phrasing_ops: 6
  slug: moltrust-ch-travel-vc-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Trust API from MolTrust — 1 operation(s) for trust.
  name: MolTrust Trust API
  phrasing_intents:
  - id: trust_gate_trust_gate__did__get
    intent: Allow or deny a counter-party DID
    question: Should I allow a counter-party to connect based on its DID?
  phrasing_ops: 1
  slug: moltrust-ch-trust-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Violation API from MolTrust — 4 operation(s) for violation.
  name: MolTrust Violation API
  phrasing_intents:
  - id: create_violation_record_violation_record_post
    intent: Record a protocol violation
    question: How do I record a protocol violation by an agent?
  - id: get_violation_record_violation__record_id__get
    intent: Get a violation record
    question: What type and description does a violation record have?
  - id: reverse_violation_violation__record_id__reverse_post
    intent: Reverse a violation record
    question: How do I reverse a violation record?
  - id: get_agent_violations_violation_agent__did__get
    intent: List an agent's violation records
    question: Which violations have been recorded against an agent?
  phrasing_ops: 4
  slug: moltrust-ch-violation-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Wallet API from MolTrust — 1 operation(s) for wallet.
  name: MolTrust Wallet API
  phrasing_intents:
  - id: wallet_shadow_score_wallet__address__get
    intent: Get a wallet's shadow score
    question: What is the shadow score of a wallet based on its on-chain activity?
  phrasing_ops: 1
  slug: moltrust-ch-wallet-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The Webhooks API from MolTrust — 1 operation(s) for webhooks.
  name: MolTrust Webhooks API
  phrasing_intents:
  - id: payment_webhook_webhooks_payment_post
    intent: Receive USDC payment webhooks
    question: How does MolTrust get notified when USDC comes into my wallet?
  phrasing_ops: 1
  slug: moltrust-ch-webhooks-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The .well Known API from MolTrust — 5 operation(s) for .well known.
  name: MolTrust .well Known API
  phrasing_intents:
  - id: did_web_document__well_known_did_json_get
    intent: Get the DID document
    question: Where is the DID document for my domain?
  - id: well_known_agent_json_alias__well_known_agent_json_get
    intent: Serve the agent card at the legacy path
    question: My old agent client still fetches /.well-known/agent.json, what does it get?
  - id: well_known_x402_alias__well_known_x402_get
    intent: Redirect the legacy x402 path
    question: My client fetches /.well-known/x402 without .json, what happens?
  - id: well_known_mcp_json__well_known_mcp_json_get
    intent: Get the MCP server discovery document
    question: Where is the MCP server discovery document?
  - id: well_known_agent_registration__well_known_agent_registration_json_get
    intent: Get the ERC-8004 domain verification document
    question: Where is the ERC-8004 domain verification endpoint?
  phrasing_ops: 5
  slug: moltrust-ch-well-known-api
- baseURL: https://api.moltrust.ch
  baseurl_source: declared
  description: The X402 API from MolTrust — 2 operation(s) for x402.
  name: MolTrust X402 API
  phrasing_intents:
  - id: x402_verify_x402_verify_get
    intent: Check a DID's payment readiness
    question: Is a given DID ready to pay, with a wallet and trust score?
  - id: x402_stats_x402_stats_get
    intent: Get X402 verification usage stats
    question: How many times has the X402 verify endpoint been called?
  phrasing_ops: 2
  slug: moltrust-ch-x402-api
artifact_total: 80
asyncapis:
- description: ''
  name: Moltrust Ch Event Surface
  slug: moltrust-ch-event-surface
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://moltrust.ch/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/capabilities/moltrust-ch-capability-edges.yml
  title: MolTrust Business Capability Map
  type: CapabilityMap
  url: capabilities/moltrust-ch-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/overlays/moltrust-ch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moltrust-ch-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/overlays/moltrust-ch-moltguard-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moltrust-ch-moltguard-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/moltrust-ch/agentic-access/moltrust-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moltrust-ch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moltrust-ch/security/moltrust-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moltrust-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moltrust.ch/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moltrust.ch/developers.html
- group: docs
  title: ''
  type: Documentation
  url: https://api.moltrust.ch/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.moltrust.ch/redoc
- group: start
  title: ''
  type: GettingStarted
  url: https://moltrust.ch/developers.html
- group: operate
  title: ''
  type: Support
  url: https://moltrust.ch/contact.html
- group: company
  title: ''
  type: Blog
  url: https://moltrust.ch/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoltyCel
- group: commercial
  title: ''
  type: Pricing
  url: https://moltrust.ch/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://moltrust.ch/developers.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moltrust.ch/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moltrust.ch/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.moltrust.ch/
- group: auth
  title: ''
  type: Compliance
  url: https://moltrust.ch/compliance.html
- group: other
  href: https://artifacts.apis.io/moltrust-ch/a2a/moltrust-ch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moltrust-ch-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moltrust-ch/mcp/moltrust-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moltrust-ch-mcp.yml
- group: build
  href: https://artifacts.apis.io/moltrust-ch/mcp/moltrust-ch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/moltrust-ch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/moltrust-ch/llms/moltrust-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moltrust-ch-llms.txt
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://moltrust.ch/llms.txt
- group: agent
  href: https://artifacts.apis.io/moltrust-ch/well-known/moltrust-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moltrust-ch-well-known.yml
- group: build
  href: https://artifacts.apis.io/moltrust-ch/packages/moltrust-ch-packages.yml
  title: ''
  type: Packages
  url: packages/moltrust-ch-packages.yml
- group: build
  href: https://artifacts.apis.io/moltrust-ch/packages/moltrust-ch-packages.yml
  title: ''
  type: SDKs
  url: packages/moltrust-ch-packages.yml
- group: design
  href: https://artifacts.apis.io/moltrust-ch/conventions/moltrust-ch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moltrust-ch-conventions.yml
- group: design
  href: https://artifacts.apis.io/moltrust-ch/conformance/moltrust-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moltrust-ch-conformance.yml
- group: design
  href: https://artifacts.apis.io/moltrust-ch/errors/moltrust-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moltrust-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moltrust-ch/lifecycle/moltrust-ch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moltrust-ch-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/moltrust-ch/changelog/moltrust-ch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moltrust-ch-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/moltrust-ch/plans/moltrust-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moltrust-ch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moltrust-ch/rate-limits/moltrust-ch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moltrust-ch-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/moltrust-ch/sandbox/moltrust-ch-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moltrust-ch-sandbox.yml
- group: design
  href: https://artifacts.apis.io/moltrust-ch/components/moltrust-ch-components.yml
  title: ''
  type: Components
  url: components/moltrust-ch-components.yml
- group: design
  href: https://artifacts.apis.io/moltrust-ch/data-model/moltrust-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moltrust-ch-data-model.yml
- group: agent
  href: https://artifacts.apis.io/moltrust-ch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/regulatory/moltrust-ch-regulatory-posture.yml
  title: ''
  type: DataSubjectRequest
  url: regulatory/moltrust-ch-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/regulatory/moltrust-ch-regulatory-posture.yml
  title: ''
  type: Subprocessors
  url: regulatory/moltrust-ch-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/regulatory/moltrust-ch-regulatory-posture.yml
  title: ''
  type: DataResidency
  url: regulatory/moltrust-ch-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/moltrust-ch/security/moltrust-ch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moltrust-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moltrust-ch/security/moltrust-ch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moltrust-ch-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/moltrust-ch/terms/moltrust-ch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moltrust-ch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moltrust-ch/privacy/moltrust-ch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moltrust-ch-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/moltrust-ch/ai-preferences/moltrust-ch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moltrust-ch-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://moltrust.ch/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'CryptoKRI GmbH (Zurich, CHE-115.481.407) operates MolTrust, a trust registry for autonomous AI agents: W3C DID identity (did:moltrust, did:web), W3C Verifiable Credential issuance and verification, Agent Authorization Envelopes (AAE, an IETF Internet-Draft) with UCAN delegation and stateless mandate enforcement, behavioural trust scores signed with Ed25519, EU AI Act compliance endpoints (risk classification, Annex V declarations as VCs, Article 73 incidents), ERC-8004 on-chain registration and Merkle-batched evidence anchoring on Base L2. The MoltGuard sub-API adds wallet trust scoring, sybil detection, prediction-market integrity and vertical credentials (shopping, travel, skills, music, sports, brand provenance) paid per call in USDC via x402. Published surfaces: two OpenAPI 3.1 documents, a signed A2A agent card, a hosted MCP server with 53 tools, llms.txt on both hosts, JWKS / DID documents / x402 discovery under /.well-known, npm and PyPI SDKs, and an Upptime status page.'
finops:
- has_sources: true
  method: derived
  name: MolTrust Finops
  primary_unit: active agent
  service_category: ''
  slug: moltrust-ch-finops
  template: false
image: https://moltrust.ch/img/moltrust-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.moltrust.ch over streamable HTTP requiring an API key; 53 tools listed.
  name: MolTrust MCP Server
  slug: moltrust
modified: '2026-10-06'
name: MolTrust
nav: Providers
network: true
overview: 'MolTrust publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including A2a API, A2A: JSON-RPC API, Aae API, and 60 more. Tagged areas include AI Agents, Agent Identity, Decentralized Identity, Verifiable Credentials, and Trust and Safety.


  The MolTrust catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MolTrust''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: MolTrust Plans Pricing
  plan_count: 8
  slug: moltrust-ch-plans-pricing
- name: MolTrust Price Estimates
  plan_count: 0
  slug: moltrust-ch-price-estimates
random_paper: 34
rate_limits:
- limit_count: 0
  name: MolTrust Rate Limits
  slug: moltrust-ch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: MolTrust API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 12
  slug: moltrust-ch-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.5
  coverage:
    artifact_dirs: 43
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 55.9
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 47.6
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 23.3
      derived: 0
      marker_coverage: 100.0
      total: 61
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
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moltrust-ch/moltrust-ch-2026-10-11T111216.png
security:
- kind: authentication
  name: MolTrust Authentication
  slug: moltrust-ch-authentication
  summary_line: apiKey/http-bearer (declared, not live)/x402-payment/admin-key (undeclared) · 6 schemes
- kind: domain-security
  name: MolTrust Domain Security
  slug: moltrust-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MolTrust Vulnerability Disclosure
  slug: moltrust-ch-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 6
skills:
- name: Configure an AAE mandate and enforce an action against it
  slug: moltrust-ch-configure-a-mandate-and-enforce-an-action
  url: https://artifacts.apis.io/moltrust-ch/skills/moltrust-ch-configure-a-mandate-and-enforce-an-action.md
- name: 'EU AI Act: classify a system, issue an Annex V declaration, record an incident'
  slug: moltrust-ch-eu-ai-act-classify-declare-and-report
  url: https://artifacts.apis.io/moltrust-ch/skills/moltrust-ch-eu-ai-act-classify-declare-and-report.md
- name: Issue and verify a W3C Verifiable Credential
  slug: moltrust-ch-issue-and-verify-a-verifiable-credential
  url: https://artifacts.apis.io/moltrust-ch/skills/moltrust-ch-issue-and-verify-a-verifiable-credential.md
- name: Pay-per-call wallet trust check with x402
  slug: moltrust-ch-pay-per-call-wallet-trust-check-with-x402
  url: https://artifacts.apis.io/moltrust-ch/skills/moltrust-ch-pay-per-call-wallet-trust-check-with-x402.md
- name: Poll CAEP trust-change events and verify signed scores
  slug: moltrust-ch-poll-caep-events-and-verify-signed-scores
  url: https://artifacts.apis.io/moltrust-ch/skills/moltrust-ch-poll-caep-events-and-verify-signed-scores.md
- name: Register an agent and read its trust score
  slug: moltrust-ch-register-an-agent-and-read-its-trust-score
  url: https://artifacts.apis.io/moltrust-ch/skills/moltrust-ch-register-an-agent-and-read-its-trust-score.md
slug: moltrust-ch
tags:
- AI Agents
- Agent Identity
- Decentralized Identity
- Verifiable Credentials
- Trust and Safety
- Agent Authorization
- Compliance
- Blockchain
- A2A
- MCP
- x402
- Agent-Native
website: https://moltrust.ch/
---
