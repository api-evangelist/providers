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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: BuiltWith Agentic Access
  operation_count: 55
  slug: builtwith-agentic-access
  summary_line: 55 operations · 10 acting
api_count: 10
apis:
- baseURL: https://api.builtwith.com/v22
  baseurl_source: declared
  description: Current and historical website technology information for single or multiple domains with support for JSON, XML, and CSV formats.
  name: BuiltWith Domain API
  phrasing_intents:
  - id: domain_lookup_v22
    intent: Look up a website's technologies
    question: What technologies and server details does BuiltWith know about a website?
  - id: domain_bulk_v22_legacy
    intent: Submit a legacy bulk domain lookup
    question: How do I submit a batch of domains for a legacy bulk lookup?
  - id: domain_bulk_submit_v22
    intent: Submit a high-volume domain lookup job
    question: How do I submit a large batch of domains for a high-volume lookup?
  - id: domain_bulk_status_v22
    intent: Check a bulk lookup job's status
    question: Has my bulk domain lookup job finished?
  - id: domain_bulk_result_v22
    intent: Download a bulk lookup job's results
    question: Where do I download the results of a bulk lookup job?
  phrasing_ops: 5
  slug: builtwith-domain-api
- baseURL: https://api.builtwith.com/lists12
  baseurl_source: declared
  description: Retrieve lists of websites using specific web technologies in XML, JSON, TXT, CSV, and TSV formats.
  name: BuiltWith Lists API
  phrasing_intents:
  - id: lists_v12
    intent: List sites using a technology
    question: Which websites use a given technology?
  phrasing_ops: 1
  slug: builtwith-lists-api
- baseURL: https://api.builtwith.com/trends/v6
  baseurl_source: declared
  description: Access technology trend data showing adoption and growth of web technologies over time.
  name: BuiltWith Trends API
  phrasing_intents:
  - id: trends_v6
    intent: Get technology trends
    question: How popular is a given technology over time?
  phrasing_ops: 1
  slug: builtwith-trends-api
- baseURL: https://api.builtwith.com/change1
  baseurl_source: declared
  description: Track technology additions and removals on websites with business context in JSON format.
  name: BuiltWith Change API
  phrasing_intents:
  - id: change_v1
    intent: See tech changes for domains
    question: Which technologies were added or removed from a domain?
  phrasing_ops: 1
  slug: builtwith-change-api
- baseURL: https://api.builtwith.com/rv4
  baseurl_source: declared
  description: Website interconnection data revealing domain relationships via shared IPs, analytics, and other attributes.
  name: BuiltWith Relationships API
  phrasing_intents:
  - id: relationships_v4
    intent: Look up relationships between websites
    question: Which websites link to a given domain?
  phrasing_ops: 1
  slug: builtwith-relationships-api
- baseURL: https://api.builtwith.com/free1
  baseurl_source: declared
  description: Free tier API providing technology group counts and last-updated timestamps for website domains.
  name: BuiltWith Free API
  phrasing_intents:
  - id: free_v1
    intent: Get technology group counts for a domain
    question: Which technology groups does a website use, like web servers and frameworks?
  phrasing_ops: 1
  slug: builtwith-free-api
- baseURL: https://api.builtwith.com/ask1
  baseurl_source: declared
  description: Natural language website lookups returning technology profile data in JSON and CSV formats.
  name: BuiltWith Ask API
  phrasing_intents:
  - id: ask_v1
    intent: Ask a natural language question about websites
    question: How do I ask a natural language question about websites and get a preview?
  phrasing_ops: 1
  slug: builtwith-ask-api
- baseURL: wss://sync.builtwith.com/wss/
  baseurl_source: declared
  description: Real-time WebSocket feed of technology detections as they happen across the web.
  name: BuiltWith Live Feed API
  slug: builtwith-live-feed-api
- description: Resolve company names to their associated domain names in JSON and XML formats.
  name: BuiltWith Company to URL API
  slug: builtwith-company-to-url-api
- baseURL: https://api.builtwith.com/tag1
  baseurl_source: declared
  description: Retrieve related domains associated with IPs and other website attributes.
  name: BuiltWith Tags API
  phrasing_intents:
  - id: tags_v1
    intent: Look up tags for a domain
    question: What tags are associated with a domain?
  phrasing_ops: 1
  slug: builtwith-tags-api
- baseURL: https://api.builtwith.com/rec1
  baseurl_source: declared
  description: Get technology suggestions based on a website's existing technology profile.
  name: BuiltWith Recommendations API
  phrasing_intents:
  - id: recommendations_v1
    intent: Get technology recommendations for a domain
    question: Which technologies does a given domain use?
  phrasing_ops: 1
  slug: builtwith-recommendations-api
- baseURL: https://api.builtwith.com/kw2
  baseurl_source: declared
  description: Find websites that use specific keywords in their content.
  name: BuiltWith Keywords API
  phrasing_intents:
  - id: keywords_v2
    intent: Get keywords for a domain
    question: What keywords are used on a website?
  phrasing_ops: 1
  slug: builtwith-keywords-api
- description: Search websites by keyword content returning results in JSON and CSV formats.
  name: BuiltWith Keyword Search API
  slug: builtwith-keyword-search-api
- description: Text-based technology searches using vector embeddings for semantic similarity matching.
  name: BuiltWith Vector Search API
  slug: builtwith-vector-search-api
- baseURL: https://api.builtwith.com/redirect1
  baseurl_source: declared
  description: Access website redirect chain data to understand domain redirect patterns.
  name: BuiltWith Redirects API
  phrasing_intents:
  - id: redirects_v1
    intent: Get a domain's redirect history
    question: What redirects has a website gone through over time?
  phrasing_ops: 1
  slug: builtwith-redirects-api
- baseURL: https://api.builtwith.com/productv1
  baseurl_source: declared
  description: eCommerce product lookup for identifying products and merchants across the web.
  name: BuiltWith Product API
  phrasing_intents:
  - id: product_v1
    intent: Find websites selling a product
    question: Which websites sell a product I'm interested in?
  phrasing_ops: 1
  slug: builtwith-product-api
- baseURL: https://api.builtwith.com/trustv1
  baseurl_source: declared
  description: Website trustworthiness assessment providing reliability and safety scores for domains.
  name: BuiltWith Trust API
  phrasing_intents:
  - id: trust_v1
    intent: Get trust and fraud signals for a domain
    question: Is a given domain trustworthy, and what fraud signals does it carry?
  phrasing_ops: 1
  slug: builtwith-trust-api
- baseURL: https://api.builtwith.com/financial1
  baseurl_source: declared
  description: Access financial data from SEC Edgar and UK Companies House filings for domains, including revenue, assets, and equity data.
  name: BuiltWith Financial API
  phrasing_intents:
  - id: financial_v1
    intent: Look up financial data for a domain
    question: What revenue and funding data does BuiltWith have for a company's domain?
  phrasing_ops: 1
  slug: builtwith-financial-api
- description: Batch domain processing for high-volume technology lookups across large domain lists.
  name: BuiltWith Bulk Domain API
  slug: builtwith-bulk-domain-api
- description: Model Context Protocol server integration enabling AI assistants to query BuiltWith technology detection data natively.
  name: BuiltWith MCP API
  slug: builtwith-mcp-api
- baseURL: https://api.builtwith.com/v22
  baseurl_source: declared
  description: Asynchronous batch domain processing
  name: BuiltWith Bulk Processing API
  phrasing_intents:
  - id: bulkDomainLookup
    intent: Look up the technology stack of many domains
    question: How do I get the technology stack for a batch of websites at once?
  phrasing_ops: 1
  slug: builtwith-bulk-processing-api
- baseURL: https://api.builtwith.com/v22
  baseurl_source: declared
  description: Single or multi-domain technology detection endpoints
  name: BuiltWith Domain Lookup API
  phrasing_intents:
  - id: getDomainTechnologiesJson
    intent: Look up the technology stack of domains
    question: Which web technologies power a given domain?
  - id: getDomainTechnologiesXml
    intent: Look up domains' technologies as XML
    question: Can I get a domain's technology profile as XML?
  - id: getDomainTechnologiesCsv
    intent: Look up domains' technologies as CSV
    question: Can I export a domain's technology stack to CSV?
  phrasing_ops: 3
  slug: builtwith-domain-lookup-api
- baseURL: https://api.builtwith.com/lists12
  baseurl_source: contract
  description: Retrieve websites using specific technologies
  name: BuiltWith Technology Lists API
  phrasing_intents:
  - id: getTechListJson
    intent: List websites using a technology (JSON)
    question: Which websites use a given technology, returned as JSON?
  - id: getTechListXml
    intent: List websites using a technology (XML)
    question: Can I get the websites using a technology as XML?
  - id: getTechListTxt
    intent: List websites using a technology (plain text)
    question: Can I get just the domain names of websites using a technology?
  - id: getTechListCsv
    intent: List websites using a technology (CSV)
    question: Can I download the websites using a technology as a CSV file?
  - id: getTechListTsv
    intent: List websites using a technology (TSV)
    question: Can I get the websites using a technology as a tab-separated file?
  phrasing_ops: 5
  slug: builtwith-technology-lists-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The AgentAuth API from BuiltWith — 2 operation(s) for agentauth.
  name: BuiltWith Agent Auth API
  phrasing_intents:
  - id: agent_auth_start
    intent: Start device-code authorization for an agent
    question: How does an AI agent get authorized to use BuiltWith without an API key?
  - id: agent_auth_token
    intent: Poll for an agent authorization token
    question: How do I poll the device-code authorization result for an agent?
  phrasing_ops: 2
  slug: builtwith-agentauth-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The AgentPayments API from BuiltWith — 3 operation(s) for agentpayments.
  name: BuiltWith Agent Payments API
  phrasing_intents:
  - id: agent_payment_api_discovery
    intent: Discover the agent payment API
    question: Which endpoints does the agent payment API expose?
  - id: agent_payment_api_configuration
    intent: Get the agent payment API configuration
    question: What is the current configuration of the agent payment API?
  - id: agent_payment_api_purchase
    intent: Buy API credits
    question: How do I buy more API credits for my agent?
  phrasing_ops: 3
  slug: builtwith-agentpayments-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Ask API from BuiltWith — 1 operation(s) for ask.
  name: BuiltWith Ask API
  phrasing_intents:
  - id: ask_v1
    intent: Ask a natural language question about websites
    question: How do I ask a natural language question about websites and get a preview?
  phrasing_ops: 1
  slug: builtwith-ask-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Change API from BuiltWith — 1 operation(s) for change.
  name: BuiltWith Change API
  phrasing_intents:
  - id: change_v1
    intent: See tech changes for domains
    question: Which technologies were added or removed from a domain?
  phrasing_ops: 1
  slug: builtwith-change-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Company Research API from BuiltWith — 4 operation(s) for company research.
  name: BuiltWith Company Research API
  phrasing_intents:
  - id: findRelatedWebsites
    intent: Find websites related to a domain
    question: Which websites share analytics, infrastructure or ownership signals with example.com?
  - id: findCompanyDomains
    intent: Resolve a company name to its websites
    question: What websites are associated with a company name?
  - id: findDomainsByTag
    intent: Find domains by IP or infrastructure tag
    question: Which websites use a particular IP address?
  - id: getCompanyIdentifiers
    intent: Get public identifiers for a domain
    question: What company registration or VAT number is on a website?
  phrasing_ops: 4
  slug: builtwith-company-research-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The CompanyToUrl API from BuiltWith — 1 operation(s) for companytourl.
  name: BuiltWith Company To URL API
  phrasing_intents:
  - id: company_to_url_v3
    intent: Find websites for a company
    question: What websites does a company own?
  phrasing_ops: 1
  slug: builtwith-companytourl-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Domain API from BuiltWith — 4 operation(s) for domain.
  name: BuiltWith Domain API
  phrasing_intents:
  - id: domain_lookup_v22
    intent: Look up a website's technologies
    question: What technologies and server details does BuiltWith know about a website?
  - id: domain_bulk_v22_legacy
    intent: Submit a legacy bulk domain lookup
    question: How do I submit a batch of domains for a legacy bulk lookup?
  - id: domain_bulk_submit_v22
    intent: Submit a high-volume domain lookup job
    question: How do I submit a large batch of domains for a high-volume lookup?
  - id: domain_bulk_status_v22
    intent: Check a bulk lookup job's status
    question: Has my bulk domain lookup job finished?
  - id: domain_bulk_result_v22
    intent: Download a bulk lookup job's results
    question: Where do I download the results of a bulk lookup job?
  phrasing_ops: 5
  slug: builtwith-domain-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Domain Intelligence API from BuiltWith — 2 operation(s) for domain intelligence.
  name: BuiltWith Domain Intelligence API
  phrasing_intents:
  - id: getDomainRedirects
    intent: Get a domain's redirects
    question: Where does a domain currently point to and where has it pointed historically?
  - id: getDomainKeywords
    intent: Get keyword data for a domain
    question: What keywords and topics are associated with a website?
  phrasing_ops: 2
  slug: builtwith-domain-intelligence-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Financial API from BuiltWith — 1 operation(s) for financial.
  name: BuiltWith Financial API
  phrasing_intents:
  - id: financial_v1
    intent: Look up financial data for a domain
    question: What revenue and funding data does BuiltWith have for a company's domain?
  phrasing_ops: 1
  slug: builtwith-financial-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Free API from BuiltWith — 1 operation(s) for free.
  name: BuiltWith Free API
  phrasing_intents:
  - id: free_v1
    intent: Get technology group counts for a domain
    question: Which technology groups does a website use, like web servers and frameworks?
  phrasing_ops: 1
  slug: builtwith-free-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Keywords API from BuiltWith — 1 operation(s) for keywords.
  name: BuiltWith Keywords API
  phrasing_intents:
  - id: keywords_v2
    intent: Get keywords for a domain
    question: What keywords are used on a website?
  phrasing_ops: 1
  slug: builtwith-keywords-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The KeywordSearch API from BuiltWith — 1 operation(s) for keywordsearch.
  name: BuiltWith Keyword Search API
  phrasing_intents:
  - id: keyword_search_v1
    intent: Find websites containing a keyword
    question: Which websites use a particular technology keyword?
  phrasing_ops: 1
  slug: builtwith-keywordsearch-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The List Passes API from BuiltWith — 2 operation(s) for list passes.
  name: BuiltWith List Passes API
  phrasing_intents:
  - id: purchaseBasicListPass
    intent: Buy a basic 30-day List pass
    question: How do I get a 30-day basic List pass for 295 USDC?
  - id: purchaseProListPass
    intent: Buy a pro 30-day List pass
    question: How do I get a 30-day pro List pass for 495 USDC?
  phrasing_ops: 2
  slug: builtwith-list-passes-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Lists API from BuiltWith — 1 operation(s) for lists.
  name: BuiltWith Lists API
  phrasing_intents:
  - id: lists_v12
    intent: List sites using a technology
    question: Which websites use a given technology?
  phrasing_ops: 1
  slug: builtwith-lists-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Meta API from BuiltWith — 2 operation(s) for meta.
  name: BuiltWith Meta API
  phrasing_intents:
  - id: whoami_v1
    intent: Check my API key and account
    question: Which account is my API key registered to?
  - id: usage_v2
    intent: Check my API key's usage
    question: How many requests has my API key made?
  phrasing_ops: 2
  slug: builtwith-meta-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Mppx API from BuiltWith — 3 operation(s) for mppx.
  name: BuiltWith Mppx API
  phrasing_intents:
  - id: getStripeTopUpBalance
    intent: Check my account credit balance
    question: How many API credits are left on my account?
  - id: getStripeTopUpConfiguration
    intent: View spending limits and purchase rules
    question: What are the spending limits and purchase rules for my account?
  - id: purchaseAccountCreditsWithStripe
    intent: Buy API credits with my saved card
    question: How do I buy more API credits using my saved Stripe card?
  phrasing_ops: 3
  slug: builtwith-mppx-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Product API from BuiltWith — 1 operation(s) for product.
  name: BuiltWith Product API
  phrasing_intents:
  - id: product_v1
    intent: Find websites selling a product
    question: Which websites sell a product I'm interested in?
  phrasing_ops: 1
  slug: builtwith-product-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Recommendations API from BuiltWith — 1 operation(s) for recommendations.
  name: BuiltWith Recommendations API
  phrasing_intents:
  - id: recommendations_v1
    intent: Get technology recommendations for a domain
    question: Which technologies does a given domain use?
  phrasing_ops: 1
  slug: builtwith-recommendations-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Redirects API from BuiltWith — 1 operation(s) for redirects.
  name: BuiltWith Redirects API
  phrasing_intents:
  - id: redirects_v1
    intent: Get a domain's redirect history
    question: What redirects has a website gone through over time?
  phrasing_ops: 1
  slug: builtwith-redirects-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Relationships API from BuiltWith — 1 operation(s) for relationships.
  name: BuiltWith Relationships API
  phrasing_intents:
  - id: relationships_v4
    intent: Look up relationships between websites
    question: Which websites link to a given domain?
  phrasing_ops: 1
  slug: builtwith-relationships-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Social API from BuiltWith — 1 operation(s) for social.
  name: BuiltWith Social API
  phrasing_intents:
  - id: social_v1
    intent: Look up social profiles for a domain
    question: Which social profiles are linked to a website?
  phrasing_ops: 1
  slug: builtwith-social-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Tags API from BuiltWith — 1 operation(s) for tags.
  name: BuiltWith Tags API
  phrasing_intents:
  - id: tags_v1
    intent: Look up tags for a domain
    question: What tags are associated with a domain?
  phrasing_ops: 1
  slug: builtwith-tags-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Technology Discovery API from BuiltWith — 1 operation(s) for technology discovery.
  name: BuiltWith Technology Discovery API
  phrasing_intents:
  - id: searchTechnologies
    intent: Find technologies matching a concept
    question: Which payment gateways match the concept 'payment gateway'?
  phrasing_ops: 1
  slug: builtwith-technology-discovery-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Technology Intelligence API from BuiltWith — 3 operation(s) for technology intelligence.
  name: BuiltWith Technology Intelligence API
  phrasing_intents:
  - id: lookupDomainTechnologies
    intent: Look up a domain's technologies
    question: What technologies does a website use?
  - id: getDomainTechnologyChanges
    intent: Get a domain's technology changes
    question: What technologies has a website added or removed over time?
  - id: recommendTechnologies
    intent: Recommend technologies for a website
    question: What technologies should a website adopt?
  phrasing_ops: 3
  slug: builtwith-technology-intelligence-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Trends API from BuiltWith — 1 operation(s) for trends.
  name: BuiltWith Trends API
  phrasing_intents:
  - id: trends_v6
    intent: Get technology trends
    question: How popular is a given technology over time?
  phrasing_ops: 1
  slug: builtwith-trends-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Trust and Risk API from BuiltWith — 1 operation(s) for trust and risk.
  name: BuiltWith Trust and Risk API
  phrasing_intents:
  - id: getDomainTrust
    intent: Get trust and risk signals for a domain
    question: Is a website trustworthy according to BuiltWith signals?
  phrasing_ops: 1
  slug: builtwith-trust-and-risk-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Trust API from BuiltWith — 1 operation(s) for trust.
  name: BuiltWith Trust API
  phrasing_intents:
  - id: trust_v1
    intent: Get trust and fraud signals for a domain
    question: Is a given domain trustworthy, and what fraud signals does it carry?
  phrasing_ops: 1
  slug: builtwith-trust-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Vector API from BuiltWith — 1 operation(s) for vector.
  name: BuiltWith Vector API
  phrasing_intents:
  - id: vector_search_v1
    intent: Search technologies and categories by vector
    question: Can I search BuiltWith's technology and category vectors with a semantic query?
  phrasing_ops: 1
  slug: builtwith-vector-api
- baseURL: https://api.builtwith.com
  baseurl_source: contract
  description: The Website Search API from BuiltWith — 1 operation(s) for website search.
  name: BuiltWith Website Search API
  phrasing_intents:
  - id: askForWebsites
    intent: Find websites matching a natural-language query
    question: How do I find websites that match a description like 'e-commerce sites selling running shoes'?
  phrasing_ops: 1
  slug: builtwith-website-search-api
artifact_total: 86
asyncapis:
- description: Real-time technology detection notifications over WebSocket. Subscribe to technology channels or rule channels and receive an event each time BuiltWith detects a technology on a website. Requires an a
  name: BuiltWith Live Feed API
  slug: builtwith-live-feed-asyncapi
collections:
- collection_type: open
  name: BuiltWith Change Bulk Processing API
  slug: open-builtwith-bulk-processing-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Domain Lookup API
  slug: open-builtwith-domain-lookup-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Domain Relationships API
  slug: open-builtwith-domain-relationships-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Free Lookup API
  slug: open-builtwith-free-lookup-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Tag Lookup API
  slug: open-builtwith-tag-lookup-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Technology Changes API
  slug: open-builtwith-technology-changes-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Technology Lists API
  slug: open-builtwith-technology-lists-api
- collection_type: open
  name: BuiltWith Change Bulk Processing Technology Trends API
  slug: open-builtwith-technology-trends-api
common:
- group: other
  href: https://artifacts.apis.io/builtwith/capabilities/builtwith-capability-edges.yml
  title: BuiltWith Business Capability Map
  type: CapabilityMap
  url: capabilities/builtwith-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/builtwith/skills/builtwith-pay-per-call-with-x402.md
  title: ''
  type: AgentSkill
  url: skills/builtwith-pay-per-call-with-x402.md
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/builtwith/builtwith-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/builtwith/builtwith-mcp/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/builtwith/builtwith-mcp/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/builtwith/agentic-access/builtwith-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/builtwith-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/builtwith/security/builtwith-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/builtwith-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/builtwith/security/builtwith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builtwith-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/builtwith/authentication/builtwith-authentication.yml
  title: ''
  type: Authentication
  url: authentication/builtwith-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://builtwith.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.builtwith.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/builtwith
- group: company
  title: ''
  type: Blog
  url: https://blog.builtwith.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://builtwith.com/plans
- group: other
  title: ''
  type: X
  url: https://x.com/builtwith
- group: other
  title: ''
  type: KnowledgeBase
  url: https://kb.builtwith.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/builtwithcom/builtwith/overview
- group: commercial
  href: https://artifacts.apis.io/builtwith/plans/builtwith-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/builtwith-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/builtwith/rate-limits/builtwith-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/builtwith-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/builtwith/finops/builtwith-finops.yml
  title: ''
  type: FinOps
  url: finops/builtwith-finops.yml
- group: other
  href: https://artifacts.apis.io/builtwith/a2a/builtwith-a2a.yml
  title: BuiltWith A2A Agent Card (conformant, A2A 0.3.0)
  type: AgentCard
  url: a2a/builtwith-a2a.yml
- group: agent
  href: https://artifacts.apis.io/builtwith/mcp/builtwith-mcp.yml
  title: BuiltWith hosted MCP server (48 tools, streamable HTTP)
  type: MCPServer
  url: mcp/builtwith-mcp.yml
- group: build
  href: https://artifacts.apis.io/builtwith/mcp/builtwith-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/builtwith-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/builtwith/llms/builtwith-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builtwith-llms.txt
- group: agent
  href: https://artifacts.apis.io/builtwith/well-known/builtwith-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/builtwith-well-known.yml
- group: other
  href: https://artifacts.apis.io/builtwith/well-known/builtwith-api-catalog.json
  title: RFC 9727 api-catalog linkset
  type: APICatalog
  url: well-known/builtwith-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/builtwith/well-known/builtwith-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/builtwith-security.txt
- group: auth
  title: RFC 9116 security contact and PGP key
  type: Security
  url: https://builtwith.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/builtwith/scopes/builtwith-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/builtwith-scopes.yml
- group: build
  href: https://artifacts.apis.io/builtwith/packages/builtwith-packages.yml
  title: ''
  type: Packages
  url: packages/builtwith-packages.yml
- group: build
  href: https://artifacts.apis.io/builtwith/packages/builtwith-packages.yml
  title: First-party client libraries and CLI
  type: SDKs
  url: packages/builtwith-packages.yml
- group: build
  href: https://artifacts.apis.io/builtwith/cli/builtwith-cli.yml
  title: ''
  type: CLI
  url: cli/builtwith-cli.yml
- group: design
  href: https://artifacts.apis.io/builtwith/conventions/builtwith-conventions.yml
  title: ''
  type: Conventions
  url: conventions/builtwith-conventions.yml
- group: design
  href: https://artifacts.apis.io/builtwith/conventions/builtwith-conventions.yml
  title: Idempotency-Key on account credit purchases
  type: Idempotency
  url: conventions/builtwith-conventions.yml
- group: design
  href: https://artifacts.apis.io/builtwith/errors/builtwith-error-codes.yml
  title: BuiltWith API error-code registry
  type: ErrorCatalog
  url: errors/builtwith-error-codes.yml
- group: design
  href: https://artifacts.apis.io/builtwith/errors/builtwith-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/builtwith-problem-types.yml
- group: design
  href: https://artifacts.apis.io/builtwith/lifecycle/builtwith-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/builtwith-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/builtwith/conformance/builtwith-conformance.yml
  title: ''
  type: Conformance
  url: conformance/builtwith-conformance.yml
- group: design
  href: https://artifacts.apis.io/builtwith/data-model/builtwith-data-model.yml
  title: ''
  type: DataModel
  url: data-model/builtwith-data-model.yml
- group: design
  href: https://artifacts.apis.io/builtwith/components/builtwith-components.yml
  title: ''
  type: Components
  url: components/builtwith-components.yml
- group: agent
  href: https://artifacts.apis.io/builtwith/skills/_index.yml
  title: BuiltWith agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/builtwith/asyncapi/builtwith-live-feed-asyncapi.yml
  title: BuiltWith Live Feed API events
  type: AsyncAPI
  url: asyncapi/builtwith-live-feed-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/builtwith/vocabulary/builtwith-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/builtwith-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/builtwith/json-schema/builtwith-domain-schema.json
  title: Domain lookup schema
  type: JSONSchema
  url: json-schema/builtwith-domain-schema.json
- group: docs
  href: https://artifacts.apis.io/builtwith/json-schema/builtwith-change-schema.json
  title: Technology change schema
  type: JSONSchema
  url: json-schema/builtwith-change-schema.json
- group: docs
  href: https://artifacts.apis.io/builtwith/json-schema/builtwith-lists-schema.json
  title: Technology lists schema
  type: JSONSchema
  url: json-schema/builtwith-lists-schema.json
- group: design
  href: https://artifacts.apis.io/builtwith/json-ld/builtwith-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/builtwith-context.jsonld
- group: design
  href: https://artifacts.apis.io/builtwith/rules/builtwith-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/builtwith-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/builtwith/examples/builtwith-domain-example.json
  title: Domain lookup example
  type: Examples
  url: examples/builtwith-domain-example.json
- group: build
  href: https://artifacts.apis.io/builtwith/examples/builtwith-lists-example.json
  title: Technology lists example
  type: Examples
  url: examples/builtwith-lists-example.json
- group: build
  href: https://artifacts.apis.io/builtwith/examples/builtwith-trends-example.json
  title: Technology trends example
  type: Examples
  url: examples/builtwith-trends-example.json
- group: build
  href: https://artifacts.apis.io/builtwith/examples/builtwith-change-example.json
  title: Technology change example
  type: Examples
  url: examples/builtwith-change-example.json
- group: other
  href: https://artifacts.apis.io/builtwith/overlays/builtwith-rest-api-overlay.yaml
  title: API Evangelist overlay for the published REST OpenAPI
  type: Overlay
  url: overlays/builtwith-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/builtwith/overlays/builtwith-x402-pay-per-call-overlay.yaml
  title: API Evangelist overlay for the x402 pay-per-call OpenAPI
  type: Overlay
  url: overlays/builtwith-x402-pay-per-call-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.builtwith.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.builtwith.com/domain-api
- group: operate
  title: ''
  type: Support
  url: https://builtwith.com/contact
- group: operate
  title: ''
  type: SupportFAQs
  url: https://builtwith.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://builtwith.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://builtwith.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://builtwith.com/signup
- group: start
  title: ''
  type: Login
  url: https://builtwith.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/builtwith
- group: commercial
  href: https://artifacts.apis.io/builtwith/terms/builtwith-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/builtwith-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/builtwith/privacy/builtwith-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/builtwith-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/builtwith/eligibility/builtwith-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/builtwith-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/builtwith/ai-preferences/builtwith-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/builtwith-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/builtwith/data-license/builtwith-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/builtwith-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://builtwith.com/.well-known/agent-skills/index.json
created: 2026-06-13
description: Technology profiling and lead generation platform with a REST API for detecting technologies used by websites, tracking technology trends, and identifying technology adoption across 491.9 million domains and 115,907 tracked web technologies.
examples:
- key_count: 1
  name: BuiltWith Change Example
  slug: builtwith-change-example
- key_count: 1
  name: BuiltWith Domain Example
  slug: builtwith-domain-example
- key_count: 2
  name: BuiltWith Lists Example
  slug: builtwith-lists-example
- key_count: 1
  name: BuiltWith Trends Example
  slug: builtwith-trends-example
finops:
- has_sources: true
  method: derived
  name: BuiltWith Finops
  primary_unit: subscription
  service_category: ''
  slug: builtwith-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/builtwith.png
json_schemas:
- name: BuiltWith Change API Result
  property_count: 1
  slug: builtwith-change
- name: BuiltWith Domain API Result
  property_count: 1
  slug: builtwith-domain
- name: BuiltWith Lists API Result
  property_count: 2
  slug: builtwith-lists
jsonld:
- class_count: 10
  name: Builtwith Context
  property_count: 52
  slug: builtwith-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.builtwith.com over streamable HTTP requiring an API key; 48 tools listed.
  name: BuiltWith MCP Server
  slug: builtwith
modified: '2026-08-14'
name: BuiltWith
nav: Providers
network: true
overview: 'BuiltWith publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Domain API, Lists API, Trends API, and 49 more. Tagged areas include Technology Profiling, Lead Generation, Web Intelligence, Technology Detection, and Website Analysis.


  The BuiltWith catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BuiltWith''s developer surface includes authentication, documentation, engineering blog, pricing, CLI, code examples, API reference, and 62 more developer resources.'
plans:
- name: BuiltWith Plans Pricing
  plan_count: 6
  slug: builtwith-plans-pricing
- name: BuiltWith Price Estimates
  plan_count: 0
  slug: builtwith-price-estimates
random_paper: 28
rate_limits:
- limit_count: 0
  name: BuiltWith Rate Limits
  slug: builtwith-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: BuiltWith — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: builtwith-jsonschema-spectral-rules
scopes:
- name: BuiltWith Scopes
  scope_count: 2
  slug: builtwith-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: base
      contribution: -3.98
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.17
  coverage:
    artifact_dirs: 47
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 41.7
    contract_quality: 72.2
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 25.0
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.6
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/builtwith/builtwith-2026-06-20T173756.png
security:
- kind: authentication
  name: BuiltWith Authentication
  slug: builtwith-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: BuiltWith Domain Security
  slug: builtwith-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BuiltWith Vulnerability Disclosure
  slug: builtwith-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 6
skills:
- name: Bulk enrich a large domain list
  slug: builtwith-bulk-enrich-domains
  url: https://artifacts.apis.io/builtwith/skills/builtwith-bulk-enrich-domains.md
- name: Find and qualify websites using a technology
  slug: builtwith-find-prospects-by-technology
  url: https://artifacts.apis.io/builtwith/skills/builtwith-find-prospects-by-technology.md
- name: Call BuiltWith with no account using x402
  slug: builtwith-pay-per-call-with-x402
  url: https://artifacts.apis.io/builtwith/skills/builtwith-pay-per-call-with-x402.md
- name: Profile a domain's technology stack
  slug: builtwith-profile-a-domain
  url: https://artifacts.apis.io/builtwith/skills/builtwith-profile-a-domain.md
- name: Research a company from its name to its web estate
  slug: builtwith-research-a-company
  url: https://artifacts.apis.io/builtwith/skills/builtwith-research-a-company.md
- name: Top up account API credits safely
  slug: builtwith-top-up-api-credits
  url: https://artifacts.apis.io/builtwith/skills/builtwith-top-up-api-credits.md
slug: builtwith
tags:
- Technology Profiling
- Lead Generation
- Web Intelligence
- Technology Detection
- Website Analysis
- Market Research
- Technographics
- Sales Intelligence
- AI Agents
- MCP
- Agentic Commerce
- Real-Time Data
- Real-Time
- A2A
website: https://builtwith.com/
---
