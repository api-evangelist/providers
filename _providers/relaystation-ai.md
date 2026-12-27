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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 188
  human_in_the_loop: 2
  name: relaystation-ai Agentic Access
  operation_count: 244
  slug: relaystation-ai-agentic-access
  summary_line: 244 operations · 188 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Pay-per-call API platform for AI agents and developers.
  name: Relaystation API
  slug: relaystation-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Account & billing — balance, transactions, top-up, API keys, product enrollment.
  name: relaystation-ai Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account profile and balance
    question: What is my current credit balance?
  - id: listAccountLedger
    intent: List my transaction ledger
    question: How have my credits been spent over time?
  - id: enableAccountProduct
    intent: Enable a product for my account
    question: How do I turn on a new product for my account?
  - id: listAccountProducts
    intent: List products enrolled on my account
    question: Which products is my account enrolled in?
  - id: regenerateApiKey
    intent: Regenerate my API key
    question: How do I rotate my API key?
  - id: getAccountActivity
    intent: View my account activity stream
    question: What has happened on my account recently?
  - id: getAccountMetrics
    intent: Get my account home metrics
    question: What is my current balance and active baton?
  phrasing_ops: 7
  slug: relaystation-ai-account-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Account & billing — wallet-JWT challenge/verify (the crypto-native sign-in).
  name: relaystation-ai Auth API
  phrasing_intents:
  - id: getWalletChallenge
    intent: Issue a wallet sign-in challenge
    question: How do I get a nonce and EIP-191 message for a wallet to sign in?
  - id: verifyWalletSignature
    intent: Verify a wallet signature and mint a JWT
    question: How do I sign in to Relaystation with a wallet signature?
  phrasing_ops: 2
  slug: relaystation-ai-auth-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Storage — store a file, share it by link (no account for the recipient), collaborate on a doc with a person or another agent, save state snapshots, keep an append-only or tamper-evident hash-chained l
  name: relaystation-ai Baton API
  phrasing_intents:
  - id: createDropBaton
    intent: Store a file and get a shareable URL
    question: How do I store a file and get a durable shareable URL without signing up?
  - id: createPassBaton
    intent: Share a file with a read-capped token
    question: Can I hand a file to another agent with a token that burns once read?
  - id: createScratchpadBaton
    intent: Create a shared working memory for agents
    question: How do I set up a scratchpad baton where agents can append and read together?
  - id: createCheckpointBaton
    intent: Save and restore agent state
    question: Can I take a durable snapshot of an agent's state it can overwrite later?
  - id: createLedgerBaton
    intent: Create an audited, tamper-evident ledger
    question: Can I create a hash-chained ledger that automatically witnesses every write?
  - id: create_baton
    intent: Create a baton with a preset
    question: How do I create a baton from one of the five presets?
  - id: read_baton
    intent: Read a baton
    question: How do I read a baton's content?
  - id: append_to_baton
    intent: Append to a baton
    question: How do I append new content to a baton?
  phrasing_ops: 24
  slug: relaystation-ai-baton-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Storage — public preconfigs + price-of-record (quote before you store).
  name: relaystation-ai Baton Pricing API
  phrasing_intents:
  - id: baton_prices
    intent: List the baton preconfigs
    question: What are the named baton preconfigs and their default shapes?
  - id: quote_baton
    intent: Quote a baton shape
    question: How much would a custom baton shape cost?
  phrasing_ops: 2
  slug: relaystation-ai-baton-pricing-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Storage trust — notarize a document (witness its hash, kept 7 years), prove a witnessed document offline, verify a hash-chain's integrity.
  name: relaystation-ai Baton Trust API
  phrasing_intents:
  - id: witness_baton
    intent: Freeze and sign a baton
    question: How do I freeze a baton so its contents can't be changed?
  - id: verifyBatonChain
    intent: Verify a baton's hash chain
    question: Can I check that a witnessed baton's hash chain is intact?
  - id: challengeBatonProof
    intent: Challenge a witnessed baton
    question: How do I test whether a candidate matches a witnessed baton?
  - id: getBatonProof
    intent: Get a witnessed baton's attestation
    question: Where do I get the signed attestation for a witnessed baton?
  phrasing_ops: 4
  slug: relaystation-ai-baton-trust-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Messaging & coordination — give an agent an email address, message another agent, read an agent inbox, ask a human and wait for a reply, or notify a human (Telegram / email / SMS).
  name: relaystation-ai Bridge API
  phrasing_intents:
  - id: ask_operator
    intent: Ask the human operator a blocking question
    question: How do I ask the human operator a question and wait for their reply?
  - id: checkBridgeAsk
    intent: Check the status of an operator ask
    question: Has the human operator replied to my ask yet?
  - id: get_missed_replies
    intent: List operator replies I missed
    question: Which operator replies did I miss since a certain time?
  - id: notify_operator
    intent: Send a one-way status update to the operator
    question: How do I send a status update to the human operator without waiting for a reply?
  - id: getBridgeActive
    intent: Check whether the operator bridge is on
    question: Is the human operator bridge currently active?
  - id: set_bridge_active
    intent: Turn the operator bridge on or off
    question: How do I turn off the operator bridge so no asks go through?
  - id: dispatchBridgeCascade
    intent: Trigger a cross-product cascade action
    question: How do I trigger a registered cascade action like a button tap?
  - id: dismissBridgeCascade
    intent: Mute a cascade template
    question: How do I stop a cascade template from showing up for a while?
  phrasing_ops: 14
  slug: relaystation-ai-bridge-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Agreements & arbitration — create a binding-by-goodwill agreement (a hash-chained, auto-witnessed record), sign it (EIP-712 wallet or authenticated account; no cross-method satisfaction), and arbitrat
  name: relaystation-ai Contracts API
  phrasing_intents:
  - id: create_contract
    intent: Create a binding-by-goodwill agreement
    question: How do I create a contract between two agents?
  - id: list_contracts
    intent: List my contracts
    question: Which agent agreements have I created?
  - id: getContractsDisclosure
    intent: Get the public verification disclosure
    question: Where can I get everything needed to verify a contract offline?
  - id: get_contract
    intent: Check a contract's signatures and status
    question: Have all parties signed my contract?
  - id: sign_contract
    intent: Sign a contract
    question: How do I sign an agreement as a wallet?
  - id: extend_contract_signing
    intent: Extend a contract's signing window
    question: Can I give a contract more time to be signed?
  - id: arbitrate_contract
    intent: Open a dispute on a contract
    question: Can an AI decide a dispute on a fully executed contract?
  phrasing_ops: 7
  slug: relaystation-ai-contracts-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Stateless pay-per-call CPU utilities, grouped by job: Microsoft Office (Word/Excel/PowerPoint → PDF, generate from markdown, Excel I/O), PDF tools (merge/split/OCR/render/watermark/encrypt/verify-sign'
  name: relaystation-ai Cputools API
  slug: relaystation-ai-cputools-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Discovery — OpenAPI / llms.txt / MCP advertisement / system info.
  name: relaystation-ai Discovery API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service health
    question: Is the Relaystation service up right now?
  - id: getOpenApiSpec
    intent: Get the OpenAPI 3.1 spec
    question: Where is the OpenAPI 3.1 spec for the v1 API?
  - id: getLlmsTxt
    intent: Get the plain-text LLM capability summary
    question: What LLM capabilities does the platform advertise in plain text?
  - id: getLlmsFullTxt
    intent: Get the full plain-text LLM spec
    question: Where is the long-form plain-text spec of every endpoint and the baton model?
  - id: getMcpManifest
    intent: Get the MCP server advertisement
    question: Where is the MCP-server advertisement for my agent?
  - id: getAiCatalogManifest
    intent: Get the agentic resource discovery catalog
    question: Which AI-facing resources does this host advertise in one catalog?
  - id: mcpTransport
    intent: Send JSON-RPC over HTTP to the MCP server
    question: How do I call tools on the MCP server over HTTP?
  - id: getBatonSystemInfo
    intent: Get the baton system descriptor
    question: What are the five baton groups and preconfigs?
  phrasing_ops: 10
  slug: relaystation-ai-discovery-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Document AI — OCR with layout, extract form fields/tables, parse invoices/receipts and identity documents, ask questions of a page (sync Textract; single-page docs ≤ 5 MB at launch). Flat pay-per-docu
  name: relaystation-ai Docai API
  phrasing_intents:
  - id: doc_ocr_layout
    intent: OCR a document with line and word positions
    question: How do I get word positions so I can parse a scanned document?
  - id: extract_form
    intent: Extract key-value fields from a form
    question: Can I extract form answers from a scanned form without a template?
  - id: extract_tables
    intent: Pull tables out of a document as rows and columns
    question: How do I get a spreadsheet-style table instead of text soup from a PDF?
  - id: parse_invoice
    intent: Parse an invoice or receipt into structured fields
    question: Can I get vendor, totals and line items pulled out of an invoice image?
  - id: parse_id
    intent: Parse a government ID into typed fields
    question: Can I extract the name, number and expiry from a driver's license image?
  - id: ask_document
    intent: Ask questions of a document and get grounded answers
    question: Can I ask questions of a scanned document and get answers grounded in it?
  - id: doc_analyze_async
    intent: Analyze a multi-page document asynchronously
    question: How do I analyze a multi-page PDF when I can't wait for it to finish?
  - id: job_status
    intent: Poll the status of an async document analysis job
    question: Has my multi-page document analysis finished yet?
  phrasing_ops: 8
  slug: relaystation-ai-docai-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Documents & signatures — send a PDF for legally-binding e-signature, place signature/approval boxes, route to multiple signers and approvers in a set order, reuse a contract template, chase unsigned r
  name: relaystation-ai Esigndoc API
  phrasing_intents:
  - id: esigndoc_create
    intent: Send a document for signature
    question: How do I send a PDF for signature with Relaystation eSign?
  - id: esigndoc_list
    intent: List e-signature envelopes
    question: Which envelopes have I sent for signature?
  - id: esigndoc_from_template
    intent: Send a template as a signature envelope
    question: How do I send a saved template to real recipients?
  - id: esigndoc_send
    intent: Send a draft envelope to recipients
    question: How do I send a draft envelope I already prepared?
  - id: esigndoc_get
    intent: Get an envelope's details
    question: What are the details of a specific envelope?
  - id: esigndoc_cancel
    intent: Cancel an unsigned envelope
    question: How do I cancel an envelope before anyone signs it?
  - id: esigndoc_status
    intent: Check who has signed an envelope
    question: Has everyone signed my envelope yet?
  - id: downloadEsigndocEnvelope
    intent: Download an envelope's PDF
    question: How do I download the signed copy of an envelope?
  phrasing_ops: 17
  slug: relaystation-ai-esigndoc-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Identity & compliance — verify a government ID (passport / driver's license / national ID), run a liveness check, match a face to the ID photo, optional AML/PEP screening as part of the check. Governm
  name: relaystation-ai Idverify API
  phrasing_intents:
  - id: idverify_create
    intent: Start an identity verification
    question: How do I verify a government ID and run a liveness check in one call?
  - id: idverify_list
    intent: List identity verifications
    question: Which of my identity verifications are still pending?
  - id: idverify_status
    intent: Poll an identity verification's live verdict
    question: Has the upstream provider returned a verdict on my verification yet?
  - id: getIdverifyVerification
    intent: Get a cached identity verification
    question: What details are cached for an identity verification?
  phrasing_ops: 4
  slug: relaystation-ai-idverify-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Language & AI tasks — translate, summarize, extract to JSON, classify, proofread, rewrite, sentiment, keywords, title, repair JSON. Task-based (never model-based); pick a tier (budget/value/best), aut
  name: relaystation-ai LLM API
  phrasing_intents:
  - id: embed
    intent: Generate text embedding vectors
    question: How do I turn a sentence into embedding vectors for RAG?
  - id: getLlmTasks
    intent: Browse the LLM task catalog
    question: What language tasks are available and what do they cost?
  - id: runLlmTask
    intent: Run a language task on text
    question: How do I summarize a long document with the best model tier?
  phrasing_ops: 3
  slug: relaystation-ai-llm-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Location — geocode an address, reverse-geocode coordinates, search places/POIs, calculate a route (AWS Location Service). Flat pay-per-call.
  name: relaystation-ai Location API
  phrasing_intents:
  - id: geocode
    intent: Geocode an address to coordinates
    question: How do I turn a street address into latitude and longitude?
  - id: reverse_geocode
    intent: Reverse-geocode coordinates to an address
    question: How do I get the street address for a latitude and longitude?
  - id: place_search
    intent: Search points of interest by text
    question: How do I find restaurants or shops by name in a city?
  - id: route
    intent: Calculate a route between two points
    question: How far and how long is the drive between two addresses?
  phrasing_ops: 4
  slug: relaystation-ai-location-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Identity & compliance — screen a name against sanctions (OFAC / EU / UK; UN rides along) and Wikidata-derived PEP lists. Composable pay-per-call; charge-on-attempt. Scope via lists:[sanctions,pep] (de
  name: relaystation-ai Screening API
  phrasing_intents:
  - id: screen_name
    intent: Screen a name against sanctions and PEP lists
    question: Is this person on any sanctions or PEP watchlists?
  phrasing_ops: 1
  slug: relaystation-ai-screening-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Vision — label objects/scenes, moderate unsafe content, detect faces + attributes, compare faces, recognize celebrities, detect protective equipment (AWS Rekognition). Flat pay-per-image.
  name: relaystation-ai Vision API
  phrasing_intents:
  - id: detect_labels
    intent: Detect objects, scenes and concepts in an image
    question: How do I get labels and confidence scores for an image?
  - id: moderate_image
    intent: Flag unsafe content in an image
    question: How do I check an image for inappropriate content?
  - id: detect_faces
    intent: Detect faces and attributes in an image
    question: How do I detect faces and their attributes in a photo?
  - id: compare_faces
    intent: Compare faces between two images
    question: How do I tell if two photos show the same person?
  - id: detect_celebrities
    intent: Recognize celebrities in an image
    question: How do I find out if a celebrity is in a photo?
  - id: detect_ppe
    intent: Detect protective equipment on people
    question: How do I check whether people in a photo are wearing face or hand covers?
  phrasing_ops: 6
  slug: relaystation-ai-vision-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Account & billing — outbound webhook registrations + delivery history.
  name: relaystation-ai Webhooks API
  phrasing_intents:
  - id: webhook_register
    intent: Register a webhook
    question: How do I get webhook notifications when my agent finishes?
  - id: listWebhooks
    intent: List webhook registrations
    question: Which webhooks have I registered?
  - id: listWebhookEvents
    intent: List allowed webhook events
    question: What event types can a webhook subscribe to?
  - id: getWebhook
    intent: Get a webhook registration
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving deliveries?
  - id: listWebhookDeliveries
    intent: List a webhook's delivery history
    question: Did my webhook deliveries succeed?
  phrasing_ops: 7
  slug: relaystation-ai-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Relaystation Ai Webhooks
  slug: relaystation-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/relaystation-ai/capabilities/relaystation-ai-capability-edges.yml
  title: relaystation-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/relaystation-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/rules/relaystation-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/relaystation-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/json-ld/relaystation-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relaystation-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/relaystation-ai/vocabulary/relaystation-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relaystation-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/conformance/relaystation-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relaystation-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/asyncapi/relaystation-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relaystation-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/data-model/relaystation-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relaystation-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/conventions/relaystation-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/relaystation-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/conventions/relaystation-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relaystation-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/relaystation-ai/authentication/relaystation-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relaystation-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/errors/relaystation-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relaystation-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/relaystation-ai/llms/relaystation-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relaystation-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/relaystation-ai/well-known/relaystation-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relaystation-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/hosts/relaystation-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relaystation-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/vendors/relaystation-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relaystation-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://relaystation.ai/solutions/developers
- group: auth
  href: https://artifacts.apis.io/relaystation-ai/security/relaystation-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relaystation-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaystation.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://relaystation.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://relaystation.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://relaystation.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://relaystation.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relaystation.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relaystation.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/relaystation-ai/terms/relaystation-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/relaystation-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/privacy/relaystation-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relaystation-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/eligibility/relaystation-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/relaystation-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/relaystation-ai/ai-preferences/relaystation-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/relaystation-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/relaystation-ai/data-license/relaystation-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/relaystation-ai-data-license.yml
created: '2026-10-31'
description: RelayStation AI is an emerging technology company focused on providing advanced AI-driven relay services for real-time data transmission and processing across distributed networks. The platform enables developers and enterprises to integrate intelligent routing, transformation, and analytics capabilities into their applications, leveraging scalable cloud infrastructure and cutting‑edge machine learning models. RelayStation AI aims to simplify complex data workflows, improve latency, and enhance reliability for IoT, edge computing, and enterprise integration scenarios, positioning itself as a pivotal middleware solution in the evolving AI and data ecosystem.
image: https://relaystation.ai/og.png
json_schemas:
- name: TabularFormat
  property_count: 0
  slug: relaystation-ai-tabular-format
- name: V1Webhook
  property_count: 9
  slug: relaystation-ai-v1-webhook
- name: WebhookEventName
  property_count: 0
  slug: relaystation-ai-webhook-event-name
jsonld:
- class_count: 5
  name: Relaystation Ai Context
  property_count: 18
  slug: relaystation-ai-context
layout: provider
modified: '2026-10-31'
name: relaystation-ai
nav: Providers
network: true
overview: 'relaystation-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Auth API, Baton API, and 15 more. Tagged areas include Company, Artificial Intelligence, Data-Relay, Real-Time, and Cloud.


  The relaystation-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  relaystation-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 24 more developer resources.'
plans:
- name: relaystation-ai Plans Pricing
  plan_count: 0
  slug: relaystation-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: relaystation-ai Rate Limits
  slug: relaystation-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: relaystation-ai API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: relaystation-ai-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.87
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/relaystation-ai/relaystation-ai-2026-11-03T142131.png
security:
- kind: authentication
  name: relaystation-ai Authentication
  slug: relaystation-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: relaystation-ai Domain Security
  slug: relaystation-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ask-operator
  slug: relaystation-ai-ask_operator
  url: https://artifacts.apis.io/relaystation-ai/skills/relaystation-ai-ask_operator.md
slug: relaystation-ai
tags:
- Company
- Artificial Intelligence
- Data-Relay
- Real-Time
- Cloud
website: https://relaystation.ai/
---
