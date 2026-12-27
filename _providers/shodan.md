---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Shodan Agentic Access
  operation_count: 51
  slug: shodan-agentic-access
  summary_line: 51 operations · 12 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: Account, profile, and API plan information.
  name: Shodan Account API
  phrasing_intents:
  - id: getAccountProfile
    intent: Get my Shodan account profile
    question: What account details are on file for my API key?
  - id: getApiInfo
    intent: Check my API plan and credits
    question: How many API query and scan credits do I have left?
  phrasing_ops: 2
  slug: shodan-account-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: Enterprise bulk data exports.
  name: Shodan Bulk Data API
  phrasing_intents:
  - id: listBulkDatasets
    intent: List bulk data sets
    question: Which bulk data sets are available to my account?
  - id: listBulkDatasetFiles
    intent: List files in a bulk data set
    question: What files are in a bulk data set?
  phrasing_ops: 2
  slug: shodan-bulk-data-api
- baseURL: https://cvedb.shodan.io
  baseurl_source: contract
  description: The CPE API from Shodan — 1 operation(s) for cpe.
  name: Shodan CPE API
  phrasing_intents:
  - id: searchCpes
    intent: Search CPEs for a product
    question: What CPE 2.3 entries match a product name?
  phrasing_ops: 1
  slug: shodan-cpe-api
- baseURL: https://cvedb.shodan.io
  baseurl_source: contract
  conformant_ops: 0
  description: The CVE API from Shodan — 2 operation(s) for cve.
  name: Shodan CVE API
  phrasing_intents:
  - id: getCve
    intent: Get a CVE's details
    question: What is the CVSS score and description of a CVE?
  - id: searchCves
    intent: Search the CVE catalog
    question: Which known-exploited vulnerabilities affect a specific product?
  phrasing_ops: 2
  slug: shodan-cve-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: Browse and search saved Shodan queries.
  name: Shodan Directory API
  phrasing_intents:
  - id: listSavedQueries
    intent: Browse the saved queries directory
    question: Which saved queries have other users shared in the Shodan community?
  - id: searchSavedQueries
    intent: Search the saved queries directory
    question: How do I find saved queries that match a particular search term?
  - id: listSavedQueryTags
    intent: List popular saved query tags
    question: What tags are most commonly used on saved queries?
  phrasing_ops: 3
  slug: shodan-directory-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: Forward, reverse, and domain DNS lookups.
  name: Shodan DNS API
  phrasing_intents:
  - id: getDomainDns
    intent: Look up DNS records for a domain
    question: What subdomains and DNS records are known for a domain?
  - id: resolveHostnames
    intent: Resolve hostnames to IP addresses
    question: How do I find the IP addresses behind a list of hostnames?
  - id: reverseDnsLookup
    intent: Look up hostnames for IP addresses
    question: Which hostnames resolve to a given IP address?
  phrasing_ops: 3
  slug: shodan-dns-api
- baseURL: https://internetdb.shodan.io
  baseurl_source: contract
  description: The InternetDB API from Shodan — 1 operation(s) for internetdb.
  name: Shodan InternetDB API
  phrasing_intents:
  - id: getInternetDbHost
    intent: Look up an IP's ports, CPEs and CVEs
    question: Which open ports and known CVEs does a given IP have?
  phrasing_ops: 1
  slug: shodan-internetdb-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  conformant_ops: 1
  description: Create and manage alerts on monitored IP ranges.
  name: Shodan Network Alerts API
  phrasing_intents:
  - id: createAlert
    intent: Create a network alert on IP ranges
    question: How do I get an alert when Shodan finds a new device in a range I own?
  - id: listAlerts
    intent: List my network alerts
    question: Which network alerts have I created?
  - id: getAlert
    intent: Get a network alert
    question: What filters does a particular network alert use?
  - id: updateAlert
    intent: Change a network alert's IP ranges or name
    question: Can I add another IP range to an existing network alert?
  - id: deleteAlert
    intent: Delete a network alert
    question: How do I stop getting alerts for an IP range I no longer own?
  - id: listAlertTriggers
    intent: List the triggers a network alert can use
    question: Which triggers can I turn on for a network alert?
  - id: enableAlertTrigger
    intent: Turn on a trigger on a network alert
    question: How do I start getting notified when a new device appears in an alert range?
  - id: disableAlertTrigger
    intent: Turn off a trigger on a network alert
    question: How do I stop a network alert from watching for a particular trigger?
  phrasing_ops: 8
  slug: shodan-network-alerts-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: Manage notification providers used by alerts.
  name: Shodan Notifiers API
  phrasing_intents:
  - id: listNotifiers
    intent: List my alert notifiers
    question: Which alert notifiers have I set up?
  - id: createNotifier
    intent: Create an alert notifier
    question: How do I get alerts sent to my email or Slack when a new vulnerability is found?
  - id: listNotifierProviders
    intent: List notification provider types
    question: Which notification providers can I use for alerts?
  - id: getNotifier
    intent: Get an alert notifier
    question: How do I see the configuration of one of my notifiers?
  - id: updateNotifier
    intent: Update an alert notifier
    question: How do I change the provider or args of an existing notifier?
  - id: deleteNotifier
    intent: Delete an alert notifier
    question: How do I stop getting alerts by removing a notifier?
  phrasing_ops: 6
  slug: shodan-notifiers-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  conformant_ops: 0
  description: Request crawls of specific IPs, netblocks, or the entire Internet.
  name: Shodan On-Demand Scanning API
  phrasing_intents:
  - id: listPorts
    intent: List ports Shodan crawls
    question: Which ports does Shodan crawl on the Internet?
  - id: listProtocols
    intent: List protocols for on-demand scans
    question: Which protocols can I use in an on-demand scan?
  - id: createScan
    intent: Crawl an IP or netblock
    question: How do I get Shodan to crawl a specific IP or CIDR range?
  - id: createInternetScan
    intent: Scan the Internet for a port
    question: Can I scan the whole Internet for a single port?
  - id: listScans
    intent: List on-demand scans
    question: Which on-demand scans have I submitted?
  - id: getScan
    intent: Check an on-demand scan's status
    question: Has my on-demand scan finished yet?
  phrasing_ops: 6
  slug: shodan-on-demand-scanning-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: Enterprise organization management.
  name: Shodan Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get my organization's details
    question: Which organization is my API key part of?
  - id: addOrganizationMember
    intent: Add a user to my organization
    question: How do I add a colleague to my organization?
  - id: removeOrganizationMember
    intent: Remove a user from my organization
    question: How do I remove someone from my organization?
  phrasing_ops: 3
  slug: shodan-organization-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  conformant_ops: 0
  description: Search and lookup endpoints for indexed devices.
  name: Shodan Search Methods API
  phrasing_intents:
  - id: getHost
    intent: Get information about a host
    question: What services are running on a given IP address?
  - id: getHostCount
    intent: Count how many hosts match a search
    question: How many hosts match a particular search query?
  - id: searchHosts
    intent: Search the Shodan Internet database
    question: How do I find devices on the Internet that match a search?
  - id: listSearchFacets
    intent: List facets for summarizing searches
    question: Which facets can I use to summarize search results?
  - id: listSearchFilters
    intent: List filters for searching
    question: What filters can I use when searching Shodan?
  - id: tokenizeSearchQuery
    intent: Break a search query into tokens
    question: How do I see which filters and tokens make up a search query?
  phrasing_ops: 6
  slug: shodan-search-methods-api
- baseURL: https://stream.shodan.io
  baseurl_source: contract
  description: The Streaming API from Shodan — 5 operation(s) for streaming.
  name: Shodan Streaming API
  phrasing_intents:
  - id: streamBanners
    intent: Stream every banner Shodan collects
    question: How do I get every banner Shodan sees in real time?
  - id: streamBannersByAsn
    intent: Stream banners for an ASN
    question: How do I stream banners from a specific autonomous system?
  - id: streamBannersByCountry
    intent: Stream banners for a country
    question: How do I stream banners from a particular country?
  - id: streamBannersByPort
    intent: Stream banners for a port
    question: How do I stream banners on a specific port?
  - id: streamBannersByVuln
    intent: Stream banners for a vulnerability
    question: How do I stream banners that match a CVE?
  phrasing_ops: 5
  slug: shodan-streaming-api
- baseURL: https://trends.shodan.io
  baseurl_source: contract
  description: The Trends API from Shodan — 1 operation(s) for trends.
  name: Shodan Trends API
  phrasing_intents:
  - id: searchTrends
    intent: Search historical trends
    question: How many devices matched a search query each month over the last year?
  phrasing_ops: 1
  slug: shodan-trends-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  conformant_ops: 0
  description: Helper endpoints for HTTP headers and IP detection.
  name: Shodan Utility API
  phrasing_intents:
  - id: getHttpHeaders
    intent: See the HTTP headers Shodan sees
    question: What HTTP headers does Shodan see when I request a page?
  - id: getMyIp
    intent: Find the IP my request comes from
    question: Which IP address does Shodan see as my client IP?
  phrasing_ops: 2
  slug: shodan-utility-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The Account Methods API from Shodan, for account methods.
  name: Shodan Account Methods API
  slug: shodan-account-methods-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The API Status Methods API from Shodan, for api status methods.
  name: Shodan API Status Methods API
  slug: shodan-api-status-methods-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The Bulk Data (Enterprise) API from Shodan, for bulk data (enterprise).
  name: Shodan Bulk Data (Enterprise) API
  slug: shodan-bulk-data-enterprise-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The Directory Methods API from Shodan, for directory methods.
  name: Shodan Directory Methods API
  slug: shodan-directory-methods-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The DNS Methods API from Shodan, for dns methods.
  name: Shodan DNS Methods API
  slug: shodan-dns-methods-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The Manage Organization (Enterprise) API from Shodan, for manage organization (enterprise).
  name: Shodan Manage Organization (Enterprise) API
  slug: shodan-manage-organization-enterprise-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The Utility Methods API from Shodan, for utility methods.
  name: Shodan Utility Methods API
  slug: shodan-utility-methods-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The If you have the name of a specific software product and want to check if there are any Common Platform Enumeration (CPE) entries that have vulnerabilities (CVE) attached and are related to your pr
  name: Shodan If you have the name of a specific software product and want to check if there are any Common Platform Enumeration (CPE) entries that have vulnerabilities (CVE) attached and are related to your product, then this endpoint is just for you. API
  slug: shodan-if-you-have-the-name-of-a-specific-software-product-and-want-to-check-if-there-are-any-common-platform-enumeration-cpe-entries-that-have-vulnerabilities-cve-attached-and-are-related-to-your-product-then-this-endpoint-is-just-for-you-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The This endpoint delivers detailed information on a particular CVE when you provide its unique CVE ID. API from Shodan, for this endpoint delivers detailed information on a particular cve when you pr
  name: Shodan This endpoint delivers detailed information on a particular CVE when you provide its unique CVE ID. API
  slug: shodan-this-endpoint-delivers-detailed-information-on-a-particular-cve-when-you-provide-its-unique-cve-id-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The This endpoint delivers detailed information on a particular EUVD when you provide its unique EUVD ID. API from Shodan, for this endpoint delivers detailed information on a particular euvd when you
  name: Shodan This endpoint delivers detailed information on a particular EUVD when you provide its unique EUVD ID. API
  slug: shodan-this-endpoint-delivers-detailed-information-on-a-particular-euvd-when-you-provide-its-unique-euvd-id-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The This endpoint delivers detailed information on a particular GHSA when you provide its unique GHSA ID. API from Shodan, for this endpoint delivers detailed information on a particular ghsa when you
  name: Shodan This endpoint delivers detailed information on a particular GHSA when you provide its unique GHSA ID. API
  slug: shodan-this-endpoint-delivers-detailed-information-on-a-particular-ghsa-when-you-provide-its-unique-ghsa-id-api
- baseURL: https://api.shodan.io
  baseurl_source: declared
  description: The This endpoint is tailored for searches based on product name or specific CPE23, allowing you to retrieve relevant CVE information. API from Shodan, for this endpoint is tailored for searches based
  name: Shodan This endpoint is tailored for searches based on product name or specific CPE23, allowing you to retrieve relevant CVE information. API
  slug: shodan-this-endpoint-is-tailored-for-searches-based-on-product-name-or-specific-cpe23-allowing-you-to-retrieve-relevant-cve-information-api
arazzos:
- description: Pull the account profile, API plan limits, and the client's own IP.
  name: Shodan Account Overview
  slug: shodan-account-overview-workflow
- description: Create a notifier, attach it via an alert, and arm a trigger for delivery.
  name: Shodan Alert With Notifier
  slug: shodan-alert-with-notifier-workflow
- description: Resolve a product to a CPE, search its CVEs, then pull full CVE details.
  name: Shodan CVEDB Product Vulnerability Enrichment
  slug: shodan-cve-enrichment-workflow
- description: Enumerate a domain's DNS records, resolve a subdomain, and inspect the host.
  name: Shodan Domain Reconnaissance
  slug: shodan-domain-recon-workflow
- description: Pull an IP's free InternetDB record, then detail one of its known CVEs.
  name: Shodan InternetDB Vulnerability Triage
  slug: shodan-internetdb-vuln-triage-workflow
- description: Create a network alert, enable a trigger, verify it, then update the IP set.
  name: Shodan Network Alert Lifecycle
  slug: shodan-network-alert-lifecycle-workflow
- description: Create a notifier, read it back, update it, then delete it.
  name: Shodan Notifier Lifecycle
  slug: shodan-notifier-lifecycle-workflow
- description: Browse popular query tags, search the saved-query directory, then run a match.
  name: Shodan Query Directory Explorer
  slug: shodan-query-directory-workflow
- description: Resolve a hostname to an IP and pull the full Shodan host record for that IP.
  name: Shodan Resolve Hostname and Inspect Host
  slug: shodan-resolve-and-host-info-workflow
- description: Reverse-resolve an IP to its hostnames, then pull the full host record.
  name: Shodan Reverse DNS to Host Info
  slug: shodan-reverse-dns-to-host-info-workflow
- description: Submit a single-IP scan, poll until done, then pull the fresh host record.
  name: Shodan Scan Then Inspect Host
  slug: shodan-scan-then-inspect-host-workflow
- description: Discover available filters and facets, validate a query, then count its results.
  name: Shodan Search Builder
  slug: shodan-search-builder-workflow
- description: Estimate a search, run it, then drill into the first matching host.
  name: Shodan Search to Host Detail
  slug: shodan-search-to-host-detail-workflow
- description: Submit an on-demand scan and poll its status until the crawl completes.
  name: Shodan Submit On-Demand Scan and Poll
  slug: shodan-submit-scan-and-poll-workflow
- description: Pull historical monthly trends for a query, then compare to the live count.
  name: Shodan Historical Trends vs Live Exposure
  slug: shodan-trends-vs-live-workflow
artifact_total: 140
asyncapis:
- description: Real-time streaming firehose of banner data collected by Shodan, delivered as newline-separated JSON or Server-Sent Events. Subscribers can consume the full firehose or filter by ASN, country, port, o
  name: Shodan Streaming API
  slug: shodan-stream-asyncapi
- description: ''
  name: Shodan Webhooks
  slug: shodan-webhooks
collections:
- collection_type: postman
  name: Shodan CVEDB API
  slug: postman-shodan-cvedb
- collection_type: postman
  name: Shodan InternetDB API
  slug: postman-shodan-internetdb
- collection_type: postman
  name: Shodan REST API
  slug: postman-shodan-rest
- collection_type: postman
  name: Shodan Streaming API
  slug: postman-shodan-stream
- collection_type: postman
  name: Shodan Trends API
  slug: postman-shodan-trends
- collection_type: open
  name: Shodan CVEDB Account API
  slug: open-shodan-account-api
- collection_type: open
  name: Shodan CVEDB Account Bulk Data API
  slug: open-shodan-bulk-data-api
- collection_type: open
  name: Shodan CVEDB Account CPE API
  slug: open-shodan-cpe-api
- collection_type: open
  name: Shodan CVEDB Account CVE API
  slug: open-shodan-cve-api
- collection_type: open
  name: Shodan CVEDB API
  slug: open-shodan-cvedb
- collection_type: open
  name: Shodan CVEDB Account Directory API
  slug: open-shodan-directory-api
- collection_type: open
  name: Shodan CVEDB Account DNS API
  slug: open-shodan-dns-api
- collection_type: open
  name: Shodan CVEDB Account InternetDB API
  slug: open-shodan-internetdb-api
- collection_type: open
  name: Shodan InternetDB API
  slug: open-shodan-internetdb
- collection_type: open
  name: Shodan CVEDB Account Network Alerts API
  slug: open-shodan-network-alerts-api
- collection_type: open
  name: Shodan CVEDB Account Notifiers API
  slug: open-shodan-notifiers-api
- collection_type: open
  name: Shodan CVEDB Account On-Demand Scanning API
  slug: open-shodan-on-demand-scanning-api
- collection_type: open
  name: Shodan CVEDB Account Organization API
  slug: open-shodan-organization-api
- collection_type: open
  name: Shodan REST API
  slug: open-shodan-rest
- collection_type: open
  name: Shodan CVEDB Account Search Methods API
  slug: open-shodan-search-methods-api
- collection_type: open
  name: Shodan Streaming API
  slug: open-shodan-stream
- collection_type: open
  name: Shodan CVEDB Account Streaming API
  slug: open-shodan-streaming-api
- collection_type: open
  name: Shodan CVEDB Account Trends API
  slug: open-shodan-trends-api
- collection_type: open
  name: Shodan Trends API
  slug: open-shodan-trends
- collection_type: open
  name: Shodan CVEDB Account Utility API
  slug: open-shodan-utility-api
common:
- group: design
  href: https://artifacts.apis.io/shodan/rules/shodan-rules.yml
  title: ''
  type: Spectral
  url: rules/shodan-rules.yml
- group: design
  href: https://artifacts.apis.io/shodan/rules/shodan-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shodan-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/shodan/rules/shodan-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shodan-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/shodan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shodan/asyncapi/shodan-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shodan-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shodan/data-model/shodan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shodan-data-model.yml
- group: design
  href: https://artifacts.apis.io/shodan/errors/shodan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shodan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shodan/conformance/shodan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shodan-conformance.yml
- group: other
  href: https://artifacts.apis.io/shodan/overlays/shodan-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shodan-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shodan/llms/shodan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shodan-llms.txt
- group: other
  href: https://artifacts.apis.io/shodan/hosts/shodan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shodan-hosts.yml
- group: build
  href: https://artifacts.apis.io/shodan/integrations/shodan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shodan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shodan/vendors/shodan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shodan-vendors.yml
- group: build
  href: https://artifacts.apis.io/shodan/packages/shodan-packages.yml
  title: ''
  type: Packages
  url: packages/shodan-packages.yml
- group: other
  href: https://artifacts.apis.io/shodan/capabilities/shodan-capability-edges.yml
  title: Shodan Business Capability Map
  type: CapabilityMap
  url: capabilities/shodan-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/achillean/shodan-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/achillean/shodan-python/releases
- group: agent
  href: https://artifacts.apis.io/shodan/agentic-access/shodan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shodan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shodan/security/shodan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shodan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shodan/authentication/shodan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shodan-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/shodan/overview
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-account-overview-workflow.yml
  title: Shodan Account Overview
  type: Arazzo
  url: arazzo/shodan-account-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-alert-with-notifier-workflow.yml
  title: Shodan Alert With Notifier
  type: Arazzo
  url: arazzo/shodan-alert-with-notifier-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-cve-enrichment-workflow.yml
  title: Shodan CVEDB Product Vulnerability Enrichment
  type: Arazzo
  url: arazzo/shodan-cve-enrichment-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-domain-recon-workflow.yml
  title: Shodan Domain Reconnaissance
  type: Arazzo
  url: arazzo/shodan-domain-recon-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-internetdb-vuln-triage-workflow.yml
  title: Shodan InternetDB Vulnerability Triage
  type: Arazzo
  url: arazzo/shodan-internetdb-vuln-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-network-alert-lifecycle-workflow.yml
  title: Shodan Network Alert Lifecycle
  type: Arazzo
  url: arazzo/shodan-network-alert-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-notifier-lifecycle-workflow.yml
  title: Shodan Notifier Lifecycle
  type: Arazzo
  url: arazzo/shodan-notifier-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-query-directory-workflow.yml
  title: Shodan Query Directory Explorer
  type: Arazzo
  url: arazzo/shodan-query-directory-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-resolve-and-host-info-workflow.yml
  title: Shodan Resolve Hostname and Inspect Host
  type: Arazzo
  url: arazzo/shodan-resolve-and-host-info-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-reverse-dns-to-host-info-workflow.yml
  title: Shodan Reverse DNS to Host Info
  type: Arazzo
  url: arazzo/shodan-reverse-dns-to-host-info-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-scan-then-inspect-host-workflow.yml
  title: Shodan Scan Then Inspect Host
  type: Arazzo
  url: arazzo/shodan-scan-then-inspect-host-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-search-builder-workflow.yml
  title: Shodan Search Builder
  type: Arazzo
  url: arazzo/shodan-search-builder-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-search-to-host-detail-workflow.yml
  title: Shodan Search to Host Detail
  type: Arazzo
  url: arazzo/shodan-search-to-host-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-submit-scan-and-poll-workflow.yml
  title: Shodan Submit On-Demand Scan and Poll
  type: Arazzo
  url: arazzo/shodan-submit-scan-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/shodan/arazzo/shodan-trends-vs-live-workflow.yml
  title: Shodan Historical Trends vs Live Exposure
  type: Arazzo
  url: arazzo/shodan-trends-vs-live-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.shodan.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.shodan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shodan.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.shodan.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://account.shodan.io/billing
- group: commercial
  href: https://artifacts.apis.io/shodan/plans/shodan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shodan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shodan/rate-limits/shodan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shodan-rate-limits.yml
- group: start
  title: ''
  type: Signup
  url: https://account.shodan.io/register
- group: start
  title: ''
  type: Login
  url: https://account.shodan.io/login
- group: start
  title: ''
  type: Console
  url: https://www.shodan.io/dashboard
- group: auth
  title: ''
  type: Authentication
  url: https://developer.shodan.io/api/requirements
- group: start
  title: ''
  type: GettingStarted
  url: https://help.shodan.io/the-basics/what-is-shodan
- group: start
  title: ''
  type: GettingStarted
  url: https://help.shodan.io/the-basics/search-query-fundamentals
- group: learn
  title: ''
  type: Tutorials
  url: https://help.shodan.io/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://help.shodan.io/
- group: other
  title: ''
  type: Glossary
  url: https://datapedia.shodan.io/
- group: operate
  title: ''
  type: Support
  url: mailto:support@shodan.io
- group: company
  title: ''
  type: Blog
  url: https://blog.shodan.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shodan.io/
- group: other
  title: ''
  type: X
  url: https://x.com/shodanhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shodan
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/achillean
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/achillean/shodan-python
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/achillean/shodan-developer-docs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/achillean/shodan-ruby
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/achillean/shodan-perl
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/achillean/Shodan.NET
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/achillean/steampipe-plugin-shodan
- group: build
  title: ''
  type: CLI
  url: https://help.shodan.io/command-line-interface/0-installation
- group: build
  title: Python
  type: SDKs
  url: https://github.com/achillean/shodan-python
- group: build
  title: Ruby
  type: SDKs
  url: https://github.com/picatz/shodanz
- group: build
  title: PHP
  type: SDKs
  url: https://github.com/ScadaExposure/Shodan-PHP-REST-API
- group: build
  title: C++
  type: SDKs
  url: https://github.com/prophetl33t/ShodanCPP
- group: build
  title: C#
  type: SDKs
  url: https://www.nuget.org/packages/Shodan/
- group: build
  title: C# (alt)
  type: SDKs
  url: https://github.com/tparnell8/Shodan.Net
- group: build
  title: Go
  type: SDKs
  url: https://github.com/shadowscatcher/shodan
- group: build
  title: Go (ns3777k)
  type: SDKs
  url: https://github.com/ns3777k/go-shodan
- group: build
  title: Haskell
  type: SDKs
  url: https://github.com/iomonad/shodan
- group: build
  title: Java
  type: SDKs
  url: https://github.com/fooock/jshodan
- group: build
  title: Node.js
  type: SDKs
  url: https://github.com/jesusprubio/shodan-client.js
- group: build
  title: Perl
  type: SDKs
  url: https://github.com/Dudley5000/WWW-Shodan-API
- group: build
  title: PowerShell
  type: SDKs
  url: https://github.com/darkoperator/Posh-Shodan
- group: build
  title: Rust
  type: SDKs
  url: https://github.com/femiagbabiaka/shodan-rust
- group: build
  title: Crystal
  type: SDKs
  url: https://github.com/PercussiveElbow/Shodan
- group: build
  title: Steampipe Plugin
  type: Tools
  url: https://github.com/achillean/steampipe-plugin-shodan
- group: build
  title: Shodan Monitor
  type: Tools
  url: https://monitor.shodan.io
- group: build
  title: Shodan Maps
  type: Tools
  url: https://maps.shodan.io
- group: build
  title: Shodan Images
  type: Tools
  url: https://images.shodan.io
- group: build
  title: Shodan Bulk Data
  type: Tools
  url: https://enterprise.shodan.io
- group: build
  title: Shodan Snippets
  type: Tools
  url: https://snippets.shodan.io
- group: build
  title: MCP Server (BurtTheCoder)
  type: Tools
  url: https://github.com/BurtTheCoder/mcp-shodan
- group: build
  title: MCP Server (ADEOSec)
  type: Tools
  url: https://github.com/ADEOSec/mcp-shodan
- group: build
  title: MCP Server (Cyreslab-AI)
  type: Tools
  url: https://github.com/Cyreslab-AI/shodan-mcp-server
- group: build
  title: MCP Server (Vorota-ai)
  type: Tools
  url: https://github.com/Vorota-ai/shodan-mcp
- group: build
  title: MCP Server (mohdhaji87)
  type: Tools
  url: https://github.com/mohdhaji87/Shodan-MCP
- group: design
  href: https://artifacts.apis.io/shodan/rules/shodan-rules.yml
  title: ''
  type: SpectralRules
  url: rules/shodan-rules.yml
- group: design
  href: https://artifacts.apis.io/shodan/vocabulary/shodan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shodan-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/shodan/finops/shodan-finops.yml
  title: ''
  type: FinOps
  url: finops/shodan-finops.yml
created: '2026-05-28'
description: Shodan is the world's first search engine for Internet-connected devices. It continuously crawls the public Internet to build a searchable database of servers, IoT devices, industrial control systems, routers, webcams, databases, and any other host that exposes a service. Shodan provides REST, Streaming, and Trends APIs along with on-demand scanning, network alerts, notifiers, DNS lookups, the InternetDB API, and the CVEDB vulnerability database. It is widely used for attack-surface management, security research, threat intelligence, vulnerability discovery, market research, and academic study of the Internet itself.
examples:
- key_count: 2
  name: Shodan Cvedb Cve Lookup Example
  slug: shodan-cvedb-cve-lookup-example
- key_count: 2
  name: Shodan Internetdb Host Example
  slug: shodan-internetdb-host-example
- key_count: 2
  name: Shodan Rest Alert Create Example
  slug: shodan-rest-alert-create-example
- key_count: 2
  name: Shodan Rest Host Lookup Example
  slug: shodan-rest-host-lookup-example
- key_count: 2
  name: Shodan Rest Scan Create Example
  slug: shodan-rest-scan-create-example
- key_count: 2
  name: Shodan Rest Search Example
  slug: shodan-rest-search-example
- key_count: 2
  name: Shodan Stream Banner Example
  slug: shodan-stream-banner-example
- key_count: 2
  name: Shodan Trends Search Example
  slug: shodan-trends-search-example
features:
- description: Search billions of indexed banners from servers, routers, webcams, industrial control systems, and IoT devices using a powerful query language with facets and filters.
  name: Internet-Wide Device Search
- description: Retrieve all known information for an IP including open ports, service banners, geolocation, ASN/ISP, hostnames, vulnerabilities, SSL/TLS certificates, and detected technologies.
  name: Host Information Lookup
- description: Submit IPs, CIDR ranges, or netblocks for an on-demand crawl using scan credits. Enterprise plans can request Internet-wide scans for a specific port or protocol.
  name: On-Demand Scanning
- description: Create alerts on monitored IP ranges that fire when new services, changes, vulnerabilities, or expirations are detected, with delivery via Slack, email, webhook, and other notifier providers.
  name: Network Alerts and Notifiers
- description: Forward, reverse, and full-domain DNS lookups including subdomain enumeration backed by Shodan's passive DNS database.
  name: DNS Lookup Suite
- description: Subscribe to real-time banner data filtered by ASN, country, port, or CVE for SIEMs, data lakes, and bespoke analytics pipelines.
  name: Streaming Firehose
- description: Run faceted queries against the full historical scan database to analyze product adoption, regional exposure, and changes over time.
  name: Trends Analytics
- description: Open, key-free lookup that returns the open ports, CPEs, tags, and CVEs for any IPv4 address; refreshed weekly.
  name: InternetDB Free Lookup
- description: Open vulnerability lookup with CPE search, KEV filter, EPSS sorting, and date-range queries.
  name: CVEDB Vulnerability Database
- description: Enterprise-tier daily and on-demand bulk exports of Shodan's underlying datasets for offline analysis and warehousing.
  name: Bulk Data Exports
- description: Enterprise organization support for sharing credits and managing members through the API.
  name: Organization Management
- description: Browse, search, and tag community-contributed Shodan queries covering common technologies, exposures, and devices.
  name: Saved Query Directory
- description: Built-in notification provider integrations for Slack, email, Discord, Telegram, webhook, and more.
  name: Notifier Providers
finops:
- has_sources: true
  method: derived
  name: Shodan Finops
  primary_unit: account upgrade
  service_category: ''
  slug: shodan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shodan.png
integrations:
- description: Shodan data is widely ingested into Splunk for security analytics via the streaming API and the Splunk add-on ecosystem.
  name: Splunk
- description: Shodan transforms for Maltego enable graph-based pivoting on banners, certificates, and IPs.
  name: Maltego
- description: Notifier integration delivers alert events to Slack channels.
  name: Slack
- description: Notifier integration delivers alert events to mailboxes.
  name: Email
- description: Notifier integration posts alert events to arbitrary HTTPS endpoints.
  name: Webhook
- description: Notifier integration delivers alert events to Discord servers.
  name: Discord
- description: Notifier integration delivers alert events to Telegram chats.
  name: Telegram
- description: Official Steampipe plugin lets you query Shodan host, DNS, and exploit data using standard SQL.
  name: Steampipe
- description: Multiple community MCP servers expose Shodan tools to AI assistants including Claude, Cursor, and VS Code.
  name: Model Context Protocol
- description: Shodan's CLI ships helpers to enrich Nmap scan output with Shodan-derived banner context.
  name: Nmap
json_schemas:
- name: Shodan CVEDB CPE
  property_count: 4
  slug: shodan-cvedb-cpe
- name: Shodan CVEDB CVE
  property_count: 14
  slug: shodan-cvedb-cve
- name: Shodan InternetDB Host
  property_count: 6
  slug: shodan-internetdb-host
- name: Shodan Network Alert
  property_count: 8
  slug: shodan-rest-alert
- name: Shodan Banner
  property_count: 19
  slug: shodan-rest-banner
- name: Shodan Host
  property_count: 20
  slug: shodan-rest-host
- name: Shodan Notifier
  property_count: 4
  slug: shodan-rest-notifier
- name: Shodan On-Demand Scan
  property_count: 5
  slug: shodan-rest-scan
- name: Shodan Search Result
  property_count: 3
  slug: shodan-rest-search-result
- name: Shodan Streaming Banner
  property_count: 19
  slug: shodan-stream-banner
- name: Shodan Trends Result
  property_count: 3
  slug: shodan-trends-result
json_structures:
- name: Shodan Rest Alert Structure
  property_count: 0
  slug: shodan-rest-alert-structure
- name: Shodan Rest Host Structure
  property_count: 0
  slug: shodan-rest-host-structure
- name: Shodan Stream Banner Structure
  property_count: 0
  slug: shodan-stream-banner-structure
jsonld:
- class_count: 8
  name: Shodan Context
  property_count: 46
  slug: shodan-context
layout: provider
modified: '2026-05-30'
name: Shodan
nav: Providers
network: true
overview: 'Shodan publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account API, Bulk Data API, CPE API, and 24 more. Tagged areas include Security, Search, Internet, Devices, and IoT.


  The Shodan catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Shodan''s developer surface includes authentication, documentation, API reference, pricing, signup flow, developer console, getting-started guide, and 87 more developer resources.'
plans:
- name: Shodan Plans Pricing
  plan_count: 2
  slug: shodan-plans-pricing
- name: Shodan Price Estimates
  plan_count: 0
  slug: shodan-price-estimates
random_paper: 37
rate_limits:
- limit_count: 17
  name: Shodan Rate Limits
  slug: shodan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Shodan — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: shodan-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shodan — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: shodan-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Shodan API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 5
  slug: shodan-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.86
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.0
    catalog_earned_first_party: 8.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 76.6
    developer_ergonomics: 87.8
    discoverability: 78.6
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 81.5
      derived: 0
      marker_coverage: 63.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shodan/shodan-2026-06-20T193830.png
security:
- kind: authentication
  name: Shodan Authentication
  slug: shodan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shodan Domain Security
  slug: shodan-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: shodan-notifier-lifecycle
  slug: shodan-notifier-lifecycle
  url: https://artifacts.apis.io/shodan/skills/shodan-notifier-lifecycle.md
- name: shodan-on-demand-scan
  slug: shodan-on-demand-scan
  url: https://artifacts.apis.io/shodan/skills/shodan-on-demand-scan.md
slug: shodan
solutions:
- description: Hosted attack-surface monitoring product built on the network alerts and notifiers APIs.
  name: Shodan Monitor
- description: Real-time firehose and daily bulk data exports for SOCs, threat intelligence platforms, and academic researchers.
  name: Enterprise Data Feed
- description: Free, unauthenticated host lookup designed for embedding into security tools and dashboards.
  name: InternetDB
- description: Free vulnerability database with KEV and EPSS metadata for prioritization workflows.
  name: CVEDB
- description: Enterprise-only capability to request a scan of the entire Internet for a specific port or protocol.
  name: Internet-Wide Scanning
tags:
- Security
- Search
- Internet
- Devices
- IoT
- Vulnerabilities
- CVE
- Attack Surface
- Threat Intelligence
- Reconnaissance
- Networks
- DNS
- Scanning
- Public APIs
use_cases:
- description: Continuously monitor an organization's external attack surface for new services, configuration drift, and vulnerable software.
  name: Attack Surface Management
- description: Quantify exposure to specific CVEs across the Internet or a defined customer footprint using CVEDB and the search/trends APIs.
  name: Vulnerability Intelligence
- description: Pivot from IPs, certificates, banners, and ASNs to map adversary infrastructure and discover related hosts.
  name: Threat Hunting and OSINT
- description: Study the distribution of misconfigured services, exposed databases, and emerging IoT ecosystems across the public Internet.
  name: Security Research
- description: Track adoption of products, web servers, cloud providers, and frameworks across regions and industries using Trends.
  name: Competitive and Market Research
- description: Demonstrate visibility into externally exposed assets for frameworks that require attack-surface inventories.
  name: Regulatory and Compliance Reporting
- description: Inform cyber-insurance scoring with externally observable evidence of exposed services, vulnerabilities, and hygiene.
  name: Insurance Underwriting
- description: Triage IPs observed in alerts against Shodan history to determine who they are and what services they expose.
  name: Incident Response
website: https://www.shodan.io/
---
