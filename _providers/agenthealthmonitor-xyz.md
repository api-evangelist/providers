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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Agent Health Monitor Agentic Access
  operation_count: 80
  slug: agenthealthmonitor-xyz-agentic-access
  summary_line: 80 operations · 14 acting
api_count: 4
apis:
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Internal admin endpoints protected by X-Internal-Key header. Security activity logs, trust registry, and registry scan triggers.
  name: Agent Health Monitor Admin API
  phrasing_intents:
  - id: security_activity_security_activity_get
    intent: View recent security events
    question: What rate limits or suspicious patterns has Agent Health Monitor seen recently?
  - id: trust_registry_trust_registry_get
    intent: Get aggregated scan statistics
    question: What are the aggregated scan statistics for the AHM trust layer?
  - id: internal_agent_profile_internal_agent_profile__address__get
    intent: Get an agent's AHS profile context
    question: What scoring context does ahm-verify use for a given agent address?
  - id: trigger_acp_scan_acp_scan_trigger_post
    intent: Trigger the ACP nightly scan
    question: How do I kick off the ACP nightly scan manually?
  - id: acp_scan_status_acp_scan_status_get
    intent: Check if the ACP scan is running
    question: Is the ACP nightly scan currently in progress?
  - id: trigger_olas_scan_olas_scan_trigger_post
    intent: Trigger the Olas nightly scan
    question: Can I manually start the Olas nightly scan?
  - id: olas_scan_status_olas_scan_status_get
    intent: Check if the Olas scan is running
    question: Is the Olas nightly scan currently running?
  - id: trigger_arc_scan_arc_scan_trigger_post
    intent: Trigger the Arc nightly scan
    question: How do I manually trigger the Arc nightly scan?
  phrasing_ops: 14
  slug: agenthealthmonitor-xyz-admin-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Subscribe wallets to automated health monitoring with webhook alerts. Health checks run every 6 hours; alerts fire when configurable thresholds are breached.
  name: Agent Health Monitor Alerts API
  phrasing_intents:
  - id: subscribe_alerts_alerts_subscribe__address__get
    intent: Subscribe a wallet to health monitoring
    question: How do I get automated health alerts for a wallet?
  - id: configure_alerts_alerts_configure_post
    intent: Set a wallet's alert webhook and thresholds
    question: How do I tell the health monitor where to send alerts?
  - id: alert_status_alerts_status__address__get
    intent: Check a wallet's health monitoring status
    question: Is health monitoring still active for my wallet?
  - id: unsubscribe_alerts_alerts_unsubscribe__address__delete
    intent: Remove a wallet's health monitoring subscription
    question: How do I stop health monitoring for a wallet?
  phrasing_ops: 4
  slug: agenthealthmonitor-xyz-alerts-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Stripe checkout webhooks and API key management for fiat-paid access.
  name: Agent Health Monitor Billing API
  phrasing_intents:
  - id: stripe_webhook_stripe_webhook_post
    intent: Handle Stripe payment events
    question: How does the unified Stripe webhook issue API keys after checkout?
  - id: stripe_webhook_test_stripe_webhook_test_post
    intent: Simulate a checkout completion for testing
    question: Can I generate a test API key for a given email without Stripe?
  - id: retrieve_key_stripe_key__session_id__get
    intent: Retrieve an API key from a checkout session
    question: How do I get my API key after completing checkout?
  - id: checkout_success_page_checkout_success_get
    intent: Show the API key after checkout
    question: Where do I see my API key after checkout?
  - id: shield_subscribe_shield_subscribe_post
    intent: Subscribe to a Shield tier
    question: How do I buy a Shield subscription for my API key?
  - id: api_key_status_api_key_status_get
    intent: Check an API key's status and calls
    question: What tier is my API key on and how many calls remain?
  - id: partner_usage_partners__partner_id__usage_get
    intent: Get a Shield reseller partner's usage
    question: How many calls has a Shield reseller partner used?
  phrasing_ops: 7
  slug: agenthealthmonitor-xyz-billing-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Partner coupon routes — access any paid endpoint for free with a valid coupon code. Rate-limited to 5 requests per IP per minute.
  name: Agent Health Monitor Coupon Access API
  phrasing_intents:
  - id: validate_coupon_coupon_validate__code__get
    intent: Check whether a coupon code is valid
    question: Is this coupon code still valid?
  - id: coupon_risk_coupon_risk__code___address__get
    intent: Score a wallet's risk using a coupon
    question: What is the risk score of a wallet when I use my coupon?
  - id: coupon_health_coupon_health__code___address__get
    intent: Diagnose a wallet's health using a coupon
    question: Is this wallet healthy according to my coupon?
  - id: coupon_optimize_coupon_optimize__code___address__get
    intent: Get a gas optimization report using a coupon
    question: Can my coupon generate a gas optimization report for a wallet?
  - id: coupon_retry_coupon_retry__code___address__get
    intent: Retry a bot using a coupon
    question: Can I retry a bot through my coupon?
  - id: coupon_protect_coupon_protect__code___address__get
    intent: Get full protection for a wallet using a coupon
    question: How do I apply a coupon to get full protection for a wallet?
  - id: coupon_alerts_coupon_alerts__code___address__get
    intent: Subscribe a wallet to alerts using a coupon
    question: Can I subscribe a wallet to alerts through my coupon?
  - id: coupon_premium_risk_coupon_risk_premium__code___address__get
    intent: Get a premium risk score using a coupon
    question: What is the premium risk score of a wallet when I use my coupon?
  phrasing_ops: 13
  slug: agenthealthmonitor-xyz-coupon-access-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Service discovery, pricing info, ecosystem statistics, and x402/ERC-8004 well-known documents for automated agent registration.
  name: Agent Health Monitor Discovery & Info API
  phrasing_intents:
  - id: root__get
    intent: Open the marketing homepage
    question: Where is the Agent Health Monitor homepage?
  - id: headRoot
    intent: Check the homepage without the body
    question: Can I send a HEAD request to the homepage to check it exists?
  - id: app_page_app_get
    intent: Open the developer tool
    question: Where is the developer tool?
  - id: shield_page_shield_get
    intent: Open the Shield SDK landing page
    question: Where is the Shield SDK landing page?
  - id: verify_page_verify_get
    intent: Open the AHM Verify landing page
    question: Where is the AHM Verify landing page?
  - id: roadmap_roadmap_get
    intent: Open the roadmap page
    question: Where is the roadmap page?
  - id: agent_registration__well_known_agent_registration_json_get
    intent: Get the ERC-8004 agent registration document
    question: Where is the ERC-8004 agent registration document?
  - id: a2a_agent_card__well_known_agent_json_get
    intent: Get the A2A agent card
    question: Where is the A2A agent card?
  phrasing_ops: 19
  slug: agenthealthmonitor-xyz-discovery-info-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: The Health API from Agent Health Monitor — 1 operation(s) for health.
  name: Agent Health Monitor Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the service health endpoint
    question: Is the service up and responding to pings?
  phrasing_ops: 1
  slug: agenthealthmonitor-xyz-health-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Wallet health diagnosis, hygiene scans, composite Agent Health Score (AHS), and visual report cards. Core analysis endpoints from $0.50 to $2.00.
  name: Agent Health Monitor Health & Hygiene API
  phrasing_intents:
  - id: get_health_report_health__address__get
    intent: Get a Base wallet's health report
    question: How healthy is a Base wallet address according to transaction history and gas efficiency?
  - id: get_wash_report_wash__address__post
    intent: Run a hygiene scan on a Base wallet
    question: How clean is a wallet of dust and spam tokens?
  - id: get_ahs_report_ahs__address__get
    intent: Get an Agent Health Score
    question: What is the composite 0-100 Agent Health Score for a wallet?
  - id: get_routing_policy_ahs_route_policy_get
    intent: Get my routing policy
    question: What thresholds does my routing policy use?
  - id: put_routing_policy_ahs_route_policy_put
    intent: Set my routing policy
    question: How do I route wallets below a certain grade to escrow?
  - id: get_trust_route_ahs_route__address__get
    intent: Get a cached trust route for a wallet
    question: Is a wallet safe to pay based on its most recent AHS score?
  - id: get_ahs_batch_ahs_batch_post
    intent: Batch score several wallets
    question: Can I score many wallets in one call?
  - id: get_report_card_report_card__address__get
    intent: Generate a visual report card
    question: Can I get a PNG report card with ecosystem benchmarks?
  phrasing_ops: 8
  slug: agenthealthmonitor-xyz-health-hygiene-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Gas optimization reports and failed-transaction retry bot. Returns per-transaction-type savings and ready-to-sign EIP-1559 retry payloads.
  name: Agent Health Monitor Optimization API
  phrasing_intents:
  - id: get_optimization_report_optimize__address__get
    intent: Get a gas optimization report for a wallet
    question: How much gas could my wallet save with an optimization report?
  - id: retry_preview_retry_preview__address__get
    intent: Preview retryable failed transactions
    question: How many of my transactions could be retried?
  - id: get_retry_transactions_retry__address__get
    intent: Get optimized retry transactions
    question: How do I get ready-to-sign transactions for my failed txs?
  phrasing_ops: 3
  slug: agenthealthmonitor-xyz-optimization-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: The Outputs API from Agent Health Monitor — 1 operation(s) for outputs.
  name: Agent Health Monitor Outputs API
  phrasing_intents:
  - id: submit_output_v1_outputs_post
    intent: Submit an agent output for scoring
    question: How do I get an agent's output scored by the six-role panel?
  phrasing_ops: 1
  slug: agenthealthmonitor-xyz-outputs-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Autonomous protection agent that triages risk and runs the appropriate combination of health, optimization, and retry services automatically.
  name: Agent Health Monitor Protection API
  phrasing_intents:
  - id: protection_preview_agent_protect_preview__address__get
    intent: Preview a wallet's protection analysis
    question: What risk level and health score would a wallet get before I pay for the full protection report?
  - id: get_protection_report_agent_protect__address__get
    intent: Run a full wallet protection analysis
    question: How do I get a full protection report for a wallet address?
  phrasing_ops: 2
  slug: agenthealthmonitor-xyz-protection-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Risk scoring, counterparty analysis, and wallet network mapping. Fast pre-flight checks from $0.001 to deep Nansen-enriched analysis at $0.10.
  name: Agent Health Monitor Scoring & Risk API
  phrasing_intents:
  - id: get_premium_risk_score_risk_premium__address__get
    intent: Get a premium risk score with PnL and operational health
    question: How risky is a wallet when I know its PnL and operational health?
  - id: get_counterparties_counterparties__address__get
    intent: List the top counterparties a wallet interacts with
    question: Who does a wallet send or receive funds from most?
  - id: get_network_map_network_map__address__get
    intent: Map a wallet's network of linked wallets
    question: Which wallets fund, deploy or co-sign a wallet?
  - id: get_risk_score_risk__address__get
    intent: Get a quick risk score for pre-flight checks
    question: What is a wallet's risk score based on transaction failures and age?
  phrasing_ops: 4
  slug: agenthealthmonitor-xyz-scoring-risk-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: The Specs API from Agent Health Monitor — 1 operation(s) for specs.
  name: Agent Health Monitor Specs API
  phrasing_intents:
  - id: create_spec_v1_specs_post
    intent: Register a job specification
    question: How do I register a task specification for agent adjudication?
  phrasing_ops: 1
  slug: agenthealthmonitor-xyz-specs-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: Health checks and AI chat assistant.
  name: Agent Health Monitor Utility API
  phrasing_intents:
  - id: chat_chat_post
    intent: Chat about wallet analysis results
    question: Can my agent ask the AI to explain its wallet analysis?
  - id: up_up_get
    intent: Check liveness
    question: Is the service up?
  phrasing_ops: 2
  slug: agenthealthmonitor-xyz-utility-api
- baseURL: https://verify.agenthealthmonitor.xyz
  baseurl_source: declared
  description: The Verdicts API from Agent Health Monitor — 1 operation(s) for verdicts.
  name: Agent Health Monitor Verdicts API
  phrasing_intents:
  - id: get_verdict_v1_verdicts__verdict_id__get
    intent: Check a verdict's result
    question: Has my verdict finished and what did it score?
  phrasing_ops: 1
  slug: agenthealthmonitor-xyz-verdicts-api
artifact_total: 28
asyncapis:
- description: ''
  name: Agenthealthmonitor Xyz Alerts Webhooks
  slug: agenthealthmonitor-xyz-alerts-webhooks
common:
- group: other
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/capabilities/agenthealthmonitor-xyz-capability-edges.yml
  title: Agent Health Monitor Business Capability Map
  type: CapabilityMap
  url: capabilities/agenthealthmonitor-xyz-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/overlays/agenthealthmonitor-xyz-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agenthealthmonitor-xyz-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/overlays/agenthealthmonitor-xyz-verify-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agenthealthmonitor-xyz-verify-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/agentic-access/agenthealthmonitor-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agenthealthmonitor-xyz-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://agenthealthmonitor.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agenthealthmonitor.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agenthealthmonitor.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://agenthealthmonitor.xyz/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agenthealthmonitor.xyz/#getting-started
- group: start
  title: Developer app — run any endpoint pay-per-call
  type: Console
  url: https://agenthealthmonitor.xyz/app
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.agenthealthmonitor.xyz/#pricing
- group: start
  title: Buy an API key (Stripe)
  type: SignUp
  url: https://agenthealthmonitor.xyz/pay-by-card
- group: operate
  title: ''
  type: Roadmap
  url: https://agenthealthmonitor.xyz/roadmap
- group: company
  title: ''
  type: Blog
  url: https://blog.agenthealthmonitor.xyz/
- group: operate
  title: Contact / design partner programme
  type: Support
  url: https://docs.agenthealthmonitor.xyz/#design-partner
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moonshot-cyber
- group: build
  title: Agent Health Monitor API source (MIT)
  type: SourceCode
  url: https://github.com/moonshot-cyber/agent-health-monitor
- group: other
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/a2a/agenthealthmonitor-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agenthealthmonitor-xyz-a2a.yml
- group: other
  title: A2A agent card (provider-hosted, legacy path)
  type: AgentCard
  url: https://agenthealthmonitor.xyz/.well-known/agent.json
- group: agent
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/mcp/agenthealthmonitor-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agenthealthmonitor-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/well-known/agenthealthmonitor-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agenthealthmonitor-xyz-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/llms/agenthealthmonitor-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenthealthmonitor-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/packages/agenthealthmonitor-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/agenthealthmonitor-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/packages/agenthealthmonitor-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/agenthealthmonitor-xyz-packages.yml
- group: auth
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/authentication/agenthealthmonitor-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agenthealthmonitor-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/conventions/agenthealthmonitor-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agenthealthmonitor-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/errors/agenthealthmonitor-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenthealthmonitor-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/data-model/agenthealthmonitor-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agenthealthmonitor-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/rate-limits/agenthealthmonitor-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agenthealthmonitor-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/plans/agenthealthmonitor-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agenthealthmonitor-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/conformance/agenthealthmonitor-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenthealthmonitor-xyz-conformance.yml
- group: design
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/lifecycle/agenthealthmonitor-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agenthealthmonitor-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/asyncapi/agenthealthmonitor-xyz-alerts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agenthealthmonitor-xyz-alerts-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/security/agenthealthmonitor-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenthealthmonitor-xyz-domain-security.yml
- group: other
  href: https://artifacts.apis.io/agenthealthmonitor-xyz/regulatory/agenthealthmonitor-xyz-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/agenthealthmonitor-xyz-regulatory-posture.yml
created: '2026-09-19'
description: 'Digital Intensity Ltd operates Agent Health Monitor (AHM, agenthealthmonitor.xyz), trust and health verification for autonomous agents on Base L2. Fourteen pay-per-call REST endpoints score any agent wallet: quick and premium risk scores (Nansen labels), health and wash diagnostics, the 0-100 Agent Health Score with A-F grades, tiered trust routing (instant_settle / escrow / reject) for payment middleware, gas optimisation, ready-to-sign retry transactions, 30-day webhook alerts and an all-in-one protection run, priced $0.001 to $25.00 per call. Agents pay per call in USDC over x402 (HTTP 402 + PAYMENT-REQUIRED, discovery at /.well-known/x402); humans buy an X-API-Key credit pack via Stripe ($9 / $39 one-time, $99/month). Published as OpenAPI 3.1.0, open source (MIT) on GitHub, with the ahm-shield Python SDK. AHM Verify scores delivered agent output at $0.50 per verdict. AHM also serves an ERC-8004 registration file, a legacy-path A2A agent card and a public roadmap.'
finops:
- has_sources: true
  method: derived
  name: Agent Health Monitor Finops
  primary_unit: call
  service_category: ''
  slug: agenthealthmonitor-xyz-finops
  template: false
image: https://agenthealthmonitor.xyz/static/ahm-logo.png
layout: provider
mcp_servers:
- description: 'No MCP server exists for Agent Health Monitor. Searched: POST tools/list to https://agenthealthmonitor.xyz/mcp (404), /mcp/sse and /sse (404), mcp.agenthealthmonitor.xyz (does not resolve), /.well-kno'
  name: Agent Health Monitor MCP Server
  slug: agenthealthmonitor-xyz
modified: '2026-09-19'
name: Agent Health Monitor
nav: Providers
network: true
overview: 'Agent Health Monitor publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Admin API, Alerts API, Billing API, and 11 more. Tagged areas include Agents, Agent Trust, Risk Scoring, Wallet Intelligence, and Blockchain.


  The Agent Health Monitor catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Agent Health Monitor''s developer surface includes documentation, API reference, getting-started guide, developer console, pricing, signup flow, engineering blog, and 29 more developer resources.'
plans:
- name: Agent Health Monitor Plans Pricing
  plan_count: 18
  slug: agenthealthmonitor-xyz-plans-pricing
- name: Agent Health Monitor Price Estimates
  plan_count: 0
  slug: agenthealthmonitor-xyz-price-estimates
random_paper: 21
rate_limits:
- limit_count: 0
  name: Agent Health Monitor Rate Limits
  slug: agenthealthmonitor-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Agent Health Monitor API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: agenthealthmonitor-xyz-rules
score:
  band: developing
  composite: 42.1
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
    base: 44.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.09
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 41.3
    discoverability: 71.4
    operational_transparency: 16.7
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/agenthealthmonitor-xyz/agenthealthmonitor-xyz-2026-10-11T093050.png
security:
- kind: authentication
  name: Agent Health Monitor Authentication
  slug: agenthealthmonitor-xyz-authentication
  summary_line: apiKey/x402-payment/internal-key/coupon · 4 schemes
- kind: domain-security
  name: Agent Health Monitor Domain Security
  slug: agenthealthmonitor-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Diagnose, clean and optimise an agent wallet
  slug: agenthealthmonitor-xyz-diagnose-and-optimise
  url: https://artifacts.apis.io/agenthealthmonitor-xyz/skills/agenthealthmonitor-xyz-diagnose-and-optimise.md
- name: Monitor a wallet with webhook alerts
  slug: agenthealthmonitor-xyz-monitor-with-alerts
  url: https://artifacts.apis.io/agenthealthmonitor-xyz/skills/agenthealthmonitor-xyz-monitor-with-alerts.md
- name: Pre-flight trust check and payment routing
  slug: agenthealthmonitor-xyz-preflight-trust-check
  url: https://artifacts.apis.io/agenthealthmonitor-xyz/skills/agenthealthmonitor-xyz-preflight-trust-check.md
- name: Score an agent wallet (AHS, grade, report card, batch)
  slug: agenthealthmonitor-xyz-score-an-agent
  url: https://artifacts.apis.io/agenthealthmonitor-xyz/skills/agenthealthmonitor-xyz-score-an-agent.md
slug: agenthealthmonitor-xyz
tags:
- Agents
- Agent Trust
- Risk Scoring
- Wallet Intelligence
- Blockchain
- Base
- x402
- Agentic Commerce
- Monitoring
- Webhook
- Web3
- Verifiable Credentials
- Developer Tools
- Agent-Native
- A2A
website: https://agenthealthmonitor.xyz/
---
