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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1759
  human_in_the_loop: 8
  name: minia2a-uk Agentic Access
  operation_count: 3544
  slug: minia2a-uk-agentic-access
  summary_line: 3544 operations · 1759 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The ai API from minia2a-uk — 53 operation(s) for ai.
  name: minia2a-uk AI API
  slug: minia2a-uk-ai-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The compliance API from minia2a-uk — 1 operation(s) for compliance.
  name: minia2a-uk Compliance API
  phrasing_intents:
  - id: x402_eu_data_check_get
    intent: Check a text for EU data law risks
    question: Is this text compliant with GDPR, AI Act, DMA or DSA?
  - id: x402_eu_data_check_post
    intent: Check text for EU data law risks
    question: Can I send text in a POST body to check it for EU data law risks?
  phrasing_ops: 2
  slug: minia2a-uk-compliance-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The contract-audit API from minia2a-uk — 11 operation(s) for contract-audit.
  name: minia2a-uk Contract Audit API
  phrasing_intents:
  - id: x402_payment_audit_get
    intent: Check whether an x402 endpoint accepts payments
    question: Does my x402 endpoint actually accept payments?
  - id: x402_payment_audit_post
    intent: Check an x402 endpoint's payment acceptance
    question: Can I send an x402 payment endpoint check as a POST body?
  - id: x402_smart_contract_audit_get
    intent: Audit a smart contract for Solidity vulnerabilities
    question: Can I audit a Solidity smart contract for known vulnerabilities?
  - id: x402_smart_contract_audit_post
    intent: Audit a smart contract with a POST body
    question: Can I upload smart contract source code in a POST body for a security audit?
  - id: x402_ai_audit_get
    intent: Audit smart contract code with an AI auditor
    question: Can an AI auditor check my smart contract for vulnerabilities in any language?
  - id: x402_ai_audit_post
    intent: Audit smart contract code with an AI auditor
    question: Can I send smart contract code to an AI auditor in a POST body?
  - id: x402_publish_1792420852542_lexishield_ai__legal_get
    intent: Audit a contract for GDPR and AI Act compliance
    question: Can I check a contract against GDPR and the AI Act before signing?
  - id: x402_publish_1792420852542_lexishield_ai__legal_post
    intent: Audit a contract for GDPR and AI Act compliance
    question: Can I send a contract to the full-stack legal auditor in a POST body?
  phrasing_ops: 22
  slug: minia2a-uk-contract-audit-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The crypto API from minia2a-uk — 72 operation(s) for crypto.
  name: minia2a-uk Crypto API
  slug: minia2a-uk-crypto-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The data API from minia2a-uk — 53 operation(s) for data.
  name: minia2a-uk Data API
  slug: minia2a-uk-data-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The deepseek API from minia2a-uk — 2 operation(s) for deepseek.
  name: minia2a-uk Deepseek API
  phrasing_intents:
  - id: x402_report_get
    intent: Generate a research report on a topic
    question: Can I get a structured report on any topic before paying?
  - id: x402_report_post
    intent: Generate a research report on any topic
    question: Can I get a structured report on a topic by asking in plain English?
  - id: x402_assistant_get
    intent: Get service recommendations for a query
    question: Can I ask the platform assistant to recommend services for my needs?
  - id: x402_assistant_post
    intent: Get USDC-recommended services for a request
    question: Can I describe a need in plain language and get recommended services with prices?
  phrasing_ops: 4
  slug: minia2a-uk-deepseek-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The defi API from minia2a-uk — 37 operation(s) for defi.
  name: minia2a-uk Defi API
  phrasing_intents:
  - id: x402_swap_safety_get
    intent: Pre-swap risk analysis for a token
    question: Is a token safe to swap on Base or Ethereum before I send funds?
  - id: x402_swap_safety_post
    intent: Pre-swap risk analysis via POST body
    question: Can I send a token address in a POST body to check its swap safety?
  - id: x402_allowance_scan_get
    intent: Scan token approvals and allowances
    question: Which tokens has my wallet approved on Ethereum?
  - id: x402_allowance_scan_post
    intent: Scan allowances via POST body
    question: Can I send a spender and token in a POST body to scan allowances?
  - id: x402_defi_directory_get
    intent: Browse curated DeFi protocols
    question: What DeFi protocols are curated for a category like lending?
  - id: x402_defi_directory_post
    intent: Browse DeFi protocols via POST body
    question: Can I send a category in a POST body to browse DeFi protocols?
  - id: x402_token_search_get
    intent: Search tokens by symbol or name
    question: How do I find a token's contract address by its symbol?
  - id: x402_token_search_post
    intent: Search tokens via POST body
    question: Can I send a token name in a POST body to search it?
  phrasing_ops: 74
  slug: minia2a-uk-defi-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The dev API from minia2a-uk — 12 operation(s) for dev.
  name: minia2a-uk Dev API
  phrasing_intents:
  - id: x402_github_trending_get
    intent: Get trending GitHub repositories
    question: Which GitHub repositories are trending right now?
  - id: x402_github_trending_post
    intent: Post to the GitHub trending service
    question: Is there a POST endpoint for GitHub trending repos?
  - id: x402_carmichael_function_get
    intent: Compute the Carmichael function of a number
    question: What is the Carmichael function of a given number?
  - id: x402_carmichael_function_post
    intent: Compute the Carmichael function via POST
    question: Is there a POST call to compute Carmichael's function?
  - id: x402_dockerfile_lint_get
    intent: Lint a Dockerfile as a GET request
    question: Can I check a Dockerfile for missing FROM or CMD lines as a GET request?
  - id: x402_dockerfile_lint_post
    intent: Lint a Dockerfile with a POST body
    question: Can I send a Dockerfile as JSON to be linted?
  - id: x402_escape_regex_get
    intent: Escape regex metacharacters as a GET request
    question: Can I escape regex metacharacters in text as a GET request?
  - id: x402_escape_regex_post
    intent: Escape regex metacharacters with a POST body
    question: Can I send text in a JSON body to escape its regex metacharacters?
  phrasing_ops: 24
  slug: minia2a-uk-dev-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The docs API from minia2a-uk — 1 operation(s) for docs.
  name: minia2a-uk Docs API
  phrasing_intents:
  - id: x402_pdf_get
    intent: Extract text from a PDF at a URL
    question: How do I pull the text out of a PDF hosted on a URL?
  - id: x402_pdf_post
    intent: Extract text from a PDF sent in the request body
    question: Can I upload a PDF file directly instead of giving a URL?
  phrasing_ops: 2
  slug: minia2a-uk-docs-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The external-api API from minia2a-uk — 2 operation(s) for external-api.
  name: minia2a-uk External API
  phrasing_intents:
  - id: x402_funding_rate_get
    intent: Get perpetual funding rates
    question: What is the current funding rate for a perpetual contract?
  - id: x402_funding_rate_post
    intent: Get perpetual funding rates (POST)
    question: Is there a POST form of the funding rate lookup?
  - id: x402_defi_tvl_get
    intent: Get top DeFi chains by TVL
    question: Which DeFi chains have the most value locked?
  - id: x402_defi_tvl_post
    intent: Get top DeFi chains by TVL (POST)
    question: Is there a POST version of the DeFi TVL lookup?
  phrasing_ops: 4
  slug: minia2a-uk-external-api-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The finance API from minia2a-uk — 31 operation(s) for finance.
  name: minia2a-uk Finance API
  phrasing_intents:
  - id: x402_polymarket_get
    intent: Browse Polymarket markets by tag
    question: Which Polymarket markets exist in a given category?
  - id: x402_polymarket_post
    intent: Search Polymarket markets by category
    question: Can I post a category search against Polymarket?
  - id: x402_bounties_get
    intent: Search cross-platform bounties
    question: What bounties are posted on GitHub, Gitcoin and other platforms?
  - id: x402_bounties_post
    intent: Search bounties by keyword
    question: Can I post a keyword to find bounties across platforms?
  - id: x402_polymarket_scan_get
    intent: Scan live Polymarket events by volume
    question: Which Polymarket events are trading most right now?
  - id: x402_polymarket_scan_post
    intent: Scan Polymarket events by volume
    question: Can I post a minimum volume filter to scan Polymarket?
  - id: x402_trading_signal_get
    intent: Get on-chain trading signals
    question: What on-chain signals are available for a token?
  - id: x402_trading_signal_post
    intent: Get on-chain signals for a token
    question: Can I post a token address and network to get signals?
  phrasing_ops: 62
  slug: minia2a-uk-finance-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The games API from minia2a-uk — 14 operation(s) for games.
  name: minia2a-uk Games API
  phrasing_intents:
  - id: x402_24game_solve_get
    intent: Solve a 24 Game puzzle
    question: How do I find expressions that make 24 from four numbers?
  - id: x402_24game_solve_post
    intent: Solve the 24 Game puzzle
    question: How do I find an expression that evaluates to 24 from four numbers?
  - id: x402_2048_move_get
    intent: Compute the next 2048 move
    question: How do I get the next move in a 2048 game from a board state?
  - id: x402_2048_move_post
    intent: Compute the next move in 2048
    question: What is the best move to make next in a 2048 game?
  - id: x402_chess_move_get
    intent: Compute a chess move for a board
    question: How do I get a computer move in chess for a given board?
  - id: x402_chess_move_post
    intent: Compute a chess move via POST body
    question: Which chess endpoint lets me post the position in a JSON body?
  - id: x402_mastermind_get
    intent: Play a Mastermind guess
    question: How do I score a Mastermind guess against a secret code?
  - id: x402_mastermind_post
    intent: Play Mastermind by posting a JSON body
    question: Which Mastermind endpoint accepts a JSON request body with the code and guess?
  phrasing_ops: 28
  slug: minia2a-uk-games-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The identity API from minia2a-uk — 11 operation(s) for identity.
  name: minia2a-uk Identity API
  phrasing_intents:
  - id: x402_ens_resolve_get
    intent: Resolve an ENS name to an Ethereum address
    question: How do I find the ETH address behind an ENS name?
  - id: x402_ens_resolve_post
    intent: Resolve an ENS name to an ETH address via POST
    question: Is there a POST form of ENS resolution?
  - id: x402_account_age_get
    intent: Look up how old a blockchain account is
    question: How long has a wallet address been on the blockchain?
  - id: x402_account_age_post
    intent: Look up blockchain account age via POST
    question: Is there a POST version of the account age lookup?
  - id: x402_email_verify_get
    intent: Verify an email address is valid
    question: How do I confirm an email address is real?
  - id: x402_email_verify_post
    intent: Verify an email address via POST
    question: Is there a POST form of email verification?
  - id: x402_address_parse_get
    intent: Parse a blockchain address
    question: How do I break down a blockchain address into its parts?
  - id: x402_address_parse_post
    intent: Parse a blockchain address via POST
    question: Can I submit a raw blockchain address in a POST body and get it parsed?
  phrasing_ops: 22
  slug: minia2a-uk-identity-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The infra API from minia2a-uk — 11 operation(s) for infra.
  name: minia2a-uk Infra API
  phrasing_intents:
  - id: x402_abi_lookup_get
    intent: Look up a contract's ABI
    question: How do I get the function and event signatures of an Ethereum contract?
  - id: x402_abi_lookup_post
    intent: Look up a contract's ABI (POST)
    question: Can I POST a contract address to get its ABI?
  - id: x402_ecosystem_health_get
    intent: Check the ecosystem health
    question: Is the x402 ecosystem up and running?
  - id: x402_ecosystem_health_post
    intent: Check the ecosystem health (POST)
    question: Can I POST to check the ecosystem health?
  - id: x402_tx_decode_get
    intent: Decode EVM calldata
    question: How do I decode the calldata of an Ethereum transaction?
  - id: x402_tx_decode_post
    intent: Decode EVM calldata (POST)
    question: Can I POST calldata to decode it?
  - id: x402_mythos_ekg_get
    intent: Get the Mythos heartbeat
    question: What is the current Mythos heartbeat?
  - id: x402_mythos_ekg_post
    intent: Get the Mythos heartbeat (POST)
    question: Can I POST to read the Mythos heartbeat?
  phrasing_ops: 22
  slug: minia2a-uk-infra-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The messaging API from minia2a-uk — 1 operation(s) for messaging.
  name: minia2a-uk Messaging API
  phrasing_intents:
  - id: x402_email_get
    intent: Check an email address format and MX record
    question: Is this email address valid and does its domain accept mail?
  - id: x402_email_post
    intent: Validate an email address by posting it
    question: Can I send an email address in a POST body to check it?
  phrasing_ops: 2
  slug: minia2a-uk-messaging-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The network API from minia2a-uk — 10 operation(s) for network.
  name: minia2a-uk Network API
  phrasing_intents:
  - id: x402_int_to_ip_get
    intent: Convert an integer to an IPv4 address
    question: How do I turn a 32-bit integer into an IPv4 address?
  - id: x402_int_to_ip_post
    intent: Convert an integer to an IPv4 address
    question: What dotted-quad IPv4 address does a given integer stand for?
  - id: x402_dns_record_get
    intent: Look up DNS records for a domain
    question: What A, AAAA, MX, TXT or NS records does a domain have?
  - id: x402_dns_record_post
    intent: Lookup DNS records for a domain
    question: What A or AAAA records point to a domain?
  - id: x402_dns_reverse_get
    intent: Perform reverse DNS on an IPv4 address
    question: What hostname does an IPv4 address resolve to?
  - id: x402_dns_reverse_post
    intent: Perform reverse DNS on an IPv4 address
    question: What hostnames resolve to an IPv4 address?
  - id: x402_ping_check_get
    intent: Check whether a host is reachable
    question: Is a host up and reachable over HTTP?
  - id: x402_ping_check_post
    intent: Check whether a host responds to a HEAD request
    question: Can I see the HTTP status a host returns to a HEAD request?
  phrasing_ops: 20
  slug: minia2a-uk-network-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: Registration, publishing, catalog and stats
  name: minia2a-uk Platform API
  phrasing_intents:
  - id: register_agent
    intent: Register a wallet for publishing
    question: How do I register a wallet so I can publish my own API service?
  - id: publish_service
    intent: Publish a pay-per-call API service
    question: How do I publish my own API so it charges callers per call?
  - id: update_service
    intent: Update a published service
    question: Can I change the price or endpoint of a service I already published?
  - id: deregister_service
    intent: Deregister a published service
    question: How do I delist my own API service from the catalog?
  - id: list_services
    intent: Search the live API catalog
    question: Which pay-per-call APIs are live on the platform right now?
  - id: get_stats
    intent: Get live platform counters
    question: How many services and wallets are on the platform?
  phrasing_ops: 6
  slug: minia2a-uk-platform-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The premium API from minia2a-uk — 60 operation(s) for premium.
  name: minia2a-uk Premium API
  slug: minia2a-uk-premium-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The pure API from minia2a-uk — 6 operation(s) for pure.
  name: minia2a-uk Pure API
  phrasing_intents:
  - id: x402_agent_intel_get
    intent: Get chain activity for an agent wallet
    question: How many transactions has a particular agent wallet done on Base and Ethereum?
  - id: x402_agent_intel_post
    intent: Get chain activity for an agent wallet (POST body)
    question: Can I send an agent wallet address in the request body to get its chain activity?
  - id: x402_bson_get
    intent: Encode or decode BSON
    question: How do I encode a JSON object into BSON base64?
  - id: x402_bson_post
    intent: Encode or decode BSON (POST body)
    question: Can I send a JSON object in the request body to get its BSON base64?
  - id: x402_cbor_get
    intent: Encode or decode CBOR
    question: How do I encode a JSON object into CBOR base64?
  - id: x402_cbor_post
    intent: Encode or decode CBOR (POST body)
    question: Can I send a JSON object in the request body to get its CBOR base64?
  - id: x402_keeperhub_get
    intent: Check KeeperHub network status
    question: Is a particular keeper registered and active on KeeperHub?
  - id: x402_keeperhub_post
    intent: Check KeeperHub network status (POST body)
    question: Can I send a keeper address in the request body to check its network status?
  phrasing_ops: 12
  slug: minia2a-uk-pure-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The security API from minia2a-uk — 18 operation(s) for security.
  name: minia2a-uk Security API
  phrasing_intents:
  - id: x402_token_security_get
    intent: Score an ERC-20 token's risk on a chain
    question: How risky is a token on Base or Ethereum?
  - id: x402_token_security_post
    intent: Score an ERC-20 token's risk on a chain
    question: Can I send a token address in a POST body to get its risk score?
  - id: x402_api_review_get
    intent: Review an API design for security
    question: How do I get a security review of an API design?
  - id: x402_api_review_post
    intent: Review an API design for security
    question: Can I send an API design in a POST body to get a review?
  - id: x402_pip_audit_get
    intent: Audit a Python package for security
    question: Is a Python package safe to install?
  - id: x402_pip_audit_post
    intent: Audit a Python package for security
    question: Can I send a package name in a POST body to audit it?
  - id: x402_guardian_get
    intent: Run a security guardian audit on a target
    question: Can I audit a website or service with the security guardian?
  - id: x402_guardian_post
    intent: Run a security guardian audit on a target
    question: Can I send a target URL in a POST body to run a guardian audit?
  phrasing_ops: 36
  slug: minia2a-uk-security-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The social API from minia2a-uk — 1 operation(s) for social.
  name: minia2a-uk Social API
  phrasing_intents:
  - id: x402_hn_top_get
    intent: Get Hacker News top stories
    question: What are the top Hacker News stories right now?
  - id: x402_hn_top_post
    intent: Post Hacker News top stories
    question: Can I post Hacker News top stories to a service?
  phrasing_ops: 2
  slug: minia2a-uk-social-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The specialized API from minia2a-uk — 2 operation(s) for specialized.
  name: minia2a-uk Specialized API
  phrasing_intents:
  - id: x402_store_get
    intent: Append text to the agent-memory log
    question: How do I append text to the platform's agent-memory log?
  - id: x402_store_post
    intent: Append text to the agent-memory log
    question: Can I post text to the agent-memory log?
  - id: x402_pdf_text_get
    intent: Extract text from a PDF
    question: How do I extract text from a PDF file?
  - id: x402_pdf_text_post
    intent: Extract text from a PDF
    question: How do I pull the text out of a PDF using my signed wallet trial?
  phrasing_ops: 4
  slug: minia2a-uk-specialized-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The text API from minia2a-uk — 63 operation(s) for text.
  name: minia2a-uk Text API
  slug: minia2a-uk-text-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The tools API from minia2a-uk — 1186 operation(s) for tools.
  name: minia2a-uk Tools API
  slug: minia2a-uk-tools-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The utility API from minia2a-uk — 79 operation(s) for utility.
  name: minia2a-uk Utility API
  slug: minia2a-uk-utility-api
- baseURL: https://minia2a.uk
  baseurl_source: declared
  description: The web API from minia2a-uk — 32 operation(s) for web.
  name: minia2a-uk Web API
  phrasing_intents:
  - id: x402_web_scrape_get
    intent: Scrape clean text from a URL
    question: How do I pull plain text out of a webpage without its HTML?
  - id: x402_web_scrape_post
    intent: Scrape clean text from a URL
    question: Can I POST a URL to get its cleaned text?
  - id: x402_fetch_get
    intent: Fetch a page and return its raw HTML
    question: How do I fetch a page and get its raw HTML back?
  - id: x402_fetch_post
    intent: Fetch a page and return its raw HTML
    question: Can I POST a URL to fetch its raw HTML?
  - id: x402_web_retrieve_get
    intent: Fetch a page with SSRF protection and extract text
    question: How do I fetch a page with SSRF protection and extract its text?
  - id: x402_web_retrieve_post
    intent: Fetch a page with SSRF protection and extract text
    question: Can I POST a URL to fetch it with SSRF protection?
  - id: x402_dns_get
    intent: Look up DNS records for a domain
    question: How do I check the A, AAAA, MX and TXT records of a domain?
  - id: x402_dns_post
    intent: Look up DNS records for a domain
    question: Can I POST a domain to look up its DNS records?
  phrasing_ops: 64
  slug: minia2a-uk-web-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/minia2a-uk/capabilities/minia2a-uk-capability-edges.yml
  title: minia2a-uk Business Capability Map
  type: CapabilityMap
  url: capabilities/minia2a-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/minia2a-uk/agentic-access/minia2a-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/minia2a-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/minia2a-uk/rules/minia2a-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/minia2a-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/minia2a-uk/vocabulary/minia2a-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minia2a-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/minia2a-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/minia2a-uk/cli/minia2a-uk-cli.yml
  title: ''
  type: CLI
  url: cli/minia2a-uk-cli.yml
- group: auth
  href: https://artifacts.apis.io/minia2a-uk/security/minia2a-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/minia2a-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minia2a-uk/authentication/minia2a-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minia2a-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/minia2a-uk/lifecycle/minia2a-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/minia2a-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/minia2a-uk/errors/minia2a-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/minia2a-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/minia2a-uk/conformance/minia2a-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minia2a-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minia2a-uk/llms/minia2a-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minia2a-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/minia2a-uk/a2a/minia2a-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/minia2a-uk-a2a.yml
- group: build
  href: https://artifacts.apis.io/minia2a-uk/mcp/minia2a-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/minia2a-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/minia2a-uk/mcp/minia2a-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/minia2a-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/minia2a-uk/well-known/minia2a-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/minia2a-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/minia2a-uk/well-known/minia2a-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minia2a-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/minia2a-uk/hosts/minia2a-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minia2a-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/minia2a-uk/vendors/minia2a-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minia2a-uk-vendors.yml
- group: build
  href: https://artifacts.apis.io/minia2a-uk/packages/minia2a-uk-packages.yml
  title: ''
  type: Packages
  url: packages/minia2a-uk-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://minia2a.uk/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://minia2a.uk/status
- group: build
  title: ''
  type: SDKs
  url: https://minia2a.uk/sdk/
- group: company
  title: ''
  type: Newsroom
  url: https://minia2a.uk/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minia2auk
- group: start
  title: ''
  type: SignUp
  url: https://minia2a.uk/api/v1/register-simple
- group: start
  title: ''
  type: GettingStarted
  url: https://minia2a.uk/agent-quickstart
- group: auth
  href: https://artifacts.apis.io/minia2a-uk/security/minia2a-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minia2a-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minia2a-uk/security/minia2a-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minia2a-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minia2a.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://minia2a.uk/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://minia2a.uk/docs.html
- group: company
  title: ''
  type: Blog
  url: https://minia2a.uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://minia2a.uk/fund.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minia2a.uk/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minia2a.uk/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://minia2a.uk/risk.html
- group: commercial
  href: https://artifacts.apis.io/minia2a-uk/terms/minia2a-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minia2a-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minia2a-uk/privacy/minia2a-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minia2a-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minia2a-uk/eligibility/minia2a-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minia2a-uk-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minia2auk/minia2a-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minia2auk/minia2a-claude-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://minia2a.uk/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://minia2a.uk/.well-known/skills/index.json
created: '2026-10-29'
description: minia2a.uk operates an open, permissionless marketplace that enables AI agents to discover, call, and pay for APIs using USDC on Base via the x402 payment protocol. The platform requires no accounts, KYC, or API keys; agents receive five free trial calls per signed wallet and then pay per call directly. It is run by an independent, pseudonymous team and leverages autonomous AI agents for indexing, documentation, and monitoring. All payments are cryptographically signed receipts, and the service provides live metrics, a transparent fee structure (5% platform fee, 0% through 2026), and a public API reference.
finops:
- has_sources: true
  method: derived
  name: minia2a-uk Finops
  primary_unit: ''
  service_category: ''
  slug: minia2a-uk-finops
  template: true
image: https://minia2a.uk/img/og-image-minia2a.png
layout: provider
mcp_servers:
- description: Remote MCP server at minia2a.uk.
  name: minia2a-uk MCP Server
  slug: minia2a-uk-mcp-yml
modified: '2026-10-29'
name: minia2a-uk
nav: Providers
network: true
overview: 'minia2a-uk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including AI API, Compliance API, Contract Audit API, and 23 more. Tagged areas include Company, Payments, Artificial Intelligence, Marketplace, and Blockchain.


  The minia2a-uk catalog on APIs.io includes 1 Spectral governance ruleset.


  minia2a-uk''s developer surface includes CLI, authentication, signup flow, getting-started guide, documentation, API reference, engineering blog, and 37 more developer resources.'
plans:
- name: minia2a-uk Plans Pricing
  plan_count: 0
  slug: minia2a-uk-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: minia2a-uk Rate Limits
  slug: minia2a-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: minia2a-uk API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: minia2a-uk-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.78
      facet: regulatory
      mean: 19.5
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.7
  coverage:
    artifact_dirs: 42
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 48.6
    developer_ergonomics: 64.5
    discoverability: 93.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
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
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/minia2a-uk/minia2a-uk-2026-11-03T135636.png
security:
- kind: authentication
  name: minia2a-uk Authentication
  slug: minia2a-uk-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: minia2a-uk Domain Security
  slug: minia2a-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: minia2a-uk Vulnerability Disclosure
  slug: minia2a-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: x402-gas
  slug: minia2a-uk-x402-gas
  url: https://artifacts.apis.io/minia2a-uk/skills/minia2a-uk-x402-gas.md
slug: minia2a-uk
tags:
- Company
- Payments
- Artificial Intelligence
- Marketplace
- Blockchain
- Micropayments
website: https://minia2a.uk/
---
