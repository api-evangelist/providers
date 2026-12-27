---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Bright Data Agentic Access
  operation_count: 54
  slug: bright-data-agentic-access
  summary_line: 54 operations · 25 acting · 1 human-in-the-loop
api_count: 10
apis:
- description: Bright Data's Model Context Protocol server exposes 60+ web-access tools (search, scrape, structured extraction, browser automation, datasets) to MCP-compatible clients including Claude Desktop, Claud
  name: Bright Data MCP Server
  slug: mcp-server
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The Access API from Bright Data — 3 operation(s) for access.
  name: Bright Data Access API
  phrasing_intents:
  - id: addWhitelist
    intent: Add an IP to a zone's whitelist
    question: How do I allow a new IP address to access a zone?
  - id: addBlacklist
    intent: Add an IP to a zone's blacklist
    question: How do I block an IP address from a zone?
  - id: getDomainPermissions
    intent: Get a zone's domain permissions
    question: Which domains are allowed or blocked in a zone?
  phrasing_ops: 3
  slug: bright-data-access-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The Archive API from Bright Data — 4 operation(s) for archive.
  name: Bright Data Archive API
  phrasing_intents:
  - id: submitArchiveSearch
    intent: Search the web archive
    question: How do I search the web archive for a domain?
  - id: getArchiveSearch
    intent: Check a web archive search
    question: Has my web archive search finished?
  - id: listArchiveSearches
    intent: List web archive searches
    question: Which web archive searches have I run?
  - id: deliverArchiveToCloud
    intent: Deliver web archive results to cloud storage
    question: How do I download the results of a web archive search to S3 or GCS?
  phrasing_ops: 4
  slug: bright-data-archive-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The Billing API from Bright Data — 2 operation(s) for billing.
  name: Bright Data Billing API
  phrasing_intents:
  - id: getCustomerBalance
    intent: Check my account balance
    question: How much money is left on my Bright Data account?
  - id: getZoneBandwidth
    intent: Check proxy zone bandwidth usage
    question: How much bandwidth has a proxy zone used?
  phrasing_ops: 2
  slug: bright-data-billing-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The Datasets API from Bright Data — 2 operation(s) for datasets.
  name: Bright Data Datasets API
  phrasing_intents:
  - id: listMarketplaceDatasets
    intent: List ready-to-use datasets
    question: Which of the 350+ ready-to-use datasets can I access?
  - id: getDatasetMetadata
    intent: Get a dataset's metadata
    question: What fields and record count does a dataset have?
  phrasing_ops: 2
  slug: bright-data-datasets-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The Lookup API from Bright Data — 6 operation(s) for lookup.
  name: Bright Data Lookup API
  phrasing_intents:
  - id: triggerDeepLookup
    intent: Start a Deep Lookup
    question: How do I find a company or professional across public sources with a natural-language prompt?
  - id: previewDeepLookup
    intent: Preview a Deep Lookup
    question: How many rows would a Deep Lookup return before I pay for it?
  - id: enhanceDeepLookupQuery
    intent: Improve a Deep Lookup prompt
    question: Can Bright Data rewrite my natural-language Deep Lookup prompt to be more effective?
  - id: getDeepLookupStatus
    intent: Check a Deep Lookup status
    question: Is my Deep Lookup finished yet?
  - id: downloadDeepLookup
    intent: Download Deep Lookup results
    question: How do I download the results of a Deep Lookup?
  - id: enrichDeepLookup
    intent: Enrich Deep Lookup columns
    question: Can I add more data to the columns of a Deep Lookup result?
  phrasing_ops: 6
  slug: bright-data-lookup-api
- baseURL: http://localhost:22999
  baseurl_source: spec
  description: The Proxies API from Bright Data — 4 operation(s) for proxies.
  name: Bright Data Proxies API
  phrasing_intents:
  - id: listProxies
    intent: List proxy ports
    question: Which proxy ports are running on my Proxy Manager?
  - id: createProxy
    intent: Create a proxy port
    question: How do I create a new proxy port in a specific zone?
  - id: getProxy
    intent: Get a proxy port
    question: What zone and country is a given proxy port set to?
  - id: updateProxy
    intent: Update a proxy port
    question: How do I change the zone or country of an existing proxy port?
  - id: deleteProxy
    intent: Delete a proxy port
    question: How do I remove a proxy port I no longer need?
  - id: banIp
    intent: Ban an IP on a proxy port
    question: How do I block a misbehaving IP from a proxy port?
  - id: refreshIps
    intent: Refresh proxy IPs
    question: How do I refresh the IP pool for a zone?
  phrasing_ops: 7
  slug: bright-data-proxies-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: Trigger and monitor asynchronous scraping jobs.
  name: Bright Data Scrape API
  phrasing_intents:
  - id: triggerScrape
    intent: Start a Web Scraper job
    question: How do I scrape a website with a Bright Data dataset?
  - id: getScrapeProgress
    intent: Check a scrape job's progress
    question: Has my Web Scraper job finished?
  - id: listDatasets
    intent: List available Web Scraper datasets
    question: Which dataset IDs can I scrape against?
  phrasing_ops: 3
  slug: bright-data-scrape-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: Inspect active Scraping Browser sessions.
  name: Bright Data Sessions API
  phrasing_intents:
  - id: listBrowserSessions
    intent: List browser sessions
    question: Which browser sessions are running right now?
  - id: getBrowserSession
    intent: Get a browser session
    question: What is the status of one browser session?
  phrasing_ops: 2
  slug: bright-data-sessions-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The Shield API from Bright Data — 4 operation(s) for shield.
  name: Bright Data Shield API
  phrasing_intents:
  - id: listShieldClasses
    intent: List Shield classifications
    question: Which classifications does Scraping Shield support?
  - id: domainsByClass
    intent: List domains in a Shield class
    question: Which domains are in a particular Shield class?
  - id: getShieldSamples
    intent: Get sample classifications
    question: Can I see example classifications for a Shield class?
  - id: zonesByClass
    intent: List zones cleared for a class
    question: Which zones are cleared for a Shield class?
  phrasing_ops: 4
  slug: bright-data-shield-api
- baseURL: http://localhost:22999
  baseurl_source: spec
  description: The Tokens API from Bright Data — 1 operation(s) for tokens.
  name: Bright Data Tokens API
  phrasing_intents:
  - id: genToken
    intent: Generate a Proxy Manager token
    question: How do I get a token to control the Proxy Manager?
  phrasing_ops: 1
  slug: bright-data-tokens-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: Submit and retrieve unlock requests.
  name: Bright Data Unlock API
  phrasing_intents:
  - id: unlockSync
    intent: Unlock a URL in one request
    question: How do I get the rendered page from a URL that blocks scrapers?
  - id: unlockAsync
    intent: Submit an asynchronous unlock request
    question: Can I submit a long-running unlock and get the result later by polling?
  - id: getUnlockResult
    intent: Get an asynchronous unlock result
    question: How do I fetch the result of an unlock I submitted earlier?
  phrasing_ops: 3
  slug: bright-data-unlock-api
- baseURL: https://api.brightdata.com
  baseurl_source: spec
  description: The IPs API from Bright Data — 2 operation(s) for ips.
  name: Bright Data I Ps API
  phrasing_intents:
  - id: listZoneIps
    intent: List IP addresses in a zone
    question: Which IP addresses are in my residential zone?
  - id: addZoneIps
    intent: Add IP addresses to a zone
    question: How do I add new IP addresses to a zone?
  - id: removeZoneIps
    intent: Remove IP addresses from a zone
    question: How do I take IP addresses out of a zone?
  - id: refreshZoneIps
    intent: Refresh a zone's IP addresses
    question: How do I get new IP addresses for a zone?
  phrasing_ops: 4
  slug: bright-data-ips-api
- baseURL: wss://brd.superproxy.io:9222
  baseurl_source: declared
  description: 'Bright Data''s Scraping Browser / Browser API: a cloud headless-browser fleet that speaks the Chrome DevTools Protocol (CDP) over a secure WebSocket, described as AsyncAPI.'
  name: Bright Data Scraping Browser (Browser API) CDP WebSocket
  slug: bright-data-scraping-browser-cdp
- baseURL: https://api.brightdata.com
  baseurl_source: declared
  description: The Delivery API from Bright Data — 2 operation(s) for delivery.
  name: Bright Data Delivery API
  phrasing_intents:
  - id: deliverDatasetSnapshot
    intent: Deliver a dataset snapshot to cloud storage
    question: How do I deliver a dataset snapshot to cloud storage?
  - id: deliverSnapshot
    intent: Deliver a dataset snapshot to cloud storage (v3)
    question: Can I deliver a v3 dataset snapshot to cloud storage?
  phrasing_ops: 2
  slug: bright-data-delivery-api
- baseURL: https://api.brightdata.com
  baseurl_source: declared
  description: The Snapshots API from Bright Data — 6 operation(s) for snapshots.
  name: Bright Data Snapshots API
  phrasing_intents:
  - id: getDatasetSnapshot
    intent: Get a dataset snapshot
    question: How do I fetch the data from a dataset snapshot?
  - id: getSnapshotLog
    intent: Get a dataset snapshot's log
    question: What happened during a dataset snapshot run?
  - id: listSnapshots
    intent: List dataset snapshots
    question: Which dataset snapshots have I run?
  - id: cancelSnapshot
    intent: Cancel a dataset snapshot
    question: How do I stop a dataset snapshot that is still running?
  - id: rerunSnapshot
    intent: Rerun a dataset snapshot
    question: Can I re-run a dataset snapshot that failed?
  - id: downloadSnapshot
    intent: Download a dataset snapshot
    question: How do I download the results of a dataset snapshot?
  phrasing_ops: 6
  slug: bright-data-snapshots-api
- baseURL: https://api.brightdata.com
  baseurl_source: declared
  description: The Zones API from Bright Data — 3 operation(s) for zones.
  name: Bright Data Zones API
  phrasing_intents:
  - id: addZone
    intent: Add a proxy zone
    question: How do I add a new proxy zone?
  - id: getZone
    intent: Look up a proxy zone
    question: Which proxy zone is a given zone code?
  - id: deleteZone
    intent: Delete a proxy zone
    question: How do I remove a proxy zone?
  - id: toggleZone
    intent: Enable or disable a proxy zone
    question: How do I turn a proxy zone on or off?
  - id: listZones
    intent: List proxy zones
    question: Which proxy zones do I have access to?
  phrasing_ops: 5
  slug: bright-data-zones-api
arazzos:
- description: Inspect a marketplace dataset's metadata, read a snapshot, and deliver it to cloud.
  name: Bright Data Marketplace Dataset Snapshot and Deliver
  slug: bright-data-dataset-marketplace-deliver-workflow
- description: Trigger a Deep Lookup, wait for it to finish, and enrich its columns.
  name: Bright Data Deep Lookup Trigger and Enrich Columns
  slug: bright-data-deep-lookup-enrich-workflow
- description: Preview a Deep Lookup query, trigger it, poll until ready, and download results.
  name: Bright Data Deep Lookup Research and Download
  slug: bright-data-deep-lookup-research-workflow
- description: Create a Web Unlocker zone, confirm it, and run a synchronous unlock against it.
  name: Bright Data Provision an Unlocker Zone then Unlock a URL
  slug: bright-data-provision-unlocker-zone-and-scrape-workflow
- description: Create a zone, confirm it, and allocate dedicated IPs to it.
  name: Bright Data Provision a Zone and Allocate IPs
  slug: bright-data-provision-zone-ips-workflow
- description: Create a proxy port in the local Proxy Manager and read it back to confirm it.
  name: Bright Data Proxy Manager Create and Verify a Port
  slug: bright-data-proxy-port-provision-workflow
- description: Submit an asynchronous SERP request and poll for the parsed search results.
  name: Bright Data Submit SERP Request and Retrieve Results
  slug: bright-data-serp-search-workflow
- description: Submit a Web Archive search, poll it until ready, and deliver the corpus to cloud.
  name: Bright Data Web Archive Search and Deliver
  slug: bright-data-web-archive-search-workflow
- description: Trigger a scrape, wait for the snapshot to finish, and deliver it to cloud storage.
  name: Bright Data Scrape and Deliver Snapshot to Cloud Storage
  slug: bright-data-web-scraper-deliver-workflow
- description: Trigger a Web Scraper collector, poll the snapshot until ready, and download the rows.
  name: Bright Data Trigger Web Scraper Job and Download Results
  slug: bright-data-web-scraper-job-workflow
- description: Read snapshot progress, pull the log on errors, and cancel a job that is still running.
  name: Bright Data Monitor a Snapshot and Cancel a Stuck Job
  slug: bright-data-web-scraper-monitor-cancel-workflow
- description: Inspect an existing snapshot, rerun it when it failed, and poll the new snapshot.
  name: Bright Data Rerun a Failed Snapshot and Monitor It
  slug: bright-data-web-scraper-rerun-workflow
- description: Submit an asynchronous Web Unlocker request and poll for the unlocked response.
  name: Bright Data Submit Async Unlock and Retrieve Result
  slug: bright-data-web-unlocker-async-workflow
artifact_total: 104
asyncapis:
- description: 'AsyncAPI 2.6 description of Bright Data''s **Scraping Browser / Browser API** WebSocket surface. Bright Data DOES publish a public WebSocket API. The Scraping Browser is a cloud headless-browser fleet '
  name: Bright Data Scraping Browser (Browser API) - CDP over WebSocket
  slug: bright-data-scraping-browser-asyncapi
collections:
- collection_type: postman
  name: Bright Data Account Management API
  slug: postman-bright-data-account-management-api
- collection_type: postman
  name: Bright Data Dataset Marketplace API
  slug: postman-bright-data-dataset-marketplace-api
- collection_type: postman
  name: Bright Data Deep Lookup API
  slug: postman-bright-data-deep-lookup-api
- collection_type: postman
  name: Bright Data Proxy Manager API
  slug: postman-bright-data-proxy-manager-api
- collection_type: postman
  name: Bright Data Scraping Browser API
  slug: postman-bright-data-scraping-browser-api
- collection_type: postman
  name: Bright Data Scraping Shield API
  slug: postman-bright-data-scraping-shield-api
- collection_type: postman
  name: Bright Data SERP API
  slug: postman-bright-data-serp-api
- collection_type: postman
  name: Bright Data Web Archive API
  slug: postman-bright-data-web-archive-api
- collection_type: postman
  name: Bright Data Web Scraper API
  slug: postman-bright-data-web-scraper-api
- collection_type: postman
  name: Bright Data Web Unlocker API
  slug: postman-bright-data-web-unlocker-api
- collection_type: open
  name: Bright Data Account Management Access API
  slug: open-bright-data-access-api
- collection_type: open
  name: Bright Data Account Management API
  slug: open-bright-data-account-management-api
- collection_type: open
  name: Bright Data Account Management Access Archive API
  slug: open-bright-data-archive-api
- collection_type: open
  name: Bright Data Account Management Access Billing API
  slug: open-bright-data-billing-api
- collection_type: open
  name: Bright Data Dataset Marketplace API
  slug: open-bright-data-dataset-marketplace-api
- collection_type: open
  name: Bright Data Account Management Access Datasets API
  slug: open-bright-data-datasets-api
- collection_type: open
  name: Bright Data Deep Lookup API
  slug: open-bright-data-deep-lookup-api
- collection_type: open
  name: Bright Data Account Management Access Delivery API
  slug: open-bright-data-delivery-api
- collection_type: open
  name: Bright Data Account Management Access IPs API
  slug: open-bright-data-ips-api
- collection_type: open
  name: Bright Data Account Management Access Lookup API
  slug: open-bright-data-lookup-api
- collection_type: open
  name: Bright Data Account Management Access Proxies API
  slug: open-bright-data-proxies-api
- collection_type: open
  name: Bright Data Proxy Manager API
  slug: open-bright-data-proxy-manager-api
- collection_type: open
  name: Bright Data Account Management Access Scrape API
  slug: open-bright-data-scrape-api
- collection_type: open
  name: Bright Data Scraping Browser API
  slug: open-bright-data-scraping-browser-api
- collection_type: open
  name: Bright Data Scraping Shield API
  slug: open-bright-data-scraping-shield-api
- collection_type: open
  name: Bright Data Account Management Access SERP API
  slug: open-bright-data-serp-api
- collection_type: open
  name: Bright Data Account Management Access Sessions API
  slug: open-bright-data-sessions-api
- collection_type: open
  name: Bright Data Account Management Access Shield API
  slug: open-bright-data-shield-api
- collection_type: open
  name: Bright Data Account Management Access Snapshots API
  slug: open-bright-data-snapshots-api
- collection_type: open
  name: Bright Data Account Management Access Tokens API
  slug: open-bright-data-tokens-api
- collection_type: open
  name: Bright Data Account Management Access Unlock API
  slug: open-bright-data-unlock-api
- collection_type: open
  name: Bright Data Web Archive API
  slug: open-bright-data-web-archive-api
- collection_type: open
  name: Bright Data Web Scraper API
  slug: open-bright-data-web-scraper-api
- collection_type: open
  name: Bright Data Web Unlocker API
  slug: open-bright-data-web-unlocker-api
- collection_type: open
  name: Bright Data Account Management Access Zones API
  slug: open-bright-data-zones-api
- collection_type: open
  name: Bright Data API (Index)
  slug: open-bright-data
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brightdata.com/privacy
- group: agent
  href: https://artifacts.apis.io/bright-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/bright-data/changelog/bright-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bright-data-changelog.yml
- group: other
  href: https://artifacts.apis.io/bright-data/overlays/bright-data-access-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bright-data-access-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bright-data/a2a/bright-data-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bright-data-a2a.yml
- group: other
  href: https://artifacts.apis.io/bright-data/hosts/bright-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bright-data-hosts.yml
- group: build
  href: https://artifacts.apis.io/bright-data/integrations/bright-data-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bright-data-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bright-data/vendors/bright-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bright-data-vendors.yml
- group: build
  href: https://artifacts.apis.io/bright-data/packages/bright-data-packages.yml
  title: ''
  type: Packages
  url: packages/bright-data-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://brightdata.com/products/serp-api/bing-search/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.brightdata.com/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://docs.brightdata.com/api-reference/authentication
- group: other
  href: https://artifacts.apis.io/bright-data/capabilities/bright-data-capability-edges.yml
  title: Bright Data Business Capability Map
  type: CapabilityMap
  url: capabilities/bright-data-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/bright-data/rules/bright-data-rules.yml
  title: ''
  type: Spectral
  url: rules/bright-data-rules.yml
- group: design
  href: https://artifacts.apis.io/bright-data/rules/bright-data-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bright-data-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bright-data/json-ld/bright-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bright-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/bright-data/vocabulary/bright-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bright-data-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bright-data/data-model/bright-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bright-data-data-model.yml
- group: design
  href: https://artifacts.apis.io/bright-data/conformance/bright-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bright-data-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bright-data/llms/bright-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bright-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/bright-data/mcp/bright-data-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bright-data-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bright-data/well-known/bright-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bright-data-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://brightdata.com/
- group: agent
  href: https://artifacts.apis.io/bright-data/agentic-access/bright-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bright-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bright-data/security/bright-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-data-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bright-data/authentication/bright-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bright-data-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bright-data/overview
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-dataset-marketplace-deliver-workflow.yml
  title: Bright Data Marketplace Dataset Snapshot and Deliver
  type: Arazzo
  url: arazzo/bright-data-dataset-marketplace-deliver-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-deep-lookup-enrich-workflow.yml
  title: Bright Data Deep Lookup Trigger and Enrich Columns
  type: Arazzo
  url: arazzo/bright-data-deep-lookup-enrich-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-deep-lookup-research-workflow.yml
  title: Bright Data Deep Lookup Research and Download
  type: Arazzo
  url: arazzo/bright-data-deep-lookup-research-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-provision-unlocker-zone-and-scrape-workflow.yml
  title: Bright Data Provision an Unlocker Zone then Unlock a URL
  type: Arazzo
  url: arazzo/bright-data-provision-unlocker-zone-and-scrape-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-provision-zone-ips-workflow.yml
  title: Bright Data Provision a Zone and Allocate IPs
  type: Arazzo
  url: arazzo/bright-data-provision-zone-ips-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-proxy-port-provision-workflow.yml
  title: Bright Data Proxy Manager Create and Verify a Port
  type: Arazzo
  url: arazzo/bright-data-proxy-port-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-serp-search-workflow.yml
  title: Bright Data Submit SERP Request and Retrieve Results
  type: Arazzo
  url: arazzo/bright-data-serp-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-web-archive-search-workflow.yml
  title: Bright Data Web Archive Search and Deliver
  type: Arazzo
  url: arazzo/bright-data-web-archive-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-web-scraper-deliver-workflow.yml
  title: Bright Data Scrape and Deliver Snapshot to Cloud Storage
  type: Arazzo
  url: arazzo/bright-data-web-scraper-deliver-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-web-scraper-job-workflow.yml
  title: Bright Data Trigger Web Scraper Job and Download Results
  type: Arazzo
  url: arazzo/bright-data-web-scraper-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-web-scraper-monitor-cancel-workflow.yml
  title: Bright Data Monitor a Snapshot and Cancel a Stuck Job
  type: Arazzo
  url: arazzo/bright-data-web-scraper-monitor-cancel-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-web-scraper-rerun-workflow.yml
  title: Bright Data Rerun a Failed Snapshot and Monitor It
  type: Arazzo
  url: arazzo/bright-data-web-scraper-rerun-workflow.yml
- group: design
  href: https://artifacts.apis.io/bright-data/arazzo/bright-data-web-unlocker-async-workflow.yml
  title: Bright Data Submit Async Unlock and Retrieve Result
  type: Arazzo
  url: arazzo/bright-data-web-unlocker-async-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://brightdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.brightdata.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.brightdata.com/quickstart
- group: start
  title: ''
  type: Signup
  url: https://brightdata.com/cp/start
- group: start
  title: ''
  type: Login
  url: https://brightdata.com/cp/zones
- group: commercial
  title: ''
  type: Pricing
  url: https://brightdata.com/pricing
- group: commercial
  href: https://artifacts.apis.io/bright-data/plans/bright-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bright-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bright-data/rate-limits/bright-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bright-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bright-data/finops/bright-data-finops.yml
  title: ''
  type: FinOps
  url: finops/bright-data-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://brightdata.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brightdata.com
- group: operate
  title: ''
  type: Support
  url: https://brightdata.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bright-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luminati-io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightdata
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/brightdata/sdk-python
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/brightdata/sdk-js
- group: build
  title: AI SDK
  type: SDKs
  url: https://github.com/brightdata/ai-sdk
- group: other
  title: Bright Data CLI
  type: CommandLineInterface
  url: https://github.com/brightdata/cli
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/brightdata/brightdata-mcp
- group: build
  title: OpenClaw Plugin
  type: Tools
  url: https://github.com/brightdata/openclaw-plugin
- group: build
  title: Cursor Plugin
  type: Tools
  url: https://github.com/brightdata/brightdata-cursor-plugin
- group: build
  title: Quickstart Templates
  type: CodeExamples
  url: https://github.com/brightdata/bright-data-quickstart-templates
- group: build
  title: Scraping Browser Examples
  type: CodeExamples
  url: https://github.com/luminati-io/sbr-examples
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.brightdata.com/llms.txt
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.brightdata.com/api-reference
- group: operate
  title: ''
  type: Forums
  url: https://discord.gg/brightdata
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brightdata/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brightdata/brightdata-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brightdata/opencode-brightdata
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://brightdata.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-07'
  detail: All probed spec URLs (e.g., https://api.brightdata.com/openapi.json) returned 404 and the documentation pages contain no OpenAPI/AsyncAPI/GraphQL definitions.
  evidence:
  - status: 404
    url: https://api.brightdata.com/openapi.json
  - status: 200
    url: https://docs.brightdata.com/api-reference/authentication
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-26'
description: Bright Data is an Israeli web data platform and operator of the world's largest legitimate residential proxy network (400M+ IPs across 195 countries). The platform combines proxy infrastructure (residential, ISP, datacenter, mobile) with higher-level web-access APIs — Web Unlocker, SERP API, Web Scraper API, Scraping Browser, Deep Lookup, and Web Archive — plus a 350-dataset marketplace and an MCP server that exposes 60+ web-access tools to AI agents. Serves 20,000+ customers across eCommerce, finance, real estate, ad-tech, and AI/ML, and is a primary supplier of training and grounding data for foundation-model providers.
features:
- Web Unlocker API — 98%+ success rate single-endpoint unblocking with proxy, JS rendering, CAPTCHA solving, and anti-bot evasion
- SERP API — real-time Google/Bing/Yandex/DuckDuckGo across 31 languages and 195 countries with organic, news, images, video, shopping, jobs, hotels, flights, lens, trends, and AI Overview result types
- Web Scraper API — 660+ pre-built dataset endpoints plus custom collectors with snapshot-based async delivery
- Scraping Browser — managed remote Chromium browsers compatible with Puppeteer, Playwright, and Selenium
- Deep Lookup API — natural-language entity research over 1,000+ sources with 95%+ accuracy
- Web Archive API — petabyte-scale historical web search over 250+ domains
- Dataset Marketplace — 350+ ready-to-use datasets across eCommerce, social, real estate, travel, and business verticals
- Proxy Networks — 400M+ residential IPs, 1.3M+ ISP IPs, datacenter and 7M+ mobile IPs across 195 countries
- Geo-targeting at country, state, city, ZIP, and ASN granularity with sticky and rotating sessions
- Account Management API — programmatic zone, IP, balance, bandwidth, and billing management
- Proxy Manager API — local self-hosted REST control plane (port 22999) for routing, banning, and refreshing
- Scraping Shield API — domain classification API for compliance and trust-and-safety workflows
- MCP Server with 60+ tools, hosted (5,000 free requests/month), self-hosted, or remote
- Direct delivery to Amazon S3, Azure Blob Storage, Google Cloud Storage, Snowflake, and webhooks
- JSON, NDJSON, CSV, XLSX, and Parquet output formats
- Official Python SDK, JavaScript SDK, AI SDK, and CLI
- Pay-only-for-success pricing across Web Unlocker, SERP, and Web Scraper APIs
- 99.99% uptime, 99.95% success rate
- SOC 2 Type II, ISO 27001, GDPR, and CCPA compliant
- Open MCP integrations with Claude Desktop, Claude Code, ChatGPT, Cursor, LangChain, LangGraph, LlamaIndex, CrewAI, n8n, Google ADK, NVIDIA NeMo, Cloudflare Agents, Snowflake Cortex, and Vapi
finops:
- has_sources: true
  method: derived
  name: Bright Data Finops
  primary_unit: 1k requests
  service_category: ''
  slug: bright-data-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bright-data.png
json_schemas:
- name: Bright Data Proxy Port
  property_count: 14
  slug: bright-data-proxy-port
- name: Bright Data Snapshot
  property_count: 13
  slug: bright-data-snapshot
- name: Bright Data Zone
  property_count: 12
  slug: bright-data-zone
jsonld:
- class_count: 36
  name: Bright Data Context
  property_count: 1
  slug: bright-data-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.brightdata.com over HTTP.
  name: Bright Data MCP Server
  slug: bright-data
modified: '2026-05-25'
name: Bright Data
nav: Providers
network: true
overview: 'Bright Data publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access API, Archive API, Billing API, and 14 more. Tagged areas include Web Data, Web Scraping, Proxy, Residential Proxy, and Datacenter Proxy.


  The Bright Data catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Bright Data''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, signup flow, and 64 more developer resources.'
plans:
- name: Bright Data Plans Pricing
  plan_count: 13
  slug: bright-data-plans-pricing
- name: Bright Data Price Estimates
  plan_count: 0
  slug: bright-data-price-estimates
random_paper: 15
rate_limits:
- limit_count: 8
  name: Bright Data Rate Limits
  slug: bright-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bright Data — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bright-data-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Bright Data API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: bright-data-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 41
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 68.7
    developer_ergonomics: 75.0
    discoverability: 73.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 6.7
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bright-data/bright-data-2026-06-20T173659.png
security:
- kind: authentication
  name: Bright Data Authentication
  slug: bright-data-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bright Data Domain Security
  slug: bright-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bright-data-deliver-snapshot
  slug: bright-data-deliver-snapshot
  url: https://artifacts.apis.io/bright-data/skills/bright-data-deliver-snapshot.md
- name: bright-data-manage-zone-ips
  slug: bright-data-manage-zone-ips
  url: https://artifacts.apis.io/bright-data/skills/bright-data-manage-zone-ips.md
- name: bright-data-scrape-job
  slug: bright-data-scrape-job
  url: https://artifacts.apis.io/bright-data/skills/bright-data-scrape-job.md
slug: bright-data
tags:
- Web Data
- Web Scraping
- Proxy
- Residential Proxy
- Datacenter Proxy
- ISP Proxy
- Mobile Proxy
- SERP
- Web Unlocker
- Scraping Browser
- Dataset Marketplace
- MCP
- AI Agents
- Data Extraction
website: https://brightdata.com/
---
