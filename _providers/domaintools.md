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
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: DomainTools Agentic Access
  operation_count: 52
  slug: domaintools-agentic-access
  summary_line: 52 operations · 8 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.dnsdb.info/dnsdb/v2
  baseurl_source: contract
  description: The Flex search API from DomainTools — 2 operation(s) for flex search.
  name: DomainTools Flex search API
  phrasing_intents:
  - id: flexSearch
    intent: Search DNS records by regex or glob
    question: Can I search DNSDB for records matching a wildcard pattern?
  - id: flexSearchByType
    intent: Search DNS records of one RR type by regex or glob
    question: Can I search only A records matching a pattern?
  phrasing_ops: 2
  slug: domaintools-flex-search-api
- baseURL: https://api.domaintools.com
  baseurl_source: declared
  description: Access the latest information about your account, including service limits.
  name: DomainTools Information API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get my account's API usage and limits
    question: What API endpoints are available to my account?
  phrasing_ops: 1
  slug: domaintools-information-api
- baseURL: https://api.domaintools.com
  baseurl_source: declared
  description: 'Iris Detect is an Internet infrastructure detection, monitoring, and enforcement tool. It rapidly discovers malicious domains that are engaged in brand impersonation, risk-scores them within minutes, '
  name: DomainTools Iris Detect API
  phrasing_intents:
  - id: patchDetectDomains
    intent: Add or remove domains from watchlists
    question: How do I add domains to my watchlist?
  - id: getDetectIgnored
    intent: List ignored domains
    question: Which domains are on my ignored list?
  - id: getDetectNewDomains
    intent: List newly discovered domains
    question: What new domains has Iris Detect discovered?
  - id: getDomainsWatched
    intent: List recently changed or escalated domains
    question: Which domains have changed recently?
  - id: postDetectEscalations
    intent: Escalate domains internally or externally
    question: How do I escalate domains to my security team?
  - id: getDetectMonitors
    intent: List Iris Detect monitors
    question: What monitors exist in my account?
  - id: postDetectMonitor
    intent: Create a monitor for a term
    question: How do I create a monitor for a brand name?
  - id: putDetectMonitor
    intent: Update an existing monitor
    question: How do I change the match settings of a monitor?
  phrasing_ops: 9
  slug: domaintools-iris-detect-api
- baseURL: https://api.domaintools.com
  baseurl_source: declared
  description: Designed to support high query volumes with batch processing and fast response times, the Iris Enrich API provides actionable insights-at-scale with enterprise-scale ingestion of DomainTools data
  name: DomainTools Iris Enrich API
  phrasing_intents:
  - id: getIrisEnrich
    intent: Look up a domain with Iris Enrich (GET)
    question: Can I get Iris Enrich results for a domain with a GET request?
  - id: postIrisEnrich
    intent: Look up a domain with Iris Enrich (POST)
    question: How do I send domains to Iris Enrich in a POST body?
  phrasing_ops: 2
  slug: domaintools-iris-enrich-api
- baseURL: https://api.domaintools.com
  baseurl_source: declared
  description: The Iris Investigate API is ideally suited for investigate and orchestrate use cases at human scale. Identify threats, map adversary infrastructure, and streamline investigations.
  name: DomainTools Iris Investigate API
  phrasing_intents:
  - id: getIrisInvestigate
    intent: Search domains by query string
    question: How do I find domains that use a particular Google Analytics or Tag Manager code?
  - id: postIrisInvestigate
    intent: Search domains with IrisQL or form parameters
    question: Can I send a complex domain search as form parameters in a POST body?
  phrasing_ops: 2
  slug: domaintools-iris-investigate-api
- baseURL: https://api.domaintools.com
  baseurl_source: declared
  description: Endpoints for retrieving detailed information about domains and IPs, and for finding connections between domains and infrastructure.
  name: DomainTools Lookups API
  phrasing_intents:
  - id: getDomainProfile
    intent: Get a domain's profile and preview data
    question: What registrant, server and registration data does DomainTools hold for a domain?
  - id: getHostingHistory
    intent: Get a domain's registrar, IP and name server history
    question: Which registrar, IP and name servers has a domain used over time?
  - id: getParsedDomainRdap
    intent: Get the most recent parsed RDAP record for a domain
    question: What does the most recent Domain-RDAP record say about a domain?
  - id: getWhoisLookup
    intent: Look up raw WHOIS for a domain or IP
    question: What WHOIS record exists for a domain or IP address?
  - id: getWhoisHistory
    intent: Get historical WHOIS records for a domain
    question: Can I see how a domain's WHOIS record changed over time?
  - id: getParsedWhois
    intent: Get parsed WHOIS results for a domain or IP
    question: Can I get parsed WHOIS results for a domain or IP address?
  - id: getDomainReputation
    intent: Get a domain's reputation score (legacy)
    question: Is the legacy domain reputation endpoint still available?
  - id: getDomainRiskScore
    intent: Get a domain's risk score and threat predictions
    question: How risky is a domain according to DomainTools Proximity and Threat Profile?
  phrasing_ops: 16
  slug: domaintools-lookups-api
- baseURL: https://api.domaintools.com
  baseurl_source: declared
  description: Endpoints for monitoring new domain registrations, changes to IP ranges, and other key infrastructure events based on specific terms.
  name: DomainTools Monitors API
  phrasing_intents:
  - id: getIpMonitor
    intent: Monitor new and deleted domains on an IP
    question: How do I get notified when new domains are registered on an IP address?
  - id: getBrandMonitor
    intent: Monitor new domains for keywords
    question: How do I get alerts when new domains contain certain keywords?
  - id: getNameServerMonitor
    intent: Monitor new and deleted domains on a name server
    question: How do I get notified when domains are added or removed from a name server?
  - id: getRegistrantMonitor
    intent: Monitor domains registered by a person or organization
    question: How do I get alerts when a specific person or organization registers a domain?
  phrasing_ops: 4
  slug: domaintools-monitors-api
- baseURL: https://api.dnsdb.info/dnsdb/v2
  baseurl_source: contract
  description: The Ping API from DomainTools — 1 operation(s) for ping.
  name: DomainTools Ping API
  phrasing_intents:
  - id: ping
    intent: Test connectivity to DNSDB
    question: Can I ping the DNSDB API to check connectivity?
  phrasing_ops: 1
  slug: domaintools-ping-api
- baseURL: https://api.dnsdb.info/dnsdb/v2
  baseurl_source: contract
  description: The Rate Limit API from DomainTools — 1 operation(s) for rate limit.
  name: DomainTools Rate Limit API
  phrasing_intents:
  - id: getRateLimit
    intent: Check my DNSDB quota and rate limit
    question: How many DNSDB queries are left on my quota?
  phrasing_ops: 1
  slug: domaintools-rate-limit-api
- baseURL: https://api.dnsdb.info/dnsdb/v2
  baseurl_source: contract
  description: The rdata Lookups API from DomainTools — 4 operation(s) for rdata lookups.
  name: DomainTools rdata Lookups API
  phrasing_intents:
  - id: lookupRdata
    intent: Find DNS records by rdata value
    question: Which DNS records point to a given IP address?
  - id: lookupRdataByType
    intent: Look up DNS records by rdata value
    question: What A records resolve to a given IP address?
  - id: summarizeRdata
    intent: Summarize DNS records by rdata value
    question: How many DNS records share a given rdata value?
  - id: summarizeRdataByType
    intent: Summarize DNS records of one type by rdata
    question: How many A records point to a given IP address?
  phrasing_ops: 4
  slug: domaintools-rdata-lookups-api
- baseURL: https://api.dnsdb.info/dnsdb/v2
  baseurl_source: contract
  description: The rrset Lookups API from DomainTools — 6 operation(s) for rrset lookups.
  name: DomainTools rrset Lookups API
  phrasing_intents:
  - id: lookupRrset
    intent: Look up DNS records by owner name
    question: How do I find every DNS record for a domain name?
  - id: lookupRrsetByType
    intent: Look up DNS records of one type
    question: How do I see only A records for a domain?
  - id: lookupRrsetByTypeAndBailiwick
    intent: Look up DNS records in a bailiwick
    question: How do I see DNS records for a domain in a specific bailiwick?
  - id: summarizeRrset
    intent: Summarize DNS records by owner name
    question: How many DNS records exist for a domain name?
  - id: summarizeRrsetByType
    intent: Summarize DNS records of one type
    question: How many A records exist for a domain?
  - id: summarizeRrsetByTypeAndBailiwick
    intent: Summarize DNS records in a bailiwick
    question: How many DNS records exist for a domain in a bailiwick?
  phrasing_ops: 6
  slug: domaintools-rrset-lookups-api
- baseURL: https://batch.sie-remote.net
  baseurl_source: contract
  description: The Siebatchd API from DomainTools — 4 operation(s) for siebatchd.
  name: DomainTools Siebatchd API
  phrasing_intents:
  - id: validate
    intent: Validate an API key
    question: Is my Siebatch API key valid?
  - id: chdetails
    intent: Get details of Siebatch channels
    question: What datetime ranges and file sizes are available for my Siebatch channels?
  - id: chfetch
    intent: Download Siebatch channel data
    question: How do I download real-time data from a Siebatch channel?
  - id: makeurl
    intent: Generate a presigned download URL for a channel
    question: Can I get a shareable link to download Siebatch data later?
  phrasing_ops: 4
  slug: domaintools-siebatchd-api
artifact_total: 33
collections:
- collection_type: open
  name: dnsdb Flex search API
  slug: open-domaintools-flex-search-api
- collection_type: open
  name: dnsdb Flex search Information API
  slug: open-domaintools-information-api
- collection_type: open
  name: dnsdb Flex search Iris Detect API
  slug: open-domaintools-iris-detect-api
- collection_type: open
  name: dnsdb Flex search Iris Enrich API
  slug: open-domaintools-iris-enrich-api
- collection_type: open
  name: dnsdb Flex search Iris Investigate API
  slug: open-domaintools-iris-investigate-api
- collection_type: open
  name: dnsdb Flex search Lookups API
  slug: open-domaintools-lookups-api
- collection_type: open
  name: dnsdb Flex search Monitors API
  slug: open-domaintools-monitors-api
- collection_type: open
  name: dnsdb Flex search Ping API
  slug: open-domaintools-ping-api
- collection_type: open
  name: dnsdb Flex search Rate Limit API
  slug: open-domaintools-rate-limit-api
- collection_type: open
  name: dnsdb Flex search rdata Lookups API
  slug: open-domaintools-rdata-lookups-api
- collection_type: open
  name: dnsdb Flex search rrset Lookups API
  slug: open-domaintools-rrset-lookups-api
- collection_type: open
  name: dnsdb Flex search Siebatchd API
  slug: open-domaintools-siebatchd-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.domaintools.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.domaintools.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.domaintools.com/
- group: other
  href: https://artifacts.apis.io/domaintools/capabilities/domaintools-capability-edges.yml
  title: DomainTools Business Capability Map
  type: CapabilityMap
  url: capabilities/domaintools-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/domaintools/overlays/domaintools-dnsdb-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/domaintools-dnsdb-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.domaintools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.domaintools.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.domaintools.com/api/iris/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.domaintools.com/api/iris/
- group: auth
  href: https://artifacts.apis.io/domaintools/authentication/domaintools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domaintools-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.domaintools.com/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.domaintools.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DomainTools
- group: start
  title: ''
  type: SignUp
  url: https://www.domaintools.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.domaintools.com/company/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.domaintools.com/company/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/domaintools/changelog/domaintools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domaintools-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://domaintools.statuspage.io
- group: operate
  href: https://artifacts.apis.io/domaintools/lifecycle/domaintools-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/domaintools-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/domaintools/lifecycle/domaintools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domaintools-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/domaintools/mcp/domaintools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domaintools-mcp.yml
- group: build
  href: https://artifacts.apis.io/domaintools/packages/domaintools-packages.yml
  title: ''
  type: Packages
  url: packages/domaintools-packages.yml
- group: build
  href: https://artifacts.apis.io/domaintools/packages/domaintools-packages.yml
  title: ''
  type: SDKs
  url: packages/domaintools-packages.yml
- group: build
  href: https://artifacts.apis.io/domaintools/cli/domaintools-cli.yml
  title: ''
  type: CLI
  url: cli/domaintools-cli.yml
- group: agent
  href: https://artifacts.apis.io/domaintools/llms/domaintools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domaintools-llms.txt
- group: design
  href: https://artifacts.apis.io/domaintools/conventions/domaintools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domaintools-conventions.yml
- group: design
  href: https://artifacts.apis.io/domaintools/errors/domaintools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domaintools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domaintools/conformance/domaintools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domaintools-conformance.yml
- group: design
  href: https://artifacts.apis.io/domaintools/data-model/domaintools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domaintools-data-model.yml
- group: agent
  href: https://artifacts.apis.io/domaintools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/domaintools/well-known/domaintools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domaintools-well-known.yml
- group: agent
  href: https://artifacts.apis.io/domaintools/agentic-access/domaintools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/domaintools-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/domaintools/security/domaintools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domaintools-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/domaintools/terms/domaintools-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/domaintools-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/domaintools/privacy/domaintools-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/domaintools-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/domaintools/eligibility/domaintools-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/domaintools-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/domaintools/ai-preferences/domaintools-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/domaintools-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/domaintools/data-license/domaintools-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/domaintools-data-license.yml
created: '2026-07-17'
description: DomainTools is a domain and DNS intelligence company whose APIs power threat investigation, hunting, and monitoring for security teams. Its product surface spans Iris Investigate (pivot-based domain investigation), Iris Enrich (bulk domain enrichment), and Iris Detect (brand-infringement monitoring); the Farsight DNSDB passive DNS history API (300+ billion records); Lookups & Monitors (WHOIS, RDAP, hosting history, reverse IP/WHOIS, reputation, risk score, and change monitors); Threat Feeds (predictive risk and discovery feeds with RPZ integration); and Farsight SIE real-time DNS event streaming. DomainTools publishes OpenAPI specifications, an official Python SDK with a bundled CLI, and a remotely hosted MCP server for AI agents. A Battery Ventures portfolio company, enriched into the API Evangelist network.
image: https://www.domaintools.com/wp-content/uploads/dt-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.domaintools.com over HTTP.
  name: DomainTools MCP Server
  slug: domaintools-mcp
modified: '2026-10-06'
name: DomainTools
nav: Providers
network: true
overview: 'DomainTools publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Flex search API, Information API, Iris Detect API, and 9 more. Tagged areas include Company, Threat Intelligence, Domain Intelligence, DNS, and WHOIS.


  The DomainTools catalog on APIs.io includes 1 Spectral governance ruleset.


  DomainTools'' developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, signup flow, and 31 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: DomainTools API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 9
  slug: domaintools-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.25
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/domaintools/domaintools-2026-07-25T212242.png
security:
- kind: authentication
  name: DomainTools Authentication
  slug: domaintools-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: DomainTools Domain Security
  slug: domaintools-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Bulk-enrich a list of domains
  slug: domaintools-enrich-domains-bulk
  url: https://artifacts.apis.io/domaintools/skills/domaintools-enrich-domains-bulk.md
- name: Investigate a suspicious domain
  slug: domaintools-investigate-suspicious-domain
  url: https://artifacts.apis.io/domaintools/skills/domaintools-investigate-suspicious-domain.md
- name: Monitor a brand for lookalike domains
  slug: domaintools-monitor-brand-lookalikes
  url: https://artifacts.apis.io/domaintools/skills/domaintools-monitor-brand-lookalikes.md
- name: Pivot through passive DNS history
  slug: domaintools-passive-dns-pivot
  url: https://artifacts.apis.io/domaintools/skills/domaintools-passive-dns-pivot.md
slug: domaintools
tags:
- Company
- Threat Intelligence
- Domain Intelligence
- DNS
- WHOIS
- Passive DNS
- Cybersecurity
- Domain Monitoring
- Risk Scoring
- Security
website: https://www.domaintools.com/
---
