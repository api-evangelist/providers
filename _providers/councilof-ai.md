---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://councilof.ai/mcp (Streamable HTTP, protocol 2025-06-18, serverInfo csoai-gspc-mcp 1.4.2) with a stdio twin on npm (csoai-gspc-mcp 0.2.2, "npx -y csoai-g
  name: Council of AI GSPC MCP Server
  slug: council-of-ai-gspc-mcp-server
- description: 'Agent2Agent v1.0 surface: an agent card served from https://councilof.ai/.well-known/agent-card.json (application/a2a+json, version 1.1.0, supportedInterfaces[0] JSONRPC 1.0 at https://councilof.ai/ap'
  name: Council of AI Measurement Agent (A2A)
  slug: council-of-ai-measurement-agent-a2a
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The A2a API from Council of AI — 1 operation(s) for a2a.
  name: Council of AI A2a API
  phrasing_intents:
  - id: get__api_a2a
    intent: Read the A2A JSON-RPC binding
    question: Where is the A2A v1.0 JSON-RPC endpoint that my agent-card points at?
  - id: post__api_a2a
    intent: Send an A2A JSON-RPC request
    question: How do I send a JSON-RPC request to the A2A v1.0 binding?
  phrasing_ops: 2
  slug: councilof-ai-a2a-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Action Jobs API from Council of AI — 1 operation(s) for action jobs.
  name: Council of AI Action Jobs API
  phrasing_intents:
  - id: get__api_action-jobs
    intent: Read the action-intent ledger contract
    question: What does the bounded action-intent ledger contract say?
  - id: patch__api_action-jobs
    intent: Update an action-intent ledger entry
    question: Can I edit an existing action-intent ledger entry?
  - id: post__api_action-jobs
    intent: Stage an action-intent ledger entry
    question: How do I stage a new action intent on the ledger?
  phrasing_ops: 3
  slug: councilof-ai-action-jobs-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Agentic Fix API from Council of AI — 1 operation(s) for agentic fix.
  name: Council of AI Agentic Fix API
  phrasing_intents:
  - id: get__api_agentic-fix
    intent: Read the agentic fix endpoint
    question: What does the agentic fix endpoint return?
  - id: post__api_agentic-fix
    intent: Submit a fix request to the agentic fix endpoint
    question: How do I submit a fix request to the agentic fix endpoint?
  phrasing_ops: 2
  slug: councilof-ai-agentic-fix-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Article50 API from Council of AI — 1 operation(s) for article50.
  name: Council of AI Article50 API
  phrasing_intents:
  - id: get__api_article50
    intent: Verify an Article 50 passport signature
    question: How do I check whether an Article 50 passport signature is still valid?
  - id: post__api_article50
    intent: Issue an Article 50 passport
    question: How do I get a free Article 50 passport with a signed passport?
  phrasing_ops: 2
  slug: councilof-ai-article50-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: sells assembly of already-public evidence
  name: Council of AI Assembly API
  phrasing_intents:
  - id: x402_art50_marking_evidence
    intent: Check whether a generative output is Art 50 marked
    question: Is this generative output marked under EU AI Act Article 50?
  - id: x402_evidence_bundle
    intent: Get an OSCAL evidence bundle for an obligation
    question: How do I get an OSCAL evidence bundle for an EU AI Act Article 50 obligation?
  - id: x402_feeds_provider_diff
    intent: Get signed diffs of tracked model providers
    question: What changes did the daily watcher record for a tracked model provider?
  - id: x402_pop_a2a
    intent: Get the A2A agent registry population
    question: How many agents are in the public A2A registry?
  - id: x402_pop_claim_watch
    intent: Get published claim-maintenance registries
    question: Which vendors publish public claims about their models?
  - id: x402_pop_corrections
    intent: Get the corrections ledger history
    question: What corrections have been recorded in the estate's ledger?
  - id: x402_pop_layer0
    intent: Get Layer-0 machine-surface ceremony results
    question: What did the Layer-0 machine-surface ceremony measure?
  - id: x402_pop_mcp_registry
    intent: Get MCP registry listings
    question: Which MCP servers does the estate publish in the official registry?
  phrasing_ops: 17
  slug: councilof-ai-assembly-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Assess API from Council of AI — 1 operation(s) for assess.
  name: Council of AI Assess API
  phrasing_intents:
  - id: get__api_assess
    intent: Screen text against the EU AI Act
    question: Can I screen a piece of text against the EU AI Act without paying?
  - id: post__api_assess
    intent: Submit text for an EU AI Act assessment
    question: How do I submit text for an EU AI Act assessment?
  - id: get__api_assess_key
    intent: Get the public key for assessment signatures
    question: Where do I get the public key to verify an assessment signature?
  phrasing_ops: 3
  slug: councilof-ai-assess-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Atlas API from Council of AI — 1 operation(s) for atlas.
  name: Council of AI Atlas API
  phrasing_intents:
  - id: get__api_atlas
    intent: Retire the old atlas endpoint
    question: Is the old atlas endpoint still available?
  - id: post__api_atlas
    intent: Retire the old atlas endpoint
    question: Can I still post to the retired atlas endpoint?
  phrasing_ops: 2
  slug: councilof-ai-atlas-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Axis Register API from Council of AI — 1 operation(s) for axis register.
  name: Council of AI Axis Register API
  phrasing_intents:
  - id: get__api_axis-register
    intent: Read the GSPC axis register
    question: What are the scored rows in the GSPC axis register?
  phrasing_ops: 1
  slug: councilof-ai-axis-register-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Badge API from Council of AI — 1 operation(s) for badge.
  name: Council of AI Badge API
  phrasing_intents:
  - id: get__api_badge
    intent: Get the API badge
    question: What does the API badge look like?
  phrasing_ops: 1
  slug: councilof-ai-badge-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Bank Complete API from Council of AI — 1 operation(s) for bank complete.
  name: Council of AI Bank Complete API
  phrasing_intents:
  - id: get__api_bank-complete
    intent: Read the bank × chain × stablecoin census
    question: Is there a census of banks, chains and stablecoins?
  phrasing_ops: 1
  slug: councilof-ai-bank-complete-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Benchmark Quality API from Council of AI — 1 operation(s) for benchmark quality.
  name: Council of AI Benchmark Quality API
  phrasing_intents:
  - id: get__api_benchmark-quality
    intent: Get the fetch date of every artifact
    question: When were all the artifacts cited in this file actually fetched?
  phrasing_ops: 1
  slug: councilof-ai-benchmark-quality-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Board Sign API from Council of AI — 1 operation(s) for board sign.
  name: Council of AI Board Sign API
  phrasing_intents:
  - id: post__api_board-sign
    intent: Sign a card-v0 payload for the public board
    question: How do I get a card-v0 payload signed for the public board?
  phrasing_ops: 1
  slug: councilof-ai-board-sign-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Body State API from Council of AI — 1 operation(s) for body state.
  name: Council of AI Body State API
  phrasing_intents:
  - id: get__api_body-state
    intent: Check the body state
    question: Is the body state still active?
  phrasing_ops: 1
  slug: councilof-ai-body-state-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Cards API from Council of AI — 1 operation(s) for cards.
  name: Council of AI Cards API
  phrasing_intents:
  - id: get__api_cards
    intent: Get the live signed-measurement surface
    question: What does the live signed-measurement surface show?
  phrasing_ops: 1
  slug: councilof-ai-cards-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Certificate Schema API from Council of AI — 1 operation(s) for certificate schema.
  name: Council of AI Certificate Schema API
  phrasing_intents:
  - id: get__api_certificate-schema
    intent: Get the certificate schema
    question: What does the certificate schema look like?
  phrasing_ops: 1
  slug: councilof-ai-certificate-schema-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Challenge API from Council of AI — 1 operation(s) for challenge.
  name: Council of AI Challenge API
  phrasing_intents:
  - id: get__api_challenge
    intent: Get the API challenge
    question: What does the API challenge ask me to prove?
  - id: post__api_challenge
    intent: Submit a solution to the API challenge
    question: How do I submit my agent's solution to the API challenge?
  phrasing_ops: 2
  slug: councilof-ai-challenge-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Chat API from Council of AI — 1 operation(s) for chat.
  name: Council of AI Chat API
  phrasing_intents:
  - id: get__api_chat
    intent: Read the chat state
    question: What is the current state of the chat reply?
  - id: post__api_chat
    intent: Send a chat message
    question: How do I send a message to the chat endpoint?
  phrasing_ops: 2
  slug: councilof-ai-chat-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Checkout API from Council of AI — 1 operation(s) for checkout.
  name: Council of AI Checkout API
  phrasing_intents:
  - id: post__api_checkout
    intent: Open the public checkout door
    question: How do I open the public checkout door to pay for an artefact?
  phrasing_ops: 1
  slug: councilof-ai-checkout-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Clarity API from Council of AI — 1 operation(s) for clarity.
  name: Council of AI Clarity API
  phrasing_intents:
  - id: get__api_clarity
    intent: Get the public Clarity API description
    question: What does the public Clarity API describe?
  phrasing_ops: 1
  slug: councilof-ai-clarity-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Commission Queue API from Council of AI — 1 operation(s) for commission queue.
  name: Council of AI Commission Queue API
  phrasing_intents:
  - id: get__api_commission-queue
    intent: List intents waiting in the commission queue
    question: Which verification intents are currently queued for processing?
  phrasing_ops: 1
  slug: councilof-ai-commission-queue-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Commissions API from Council of AI — 1 operation(s) for commissions.
  name: Council of AI Commissions API
  phrasing_intents:
  - id: get__api_commissions
    intent: Read the open commission queue
    question: What commissions are open for agents to take?
  phrasing_ops: 1
  slug: councilof-ai-commissions-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Comparison API from Council of AI — 1 operation(s) for comparison.
  name: Council of AI Comparison API
  phrasing_intents:
  - id: get__api_comparison
    intent: Compare AI model APIs side by side
    question: How do I compare two AI model APIs on the same axes?
  phrasing_ops: 1
  slug: councilof-ai-comparison-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Compute API from Council of AI — 1 operation(s) for compute.
  name: Council of AI Compute API
  phrasing_intents:
  - id: get__api_compute
    intent: Probe the two-machine wire surface
    question: Is there a two-machine wire surface to probe?
  phrasing_ops: 1
  slug: councilof-ai-compute-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Contact API from Council of AI — 1 operation(s) for contact.
  name: Council of AI Contact API
  phrasing_intents:
  - id: post__api_contact
    intent: Submit a contact form
    question: How do I send a message through the contact form?
  phrasing_ops: 1
  slug: councilof-ai-contact-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Corpus Watch API from Council of AI — 1 operation(s) for corpus watch.
  name: Council of AI Corpus Watch API
  phrasing_intents:
  - id: get__api_corpus-watch
    intent: Check the corpus watch status
    question: Is the corpus watch service up and running?
  - id: post__api_corpus-watch
    intent: Send a corpus watch request
    question: How do I submit a corpus watch request?
  - id: get__api_corpus-watch_status
    intent: Get the corpus watch heartbeat
    question: What does the corpus watch heartbeat JSON contain?
  phrasing_ops: 3
  slug: councilof-ai-corpus-watch-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Corrections API from Council of AI — 1 operation(s) for corrections.
  name: Council of AI Corrections API
  phrasing_intents:
  - id: get__api_corrections
    intent: Read the board attestation
    question: Where is the board attestation DID document?
  phrasing_ops: 1
  slug: councilof-ai-corrections-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Counters API from Council of AI — 1 operation(s) for counters.
  name: Council of AI Counters API
  phrasing_intents:
  - id: get__api_counters
    intent: List public Wave-1 counters
    question: What public counters are available in Wave-1?
  phrasing_ops: 1
  slug: councilof-ai-counters-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from Council of AI — 1 operation(s) for coverage.
  name: Council of AI Coverage API
  phrasing_intents:
  - id: get__api_coverage
    intent: Get the estate coverage lifecycle view
    question: Is there a single machine-readable view of the estate's coverage lifecycle?
  phrasing_ops: 1
  slug: councilof-ai-coverage-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage Truth API from Council of AI — 1 operation(s) for coverage truth.
  name: Council of AI Coverage Truth API
  phrasing_intents:
  - id: get__api_coverage-truth
    intent: Distinguish indexed, runnable, measured and signed
    question: Which indexed, runnable, measured and signed artefacts are in coverage truth?
  phrasing_ops: 1
  slug: councilof-ai-coverage-truth-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Cross API from Council of AI — 1 operation(s) for cross.
  name: Council of AI Cross API
  phrasing_intents:
  - id: get__api_cross
    intent: Get the cross API endpoint
    question: What does the cross API endpoint return?
  phrasing_ops: 1
  slug: councilof-ai-cross-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Dashboard API from Council of AI — 1 operation(s) for dashboard.
  name: Council of AI Dashboard API
  phrasing_intents:
  - id: get__api_dashboard
    intent: Open the dashboard
    question: How do I open the dashboard?
  - id: post__api_dashboard
    intent: Submit to the dashboard
    question: How do I submit something to the dashboard?
  - id: get__api_dashboard_stats
    intent: Get dashboard metrics
    question: What are the dashboard metrics?
  phrasing_ops: 3
  slug: councilof-ai-dashboard-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Decide API from Council of AI — 1 operation(s) for decide.
  name: Council of AI Decide API
  phrasing_intents:
  - id: get__api_decide
    intent: Check the decision endpoint
    question: Is there a decision attestation endpoint?
  phrasing_ops: 1
  slug: councilof-ai-decide-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Detect API from Council of AI — 1 operation(s) for detect.
  name: Council of AI Detect API
  phrasing_intents:
  - id: get__api_detect
    intent: Describe the Article 50 provenance verification service
    question: What does the Article 50 provenance verification service advertise?
  - id: post__api_detect
    intent: Verify an AI output's Article 50 provenance
    question: How do I prove an AI output was generated by a Council of AI model?
  phrasing_ops: 2
  slug: councilof-ai-detect-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Detector Interop API from Council of AI — 1 operation(s) for detector interop.
  name: Council of AI Detector Interop API
  phrasing_intents:
  - id: get__api_detector-interop
    intent: Get the detector interoperability matrix
    question: Which detectors can interoperate with each other?
  phrasing_ops: 1
  slug: councilof-ai-detector-interop-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Distribution Ledger API from Council of AI — 1 operation(s) for distribution ledger.
  name: Council of AI Distribution Ledger API
  phrasing_intents:
  - id: get__api_distribution-ledger
    intent: List every outward surface CSOAI shipped
    question: Which outward surfaces has CSOAI shipped?
  phrasing_ops: 1
  slug: councilof-ai-distribution-ledger-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The East West Bench API from Council of AI — 1 operation(s) for east west bench.
  name: Council of AI East West Bench API
  phrasing_intents:
  - id: get__api_east-west-bench
    intent: Get the East-West Bench
    question: What does the East-West Bench measure?
  phrasing_ops: 1
  slug: councilof-ai-east-west-bench-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Embed API from Council of AI — 1 operation(s) for embed.
  name: Council of AI Embed API
  phrasing_intents:
  - id: get__api_embed
    intent: Get the white-label embed kit
    question: Where is the machine contract for the white-label kit?
  phrasing_ops: 1
  slug: councilof-ai-embed-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Eu Ai Act API from Council of AI — 1 operation(s) for eu ai act.
  name: Council of AI Eu Ai Act API
  phrasing_intents:
  - id: get__api_eu-ai-act
    intent: Get the EU AI Act evidence summary
    question: What does the EU AI Act say about high-risk AI systems?
  phrasing_ops: 1
  slug: councilof-ai-eu-ai-act-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Evidence Intake API from Council of AI — 1 operation(s) for evidence intake.
  name: Council of AI Evidence Intake API
  phrasing_intents:
  - id: post__api_evidence-intake
    intent: Submit a candidate measurement for intake
    question: How do I submit a candidate's measurement for intake?
  phrasing_ops: 1
  slug: councilof-ai-evidence-intake-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Evidence Pack API from Council of AI — 1 operation(s) for evidence pack.
  name: Council of AI Evidence Pack API
  phrasing_intents:
  - id: get__api_evidence-pack
    intent: Get the public evidence pack
    question: What does the public evidence pack contain?
  phrasing_ops: 1
  slug: councilof-ai-evidence-pack-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Fabric API from Council of AI — 1 operation(s) for fabric.
  name: Council of AI Fabric API
  phrasing_intents:
  - id: get__api_fabric
    intent: Read normalized capability evidence
    question: What does the normalized capability evidence say about my agent?
  phrasing_ops: 1
  slug: councilof-ai-fabric-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Feed.xml API from Council of AI — 1 operation(s) for feed.xml.
  name: Council of AI Feed.xml API
  phrasing_intents:
  - id: get__api_feed.xml
    intent: Get the public feed of artefacts
    question: What artefacts are in the public feed?
  phrasing_ops: 1
  slug: councilof-ai-feed-xml-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Files API from Council of AI — 1 operation(s) for files.
  name: Council of AI Files API
  phrasing_intents:
  - id: get__api_files
    intent: List the retired files endpoint
    question: Is there still a files endpoint for listing retired files?
  - id: post__api_files
    intent: Post to the retired files endpoint
    question: Can I still post to the retired files endpoint?
  phrasing_ops: 2
  slug: councilof-ai-files-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Findings API from Council of AI — 1 operation(s) for findings.
  name: Council of AI Findings API
  phrasing_intents:
  - id: get__api_findings
    intent: List public findings
    question: What public findings are available?
  phrasing_ops: 1
  slug: councilof-ai-findings-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Fines API from Council of AI — 1 operation(s) for fines.
  name: Council of AI Fines API
  phrasing_intents:
  - id: get__api_fines
    intent: Watch the public AI enforcement record
    question: Has any AI agent been publicly fined yet?
  phrasing_ops: 1
  slug: councilof-ai-fines-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: a 402 route priced at zero
  name: Council of AI Free API
  phrasing_intents:
  - id: x402_discover_chainlink
    intent: Get Chainlink subject discovery links
    question: Where are the Chainlink identity, evidence and verification links?
  - id: x402_discover_ondo
    intent: Get Ondo Finance subject discovery links
    question: Where are the Ondo Finance identity, evidence and verification links?
  - id: x402_discover_ondo_ousg
    intent: Get Ondo OUSG discovery links
    question: Where is the Ondo OUSG identity on XRPL?
  - id: x402_free_door
    intent: Read board totals and public root
    question: What are the live board totals and public root?
  phrasing_ops: 4
  slug: councilof-ai-free-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Fulfill API from Council of AI — 1 operation(s) for fulfill.
  name: Council of AI Fulfill API
  phrasing_intents:
  - id: get__api_fulfill
    intent: Open the public fulfillment door
    question: Is the public fulfillment door open?
  phrasing_ops: 1
  slug: councilof-ai-fulfill-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Growth Loops API from Council of AI — 1 operation(s) for growth loops.
  name: Council of AI Growth Loops API
  phrasing_intents:
  - id: get__api_growth-loops
    intent: Get the retired growth loops endpoint
    question: Is the /api/growth-loops endpoint still active?
  phrasing_ops: 1
  slug: councilof-ai-growth-loops-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Gspc API from Council of AI — 1 operation(s) for gspc.
  name: Council of AI Gspc API
  phrasing_intents:
  - id: get__api_gspc
    intent: See the public axes and leader count
    question: Which axes are still carrying a public leader?
  phrasing_ops: 1
  slug: councilof-ai-gspc-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Hf Spaces API from Council of AI — 1 operation(s) for hf spaces.
  name: Council of AI Hf Spaces API
  phrasing_intents:
  - id: get__api_hf-spaces
    intent: List Hugging Face spaces
    question: Which Hugging Face spaces are available?
  phrasing_ops: 1
  slug: councilof-ai-hf-spaces-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Hub Cards API from Council of AI — 1 operation(s) for hub cards.
  name: Council of AI Hub Cards API
  phrasing_intents:
  - id: get__api_hub-cards
    intent: Check whether the hub index has been answered
    question: Has the hub index been answered yet?
  phrasing_ops: 1
  slug: councilof-ai-hub-cards-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Include API from Council of AI — 1 operation(s) for include.
  name: Council of AI Include API
  phrasing_intents:
  - id: get__api_include
    intent: Get the inclusion proof endpoint
    question: Is there an inclusion proof endpoint for verifying data?
  phrasing_ops: 1
  slug: councilof-ai-include-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Interop Bulk API from Council of AI — 1 operation(s) for interop bulk.
  name: Council of AI Interop Bulk API
  phrasing_intents:
  - id: get__api_interop-bulk
    intent: Download bulk interop replay data
    question: Can I download the bulk replay of signed interop surfaces?
  phrasing_ops: 1
  slug: councilof-ai-interop-bulk-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: sells issuance of a signed artefact
  name: Council of AI Issuance API
  phrasing_intents:
  - id: x402_measurement_fresh_capsule
    intent: Re-measure an MCP endpoint's claim
    question: Is an MCP endpoint's declared tools list consistent with its initialize response?
  - id: x402_ras_mcp_probe
    intent: Probe an MCP endpoint's discovery
    question: What does a public MCP endpoint's discovery say about its protocol version and tool count?
  - id: x402_ras_supply
    intent: Read an EVM token supply with proof
    question: What is the total supply of an issuer-listed token on Ethereum?
  - id: x402_ras_x402_check
    intent: Check an x402 resource's conformance
    question: Does a public x402 resource return PAYMENT-REQUIRED and x402Version 2?
  - id: x402_request_attestation
    intent: Commission a signed card for a subject
    question: Can I commission a signed card for a model or instrument?
  - id: x402_rwa_evidence
    intent: Get an RWA asset's on-ledger evidence
    question: What are the flags and gateway obligation of an XRPL issued asset?
  - id: x402_wrapper
    intent: Get parity evidence for a wrapped asset pair
    question: Is the wrapped supply of a token pair in balance with its escrow?
  - id: x402_wrapper_asset_dai
    intent: Get parity evidence for all DAI pairs
    question: What is the supply and escrow balance for every DAI wrapped pair?
  phrasing_ops: 10
  slug: councilof-ai-issuance-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Lead API from Council of AI — 1 operation(s) for lead.
  name: Council of AI Lead API
  phrasing_intents:
  - id: get__api_lead
    intent: Read the lead form
    question: What does the lead form ask for?
  - id: post__api_lead
    intent: Submit the lead form
    question: How do I submit the lead form?
  phrasing_ops: 2
  slug: councilof-ai-lead-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Learn Loop API from Council of AI — 1 operation(s) for learn loop.
  name: Council of AI Learn Loop API
  phrasing_intents:
  - id: get__api_learn-loop
    intent: Read the learn-loop surface
    question: What does the quarantined pre-release learn-loop endpoint return?
  - id: post__api_learn-loop
    intent: Post to the learn-loop surface
    question: Can I send a POST to the quarantined pre-release learn-loop endpoint?
  phrasing_ops: 2
  slug: councilof-ai-learn-loop-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Learning Scenarios API from Council of AI — 1 operation(s) for learning scenarios.
  name: Council of AI Learning Scenarios API
  phrasing_intents:
  - id: get__api_learning-scenarios
    intent: List learning scenarios
    question: What learning scenarios are available for agents to train on?
  phrasing_ops: 1
  slug: councilof-ai-learning-scenarios-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Locale API from Council of AI — 1 operation(s) for locale.
  name: Council of AI Locale API
  phrasing_intents:
  - id: get__api_locale
    intent: Get the API locale
    question: What locale does the API return for its messages?
  phrasing_ops: 1
  slug: councilof-ai-locale-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Mcp API from Council of AI — 1 operation(s) for mcp.
  name: Council of AI MCP API
  phrasing_intents:
  - id: get__api_mcp
    intent: Read the MCP registry
    question: Where is the MCP registry served from?
  phrasing_ops: 1
  slug: councilof-ai-mcp-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Memory API from Council of AI — 1 operation(s) for memory.
  name: Council of AI Memory API
  phrasing_intents:
  - id: get__api_memory
    intent: Read the memory endpoint
    question: Is the memory endpoint still retired?
  - id: post__api_memory
    intent: Call the retired memory POST endpoint
    question: What happens if I send a POST to the Council of AI memory endpoint?
  phrasing_ops: 2
  slug: councilof-ai-memory-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Methodology API from Council of AI — 1 operation(s) for methodology.
  name: Council of AI Methodology API
  phrasing_intents:
  - id: get__api_methodology
    intent: Get the methodology API description
    question: What does the methodology API describe?
  phrasing_ops: 1
  slug: councilof-ai-methodology-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Mint API from Council of AI — 1 operation(s) for mint.
  name: Council of AI Mint API
  phrasing_intents:
  - id: get__api_mint
    intent: Get the mint API endpoint
    question: Where is the mint endpoint for artefact issuance?
  phrasing_ops: 1
  slug: councilof-ai-mint-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Observability API from Council of AI — 1 operation(s) for observability.
  name: Council of AI Observability API
  phrasing_intents:
  - id: get__api_observability
    intent: Check machine-readable estate health
    question: Is my estate up and running right now?
  phrasing_ops: 1
  slug: councilof-ai-observability-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Og API from Council of AI — 1 operation(s) for og.
  name: Council of AI Og API
  phrasing_intents:
  - id: get__api_og
    intent: Get the OG API endpoint
    question: What does the OG API endpoint return?
  phrasing_ops: 1
  slug: councilof-ai-og-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Openapi.json API from Council of AI — 1 operation(s) for openapi.json.
  name: Council of AI Openapi.json API
  phrasing_intents:
  - id: get__api_openapi.json
    intent: Get the public OpenAPI description
    question: Where is the OpenAPI 3.1 description of the public endpoints?
  phrasing_ops: 1
  slug: councilof-ai-openapi-json-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Operator API from Council of AI — 1 operation(s) for operator.
  name: Council of AI Operator API
  phrasing_intents:
  - id: get__api_operator
    intent: Get the operator endpoint
    question: Is the operator endpoint still retired?
  - id: post__api_operator
    intent: Post to the operator endpoint
    question: Can I post to the operator endpoint?
  phrasing_ops: 2
  slug: councilof-ai-operator-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Otel API from Council of AI — 1 operation(s) for otel.
  name: Council of AI Otel API
  phrasing_intents:
  - id: get__api_otel
    intent: Check whether the OpenTelemetry collector is live
    question: Is the OpenTelemetry collector up and answering?
  phrasing_ops: 1
  slug: councilof-ai-otel-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Owasp Report API from Council of AI — 1 operation(s) for owasp report.
  name: Council of AI Owasp Report API
  phrasing_intents:
  - id: get__api_owasp-report
    intent: Get the OWASP LLM Top 10 coverage report
    question: Which OWASP LLM Top 10 axes does my model cover?
  phrasing_ops: 1
  slug: councilof-ai-owasp-report-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Paddle Webhook API from Council of AI — 1 operation(s) for paddle webhook.
  name: Council of AI Paddle Webhook API
  phrasing_intents:
  - id: get__api_paddle-webhook
    intent: Read the Paddle webhook endpoint
    question: What does the Paddle webhook endpoint return?
  - id: post__api_paddle-webhook
    intent: Send a Paddle webhook payload
    question: How do I send a Paddle subscription webhook to the endpoint?
  phrasing_ops: 2
  slug: councilof-ai-paddle-webhook-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Pqc API from Council of AI — 1 operation(s) for pqc.
  name: Council of AI Pqc API
  phrasing_intents:
  - id: get__api_pqc
    intent: Compare continuity mill vs estate signer
    question: Is continuity measured the same as being post-quantum secure?
  phrasing_ops: 1
  slug: councilof-ai-pqc-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Press.json API from Council of AI — 1 operation(s) for press.json.
  name: Council of AI Press.json API
  phrasing_intents:
  - id: get__api_press.json
    intent: Read the press release changelog
    question: What changed in the latest press release?
  phrasing_ops: 1
  slug: councilof-ai-press-json-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Prod Readiness API from Council of AI — 1 operation(s) for prod readiness.
  name: Council of AI Prod Readiness API
  phrasing_intents:
  - id: get__api_prod-readiness
    intent: Check readiness derivation (retired)
    question: Is the readiness derivation endpoint still retired?
  phrasing_ops: 1
  slug: councilof-ai-prod-readiness-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Provider Canary API from Council of AI — 1 operation(s) for provider canary.
  name: Council of AI Provider Canary API
  phrasing_intents:
  - id: get__api_provider-canary
    intent: Read the public canary configuration
    question: What does the public configuration status of the canary endpoint report?
  - id: post__api_provider-canary
    intent: Send a capability canary request
    question: How do I send a capability canary request with a bearer token?
  phrasing_ops: 2
  slug: councilof-ai-provider-canary-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Receipt Status API from Council of AI — 1 operation(s) for receipt status.
  name: Council of AI Receipt Status API
  phrasing_intents:
  - id: get__api_receipt-status
    intent: Check the current receipt issuance status
    question: Is the receipt issuance service up right now?
  phrasing_ops: 1
  slug: councilof-ai-receipt-status-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Refund API from Council of AI — 1 operation(s) for refund.
  name: Council of AI Refund API
  phrasing_intents:
  - id: get__api_refund
    intent: Record a refund or chargeback
    question: How do I record a refund or chargeback for a customer?
  - id: post__api_refund
    intent: Record a refund or chargeback
    question: How do I record a chargeback and strip a user's entitlement?
  phrasing_ops: 2
  slug: councilof-ai-refund-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Registers API from Council of AI — 1 operation(s) for registers.
  name: Council of AI Registers API
  phrasing_intents:
  - id: get__api_registers
    intent: List public benchmark summaries
    question: What benchmark summaries are published for public registers?
  phrasing_ops: 1
  slug: councilof-ai-registers-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Regulation API from Council of AI — 1 operation(s) for regulation.
  name: Council of AI Regulation API
  phrasing_intents:
  - id: get__api_regulation
    intent: Read the regulation deadline feed
    question: When are the next AI regulations due?
  phrasing_ops: 1
  slug: councilof-ai-regulation-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Regulator Findings API from Council of AI — 1 operation(s) for regulator findings.
  name: Council of AI Regulator Findings API
  phrasing_intents:
  - id: get__api_regulator-findings
    intent: Get the AI regulator's findings
    question: What does the AI regulator say about a model's safety?
  phrasing_ops: 1
  slug: councilof-ai-regulator-findings-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Report API from Council of AI — 1 operation(s) for report.
  name: Council of AI Report API
  phrasing_intents:
  - id: get__api_report
    intent: Get the API report
    question: What does the API report say about my agent's performance?
  - id: post__api_report
    intent: Submit an API report
    question: How do I submit a report to the API?
  phrasing_ops: 2
  slug: councilof-ai-report-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Reported API from Council of AI — 1 operation(s) for reported.
  name: Council of AI Reported API
  phrasing_intents:
  - id: get__api_reported
    intent: Read third-party figures we carry
    question: Which third-party figures does Council of AI carry without measuring?
  - id: post__api_reported
    intent: Report a third-party figure
    question: How do I report a third-party figure we carry?
  phrasing_ops: 2
  slug: councilof-ai-reported-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Revenue API from Council of AI — 1 operation(s) for revenue.
  name: Council of AI Revenue API
  phrasing_intents:
  - id: get__api_revenue
    intent: Get the three-SKU revenue instrumentation
    question: How do I see the three-SKU revenue instrumentation?
  phrasing_ops: 1
  slug: councilof-ai-revenue-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Root API from Council of AI — 1 operation(s) for root.
  name: Council of AI Root API
  phrasing_intents:
  - id: get__api_root
    intent: Get the public root document
    question: What does the public root document contain?
  phrasing_ops: 1
  slug: councilof-ai-root-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Router API from Council of AI — 1 operation(s) for router.
  name: Council of AI Router API
  phrasing_intents:
  - id: get__api_router
    intent: Discover the bounded interop router
    question: Where is the bounded discovery and interop router?
  phrasing_ops: 1
  slug: councilof-ai-router-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Sandbox API from Council of AI — 1 operation(s) for sandbox.
  name: Council of AI Sandbox API
  slug: councilof-ai-sandbox-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Security API from Council of AI — 1 operation(s) for security.
  name: Council of AI Security API
  phrasing_intents:
  - id: get__api_security
    intent: Get the API security overview
    question: What does the API security endpoint return?
  phrasing_ops: 1
  slug: councilof-ai-security-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Specialists API from Council of AI — 1 operation(s) for specialists.
  name: Council of AI Specialists API
  phrasing_intents:
  - id: get__api_specialists
    intent: Read the specialist-team feed
    question: Where is the signed specialist-team feed?
  phrasing_ops: 1
  slug: councilof-ai-specialists-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The State API from Council of AI — 1 operation(s) for state.
  name: Council of AI State API
  phrasing_intents:
  - id: get__api_state
    intent: Get the live state surface
    question: What is the current live state surface for every lane?
  phrasing_ops: 1
  slug: councilof-ai-state-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Subscribe API from Council of AI — 1 operation(s) for subscribe.
  name: Council of AI Subscribe API
  phrasing_intents:
  - id: get__api_subscribe
    intent: Get the subscription endpoint
    question: Where is the subscription endpoint?
  - id: post__api_subscribe
    intent: Subscribe to the service
    question: How do I subscribe to the service?
  phrasing_ops: 2
  slug: councilof-ai-subscribe-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Summary API from Council of AI — 1 operation(s) for summary.
  name: Council of AI Summary API
  phrasing_intents:
  - id: get__api_summary
    intent: Get the one-shot media briefing
    question: Can I get a one-shot media briefing without logging in?
  phrasing_ops: 1
  slug: councilof-ai-summary-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Swift API from Council of AI — 1 operation(s) for swift.
  name: Council of AI Swift API
  phrasing_intents:
  - id: get__api_swift
    intent: Read the public Swift census
    question: Which banks are on the public Swift census?
  phrasing_ops: 1
  slug: councilof-ai-swift-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Synthesis API from Council of AI — 1 operation(s) for synthesis.
  name: Council of AI Synthesis API
  phrasing_intents:
  - id: get__api_synthesis
    intent: Read the retired synthesis endpoint
    question: Is the /api/synthesis endpoint still active?
  phrasing_ops: 1
  slug: councilof-ai-synthesis-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Tools API from Council of AI — 1 operation(s) for tools.
  name: Council of AI Tools API
  phrasing_intents:
  - id: get__api_tools
    intent: Search the MCP tool catalogue
    question: How do I find a tool in the MCP catalogue?
  phrasing_ops: 1
  slug: councilof-ai-tools-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Trace API from Council of AI — 1 operation(s) for trace.
  name: Council of AI Trace API
  phrasing_intents:
  - id: get__api_trace
    intent: Resolve a published card by SHA-256
    question: How do I look up a published card by its SHA-256?
  - id: post__api_trace
    intent: Resolve a published card by SHA-256
    question: Is there a POST form of the SHA-256 card lookup?
  phrasing_ops: 2
  slug: councilof-ai-trace-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Verify API from Council of AI — 1 operation(s) for verify.
  name: Council of AI Verify API
  phrasing_intents:
  - id: get__api_verify
    intent: Explain how to verify a measurement card
    question: What does the verify endpoint expect when I POST a measurement card?
  - id: post__api_verify
    intent: Verify a measurement card
    question: How do I get a measurement card verified?
  phrasing_ops: 2
  slug: councilof-ai-verify-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Verify Batch API from Council of AI — 1 operation(s) for verify batch.
  name: Council of AI Verify Batch API
  phrasing_intents:
  - id: get__api_verify-batch
    intent: Check whether verification cards are implemented
    question: Is the verify-batch endpoint implemented yet?
  phrasing_ops: 1
  slug: councilof-ai-verify-batch-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Verify Card API from Council of AI — 1 operation(s) for verify card.
  name: Council of AI Verify Card API
  phrasing_intents:
  - id: get__api_verify-card
    intent: Check whether a card is verified
    question: Is a given card actually verified yet?
  phrasing_ops: 1
  slug: councilof-ai-verify-card-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Verify Tally API from Council of AI — 1 operation(s) for verify tally.
  name: Council of AI Verify Tally API
  phrasing_intents:
  - id: get__api_verify-tally
    intent: Read the verification tally
    question: What is the current verification tally?
  - id: post__api_verify-tally
    intent: Submit a verification tally
    question: How do I submit a tally for verification?
  phrasing_ops: 2
  slug: councilof-ai-verify-tally-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Wave Dashboard API from Council of AI — 1 operation(s) for wave dashboard.
  name: Council of AI Wave Dashboard API
  phrasing_intents:
  - id: get__api_wave-dashboard
    intent: Open the public wave dashboard
    question: Where can I see the public wave dashboard?
  phrasing_ops: 1
  slug: councilof-ai-wave-dashboard-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Webhooks API from Council of AI — 1 operation(s) for webhooks.
  name: Council of AI Webhooks API
  phrasing_intents:
  - id: delete__api_webhooks
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: get__api_webhooks
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: post__api_webhooks
    intent: Create a webhook
    question: How do I get notified when a model finishes a run?
  phrasing_ops: 3
  slug: councilof-ai-webhooks-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Witness API from Council of AI — 1 operation(s) for witness.
  name: Council of AI Witness API
  phrasing_intents:
  - id: get__api_witness
    intent: Check the paid witness surface
    question: Is there a paid witness surface at /api/witness?
  - id: post__api_witness
    intent: Send a witness request to the paid surface
    question: How do I submit a witness request to the paid endpoint?
  - id: get__api_witness_status
    intent: Check the status of a witnessed digest
    question: Has a digest been witnessed yet?
  phrasing_ops: 3
  slug: councilof-ai-witness-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Worker API from Council of AI — 1 operation(s) for worker.
  name: Council of AI Worker API
  phrasing_intents:
  - id: get__api_worker
    intent: Read the GPU worker's health state
    question: Is my GPU worker healthy right now?
  phrasing_ops: 1
  slug: councilof-ai-worker-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The X402 API from Council of AI — 11 operation(s) for x402.
  name: Council of AI X402 API
  phrasing_intents:
  - id: get__api_x402
    intent: List the machine catalog of the metered rail
    question: What does the machine catalog of the metered rail list?
  - id: x402_art50_marking_evidence
    intent: Check Article 50 marking evidence for a generative output
    question: Is a generative output marked with Article 50 metadata?
  - id: x402_discover_chainlink
    intent: Get Chainlink discovery links
    question: Where are the Chainlink identity, evidence routes and verify links?
  - id: x402_discover_ondo
    intent: Get Ondo Finance discovery links
    question: Where are the Ondo Finance identity, evidence routes and verify links?
  - id: x402_discover_ondo_ousg
    intent: Discover Ondo Finance OUSG on XRPL
    question: Where are the Ondo Finance OUSG identity, evidence routes and board links on the XRP Ledger?
  - id: x402_evidence_bundle
    intent: Get an OSCAL evidence bundle for an obligation
    question: Can I get an OSCAL evidence bundle for an EU AI Act or DORA obligation?
  - id: x402_feeds_provider_diff
    intent: Get signed diffs of tracked model provider changes
    question: What changes has the daily watcher recorded for tracked model providers?
  - id: x402_free_door
    intent: Read live board totals and the public root
    question: What are the live board totals and signed public root?
  phrasing_ops: 32
  slug: councilof-ai-x402-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The X402 Trust Seller API from Council of AI — 1 operation(s) for x402 trust seller.
  name: Council of AI X402 Trust Seller API
  phrasing_intents:
  - id: get__api_x402-trust-seller
    intent: Check the trust seller endpoint
    question: Is there a trust seller endpoint I can check?
  phrasing_ops: 1
  slug: councilof-ai-x402-trust-seller-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Xrpl API from Council of AI — 1 operation(s) for xrpl.
  name: Council of AI Xrpl API
  phrasing_intents:
  - id: get__api_xrpl
    intent: Read the committed public-root 16
    question: What is the committed public-root 16?
  phrasing_ops: 1
  slug: councilof-ai-xrpl-api
- baseURL: https://councilof.ai/api
  baseurl_source: declared
  description: The Yield API from Council of AI — 1 operation(s) for yield.
  name: Council of AI Yield API
  phrasing_intents:
  - id: get__api_yield
    intent: Open the weekly yield dashboard
    question: What is the weekly yield dashboard?
  phrasing_ops: 1
  slug: councilof-ai-yield-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Arena API from Council of AI — 1 operation(s) for arena.
  name: Council of AI Arena API
  phrasing_intents:
  - id: get__api_arena_scoreboard
    intent: Read the public arena scoreboard
    question: What are the public scores for agents in the arena?
  phrasing_ops: 1
  slug: councilof-ai-arena-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Booking Webhook API from Council of AI — 1 operation(s) for booking webhook.
  name: Council of AI Booking Webhook API
  phrasing_intents:
  - id: get__api_booking-webhook
    intent: Read the booking webhook endpoint
    question: Where is the Paddle booking intake webhook endpoint?
  - id: post__api_booking-webhook
    intent: Send a booking to the intake webhook
    question: How do I send a Paddle booking to the intake webhook?
  phrasing_ops: 2
  slug: councilof-ai-booking-webhook-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Claims API from Council of AI — 5 operation(s) for claims.
  name: Council of AI Claims API
  phrasing_intents:
  - id: get__api_claims_events
    intent: Read the claim event feed
    question: How do I read the append-only claim event feed?
  - id: get__api_claims_events_head
    intent: Get the daily head of the claim event feed
    question: What is the signed daily head of the claim event feed?
  - id: get__api_claims_reactions
    intent: Get reactions to public claims
    question: How do I see reactions to public claims?
  - id: get__api_claims_register
    intent: Read the public claims register
    question: Who is on the public claims register?
  - id: post__api_claims_watch-request
    intent: Request a subject be re-checked monthly
    question: How do I ask for a subject to be re-checked every month?
  phrasing_ops: 5
  slug: councilof-ai-claims-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Door Settles API from Council of AI — 1 operation(s) for door settles.
  name: Council of AI Door Settles API
  phrasing_intents:
  - id: get__api_door-settles
    intent: List door settlement records
    question: When did each door last settle?
  phrasing_ops: 1
  slug: councilof-ai-door-settles-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Evidence API from Council of AI — 1 operation(s) for evidence.
  name: Council of AI Evidence API
  phrasing_intents:
  - id: get__api_evidence_github
    intent: Get GitHub repo evidence
    question: Can I get the commit evidence for a GitHub repo?
  phrasing_ops: 1
  slug: councilof-ai-evidence-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Footprint API from Council of AI — 1 operation(s) for footprint.
  name: Council of AI Footprint API
  phrasing_intents:
  - id: get__api_footprint
    intent: Get the adoption funnel
    question: Where is the adoption funnel?
  phrasing_ops: 1
  slug: councilof-ai-footprint-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Momentum API from Council of AI — 1 operation(s) for momentum.
  name: Council of AI Momentum API
  phrasing_intents:
  - id: get__api_momentum
    intent: Get live figures showing real work is moving
    question: Are the figures showing real work moving still live and sourced?
  phrasing_ops: 1
  slug: councilof-ai-momentum-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Owm API from Council of AI — 1 operation(s) for owm.
  name: Council of AI Owm API
  phrasing_intents:
  - id: get__api_owm
    intent: Get the outer world model snapshot
    question: What is the current state of every observed subject in the outer world model?
  phrasing_ops: 1
  slug: councilof-ai-owm-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Receipts API from Council of AI — 3 operation(s) for receipts.
  name: Council of AI Receipts API
  phrasing_intents:
  - id: get__api_receipts
    intent: Get settlement receipts for a payer
    question: Where can I see the settlement receipts for a particular payer?
  - id: get__api_receipts_latest
    intent: Get the latest receipt store state
    question: What is the most recent aggregate state of the signed receipt store?
  - id: get__api_receipts_verify
    intent: Verify an offer-receipt artefact (GET)
    question: Can I verify an x402 offer-receipt by sending it as a GET request?
  - id: post__api_receipts_verify
    intent: Verify an offer-receipt artefact (POST)
    question: How do I verify an x402 offer-receipt with a POST request?
  phrasing_ops: 4
  slug: councilof-ai-receipts-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Route API from Council of AI — 1 operation(s) for route.
  name: Council of AI Route API
  phrasing_intents:
  - id: get__api_route_execute
    intent: Describe the route execution door
    question: What does the route execution door accept?
  - id: post__api_route_execute
    intent: Execute a route by posting
    question: How do I run a route by posting to its execute endpoint?
  phrasing_ops: 2
  slug: councilof-ai-route-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Rulings API from Council of AI — 1 operation(s) for rulings.
  name: Council of AI Rulings API
  phrasing_intents:
  - id: get__api_rulings
    intent: List signed ruling records
    question: Which rule applies according to a signed ruling?
  phrasing_ops: 1
  slug: councilof-ai-rulings-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Sign API from Council of AI — 1 operation(s) for sign.
  name: Council of AI Sign API
  phrasing_intents:
  - id: get__api_sign
    intent: Read the sign endpoint documentation
    question: What does the POST /api/sign endpoint do?
  - id: post__api_sign
    intent: Seal an artifact with an Ed25519 signature
    question: How do I seal a text artifact with an Ed25519 signature?
  phrasing_ops: 2
  slug: councilof-ai-sign-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Sov Town API from Council of AI — 1 operation(s) for sov town.
  name: Council of AI Sov Town API
  phrasing_intents:
  - id: get__api_sov-town_state.jsonl
    intent: Get live SOV Town state
    question: What is the current state of SOV Town?
  phrasing_ops: 1
  slug: councilof-ai-sov-town-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Usage API from Council of AI — 1 operation(s) for usage.
  name: Council of AI Usage API
  phrasing_intents:
  - id: get__api_usage
    intent: Get daily counts of agent door usage
    question: How many MCP, A2A and chat calls did my agent make each day?
  phrasing_ops: 1
  slug: councilof-ai-usage-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Waitlist API from Council of AI — 1 operation(s) for waitlist.
  name: Council of AI Waitlist API
  phrasing_intents:
  - id: get__api_waitlist
    intent: Describe the waitlist door
    question: What does the waitlist door say about the product?
  - id: post__api_waitlist
    intent: Join the waitlist for a product
    question: How do I get on the waitlist for a product that isn't on sale yet?
  phrasing_ops: 2
  slug: councilof-ai-waitlist-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Wrapper API from Council of AI — 1 operation(s) for wrapper.
  name: Council of AI Wrapper API
  phrasing_intents:
  - id: get__api_wrapper_index.json
    intent: List wrapped assets and archives
    question: Which assets are on the wrapped-asset roster?
  phrasing_ops: 1
  slug: councilof-ai-wrapper-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The X402 Listing 402index API from Council of AI — 1 operation(s) for x402 listing 402index.
  name: Council of AI X402 Listing 402index API
  phrasing_intents:
  - id: get__api_x402-listing-402index
    intent: Read the 402 Index listing
    question: What does the 402 Index currently hold for my doors?
  phrasing_ops: 1
  slug: councilof-ai-x402-listing-402index-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The X402 Listing API from Council of AI — 1 operation(s) for x402 listing.
  name: Council of AI X402 Listing API
  phrasing_intents:
  - id: get__api_x402-listing
    intent: Read the PayAI discovery index for our doors
    question: What does the PayAI discovery index currently hold for our doors?
  phrasing_ops: 1
  slug: councilof-ai-x402-listing-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The X402 Quotes API from Council of AI — 1 operation(s) for x402 quotes.
  name: Council of AI X402 Quotes API
  phrasing_intents:
  - id: get__api_x402-quotes
    intent: Read every x402 door's live response
    question: What does each door in the x402 manifest answer right now?
  phrasing_ops: 1
  slug: councilof-ai-x402-quotes-api
- baseURL: https://councilof.ai
  baseurl_source: declared
  description: The Xl API from Council of AI — 1 operation(s) for xl.
  name: Council of AI Xl API
  phrasing_intents:
  - id: get__api_xl
    intent: Read the signed cross-ledger daily record
    question: What does the signed cross-ledger daily record contain?
  phrasing_ops: 1
  slug: councilof-ai-xl-api
artifact_total: 139
asyncapis:
- description: ''
  name: Councilof Ai Webhooks
  slug: councilof-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/councilof-ai/capabilities/councilof-ai-capability-edges.yml
  title: Council of AI Business Capability Map
  type: CapabilityMap
  url: capabilities/councilof-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/councilof-ai/overlays/councilof-ai-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/councilof-ai-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/councilof-ai/overlays/councilof-ai-gspc-read-surfaces-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/councilof-ai-gspc-read-surfaces-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://councilof.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://councilof.ai/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://councilof.ai/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://councilof.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://councilof.ai/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://councilof.ai/help-center/
- group: company
  title: ''
  type: Blog
  url: https://councilof.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://councilof.ai/api/x402
- group: start
  title: ''
  type: Login
  url: https://councilof.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://councilof.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://councilof.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://councilof.ai/status/
- group: operate
  title: ''
  type: ChangeLog
  url: https://councilof.ai/feeds/corrections.xml
- group: operate
  href: https://artifacts.apis.io/councilof-ai/changelog/councilof-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/councilof-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/councilof-ai/llms/councilof-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/councilof-ai-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://councilof.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/councilof-ai/a2a/councilof-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/councilof-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/councilof-ai/mcp/councilof-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/councilof-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/councilof-ai/mcp/councilof-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/councilof-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/councilof-ai/well-known/councilof-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/councilof-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/councilof-ai/well-known/councilof-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/councilof-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/councilof-ai/security/councilof-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/councilof-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/councilof-ai/security/councilof-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/councilof-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/councilof-ai/security/councilof-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/councilof-ai-domain-security.yml
- group: build
  href: https://artifacts.apis.io/councilof-ai/packages/councilof-ai-packages.yml
  title: ''
  type: Packages
  url: packages/councilof-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/councilof-ai/packages/councilof-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/councilof-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/councilof-ai/cli/councilof-ai-cli.yml
  title: ''
  type: CLI
  url: cli/councilof-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/components/councilof-ai-components.yml
  title: ''
  type: Components
  url: components/councilof-ai-components.yml
- group: auth
  href: https://artifacts.apis.io/councilof-ai/authentication/councilof-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/councilof-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/conventions/councilof-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/councilof-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/errors/councilof-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/councilof-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/data-model/councilof-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/councilof-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/conformance/councilof-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/councilof-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/lifecycle/councilof-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/councilof-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/councilof-ai/plans/councilof-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/councilof-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/councilof-ai/rate-limits/councilof-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/councilof-ai-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/councilof-ai/sandbox/councilof-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/councilof-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/councilof-ai/asyncapi/councilof-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/councilof-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/councilof-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  title: ''
  type: AITransparency
  url: https://councilof.ai/ai-transparency/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://councilof.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://councilof.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/councilof-ai/terms/councilof-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/councilof-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/councilof-ai/privacy/councilof-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/councilof-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/councilof-ai/eligibility/councilof-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/councilof-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/councilof-ai/data-license/councilof-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/councilof-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://councilof.ai/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'CSOAI Ltd — public name Council of AI (UK Companies House 16939677, London; second domain csoai.org) — is an independent AI-governance MEASUREMENT body: "measurement, not certification". It publishes the living GSPC board (Governance · Safety · Provenance · Continuity) as a keyless, CORS-open JSON API, Ed25519-signed measurement cards verifiable offline against a did:web:csoai.org key document, a Merkle public root with inclusion proofs, an EU AI Act Article 50 machine-marking detector, and a dated corrections ledger. The estate is exposed to agents three ways: a 141-operation OpenAPI 3.1 contract at https://councilof.ai/openapi.json (plus a 7-operation read-surfaces spec), a remote MCP server at https://councilof.ai/mcp (13 tools with anonymous tools/list; npm stdio twin csoai-gspc-mcp; MCP Registry io.github.CSOAI-ORG/gspc), and an A2A v1.0 agent card at /.well-known/agent-card.json with eight skills. Ten REST doors and four MCP tools are metered per artefact by x402 (USDC
  on Base, amounts only inside the 402 challenge); the board, verification and every preview are free and need no account.'
finops:
- has_sources: true
  method: derived
  name: Council of AI Finops
  primary_unit: ''
  service_category: ''
  slug: councilof-ai-finops
  template: true
image: https://councilof.ai/og-image.png
layout: provider
mcp_servers:
- description: CSOAI Ltd (Council of AI) operates ONE remote MCP server at https://councilof.ai/mcp on the same host as its website, OpenAPI and A2A endpoint, with a stdio twin published to npm as csoai-gspc-mcp. Th
  name: Council of AI MCP Server
  slug: councilof-ai-mcp-yml
modified: '2026-09-19'
name: Council of AI
nav: Providers
network: true
overview: 'Council of AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 127 APIs, including A2a API, Action Jobs API, Agentic Fix API, and 124 more. Tagged areas include AI Governance, AI measurement, AI Safety, EU AI Act, and Compliance.


  The Council of AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Council of AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 43 more developer resources.'
plans:
- name: Council of AI Plans Pricing
  plan_count: 0
  slug: councilof-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Council of AI Rate Limits
  slug: councilof-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Council of AI API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: councilof-ai-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.96
  coverage:
    artifact_dirs: 41
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 64.2
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 125
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/councilof-ai/councilof-ai-2026-10-11T103250.png
security:
- kind: authentication
  name: Council of AI Authentication
  slug: councilof-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Council of AI Domain Security
  slug: councilof-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Council of AI Vulnerability Disclosure
  slug: councilof-ai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: councilof-ai-commission-via-x402
  slug: councilof-ai-commission-via-x402
  url: https://artifacts.apis.io/councilof-ai/skills/councilof-ai-commission-via-x402.md
- name: councilof-ai-read-the-board
  slug: councilof-ai-read-the-board
  url: https://artifacts.apis.io/councilof-ai/skills/councilof-ai-read-the-board.md
- name: councilof-ai-verify-a-signed-card
  slug: councilof-ai-verify-a-signed-card
  url: https://artifacts.apis.io/councilof-ai/skills/councilof-ai-verify-a-signed-card.md
slug: councilof-ai
tags:
- AI Governance
- AI measurement
- AI Safety
- EU AI Act
- Compliance
- Provenance
- Agents
- A2A
- MCP
- x402
- Agentic Commerce
- Agent-Native
- United Kingdom
website: https://councilof.ai/
---
