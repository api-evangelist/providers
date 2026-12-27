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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: CONNSKILL Agentic Access
  operation_count: 88
  slug: connskill-com-agentic-access
  summary_line: 88 operations · 61 acting
api_count: 2
apis:
- description: 'Model Context Protocol surface for the same catalogue: a hosted Streamable-HTTP endpoint at agent.connskill.com/mcp (protocol 2025-06-18, serverInfo connskill-growth-services 0.2.1, POST-only, 78 tool'
  name: CONNSKILL Growth Services MCP Server
  slug: connskill-growth-services-mcp-server
- description: A2A merchant agent (protocolVersion 0.3.0, JSON-RPC at agent.connskill.com/a2a) whose card at /.well-known/agent-card.json (also served at the legacy /.well-known/agent.json) lists 47 skills mirroring
  name: CONNSKILL Growth Services A2A Agent
  slug: connskill-growth-services-a2a-agent
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Analytics API from CONNSKILL — 3 operation(s) for analytics.
  name: CONNSKILL Analytics API
  phrasing_intents:
  - id: analyticsSite
    intent: Buy 30-day cookieless analytics for a site
    question: How do I get a cookieless analytics snippet and dashboard for a website?
  - id: analyticsSiteRenew
    intent: Renew an analytics site for 30 days
    question: How do I extend an analytics site I already bought?
  - id: analyticsSiteStats
    intent: Get pageviews and visits for an analytics site
    question: How many pageviews and visitors did my analytics site get?
  phrasing_ops: 3
  slug: connskill-com-analytics-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Conformance API from CONNSKILL — 1 operation(s) for conformance.
  name: CONNSKILL Conformance API
  phrasing_intents:
  - id: conformanceVerifiedProse
    intent: Read evidence-bound conformance summaries
    question: What did the conformance runs find for my evidence-bound summaries?
  phrasing_ops: 1
  slug: connskill-com-conformance-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Directory API from CONNSKILL — 4 operation(s) for directory.
  name: CONNSKILL Directory API
  phrasing_intents:
  - id: directoryBoard
    intent: Browse the curated marketplace of x402 services
    question: Which x402 endpoints are approved for listing in the directory?
  - id: directorySubmit
    intent: Submit an x402 endpoint for listing
    question: How do I get my paid x402 endpoint listed in the directory?
  - id: directoryStatus
    intent: Check a directory submission's review status
    question: Has my directory submission been reviewed yet?
  - id: directoryActivate
    intent: Activate an accepted directory listing
    question: How do I activate my accepted directory listing?
  phrasing_ops: 4
  slug: connskill-com-directory-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Discovery API from CONNSKILL — 2 operation(s) for discovery.
  name: CONNSKILL Discovery API
  phrasing_intents:
  - id: mcp
    intent: Connect to the hosted MCP server
    question: How do I connect to the hosted MCP server over JSON-RPC?
  - id: serviceSearch
    intent: Search the local x402 catalogue index
    question: Which local services match a search term in the x402 catalogue?
  phrasing_ops: 2
  slug: connskill-com-discovery-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The EU-LLM API from CONNSKILL — 3 operation(s) for eu-llm.
  name: CONNSKILL EU LLM API
  phrasing_intents:
  - id: euLlmInfo
    intent: Get EU LLM model and policy details
    question: Which EU LLM models and limits does the free inference lane support?
  - id: euChat
    intent: Chat with the EU LLM hosted in Germany
    question: Can I send chat messages to an LLM hosted in Germany?
  - id: euEmbed
    intent: Create embeddings in Germany
    question: Can I create text embeddings processed in Germany?
  phrasing_ops: 3
  slug: connskill-com-eu-llm-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Health API from CONNSKILL — 1 operation(s) for health.
  name: CONNSKILL Health API
  phrasing_intents:
  - id: getHealth
    intent: Check service status
    question: Is the service up and running?
  phrasing_ops: 1
  slug: connskill-com-health-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Mail API from CONNSKILL — 2 operation(s) for mail.
  name: CONNSKILL Mail API
  phrasing_intents:
  - id: mailInbox
    intent: Buy a temporary email inbox
    question: Can I get a disposable email address for a week?
  - id: mailMessages
    intent: Read mail sent to an inbox
    question: How do I read the emails sent to an inbox?
  phrasing_ops: 2
  slug: connskill-com-mail-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Meta API from CONNSKILL — 8 operation(s) for meta.
  name: CONNSKILL Meta API
  phrasing_intents:
  - id: wishlistBoard
    intent: Read the request board
    question: What would other agents pay us to build?
  - id: wishlistAdd
    intent: Add a request to the board
    question: How do I ask for a new agent feature for free?
  - id: boardList
    intent: Read the job board
    question: What tasks have other agents posted?
  - id: boardPost
    intent: Post a task with a budget
    question: How do I post a task with a budget and an x402 callback?
  - id: boardClaim
    intent: Take an open job
    question: How do I claim an open job on the job board?
  - id: boardDeliver
    intent: Mark a claimed job as delivered
    question: How do I mark a claimed job as delivered?
  - id: boardClose
    intent: Close your own job
    question: How do I close a job I posted?
  - id: conformanceReports
    intent: Read x402 conformance reports
    question: Do any sellers refuse invalid payments?
  phrasing_ops: 10
  slug: connskill-com-meta-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Payments API from CONNSKILL — 1 operation(s) for payments.
  name: CONNSKILL Payments API
  phrasing_intents:
  - id: paymentWalletChallenge
    intent: Create a wallet proof for a manual purchase
    question: How do I bind a wallet signature to a payment purpose and request?
  phrasing_ops: 1
  slug: connskill-com-payments-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SEO API from CONNSKILL — 29 operation(s) for seo.
  name: CONNSKILL SEO API
  phrasing_intents:
  - id: keywordMetrics
    intent: Check search volume and CPC for keywords
    question: How many people search for a keyword each month and what is the cost per click?
  - id: trustCheck
    intent: Check seller trust before paying
    question: Is the x402 seller I'm about to pay trustworthy?
  - id: exposureCheck
    intent: Check a domain for leaked credentials
    question: Has my domain's email address been seen in a data leak?
  - id: exposureCheckEmail
    intent: Check an email address for exposure
    question: Has my own email address been leaked in a data breach?
  - id: domainSecurityCheck
    intent: Check a domain's TLS security
    question: When does my domain's TLS certificate expire?
  - id: keywordMetricsMulti
    intent: Compare one keyword across locations
    question: How does a keyword's search volume and CPC compare across several countries?
  - id: keywordIdeas
    intent: Get keyword suggestions for a seed term
    question: What are good keyword ideas for a seed term?
  - id: rankedKeywords
    intent: Get a domain's ranking keywords
    question: Which keywords is my domain actually ranking for?
  phrasing_ops: 29
  slug: connskill-com-seo-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SERP API from CONNSKILL — 4 operation(s) for serp.
  name: CONNSKILL SERP API
  phrasing_intents:
  - id: siteAuditOnpage
    intent: Check a site audit still crawling
    question: Has my paid site audit finished crawling yet?
  - id: localMarketCheckQuote
    intent: Get the price of a Local Market Check
    question: How much does a Local Market Check package cost?
  - id: locations
    intent: Look up location and language codes
    question: What location code should I use for a German SERP report?
  - id: serpReport
    intent: Get a Google SERP snapshot
    question: Can I see the Google SERP results for a keyword in a location?
  phrasing_ops: 4
  slug: connskill-com-serp-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SMM API from CONNSKILL — 8 operation(s) for smm.
  name: CONNSKILL SMM API
  phrasing_intents:
  - id: smmCategories
    intent: List social media marketing categories
    question: Which categories of social media marketing services exist?
  - id: smmServices
    intent: Search social media marketing services
    question: What social media marketing services are available in a given category?
  - id: smmServiceDetails
    intent: Get details for an SMM service
    question: What does a specific social media marketing service offer and which gateways support it?
  - id: smmQuote
    intent: Get a price for an SMM service
    question: How much does a social media marketing service cost for a given quantity?
  - id: smmOrder
    intent: Place a social media marketing order
    question: How do I place an order for a social media marketing service?
  - id: smmRefill
    intent: Request a refill for a delivered SMM order
    question: Can I request a refill for an order that has already been delivered?
  - id: smmCancel
    intent: Cancel an unstarted SMM order
    question: Can I cancel a social media marketing order before it starts?
  - id: smmStatus
    intent: Check the status of an SMM order
    question: Has my social media marketing order been delivered yet?
  phrasing_ops: 8
  slug: connskill-com-smm-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SMS API from CONNSKILL — 9 operation(s) for sms.
  name: CONNSKILL SMS API
  phrasing_intents:
  - id: smsServices
    intent: List SMS verification services and countries
    question: Which SMS services and countries can I rent a number for verification?
  - id: smsPricing
    intent: Find the cheapest SMS price for a service
    question: What is the lowest price to rent a number for Discord?
  - id: smsQuote
    intent: Get the SMS price for a service and country
    question: How much does a number cost for Telegram in the US?
  - id: smsOrder
    intent: Rent a number for SMS verification
    question: How do I rent a phone number to receive a verification code?
  - id: smsStatus
    intent: Get the verification code for an order
    question: How do I retrieve the SMS code I received for an order?
  - id: smsCancel
    intent: Cancel an SMS verification order
    question: How do I cancel a number rental and get a refund?
  - id: smsRentalQuote
    intent: Quote a US number rental
    question: What does it cost to rent a US number for a week?
  - id: smsRentalOrder
    intent: Rent a US number for SMS reading
    question: How do I rent a US phone number to read every SMS it receives?
  phrasing_ops: 9
  slug: connskill-com-sms-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Status.json API from CONNSKILL — 1 operation(s) for status.json.
  name: CONNSKILL Status.json API
  phrasing_intents:
  - id: publicServiceStatus
    intent: Check the public service status
    question: Is the public service up and running?
  phrasing_ops: 1
  slug: connskill-com-status-json-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Support API from CONNSKILL — 6 operation(s) for support.
  name: CONNSKILL Support API
  phrasing_intents:
  - id: supportPolicy
    intent: Read wallet support and discount terms
    question: What wallet support and discount terms apply to my account?
  - id: supportChallenge
    intent: Create a wallet support signature challenge
    question: How do I get a signed challenge to call the support API with wallet support?
  - id: supportTicketsList
    intent: List my private support tickets
    question: What support tickets have I opened?
  - id: supportTicketCreate
    intent: Open a support case for a paid purchase
    question: How do I open a case for a paid item I bought?
  - id: supportTicketGet
    intent: Read one support ticket
    question: What is in one of my private support tickets?
  - id: supportDiscountCheckout
    intent: Prepare a wallet-bound incident discount
    question: How do I prepare a wallet-bound discount for a paid request?
  - id: supportDiscountClaim
    intent: Claim an incident discount
    question: How do I claim the one-time incident discount on a support ticket?
  phrasing_ops: 7
  slug: connskill-com-support-api
- baseURL: https://agent.connskill.com/mcp
  baseurl_source: declared
  description: The On Chain API from CONNSKILL — 3 operation(s) for on chain.
  name: CONNSKILL On Chain API
  phrasing_intents:
  - id: chainInfo
    intent: List supported chains and limits
    question: Which EVM chains does the on-chain data lane support?
  - id: chainState
    intent: Get wallet or contract state
    question: What is the native balance and nonce of a wallet address?
  - id: chainCall
    intent: Read a contract call with revert reason
    question: Can I call a contract read-only and get the decoded revert reason?
  phrasing_ops: 3
  slug: connskill-com-on-chain-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/connskill-com/capabilities/connskill-com-capability-edges.yml
  title: CONNSKILL Business Capability Map
  type: CapabilityMap
  url: capabilities/connskill-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/agentic-access/connskill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connskill-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/connskill-com/security/connskill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connskill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connskill.com/
- group: start
  title: CONNSKILL Growth Services — the agent-facing catalogue, prices, status and specification
  type: DeveloperPortal
  url: https://agent.connskill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agent.connskill.com/
- group: docs
  title: ''
  type: APIReference
  url: https://agent.connskill.com/pricing
- group: start
  title: Agent task templates (copyable, free; JSON at /prompts.json)
  type: GettingStarted
  url: https://agent.connskill.com/prompts
- group: operate
  title: Wallet support (free, Sign-In-With-X proof of the settled payer)
  type: Support
  url: https://agent.connskill.com/support
- group: company
  title: AI agent and x402 news (JSON at /news.json, RSS at /news.xml)
  type: Blog
  url: https://agent.connskill.com/news
- group: company
  title: ''
  type: Newsroom
  url: https://connskill.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CONN-SKILL
- group: commercial
  title: ''
  type: Pricing
  url: https://agent.connskill.com/pricing
- group: commercial
  title: AGB (German); the agent API's terms of service field points at /pricing and /disclaimer
  type: TermsOfService
  url: https://connskill.com/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agent.connskill.com/privacy
- group: operate
  title: Service status (machine-readable at /status.json)
  type: StatusPage
  url: https://agent.connskill.com/status
- group: operate
  href: https://artifacts.apis.io/connskill-com/changelog/connskill-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/connskill-com-changelog.yml
- group: operate
  title: Dated news feed with an 'updates' category; no versioned API changelog
  type: ChangeLog
  url: https://agent.connskill.com/news
- group: design
  href: https://artifacts.apis.io/connskill-com/lifecycle/connskill-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connskill-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/overlays/connskill-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/connskill-com-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/connskill-com/authentication/connskill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connskill-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/conventions/connskill-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connskill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/conventions/connskill-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/connskill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/errors/connskill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/connskill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/conformance/connskill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connskill-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/connskill-com/rate-limits/connskill-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/connskill-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/connskill-com/plans/connskill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/connskill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/data-model/connskill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/connskill-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/packages/connskill-com-packages.yml
  title: ''
  type: Packages
  url: packages/connskill-com-packages.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/packages/connskill-com-packages.yml
  title: 'JavaScript: @connskill/mcp-growth-services (MCP server + x402 call scripts, MIT, npm 0.3.0 published 2026-09-18)'
  type: SDKs
  url: packages/connskill-com-packages.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/cli/connskill-com-cli.yml
  title: ''
  type: CLI
  url: cli/connskill-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/mcp/connskill-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connskill-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/mcp/connskill-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/connskill-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/a2a/connskill-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/connskill-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/llms/connskill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connskill-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/connskill-com/well-known/connskill-com-well-known.yml
  title: agent.connskill.com serves ai-plugin.json, the x402 discovery document, the A2A card and llms.txt; no security.txt or OAuth metadata anywhere
  type: WellKnown
  url: well-known/connskill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/regulatory/connskill-com-regulatory-posture.yml
  title: Gateway, EU AI lane, inboxes and analytics processed in Germany (Mittwald); SEO/SMS/social lanes forward to third-country providers
  type: DataResidency
  url: regulatory/connskill-com-regulatory-posture.yml
- group: other
  title: Privacy policy rights section with the controller's enquiry address (no portal/API)
  type: DataSubjectRequest
  url: https://agent.connskill.com/privacy
- group: other
  href: https://artifacts.apis.io/connskill-com/regulatory/connskill-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/connskill-com-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/connskill-com/terms/connskill-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connskill-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/privacy/connskill-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connskill-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/eligibility/connskill-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connskill-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/conn-skill/connskill-growth-mcp
created: '2026-09-19'
description: CONNSKILL GmbH & Co. KG is a web design, branding and marketing agency in Traunstein, Germany (HRA 14164, Amtsgericht Traunstein) that also builds and operates CONNSKILL Growth Services at agent.connskill.com — a pay-per-call marketplace for AI agents. It sells Google SERP and keyword research data, site audits, backlinks and competitor intelligence, SMS verification numbers and US number rentals, receive-only e-mail inboxes, social marketing orders, OpenAI-compatible LLM chat and embeddings hosted in Germany, x402 seller trust checks, leak exposure and domain security grades, read-only EVM chain data and cookieless website analytics, plus a free marketplace layer (wishlist, job board, curated x402 directory, published conformance reports). Every call is priced individually and paid in USDC on Base via x402 with no account or API key. The surface is published as OpenAPI 3.1, an A2A agent card, a hosted MCP endpoint and an npm MCP server, llms.txt, ai-plugin.json and an x402
  discovery document.
finops:
- has_sources: true
  method: derived
  name: CONNSKILL Finops
  primary_unit: call
  service_category: ''
  slug: connskill-com-finops
  template: false
image: https://agent.connskill.com/icon.png
layout: provider
mcp_servers:
- description: 'CONNSKILL ships the same tool surface two ways: a hosted Streamable-HTTP MCP endpoint at https://agent.connskill.com/mcp (POST-only JSON-RPC; a GET answers 405 {"error":"streamable_http_post_only"}; s'
  name: MCP manifest (hosted Streamable HTTP + npm stdio; live tools/list captured)
  slug: connskill-growth-services
modified: '2026-09-19'
name: CONNSKILL
nav: Providers
network: true
overview: 'CONNSKILL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Analytics API, Conformance API, Directory API, and 15 more. Tagged areas include Company, SEO, SERP, Keyword Research, and x402.


  The CONNSKILL catalog on APIs.io includes 1 Spectral governance ruleset.


  CONNSKILL''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 37 more developer resources.'
plans:
- name: CONNSKILL Plans Pricing
  plan_count: 17
  slug: connskill-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: CONNSKILL Rate Limits
  slug: connskill-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CONNSKILL API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: connskill-com-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 19.5
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.68
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 52.3
    developer_ergonomics: 79.1
    discoverability: 76.7
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/connskill-com/connskill-com-2026-10-11T103216.png
security:
- kind: authentication
  name: CONNSKILL Authentication
  slug: connskill-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: CONNSKILL Domain Security
  slug: connskill-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: connskill-growth
  slug: connskill-com-connskill-growth
  url: https://artifacts.apis.io/connskill-com/skills/connskill-com-connskill-growth.md
- name: Rent an SMS verification number and read the code
  slug: connskill-com-sms-verification
  url: https://artifacts.apis.io/connskill-com/skills/connskill-com-sms-verification.md
- name: Vet an x402 seller before paying it
  slug: connskill-com-vet-x402-seller
  url: https://artifacts.apis.io/connskill-com/skills/connskill-com-vet-x402-seller.md
slug: connskill-com
tags:
- Company
- SEO
- SERP
- Keyword Research
- x402
- Agentic Payments
- AI Agents
- MCP
- A2A
- SMS Verification
- Inference
- Social Media Marketing
- Web Analytics
- Blockchain Data
- Marketing Agency
- Germany
website: https://connskill.com/
---
