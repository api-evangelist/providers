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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://domscan.net
  baseurl_source: spec
  description: The Agent Readiness API from DomScan — 1 operation(s) for agent readiness.
  name: DomScan Agent Readiness API
  phrasing_intents:
  - id: checkAgentReadiness
    intent: Score a website's agent readiness
    question: How ready is a website for an AI agent to discover and use it?
  phrasing_ops: 1
  slug: domscan-agent-readiness-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: The Batch API from DomScan — 4 operation(s) for batch.
  name: DomScan Batch API
  phrasing_intents:
  - id: createDomainDiscoveryJob
    intent: Discover available domains from a word corpus
    question: How do I find available domains from a curated word list?
  - id: createApiBatch
    intent: Queue a batch of public API requests
    question: How do I queue a batch of public API requests to run later?
  - id: listApiBatches
    intent: List queued API batches
    question: Which asynchronous API batches have I queued?
  - id: getApiBatch
    intent: Get an API batch's status and progress
    question: Has my queued API batch finished yet?
  - id: cancelApiBatch
    intent: Cancel an API batch
    question: Can I cancel a queued API batch and get refunds for its items?
  - id: getApiBatchResults
    intent: Get results of an API batch
    question: Where do I download the results of a finished API batch?
  - id: listJobs
    intent: List all my asynchronous jobs
    question: Which domain discovery, technology scan and scrape jobs do I own?
  - id: getJob
    intent: Get an asynchronous job's status
    question: Is my domain discovery job still running?
  phrasing_ops: 10
  slug: domscan-batch-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: The Brand Protection API from DomScan — 5 operation(s) for brand protection.
  name: DomScan Brand Protection API
  phrasing_intents:
  - id: getBrandMonitors
    intent: List domains I monitor for brand threats
    question: Which domains am I currently monitoring for typosquatting?
  - id: createBrandMonitor
    intent: Start monitoring a domain for brand threats
    question: How do I start monitoring a domain for new typosquatting registrations?
  - id: deleteBrandMonitor
    intent: Stop monitoring a domain for brand threats
    question: How do I stop monitoring a domain for new brand threats?
  - id: triggerBrandScan
    intent: Manually trigger a brand scan for a domain
    question: Can I run a brand protection scan on a domain right now instead of waiting for the next scheduled one?
  - id: getBrandMonitorStatus
    intent: Get the threat status of a monitored domain
    question: Has my monitored domain been registered by a typosquatter yet?
  - id: resetBrandMonitorBaseline
    intent: Acknowledge threats by resetting a monitor's baseline
    question: How do I acknowledge the current threats on a monitored domain and reset its baseline?
  - id: updateBrandMonitorAlerts
    intent: Change email and webhook alerts for a monitor
    question: How do I change the email address that gets brand threat alerts?
  - id: getIdnAnalysis
    intent: Analyze a domain for homograph and IDN risk
    question: How do I check whether a domain name is a homograph or punycode threat?
  phrasing_ops: 8
  slug: domscan-brand-protection-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Brand name quality scoring and comparison
  name: DomScan Brand Scoring API
  phrasing_intents:
  - id: getDomainScore
    intent: Score a brand name
    question: How memorable and unique is a brand name?
  - id: compareBrandNames
    intent: Compare and rank brand names
    question: Which of my brand name candidates scores highest?
  - id: getScoreInfo
    intent: Get brand scoring methodology
    question: What does each brand score dimension measure?
  phrasing_ops: 3
  slug: domscan-brand-scoring-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Reference datasets and coverage metadata
  name: DomScan Dataset API
  phrasing_intents:
  - id: getEmailBlacklistInfo
    intent: Browse disposable email domains
    question: Which disposable email domains are on the blacklist?
  - id: downloadEmailBlacklist
    intent: Download the disposable email domain list
    question: Can I download the disposable email domain list as a file?
  phrasing_ops: 2
  slug: domscan-dataset-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: DNS record lookup, security analysis, and propagation checking
  name: DomScan DNS API
  phrasing_intents:
  - id: getDnsRecords
    intent: Look up specific DNS records for a domain
    question: How do I check the A, AAAA, MX or TXT records for a domain?
  - id: bulkDnsLookup
    intent: Look up a DNS record type across many domains
    question: How do I get A, MX or TXT records for a list of domains in one request?
  - id: getAllDnsRecords
    intent: Get all common DNS records in parallel
    question: What does a full DNS configuration look like for a domain?
  - id: getDnsSecurity
    intent: Run a DNS security analysis
    question: Is DNSSEC enabled and valid for my domain?
  - id: getDnsPropagation
    intent: Compare public resolver answers for a domain
    question: Do public recursive resolvers agree on my domain's A record?
  - id: bulkDnsPropagation
    intent: Compare resolver answers across many domains
    question: Can I compare how public resolvers answer for a batch of domains?
  - id: getDnsServers
    intent: List the public recursive resolvers used
    question: Which public recursive DoH resolvers does the propagation check use?
  phrasing_ops: 7
  slug: domscan-dns-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Review lookup-driven, day-level DNS observations from DomScan
  name: DomScan DNS History API
  phrasing_intents:
  - id: getDnsHistory
    intent: Get a domain's DNS history
    question: Has a domain's DNS records changed over time?
  phrasing_ops: 1
  slug: domscan-dns-history-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Check if domains are available for registration using RDAP
  name: DomScan Domain Availability API
  phrasing_intents:
  - id: checkDomainAvailability
    intent: Check a domain name across TLDs
    question: Is my brand name available as a domain across several TLDs?
  - id: bulkCheckDomains
    intent: Check many full domains at once
    question: Can I check the availability of a whole list of full domain names in one request?
  - id: createDomainDiscoveryJob
    intent: Discover unclaimed domains from a word corpus
    question: Can I find unclaimed brandable domain names by searching a curated word list?
  - id: checkNameAvailability
    intent: Check a name across domains, handles and packages
    question: Is a brand name available as a domain, social handle and package name in one request?
  phrasing_ops: 4
  slug: domscan-domain-availability-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Comprehensive domain health analysis including DNS, SSL, and security
  name: DomScan Domain Health API
  phrasing_intents:
  - id: getDomainHealth
    intent: Run a full domain health check
    question: Does my domain have a weak SSL certificate or missing security headers?
  - id: getQuickHealth
    intent: Check DNS and SSL status quickly
    question: Is my domain resolving and its SSL certificate valid right now?
  - id: bulkHealthCheck
    intent: Check health of many domains at once
    question: How do I check the health of a whole list of domains in one request?
  phrasing_ops: 3
  slug: domscan-domain-health-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Domain comparison, scoring, popularity, lifecycle, and profile intelligence
  name: DomScan Domain Intelligence API
  phrasing_intents:
  - id: getDomainOverview
    intent: Get a domain's DNS, RDAP and reputation overview
    question: Is a domain registered, and what does its RDAP registration look like?
  - id: getDomainPopularity
    intent: Get a domain's Tranco popularity rank
    question: What is a domain's current Tranco rank?
  - id: getDomainPopularityHistory
    intent: Get a domain's recorded popularity history
    question: What Tranco ranks has a domain had in the past?
  phrasing_ops: 3
  slug: domscan-domain-intelligence-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Registration lifecycle, expiry, renewal, and deletion timing signals
  name: DomScan Domain Lifecycle API
  phrasing_intents:
  - id: getDomainLifecycle
    intent: Get a domain's lifecycle status
    question: When does this domain expire and what phase is it in?
  phrasing_ops: 1
  slug: domscan-domain-lifecycle-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: AI-powered domain name suggestions with availability checking
  name: DomScan Domain Suggestions API
  phrasing_intents:
  - id: suggestDomains
    intent: Get AI-powered domain suggestions
    question: Can I get AI-generated domain names from my keywords?
  phrasing_ops: 1
  slug: domscan-domain-suggestions-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Algorithmic domain value estimation based on multiple factors
  name: DomScan Domain Valuation API
  phrasing_intents:
  - id: getDomainValue
    intent: Estimate the intrinsic value of a domain
    question: How much is a domain worth based on its length, brandability and suffix?
  - id: bulkDomainValue
    intent: Valuate many domains at once
    question: Can I bulk valuate up to 100 domains in one request?
  phrasing_ops: 2
  slug: domscan-domain-valuation-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Email blacklist checking, disposable domain detection, and email validation
  name: DomScan Email API
  phrasing_intents:
  - id: bulkGetEmailAuth
    intent: Audit email authentication for many domains
    question: How do I check SPF, DKIM, DMARC and MTA-STS for a batch of domains at once?
  - id: getEmailCompliance
    intent: Check a domain's email compliance readiness
    question: Is my domain compliant with Gmail's high-volume sender requirements?
  - id: checkEmailBlacklist
    intent: Check one email address for disposable and free providers
    question: Is this email address disposable or role-based?
  - id: bulkEmailCheck
    intent: Check many email addresses in one request
    question: How do I screen a list of email addresses for disposable domains and MX records?
  - id: verifyEmail
    intent: Verify one email address is deliverable
    question: Is this one email address deliverable?
  - id: verifyEmailBulk
    intent: Bulk verify email addresses
    question: How do I verify a list of email addresses for deliverability?
  phrasing_ops: 6
  slug: domscan-email-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Build and validate SPF, DMARC, and DKIM records
  name: DomScan Email Authentication API
  phrasing_intents:
  - id: buildSpf
    intent: Build an SPF record
    question: How do I generate an SPF record that includes my sending IPs?
  - id: validateSpf
    intent: Validate an SPF record
    question: Is my SPF record valid and free of common issues?
  - id: flattenSpf
    intent: Flatten an SPF record to IPs
    question: How do I flatten SPF includes to IP addresses to reduce DNS lookups?
  - id: buildDmarc
    intent: Build a DMARC record
    question: How do I generate a DMARC policy record for my domain?
  - id: validateDmarc
    intent: Validate a DMARC record
    question: Is my DMARC record syntactically valid?
  - id: checkDkim
    intent: Check a DKIM selector
    question: Is a specific DKIM selector published for my domain?
  - id: discoverDkim
    intent: Discover common DKIM selectors
    question: Which DKIM selectors are commonly published for a domain?
  phrasing_ops: 7
  slug: domscan-email-authentication-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Detect hosting providers, CDN, WAF, and email providers
  name: DomScan Hosting Detection API
  phrasing_intents:
  - id: getHosting
    intent: Detect hosting and infrastructure for a domain
    question: Which hosting provider, CDN and WAF is a domain using?
  phrasing_ops: 1
  slug: domscan-hosting-detection-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Network and hosting infrastructure discovery
  name: DomScan Infrastructure API
  phrasing_intents:
  - id: bulkGetHosting
    intent: Detect hosting and infrastructure for domains
    question: Which hosting provider, CDN and WAF does a batch of domains use?
  phrasing_ops: 1
  slug: domscan-infrastructure-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: IP geolocation, ASN lookup, and reverse DNS
  name: DomScan IP Intelligence API
  phrasing_intents:
  - id: getIpInfo
    intent: Geolocate an IP address
    question: Where is a given IP address located?
  phrasing_ops: 1
  slug: domscan-ip-intelligence-api
- baseURL: https://domscan.net
  baseurl_source: spec
  conformant_ops: 0
  description: API information and system endpoints
  name: DomScan Meta API
  phrasing_intents:
  - id: getOpenApiSpec
    intent: Download the OpenAPI 3.0 spec
    question: Where do I get the OpenAPI 3.0 document for the DomScan API?
  - id: getSwaggerSpec
    intent: Download the Swagger 2.0 specification
    question: How do I get the Swagger 2.0 version of the DomScan API spec?
  - id: getPostmanCollection
    intent: Download the Postman collection
    question: Can I import the DomScan API into Postman with a Postman collection?
  - id: getRapidApiSpec
    intent: Download the RapidAPI marketplace spec
    question: How do I import the supported DomScan stateless operations into RapidAPI Studio?
  - id: getPricingInfo
    intent: Get API credit pricing
    question: How many credits does each DomScan endpoint cost?
  - id: estimateRequestCost
    intent: Estimate the credit cost of a request
    question: How many credits would a given request cost before I run it?
  phrasing_ops: 6
  slug: domscan-meta-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Open source intelligence tools for domain analysis
  name: DomScan OSINT API
  phrasing_intents:
  - id: bulkGetSubdomains
    intent: Discover subdomains for several domains
    question: How do I find every subdomain of a batch of root domains in one request?
  - id: bulkGetRdap
    intent: Run raw RDAP lookups for several domains
    question: Can I fetch raw RDAP records for a batch of domains, IPs or ASNs in one call?
  - id: getEmailAuth
    intent: Check a domain's email authentication policies
    question: Does this domain have DMARC, SPF, DKIM and MTA-STS set up?
  - id: getDomainSimilarity
    intent: Compare two domains for similarity
    question: Are these two domains visually or textually similar?
  - id: getMacInfo
    intent: Identify the manufacturer of a MAC address
    question: Which company made the device with this MAC address?
  - id: getMacLookupInfo
    intent: Get help for the MAC lookup endpoint
    question: What parameters does the MAC address lookup endpoint accept?
  - id: getFullReport
    intent: Get a full intelligence report on a domain
    question: Can I get a combined report covering everything DomScan knows about a domain?
  phrasing_ops: 7
  slug: domscan-osint-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Privacy-first phone number validation and formatting against bundled numbering-plan metadata
  name: DomScan Phone Intelligence API
  phrasing_intents:
  - id: validatePhoneNumber
    intent: Validate and normalize one phone number
    question: How do I check whether a phone number is valid and normalize it?
  - id: validatePhoneNumbersBulk
    intent: Validate up to 100 phone numbers
    question: Can I validate a batch of phone numbers in one request?
  phrasing_ops: 2
  slug: domscan-phone-intelligence-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Scheduled standard-TLD rows from official sources and separate exact-domain quotes. Current public provider coverage and source scope are documented per integration.
  name: DomScan Pricing API
  phrasing_intents:
  - id: getPrices
    intent: List daily standard TLD pricing snapshots
    question: What does the daily standard pricing snapshot cover for each TLD?
  - id: getTldPricing
    intent: Get daily pricing for a TLD
    question: How much do standard pricing slots for a TLD cost?
  - id: bulkPricing
    intent: Bulk price up to 50 TLDs
    question: Can I price up to 50 TLDs in one request?
  - id: getRegistrars
    intent: List registrar pricing metadata
    question: Which registrars offer standard pricing and exact-domain quotes?
  - id: comparePrices
    intent: Compare standard and exact-domain prices for a domain
    question: What standard and exact-domain prices are available for a domain?
  phrasing_ops: 5
  slug: domscan-pricing-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Typed RDAP lookups and related registration analysis
  name: DomScan RDAP API
  phrasing_intents:
  - id: bulkGetRdap
    intent: Look up many domains, IPs or ASNs in one RDAP batch
    question: How do I run raw RDAP lookups on a batch of domains at once?
  phrasing_ops: 1
  slug: domscan-rdap-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Compound API endpoints bundling multiple services with credit savings
  name: DomScan Recipes API
  phrasing_intents:
  - id: listRecipes
    intent: List domain analysis recipes
    question: Which compound domain analysis recipes are available and how many credits does each cost?
  - id: recipeDueDiligence
    intent: Do a full domain acquisition analysis
    question: How do I check a domain's availability, valuation, health, reputation and typosquatting in one call?
  - id: recipeBrandLaunch
    intent: Check a brand domain for pre-launch readiness
    question: Is my brand's domain ready to launch, with DNS, SSL, email and social checks?
  - id: recipeThreatAssessment
    intent: Assess a domain for typosquatting and brand threats
    question: How do I find typosquatted domains that impersonate my brand?
  - id: recipeDomainFinder
    intent: Discover brandable domains from keywords
    question: Can AI suggest brandable domain names from keywords and check their availability?
  - id: recipeCompetitorIntel
    intent: Analyze a competitor's domain infrastructure
    question: What tech stack, DNS and certificates does a competitor use?
  - id: recipePortfolioAudit
    intent: Audit a portfolio of domains (GET)
    question: How do I audit a list of domains for health, valuation and pricing in one call?
  - id: recipePortfolioAuditPost
    intent: Audit a large domain portfolio (POST)
    question: Can I audit more than 50 domains in one request?
  phrasing_ops: 13
  slug: domscan-recipes-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Security posture, reputation, exposure, and vulnerability intelligence
  name: DomScan Security API
  phrasing_intents:
  - id: bulkGetCertificates
    intent: Search Certificate Transparency for domains
    question: Can I search Certificate Transparency logs for several domains at once?
  - id: bulkGetSubdomains
    intent: Discover subdomains for domains
    question: Can I pass a list of root domains and get their subdomains back?
  - id: bulkGetEmailAuth
    intent: Audit SPF, DKIM and DMARC for domains
    question: Can I check email authentication for a batch of domains with one request?
  - id: getVulnerabilities
    intent: Scan a domain for known vulnerabilities
    question: How do I run a passive vulnerability scan on a website?
  - id: getSecurityRating
    intent: Get a domain's security rating
    question: What is the overall security rating for a domain?
  - id: getSecurityHeadersAudit
    intent: Audit HTTP security headers
    question: Can I audit the security headers on a website?
  - id: getSecurityTxt
    intent: Validate a domain's security.txt
    question: Is there a security.txt file on my domain, and is it valid?
  - id: getIdnAnalysis
    intent: Analyze homograph and IDN risk
    question: Can I check whether a domain name is a homograph attack?
  phrasing_ops: 8
  slug: domscan-security-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Social media handle availability checking
  name: DomScan Social API
  phrasing_intents:
  - id: checkNameAvailability
    intent: Check a name across domains, handles and packages
    question: Is a domain name available across the top TLDs?
  - id: checkSocialHandles
    intent: Check a social handle across platforms
    question: Is a username taken on any social platform?
  - id: bulkCheckSocialHandles
    intent: Check several handles at once
    question: Can I check up to ten handles in a single request?
  - id: getSocialInfo
    intent: List supported social handle checks
    question: Which platforms and resources can I check a handle against?
  phrasing_ops: 4
  slug: domscan-social-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: SSL certificate grading, chain analysis, and expiry monitoring
  name: DomScan SSL Analysis API
  phrasing_intents:
  - id: getSslAudit
    intent: Run a live SSL/TLS audit
    question: How secure is a domain's TLS setup right now?
  - id: getSslDeepScan
    intent: Start a premium SSL deep scan
    question: Can I get a cached deep scan of a domain's TLS setup?
  - id: getSslDeepScanStatus
    intent: Poll a premium SSL deep scan
    question: Has my deep SSL scan finished?
  - id: getSslGrade
    intent: Get an SSL security grade
    question: What SSL grade does a domain get?
  - id: getSslChain
    intent: Analyze a domain's SSL certificate chain
    question: Is a domain's certificate chain valid?
  - id: getSslExpiring
    intent: Check if a domain's SSL certificate is expiring
    question: Is a domain's SSL certificate about to expire?
  phrasing_ops: 6
  slug: domscan-ssl-analysis-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: TLS certificate, protocol, and transport security checks
  name: DomScan SSL API
  phrasing_intents:
  - id: bulkGetCertificates
    intent: Search public SSL certificates for domains
    question: Can I look up public SSL certificates for a batch of domains at once?
  phrasing_ops: 1
  slug: domscan-ssl-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Certificate transparency search and subdomain discovery
  name: DomScan SSL Certificates API
  phrasing_intents:
  - id: getCertificates
    intent: Search certificate transparency logs for a domain
    question: Which SSL certificates have been issued for my domain according to certificate transparency logs?
  - id: getSubdomains
    intent: Discover subdomains from public sources
    question: What subdomains of my domain can be found in public certificate transparency logs?
  phrasing_ops: 2
  slug: domscan-ssl-certificates-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: TLD information, comparison, and coverage data
  name: DomScan TLD Intelligence API
  phrasing_intents:
  - id: getTlds
    intent: List top-level domains
    question: Which TLDs are available for domain availability checks?
  - id: getTldDetail
    intent: Get details for one TLD
    question: What does DomScan know about a specific top-level domain?
  - id: compareDomains
    intent: Compare domains side by side
    question: How do I compare two or more domains for availability, valuation and brand score?
  - id: getCoverage
    intent: List RDAP bootstrap coverage
    question: Which TLDs have RDAP endpoints in the bootstrap map?
  phrasing_ops: 4
  slug: domscan-tld-intelligence-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Detect typosquatting and brand impersonation risks
  name: DomScan Typosquatting API
  phrasing_intents:
  - id: getTyposquatting
    intent: Generate typo permutations for a domain
    question: How do I get every possible typo variation of a domain name?
  - id: analyzeTyposquattingThreats
    intent: Run a live threat scan on a domain
    question: Which typo variants of my domain are actually registered and resolving?
  - id: generateTyposquattingReport
    intent: Generate a brand protection report
    question: Can I get defensive registration priorities and monitoring recommendations for my brand?
  - id: quickTyposquattingCheck
    intent: Find registered typo domains fast
    question: Which of my domain's typos are already registered?
  - id: getTypoPermutations
    intent: Generate typo permutations without checking registration
    question: How do I generate all possible typos of a domain without checking which are registered?
  - id: getProtectionScore
    intent: Calculate a typosquatting protection score
    question: How vulnerable is my domain to typosquatting?
  phrasing_ops: 6
  slug: domscan-typosquatting-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: API key management and usage statistics (requires login)
  name: DomScan User API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys exist on my account?
  - id: createApiKey
    intent: Create an API key
    question: How do I create a new API key for my account?
  - id: updateApiKey
    intent: Rename an API key
    question: Can I rename an existing API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  - id: getCreditBalance
    intent: Check my API credit balance
    question: How many API credits do I have left?
  - id: getCredits
    intent: View my credit balance and history
    question: Where can I see my account's credit balance and recent transactions?
  - id: getUsage
    intent: Get API usage statistics
    question: How much have we used the API this month?
  - id: getEmailPreferences
    intent: Get my email preferences
    question: Which email categories am I subscribed to?
  phrasing_ops: 20
  slug: domscan-user-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Domain monitoring for expiration and availability (requires login)
  name: DomScan Watchlist API
  phrasing_intents:
  - id: listWatchlistAlerts
    intent: List watchlist alert subscriptions
    question: Which domains am I being alerted about on my watchlist?
  - id: createWatchlistAlert
    intent: Subscribe a domain to watchlist alerts
    question: How do I get an alert when a domain's SSL certificate is about to expire?
  - id: getWatchlistAlert
    intent: Get a watchlist alert subscription
    question: What events has a specific watchlist alert subscription seen?
  - id: updateWatchlistAlert
    intent: Pause, resume or change watchlist alert settings
    question: Can I pause a watchlist alert without deleting it?
  - id: deleteWatchlistAlert
    intent: Stop a watchlist email alert
    question: How do I stop getting email alerts for a domain watchlist subscription?
  - id: getWatchlist
    intent: List domains on my watchlist
    question: Which domains am I watching for expiration?
  - id: addToWatchlist
    intent: Add a domain to my watchlist
    question: How do I start watching a domain for expiration?
  - id: removeFromWatchlist
    intent: Remove a domain from my watchlist
    question: How do I stop watching a domain on my watchlist?
  phrasing_ops: 11
  slug: domscan-watchlist-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Tech stack detection, categorization, and reputation
  name: DomScan Web Intelligence API
  phrasing_intents:
  - id: bulkGetHosting
    intent: Detect hosting and infrastructure for domains
    question: Which CDN, WAF and DNS providers host a batch of domains?
  - id: getTechStack
    intent: Detect the technology stack of a website
    question: What web server, framework and CDN does a site run on?
  - id: scrapePage
    intent: Scrape a single public web page
    question: Can I fetch the raw HTML of one public page?
  - id: createScrapeJob
    intent: Queue an asynchronous web scrape job
    question: Can I queue a batch of URLs to be scraped later?
  - id: getScrapeJob
    intent: Check progress of an asynchronous scrape job
    question: Has my queued scrape job finished yet?
  - id: getScrapeJobResults
    intent: Get results of an asynchronous scrape job
    question: Where do I download the scraped pages from a finished job?
  - id: postTechStackBulk
    intent: Detect technology stacks for several sites
    question: Can I run the fast tech detector on a list of domains?
  - id: createTechScanJob
    intent: Create an asynchronous technology scan job
    question: Can I create a durable scan job for up to 100 targets?
  phrasing_ops: 45
  slug: domscan-web-intelligence-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Domain registration data lookup via RDAP and WHOIS
  name: DomScan WHOIS/RDAP API
  phrasing_intents:
  - id: bulkGetDomainProfile
    intent: Get normalized profiles for many domains
    question: Can I get normalized registration profiles for a list of domains in one call?
  - id: getWhois
    intent: Look up WHOIS data for a domain
    question: Is a domain registered, and who is the registrar?
  - id: getWhoisV2
    intent: Look up WHOIS and RDAP in parallel
    question: Can I get both RDAP and traditional WHOIS for a domain in one call?
  - id: bulkWhois
    intent: Look up WHOIS for many domains
    question: Can I look up WHOIS records for a batch of domains?
  - id: getWhoisHistory
    intent: Read recorded WHOIS observations
    question: Has a domain's WHOIS changed over time?
  - id: getRdap
    intent: Get raw RDAP data for a domain
    question: Can I get the raw RDAP record for a domain?
  - id: getDomainProfile
    intent: Get a normalized domain registration profile
    question: Can I get registration dates, registrar and nameservers for a domain in one clean profile?
  phrasing_ops: 7
  slug: domscan-whois-rdap-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Bank details, VAT numbers, healthcare providers and sanctions screening against official registers and lists
  name: DomScan Business Verification API
  phrasing_intents:
  - id: validateBankDetails
    intent: Validate an IBAN, BIC or US routing number
    question: How do I check that an IBAN is valid for a country?
  - id: validateVatNumber
    intent: Check a VAT or tax ID
    question: Is this VAT number valid in the EU VAT register?
  - id: validateNationalId
    intent: Validate a Spanish DNI, NIE or NIF
    question: How do I check that a Spanish national ID number is well formed?
  - id: screenSanctions
    intent: Screen a name against sanctions lists
    question: Is this person or company on any sanctions lists?
  - id: lookupNpi
    intent: Look up a US healthcare provider by NPI
    question: Is this National Provider Identifier active in the NPPES registry?
  - id: searchNpi
    intent: Search US healthcare providers
    question: How do I find healthcare providers in a city by specialty?
  phrasing_ops: 6
  slug: domscan-business-verification-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: US healthcare provider lookup and verification by NPI
  name: DomScan Healthcare API
  phrasing_intents:
  - id: lookupNpi
    intent: Look up a US healthcare provider by NPI
    question: Is this National Provider Identifier valid and active?
  - id: searchNpi
    intent: Search US healthcare providers
    question: How do I find a doctor by name and specialty?
  phrasing_ops: 2
  slug: domscan-healthcare-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Website legal pages, consent tooling and trackers
  name: DomScan Privacy API
  phrasing_intents:
  - id: getLegalCompliance
    intent: Read a website's legal pages and trackers
    question: What privacy policy, terms and cookie policy does a website link to?
  phrasing_ops: 1
  slug: domscan-privacy-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: The SEO API from DomScan — 16 operation(s) for seo.
  name: DomScan SEO API
  phrasing_intents:
  - id: getRobotsTxt
    intent: Parse a website's robots.txt
    question: Which user agents does a site's robots.txt allow or disallow?
  - id: getSitemapAudit
    intent: Discover and audit XML sitemaps
    question: Which sitemaps does a site publish, and are they valid?
  - id: testRobotsTxt
    intent: Test URLs against robots.txt
    question: Can I test whether a crawler is blocked from a path without fetching robots.txt?
  - id: getOnPageAudit
    intent: Audit a page's on-page SEO
    question: Is a page's title, meta description and canonical tag on point?
  - id: getRenderDiff
    intent: Compare raw and rendered HTML for SEO
    question: How much does JavaScript change a page's title, meta description and links?
  - id: getStructuredData
    intent: Extract and validate structured data
    question: What structured data does a page contain, and is it valid?
  - id: getKeywordDensity
    intent: Analyze keyword density and phrase frequency
    question: What are the most frequent keywords on a page and their density?
  - id: getPageLinks
    intent: List a page's links and check for broken ones
    question: Which links on a page are broken, and which are nofollow or sponsored?
  phrasing_ops: 16
  slug: domscan-seo-api
- baseURL: https://domscan.net
  baseurl_source: spec
  description: Signed monitoring alerts delivered to your HTTPS endpoints, billed per delivered alert
  name: DomScan Webhooks API
  phrasing_intents:
  - id: listAlertWebhooks
    intent: List monitoring alert webhooks
    question: Which HTTPS endpoints receive my domain monitoring alerts?
  - id: createAlertWebhook
    intent: Register an HTTPS endpoint for alert webhooks
    question: How do I get domain monitoring alerts sent to my own HTTPS endpoint?
  - id: updateAlertWebhook
    intent: Enable, disable or change an alert webhook
    question: How do I pause an alert webhook without deleting it?
  - id: deleteAlertWebhook
    intent: Delete an alert webhook endpoint
    question: How do I stop monitoring alerts from going to a webhook endpoint?
  - id: testAlertWebhook
    intent: Send a test alert webhook
    question: Can I send a test event to my alert webhook before going live?
  - id: rotateAlertWebhookSecret
    intent: Rotate an alert webhook's signing secret
    question: How do I rotate the signing secret on an alert webhook?
  - id: listAlertWebhookDeliveries
    intent: List deliveries to an alert webhook
    question: Did my alert webhook receive the latest deliveries?
  phrasing_ops: 7
  slug: domscan-webhooks-api
artifact_total: 53
asyncapis:
- description: ''
  name: Domscan Webhooks
  slug: domscan-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://domscan.net/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/domscan/capabilities/domscan-capability-edges.yml
  title: DomScan Business Capability Map
  type: CapabilityMap
  url: capabilities/domscan-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://domscan.net/mcp
- group: company
  title: ''
  type: Website
  url: https://domscan.net
- group: auth
  href: https://artifacts.apis.io/domscan/security/domscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domscan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/domscan/authentication/domscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domscan-authentication.yml
- group: agent
  href: https://artifacts.apis.io/domscan/well-known/domscan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domscan-well-known.yml
- group: agent
  href: https://artifacts.apis.io/domscan/mcp/domscan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domscan-mcp.yml
- group: auth
  href: https://artifacts.apis.io/domscan/scopes/domscan-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/domscan-scopes.yml
- group: design
  href: https://artifacts.apis.io/domscan/errors/domscan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domscan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domscan/lifecycle/domscan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domscan-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/domscan/changelog/domscan-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domscan-changelog.yml
- group: design
  href: https://artifacts.apis.io/domscan/conventions/domscan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domscan-conventions.yml
- group: design
  href: https://artifacts.apis.io/domscan/conventions/domscan-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/domscan-conventions.yml
- group: design
  href: https://artifacts.apis.io/domscan/conformance/domscan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domscan-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/domscan/plans/domscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domscan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/domscan/rate-limits/domscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domscan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/domscan/data-model/domscan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domscan-data-model.yml
- group: build
  href: https://artifacts.apis.io/domscan/cli/domscan-cli.yml
  title: ''
  type: CLI
  url: cli/domscan-cli.yml
- group: build
  href: https://artifacts.apis.io/domscan/packages/domscan-packages.yml
  title: ''
  type: Packages
  url: packages/domscan-packages.yml
- group: build
  href: https://artifacts.apis.io/domscan/packages/domscan-packages.yml
  title: ''
  type: SDKs
  url: packages/domscan-packages.yml
- group: design
  href: https://artifacts.apis.io/domscan/asyncapi/domscan-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/domscan-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/domscan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/domscan/overlays/domscan-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/domscan-openapi-overlay.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://domscan.net/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://domscan.net/quickstart
- group: company
  title: ''
  type: Blog
  url: https://domscan.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://domscan.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://domscan.net/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://domscan.net/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://domscan.net/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/estevecastells
- group: commercial
  href: https://artifacts.apis.io/domscan/terms/domscan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/domscan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/domscan/privacy/domscan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/domscan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/domscan/eligibility/domscan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/domscan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/domscan/ai-preferences/domscan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/domscan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/domscan/data-license/domscan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/domscan-data-license.yml
created: '2026-07-12'
description: Domain intelligence API for domain availability, DNS, WHOIS/RDAP, valuation, security checks, email posture, social handle checks, and monitoring workflows. Offers REST API, machine-readable contracts, a hosted MCP server, and llms.txt.
finops:
- has_sources: true
  method: derived
  name: DomScan Finops
  primary_unit: credits
  service_category: ''
  slug: domscan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/domscan.png
layout: provider
mcp_servers:
- description: ''
  name: DomScan MCP Server
  slug: mcp
modified: '2026-10-06'
name: DomScan
nav: Providers
network: true
overview: 'DomScan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Agent Readiness API, Batch API, Brand Protection API, and 37 more. Tagged areas include Domains, DNS, WHOIS, RDAP, and SSL/TLS.


  The DomScan catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DomScan''s developer surface includes authentication, changelog, CLI, API reference, getting-started guide, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: DomScan Plans Pricing
  plan_count: 4
  slug: domscan-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: DomScan Rate Limits
  slug: domscan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 120
  extends:
  - spectral:oas
  name: DomScan API Rules
  rule_count: 79
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 25
  slug: domscan-rules
scopes:
- name: DomScan Scopes
  scope_count: 1
  slug: domscan-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.57
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 67.6
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 54.8
  previous_composite: 66.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 40
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/domscan/domscan-2026-07-25T212249.png
security:
- kind: authentication
  name: DomScan Authentication
  slug: domscan-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DomScan Domain Security
  slug: domscan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: domscan-brand-protection-monitoring
  slug: domscan-brand-protection-monitoring
  url: https://artifacts.apis.io/domscan/skills/domscan-brand-protection-monitoring.md
- name: domscan-domain-acquisition-due-diligence
  slug: domscan-domain-acquisition-due-diligence
  url: https://artifacts.apis.io/domscan/skills/domscan-domain-acquisition-due-diligence.md
- name: domscan-email-deliverability-audit
  slug: domscan-email-deliverability-audit
  url: https://artifacts.apis.io/domscan/skills/domscan-email-deliverability-audit.md
- name: domscan-find-available-domain
  slug: domscan-find-available-domain
  url: https://artifacts.apis.io/domscan/skills/domscan-find-available-domain.md
slug: domscan
tags:
- Domains
- DNS
- WHOIS
- RDAP
- SSL/TLS
- Email Security
- Domain Valuation
- Brand Protection
- OSINT
- Threat Intelligence
- MCP
- Agent-Native
website: https://domscan.net
---
