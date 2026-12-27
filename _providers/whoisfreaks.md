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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: WhoisFreaks Agentic Access
  operation_count: 60
  slug: whoisfreaks-agentic-access
  summary_line: 60 operations · 5 acting
api_count: 1
apis:
- description: Official open-source Model Context Protocol server (Java) exposing 14 WhoisFreaks domain-intelligence tools to MCP-compatible AI clients. Distributed as source and as the whoisfreaks/mcp-server Docker
  name: WhoisFreaks MCP Server
  slug: mcp-server
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Account, API key, and usage utilities
  name: WhoisFreaks Account API
  phrasing_intents:
  - id: rotateApiKey
    intent: Rotate my API key
    question: How do I replace my WhoisFreaks API key with a new one?
  - id: accountUsage
    intent: Check my account credit usage
    question: How many API credits have I used so far?
  - id: databaseFileStatus
    intent: Check freshness of downloadable database files
    question: When were the downloadable database files last updated?
  phrasing_ops: 3
  slug: whoisfreaks-account-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Autonomous System Number WHOIS
  name: WhoisFreaks ASN WHOIS API
  phrasing_intents:
  - id: asnWhois
    intent: Look up WHOIS for an ASN
    question: Who owns a given autonomous system number?
  phrasing_ops: 1
  slug: whoisfreaks-asn-whois-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: ASN WHOIS database snapshots
  name: WhoisFreaks Databases - ASN WHOIS API
  phrasing_intents:
  - id: dbAsnWhois
    intent: Download the ASN WHOIS snapshot
    question: Can I download the full ASN WHOIS database as a file?
  - id: dbAsnWhoisStatus
    intent: Check ASN WHOIS snapshot status
    question: Which ASN WHOIS snapshot dates are available to download?
  phrasing_ops: 2
  slug: whoisfreaks-databases-asn-whois-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: DNS database snapshots
  name: WhoisFreaks Databases - DNS API
  phrasing_intents:
  - id: dbDnsDaily
    intent: Download the daily DNS database update
    question: Where can I download yesterday's changes to the DNS database?
  - id: dbDnsWeekly
    intent: Download the weekly DNS database update
    question: Is there a weekly roll-up of DNS record changes I can pull?
  - id: dbDnsMonthly
    intent: Download the monthly DNS database update
    question: Can I download a full month of DNS record changes in one file?
  phrasing_ops: 3
  slug: whoisfreaks-databases-dns-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Expiring and dropped domain downloads
  name: WhoisFreaks Databases - Expiring & Dropped API
  phrasing_intents:
  - id: dbExpired
    intent: Download the expiring domains file
    question: Where can I get a list of domains that are about to expire?
  - id: dbExpiredCleaned
    intent: Download cleaned WHOIS for expiring domains
    question: Is there a cleaned, normalized WHOIS file for expiring domains?
  - id: dbDropped
    intent: Download the dropped domains file
    question: Where do I download the list of domains that just dropped?
  - id: dbDroppedJson
    intent: List dropped domains as JSON
    question: Can I get dropped domains as a JSON response instead of a file download?
  - id: dbDroppedBacklinks
    intent: Download dropped domains that have backlinks
    question: Which recently dropped domains still have backlinks pointing at them?
  phrasing_ops: 5
  slug: whoisfreaks-databases-expiring-dropped-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: IP geolocation database snapshots
  name: WhoisFreaks Databases - IP Geolocation API
  phrasing_intents:
  - id: dbIpCountryStatus
    intent: Check IP-to-country snapshot status
    question: Is a new IP to country snapshot available yet?
  - id: dbIpCountry
    intent: Download the IP-to-country snapshot
    question: Can I download a full IP to country mapping database?
  - id: dbIpCityStatus
    intent: Check IP-to-city snapshot status
    question: Has the IP to city database been refreshed recently?
  - id: dbIpCity
    intent: Download the IP-to-city snapshot
    question: Can I download a city-level IP geolocation database for offline use?
  phrasing_ops: 4
  slug: whoisfreaks-databases-ip-geolocation-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: IP security database snapshots
  name: WhoisFreaks Databases - IP Security API
  phrasing_intents:
  - id: dbIpSecurity
    intent: Download the IP security snapshot
    question: Can I download a bulk database of IP security and threat flags?
  - id: dbIpSecurityStatus
    intent: Check IP security snapshot status
    question: Is the latest IP security snapshot available?
  phrasing_ops: 2
  slug: whoisfreaks-databases-ip-security-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: IP WHOIS database snapshots
  name: WhoisFreaks Databases - IP WHOIS API
  phrasing_intents:
  - id: dbIpWhois
    intent: Download the IP WHOIS snapshot
    question: Can I download WHOIS data for all IP ranges as a file?
  - id: dbIpWhoisStatus
    intent: Check IP WHOIS snapshot status
    question: Is a new IP WHOIS snapshot ready to download?
  phrasing_ops: 2
  slug: whoisfreaks-databases-ip-whois-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Newly registered domain downloads
  name: WhoisFreaks Databases - Newly Registered API
  phrasing_intents:
  - id: dbNewlyGtld
    intent: Download newly registered gTLD domains (CSV)
    question: Where can I download newly registered .com and other gTLD domains?
  - id: dbNewlyCctld
    intent: Download newly registered ccTLD domains (CSV)
    question: Can I download newly registered country-code domains like .de or .uk?
  - id: dbNewlyGtldCleaned
    intent: Download cleaned WHOIS for new gTLD domains
    question: Is there a cleaned WHOIS CSV for newly registered gTLD domains?
  - id: dbNewlyCctldCleaned
    intent: Download cleaned WHOIS for new ccTLD domains
    question: Is there a cleaned WHOIS CSV for newly registered country-code domains?
  - id: dbNewlyGtldJson
    intent: List newly registered gTLD domains as JSON
    question: Can I get new gTLD registrations as JSON instead of a CSV download?
  - id: dbNewlyCctldJson
    intent: List newly registered ccTLD domains as JSON
    question: Can I pull new country-code domain registrations as JSON?
  - id: dbNewlyDns
    intent: Download newly registered domains with DNS
    question: Can I get newly registered domains together with their DNS records?
  phrasing_ops: 7
  slug: whoisfreaks-databases-newly-registered-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Subdomain database snapshots
  name: WhoisFreaks Databases - Subdomains API
  phrasing_intents:
  - id: dbSubdomainsDaily
    intent: Download the daily subdomains database update
    question: Where can I get a daily file of newly discovered subdomains?
  - id: dbSubdomainsWeekly
    intent: Download the weekly subdomains database update
    question: Is there a weekly subdomains database I can sync from?
  - id: dbSubdomainsMonthly
    intent: Download the monthly subdomains database update
    question: Can I pull a monthly bulk file of subdomains?
  phrasing_ops: 3
  slug: whoisfreaks-databases-subdomains-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: The Databases - Threat Feed API from WhoisFreaks — 6 operation(s) for databases - threat feed.
  name: WhoisFreaks Databases - Threat Feed API
  phrasing_intents:
  - id: downloadThreatFeedPhishing
    intent: Download the daily phishing threat feed
    question: Where can I download a daily list of phishing domains?
  - id: downloadThreatFeedPhishingSample
    intent: Download a sample of the phishing threat feed
    question: Is there a free phishing feed sample I can evaluate first?
  - id: downloadThreatFeedMalware
    intent: Download the daily malware threat feed
    question: Where do I get a daily feed of malware-hosting domains?
  - id: downloadThreatFeedMalwareSample
    intent: Download a sample of the malware threat feed
    question: Can I preview the malware feed before subscribing?
  - id: downloadThreatFeedSpam
    intent: Download the daily spam threat feed
    question: Where can I download a daily list of spam domains for blocklisting?
  - id: downloadThreatFeedSpamSample
    intent: Download a sample of the spam threat feed
    question: Is a sample of the spam domain feed available to test with?
  phrasing_ops: 6
  slug: whoisfreaks-databases-threat-feed-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: WHOIS database snapshots
  name: WhoisFreaks Databases - WHOIS API
  phrasing_intents:
  - id: dbWhoisDaily
    intent: Download the daily domain WHOIS database update
    question: Where can I download each day's changed domain WHOIS records?
  - id: dbWhoisWeekly
    intent: Download the weekly domain WHOIS database update
    question: Is there a weekly domain WHOIS database file to keep my copy in sync?
  - id: dbWhoisMonthly
    intent: Download the monthly domain WHOIS database update
    question: Can I download a monthly bulk dump of domain WHOIS records?
  phrasing_ops: 3
  slug: whoisfreaks-databases-whois-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: DNS lookup APIs (live, historical, reverse, bulk)
  name: WhoisFreaks DNS API
  phrasing_intents:
  - id: dnsLive
    intent: Look up current DNS records
    question: What are the current MX and TXT records for a domain?
  - id: dnsHistorical
    intent: Get historical DNS records for a domain
    question: How can I see what DNS records a domain used to have?
  - id: dnsReverse
    intent: Find domains by IP or DNS record value
    question: Which domains point to a given IP address?
  - id: dnsBulk
    intent: Look up DNS for many domains and IPs at once
    question: Can I check DNS records for a hundred domains in one request?
  phrasing_ops: 4
  slug: whoisfreaks-dns-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Check domain availability
  name: WhoisFreaks Domain Availability API
  phrasing_intents:
  - id: domainAvailabilityV2
    intent: Check if a domain is available to register
    question: Is a particular domain name still available to register?
  - id: bulkDomainAvailabilityV2
    intent: Check availability for a batch of domains
    question: Can I check availability for up to 100 domain names in one call?
  phrasing_ops: 2
  slug: whoisfreaks-domain-availability-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Real-time domain threat assessment and trust scoring
  name: WhoisFreaks Domain Reputation API
  phrasing_intents:
  - id: domainReputation
    intent: Assess a domain's threat reputation
    question: Is this domain malicious or safe to trust?
  phrasing_ops: 1
  slug: whoisfreaks-domain-reputation-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: IP geolocation lookup
  name: WhoisFreaks Geolocation API
  phrasing_intents:
  - id: geolocation
    intent: Geolocate an IP address
    question: Where is a given IP address located?
  - id: bulkGeolocation
    intent: Geolocate a batch of IP addresses
    question: Can I geolocate up to 100 IPs in a single request?
  phrasing_ops: 2
  slug: whoisfreaks-geolocation-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: IP threat intelligence
  name: WhoisFreaks IP Reputation API
  phrasing_intents:
  - id: ipReputation
    intent: Check an IP for VPN, proxy, Tor or bot activity
    question: Is this IP address a VPN, proxy or Tor exit node?
  - id: bulkIpReputation
    intent: Check reputation for a batch of IPs
    question: Can I screen up to 100 IP addresses for threats in one request?
  phrasing_ops: 2
  slug: whoisfreaks-ip-reputation-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: IP address WHOIS
  name: WhoisFreaks IP WHOIS API
  phrasing_intents:
  - id: ipWhois
    intent: Look up WHOIS for an IP address
    question: Who is the registered owner of an IP address?
  phrasing_ops: 1
  slug: whoisfreaks-ip-whois-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: SSL certificate lookup
  name: WhoisFreaks SSL API
  phrasing_intents:
  - id: sslLookup
    intent: Inspect a domain's live SSL certificate
    question: When does a website's SSL certificate expire?
  phrasing_ops: 1
  slug: whoisfreaks-ssl-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Subdomain enumeration
  name: WhoisFreaks Subdomains API
  phrasing_intents:
  - id: subdomains
    intent: Find all subdomains of a domain
    question: What subdomains exist under a domain, including nested ones?
  phrasing_ops: 1
  slug: whoisfreaks-subdomains-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: Detect typo variants of brand domains
  name: WhoisFreaks Typosquatting API
  phrasing_intents:
  - id: typosquatting
    intent: Find typo variants of a brand domain
    question: Which lookalike domains are typosquatting my brand?
  phrasing_ops: 1
  slug: whoisfreaks-typosquatting-api
- baseURL: https://api.whoisfreaks.com
  baseurl_source: declared
  description: WHOIS lookup APIs (live, historical, reverse, bulk)
  name: WhoisFreaks WHOIS API
  phrasing_intents:
  - id: whoisLive
    intent: Look up current WHOIS for a domain
    question: Who currently owns a domain and when does it expire?
  - id: bulkWhois
    intent: Look up WHOIS for many domains at once
    question: Can I run WHOIS on up to 100 domains in one request?
  - id: whoisHistory
    intent: Get a domain's historical WHOIS records
    question: How has a domain's ownership changed over the years?
  - id: whoisReverse
    intent: Find domains by a keyword in WHOIS records
    question: Which domains are registered by a given company or email?
  phrasing_ops: 4
  slug: whoisfreaks-whois-api
artifact_total: 83
asyncapis:
- description: ''
  name: Whoisfreaks Monitoring Webhooks
  slug: whoisfreaks-monitoring-webhooks
collections:
- collection_type: open
  name: WhoisFreaks Account API
  slug: open-whoisfreaks-account-api
- collection_type: open
  name: WhoisFreaks ASN WHOIS API
  slug: open-whoisfreaks-asn-whois-api
- collection_type: open
  name: WhoisFreaks Databases - ASN WHOIS API
  slug: open-whoisfreaks-databases-asn-whois-api
- collection_type: open
  name: WhoisFreaks Databases - DNS API
  slug: open-whoisfreaks-databases-dns-api
- collection_type: open
  name: WhoisFreaks Databases - Expiring & Dropped API
  slug: open-whoisfreaks-databases-expiring-dropped-api
- collection_type: open
  name: WhoisFreaks Databases - IP Geolocation API
  slug: open-whoisfreaks-databases-ip-geolocation-api
- collection_type: open
  name: WhoisFreaks Databases - IP Security API
  slug: open-whoisfreaks-databases-ip-security-api
- collection_type: open
  name: WhoisFreaks Databases - IP WHOIS API
  slug: open-whoisfreaks-databases-ip-whois-api
- collection_type: open
  name: WhoisFreaks Databases - Newly Registered API
  slug: open-whoisfreaks-databases-newly-registered-api
- collection_type: open
  name: WhoisFreaks Databases - Subdomains API
  slug: open-whoisfreaks-databases-subdomains-api
- collection_type: open
  name: WhoisFreaks Databases - Threat Feed API
  slug: open-whoisfreaks-databases-threat-feed-api
- collection_type: open
  name: WhoisFreaks Databases - WHOIS API
  slug: open-whoisfreaks-databases-whois-api
- collection_type: open
  name: WhoisFreaks DNS API
  slug: open-whoisfreaks-dns-api
- collection_type: open
  name: WhoisFreaks Domain Availability API
  slug: open-whoisfreaks-domain-availability-api
- collection_type: open
  name: WhoisFreaks Domain Reputation API
  slug: open-whoisfreaks-domain-reputation-api
- collection_type: open
  name: WhoisFreaks Geolocation API
  slug: open-whoisfreaks-geolocation-api
- collection_type: open
  name: WhoisFreaks IP Reputation API
  slug: open-whoisfreaks-ip-reputation-api
- collection_type: open
  name: WhoisFreaks IP WHOIS API
  slug: open-whoisfreaks-ip-whois-api
- collection_type: open
  name: WhoisFreaks SSL API
  slug: open-whoisfreaks-ssl-api
- collection_type: open
  name: WhoisFreaks Subdomains API
  slug: open-whoisfreaks-subdomains-api
- collection_type: open
  name: WhoisFreaks Typosquatting API
  slug: open-whoisfreaks-typosquatting-api
- collection_type: open
  name: WhoisFreaks WHOIS API
  slug: open-whoisfreaks-whois-api
common:
- group: agent
  href: https://artifacts.apis.io/whoisfreaks/agentic-access/whoisfreaks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whoisfreaks-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/whoisfreaks/finops/whoisfreaks-finops.yml
  title: ''
  type: FinOps
  url: finops/whoisfreaks-finops.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/rules/whoisfreaks-rules.yml
  title: ''
  type: Spectral
  url: rules/whoisfreaks-rules.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/json-ld/whoisfreaks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whoisfreaks-context.jsonld
- group: design
  href: https://artifacts.apis.io/whoisfreaks/vocabulary/whoisfreaks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whoisfreaks-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/whoisfreaks/hosts/whoisfreaks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whoisfreaks-hosts.yml
- group: build
  href: https://artifacts.apis.io/whoisfreaks/integrations/whoisfreaks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/whoisfreaks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/whoisfreaks/vendors/whoisfreaks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whoisfreaks-vendors.yml
- group: agent
  href: https://artifacts.apis.io/whoisfreaks/mcp/whoisfreaks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whoisfreaks-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.whoisfreaks.com/
- group: other
  href: https://artifacts.apis.io/whoisfreaks/capabilities/whoisfreaks-capability-edges.yml
  title: WhoisFreaks Business Capability Map
  type: CapabilityMap
  url: capabilities/whoisfreaks-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/WhoisFreaks/whoisfreaks-mcp-server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/WhoisFreaks/whoisfreaks-mcp-server/releases
- group: other
  href: https://artifacts.apis.io/whoisfreaks/overlays/whoisfreaks-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whoisfreaks-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whoisfreaks.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://whoisfreaks.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://whoisfreaks.com/documentation/whois-api
- group: start
  title: ''
  type: GettingStarted
  url: https://whoisfreaks.com/integrations/sdk/python
- group: operate
  title: ''
  type: Support
  url: https://whoisfreaks.com/contact
- group: company
  title: ''
  type: Blog
  url: https://whoisfreaks.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WhoisFreaks
- group: commercial
  title: ''
  type: Pricing
  url: https://whoisfreaks.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://whoisfreaks.com/signup
- group: start
  title: ''
  type: Login
  url: https://whoisfreaks.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whoisfreaks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whoisfreaks.com/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/wf-official/api
- group: operate
  title: ''
  type: StatusPage
  url: https://whoisfreaks.com/uptime-status
- group: design
  href: https://artifacts.apis.io/whoisfreaks/lifecycle/whoisfreaks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whoisfreaks-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/whoisfreaks/authentication/whoisfreaks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whoisfreaks-authentication.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/conventions/whoisfreaks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whoisfreaks-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/whoisfreaks/plans/whoisfreaks-plans.yml
  title: ''
  type: Plans
  url: plans/whoisfreaks-plans.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/errors/whoisfreaks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whoisfreaks-problem-types.yml
- group: build
  href: https://artifacts.apis.io/whoisfreaks/examples/whoisfreaks-code-examples.yml
  title: ''
  type: Examples
  url: examples/whoisfreaks-code-examples.yml
- group: build
  href: https://artifacts.apis.io/whoisfreaks/packages/whoisfreaks-packages.yml
  title: ''
  type: Packages
  url: packages/whoisfreaks-packages.yml
- group: build
  href: https://artifacts.apis.io/whoisfreaks/packages/whoisfreaks-packages.yml
  title: ''
  type: SDKs
  url: packages/whoisfreaks-packages.yml
- group: build
  href: https://artifacts.apis.io/whoisfreaks/cli/whoisfreaks-cli.yml
  title: ''
  type: CLI
  url: cli/whoisfreaks-cli.yml
- group: start
  href: https://artifacts.apis.io/whoisfreaks/sandbox/whoisfreaks-sandbox.yml
  title: ''
  type: Console
  url: sandbox/whoisfreaks-sandbox.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/asyncapi/whoisfreaks-monitoring-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whoisfreaks-monitoring-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/whoisfreaks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/whoisfreaks/llms/whoisfreaks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whoisfreaks-llms.txt
- group: agent
  href: https://artifacts.apis.io/whoisfreaks/well-known/whoisfreaks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whoisfreaks-well-known.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/conformance/whoisfreaks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whoisfreaks-conformance.yml
- group: design
  href: https://artifacts.apis.io/whoisfreaks/data-model/whoisfreaks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whoisfreaks-data-model.yml
- group: auth
  href: https://artifacts.apis.io/whoisfreaks/security/whoisfreaks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whoisfreaks-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://whoisfreaks.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/whoisfreaks/changelog/whoisfreaks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whoisfreaks-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/whoisfreaks/terms/whoisfreaks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whoisfreaks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whoisfreaks/privacy/whoisfreaks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whoisfreaks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whoisfreaks/compliance/whoisfreaks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/whoisfreaks-compliance.yml
- group: other
  href: https://artifacts.apis.io/whoisfreaks/eligibility/whoisfreaks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whoisfreaks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/whoisfreaks/ai-preferences/whoisfreaks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/whoisfreaks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/whoisfreaks/data-license/whoisfreaks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whoisfreaks-data-license.yml
created: '2026-07-29'
description: WhoisFreaks is a domain and IP intelligence provider whose REST API suite covers live WHOIS, historical WHOIS, bulk and reverse WHOIS, IP and ASN WHOIS, live/historical/reverse DNS, domain availability with suggestions, typosquatting discovery, SSL certificate lookup, subdomain enumeration, IP geolocation, IP reputation and domain reputation. Alongside the live lookup APIs it ships bulk downloadable databases (WHOIS, DNS, subdomains, IP geolocation, IP security, ASN, newly registered domains, expiring and dropped domains, and daily phishing/malware/spam threat feeds), brand/domain/registrant monitoring services with email, Telegram and webhook alerts, ten officially maintained OpenAPI-generated SDKs, a Go CLI, an n8n community node, and an open-source MCP server exposing fourteen domain-intelligence tools to AI assistants. Authentication is a single apiKey query parameter across every endpoint.
finops:
- has_sources: true
  method: derived
  name: WhoisFreaks Finops
  primary_unit: subscription
  service_category: ''
  slug: whoisfreaks-finops
  template: false
image: https://whoisfreaks.com/images/logo.png
json_schemas:
- name: AccountUsageResponse
  property_count: 3
  slug: whoisfreaks-account-usage-response
- name: AsnWhoisResponse
  property_count: 1
  slug: whoisfreaks-asn-whois-response
- name: BulkDnsResponse
  property_count: 1
  slug: whoisfreaks-bulk-dns-response
- name: BulkDomainAvailabilityRequest
  property_count: 2
  slug: whoisfreaks-bulk-domain-availability-request
- name: BulkDomainAvailabilityResponse
  property_count: 1
  slug: whoisfreaks-bulk-domain-availability-response
- name: BulkWhoisResponse
  property_count: 1
  slug: whoisfreaks-bulk-whois-response
- name: DatabaseFileStatus
  property_count: 7
  slug: whoisfreaks-database-file-status
- name: DnsResponse
  property_count: 7
  slug: whoisfreaks-dns-response
- name: DomainAvailabilityResponse
  property_count: 4
  slug: whoisfreaks-domain-availability-response
- name: DomainReputationResponse
  property_count: 10
  slug: whoisfreaks-domain-reputation-response
- name: GeolocationResponse
  property_count: 5
  slug: whoisfreaks-geolocation-response
- name: HistoricalDnsResponse
  property_count: 4
  slug: whoisfreaks-historical-dns-response
- name: IpReputationResponse
  property_count: 5
  slug: whoisfreaks-ip-reputation-response
- name: IpWhoisResponse
  property_count: 14
  slug: whoisfreaks-ip-whois-response
- name: ReverseDnsResponse
  property_count: 4
  slug: whoisfreaks-reverse-dns-response
- name: ReverseWhoisResponse
  property_count: 4
  slug: whoisfreaks-reverse-whois-response
- name: SnapshotStatus
  property_count: 5
  slug: whoisfreaks-snapshot-status
- name: SslResponse
  property_count: 4
  slug: whoisfreaks-ssl-response
- name: SubdomainsResponse
  property_count: 7
  slug: whoisfreaks-subdomains-response
- name: TyposquattingResponse
  property_count: 7
  slug: whoisfreaks-typosquatting-response
- name: WhoisHistoricalResponse
  property_count: 4
  slug: whoisfreaks-whois-historical-response
- name: WhoisResponse
  property_count: 22
  slug: whoisfreaks-whois-response
jsonld:
- class_count: 77
  name: Whoisfreaks Context
  property_count: 358
  slug: whoisfreaks-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.whoisfreaks.com requiring an API key; 28 tools listed.
  name: WhoisFreaks MCP Server
  slug: whoisfreaks
modified: '2026-08-09'
name: WhoisFreaks
nav: Providers
network: true
overview: 'WhoisFreaks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account API, ASN WHOIS API, Databases - ASN WHOIS API, and 20 more. Tagged areas include WHOIS, DNS, Domain Intelligence, IP Intelligence / Geolocation, and Cybersecurity / Threat Intelligence.


  The WhoisFreaks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WhoisFreaks'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 46 more developer resources.'
plans:
- name: WhoisFreaks Plans
  plan_count: 5
  slug: whoisfreaks-plans
- name: WhoisFreaks Price Estimates
  plan_count: 0
  slug: whoisfreaks-price-estimates
random_paper: 30
rate_limits:
- limit_count: 4
  name: WhoisFreaks Rate Limits
  slug: whoisfreaks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: WhoisFreaks API Rules
  rule_count: 69
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 5
  slug: whoisfreaks-rules
score:
  band: exemplar
  composite: 74.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.81
  coverage:
    artifact_dirs: 49
    catalog_earned: 88.6
    catalog_earned_first_party: 12.0
    catalog_gap: 26.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 72.9
    developer_ergonomics: 83.1
    discoverability: 75.0
    operational_transparency: 66.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 74.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whoisfreaks/whoisfreaks-2026-08-17T080443.png
security:
- kind: authentication
  name: WhoisFreaks Authentication
  slug: whoisfreaks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WhoisFreaks Domain Security
  slug: whoisfreaks-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: brand-typosquat-sweep
  slug: whoisfreaks-brand-typosquat-sweep
  url: https://artifacts.apis.io/whoisfreaks/skills/whoisfreaks-brand-typosquat-sweep.md
- name: domain-due-diligence
  slug: whoisfreaks-domain-due-diligence
  url: https://artifacts.apis.io/whoisfreaks/skills/whoisfreaks-domain-due-diligence.md
- name: bulk-feed-and-database-ingest
  slug: whoisfreaks-feed-ingest
  url: https://artifacts.apis.io/whoisfreaks/skills/whoisfreaks-feed-ingest.md
- name: ip-address-triage
  slug: whoisfreaks-ip-triage
  url: https://artifacts.apis.io/whoisfreaks/skills/whoisfreaks-ip-triage.md
- name: threat-actor-infrastructure-pivot
  slug: whoisfreaks-threat-actor-pivot
  url: https://artifacts.apis.io/whoisfreaks/skills/whoisfreaks-threat-actor-pivot.md
slug: whoisfreaks
tags:
- WHOIS
- DNS
- Domain Intelligence
- IP Intelligence / Geolocation
- Cybersecurity / Threat Intelligence
- OSINT
- Reverse Lookup
- SSL/Certificate
- Domain Monitoring
- Brand Protection
- Threat Feeds
- Domain Availability
website: https://www.whoisfreaks.com/
---
