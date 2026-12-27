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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Synthient API Agentic Access
  operation_count: 53
  slug: synthient-agentic-access
  summary_line: 53 operations
api_count: 1
apis:
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: Account info, quota, and the public health probe.
  name: Synthient API Account API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get my account's scopes and quota
    question: Which scopes does my account have and how much quota is left?
  - id: healthCheck
    intent: Check the API is up
    question: Is the account API reachable right now?
  phrasing_ops: 2
  slug: synthient-account-api
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: VPN, Tor, and relay-class anonymizer IP ranges. One real-time stream and one parquet export.
  name: Synthient API Anonymizers API
  phrasing_intents:
  - id: listAnonymizersExport
    intent: List anonymizer parquet exports
    question: Which anonymizer parquet exports are available for download?
  - id: downloadAnonymizersExport
    intent: Download an anonymizer parquet export
    question: How do I download a daily anonymizer parquet file?
  - id: getAnonymizersExportMeta
    intent: Get anonymizer parquet metadata
    question: What is the size and checksum of an anonymizer parquet file?
  - id: downloadAnonymizersHourlyExport
    intent: Download an anonymizer hourly parquet export
    question: How do I download one hour of anonymizer data?
  - id: getAnonymizersHourlyExportMeta
    intent: Get anonymizer hourly parquet metadata
    question: What does the hourly anonymizer parquet metadata contain?
  - id: streamAnonymizers
    intent: Stream anonymizer events in real time
    question: How do I get real-time anonymizer observations?
  phrasing_ops: 6
  slug: synthient-anonymizers-api
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: Honeypot capture streams. Helios sensors record HTTP requests, TLS ClientHellos, and ADB shell commands from inbound traffic to our honeypot tunnels. Each protocol has its own real-time stream and par
  name: Synthient API Helios API
  phrasing_intents:
  - id: listHoneypotADBExport
    intent: List honeypot ADB parquet exports
    question: Which Android Debug Bridge commands has the honeypot captured?
  - id: downloadHoneypotADBExport
    intent: Download a honeypot ADB parquet export
    question: How do I download the raw Android Debug Bridge parquet file?
  - id: getHoneypotADBExportMeta
    intent: Get honeypot ADB parquet metadata
    question: What is the row count and checksum of a honeypot ADB export?
  - id: downloadHoneypotADBHourlyExport
    intent: Download an hourly honeypot_adb export
    question: What's the way to download one hour's honeypot_adb results from Helios?
  - id: getHoneypotADBHourlyExportMeta
    intent: Get hourly honeypot ADB parquet metadata
    question: What does the schema of an hourly honeypot ADB export look like?
  - id: streamHoneypotADB
    intent: Stream honeypot Android Debug Bridge commands
    question: How do I see Android Debug Bridge commands from attackers in real time?
  - id: listHoneypotDNSExport
    intent: List honeypot DNS parquet exports
    question: Which DNS queries has the honeypot captured?
  - id: downloadHoneypotDNSExport
    intent: Download a honeypot DNS parquet export
    question: How do I download the raw DNS query parquet file?
  phrasing_ops: 24
  slug: synthient-helios-api
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: JA4T TCP-layer fingerprint sightings attributed to source IPs with provider, country, and ASN enrichment. One real-time stream and one parquet export.
  name: Synthient API JA4T API
  phrasing_intents:
  - id: listJA4TExport
    intent: List JA4T parquet exports
    question: Which daily and hourly JA4T parquet exports are available?
  - id: downloadJA4TExport
    intent: Download a JA4T parquet export
    question: How do I download a daily JA4T parquet file?
  - id: getJA4TExportMeta
    intent: Get metadata for a JA4T parquet export
    question: What is the row count and checksum of a JA4T parquet file?
  - id: downloadJA4THourlyExport
    intent: Download an hourly JA4T parquet export
    question: How do I download one hour of JA4T data?
  - id: getJA4THourlyExportMeta
    intent: Get metadata for an hourly JA4T parquet export
    question: What does the hourly JA4T metadata include?
  - id: streamJA4T
    intent: Stream JA4T TCP fingerprint sightings
    question: Can I get JA4T TCP fingerprint sightings in real time?
  phrasing_ops: 6
  slug: synthient-ja4t-api
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: Single-IP, batch-IP, and domain enrichment endpoints.
  name: Synthient API Lookup API
  phrasing_intents:
  - id: domainLookup
    intent: Look up honeypot intelligence for a domain
    question: Is a particular domain a honeypot?
  - id: ipLookup
    intent: Look up proxy, VPN and anonymizer providers for an IP
    question: Which proxy, VPN or anonymizer providers are associated with an IP?
  - id: lookupIpBatch
    intent: Enrich up to 1,000 IP addresses at once
    question: Can I enrich a batch of IP addresses in one request?
  phrasing_ops: 3
  slug: synthient-lookup-api
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: Residential, datacenter, mobile, Tor, and VPN proxy IPs. One real-time stream and one parquet export.
  name: Synthient API Proxies API
  phrasing_intents:
  - id: listProxiesExport
    intent: List proxy data exports
    question: Which daily and hourly proxy exports are available for download?
  - id: downloadProxiesExport
    intent: Download a proxy export
    question: How do I download a daily proxy export?
  - id: getProxiesExportMeta
    intent: Get metadata for a proxy export
    question: What is the row count and checksum of a proxy export?
  - id: downloadProxiesHourlyExport
    intent: Download an hourly proxy export
    question: How do I download one hour's proxy data from a day?
  - id: getProxiesHourlyExportMeta
    intent: Get metadata for an hourly proxy export
    question: What does the schema of an hourly proxy export look like?
  - id: streamProxies
    intent: Stream proxy events in real time
    question: Can I get real-time sightings of residential and VPN proxy IPs?
  phrasing_ops: 6
  slug: synthient-proxies-api
- baseURL: https://api.synthient.com/api/v4
  baseurl_source: declared
  description: DHT and tracker peer observations. One real-time stream and one parquet export.
  name: Synthient API Torrents API
  phrasing_intents:
  - id: listTorrentsExport
    intent: List torrents parquet exports
    question: Which daily and hourly torrents parquet snapshots are available?
  - id: downloadTorrentsExport
    intent: Download a torrents parquet export
    question: How do I download a torrents parquet snapshot for a date?
  - id: getTorrentsExportMeta
    intent: Get metadata for a torrents parquet export
    question: What is the SHA-256 checksum of a torrents export?
  - id: downloadTorrentsHourlyExport
    intent: Download a torrents hourly export
    question: Can I download a parquet snapshot of torrents for a specific UTC hour?
  - id: getTorrentsHourlyExportMeta
    intent: Get metadata for one hourly torrents export
    question: What does the metadata say about a single hourly torrents export?
  - id: streamTorrents
    intent: Stream torrent DHT and tracker events
    question: Can I stream real-time torrent peer sightings from the DHT?
  phrasing_ops: 6
  slug: synthient-torrents-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/synthient/capabilities/synthient-capability-edges.yml
  title: Synthient API Business Capability Map
  type: CapabilityMap
  url: capabilities/synthient-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/synthient/agentic-access/synthient-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synthient-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/synthient/rate-limits/synthient-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synthient-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synthient/plans/synthient-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synthient-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/synthient/rules/synthient-rules.yml
  title: ''
  type: Spectral
  url: rules/synthient-rules.yml
- group: design
  href: https://artifacts.apis.io/synthient/json-ld/synthient-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synthient-context.jsonld
- group: design
  href: https://artifacts.apis.io/synthient/vocabulary/synthient-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synthient-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/synthient/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/synthient/data-model/synthient-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synthient-data-model.yml
- group: build
  href: https://artifacts.apis.io/synthient/cli/synthient-cli.yml
  title: ''
  type: CLI
  url: cli/synthient-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://synthient.com/terms
- group: auth
  href: https://artifacts.apis.io/synthient/authentication/synthient-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synthient-authentication.yml
- group: design
  href: https://artifacts.apis.io/synthient/errors/synthient-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synthient-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synthient/conformance/synthient-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synthient-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synthient/llms/synthient-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synthient-llms.txt
- group: build
  href: https://artifacts.apis.io/synthient/mcp/synthient-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/synthient-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/synthient/mcp/synthient-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synthient-mcp.yml
- group: auth
  href: https://artifacts.apis.io/synthient/well-known/synthient-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/synthient-security.txt
- group: agent
  href: https://artifacts.apis.io/synthient/well-known/synthient-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synthient-well-known.yml
- group: other
  href: https://artifacts.apis.io/synthient/hosts/synthient-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synthient-hosts.yml
- group: other
  href: https://artifacts.apis.io/synthient/vendors/synthient-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synthient-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synthient.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://synthient.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synthient.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://synthient.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://synthient.com/blog
- group: auth
  href: https://artifacts.apis.io/synthient/security/synthient-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/synthient-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/synthient/security/synthient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synthient.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.synthient.com/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.synthient.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synthient.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.synthient.com/sdk
- group: build
  title: ''
  type: SDK
  url: https://docs.synthient.com/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synthient
- group: other
  title: ''
  type: SocialX
  url: https://x.com/synthient
- group: commercial
  href: https://artifacts.apis.io/synthient/terms/synthient-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synthient-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synthient/privacy/synthient-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synthient-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synthient/eligibility/synthient-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synthient-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/synthient/data-license/synthient-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synthient-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/synthient/plugins
created: '2026-09-28'
description: Synthient provides IP enrichment, account management, and real-time data feeds for cybersecurity and fraud prevention. The platform offers residential proxies, VPNs, and anonymized IP data with streaming capabilities, usage limits, and comprehensive authentication via API keys.
finops:
- has_sources: true
  method: derived
  name: Synthient API Finops
  primary_unit: ''
  service_category: ''
  slug: synthient-finops
  template: true
image: https://synthient.com/og-image.png?v=20260624
json_schemas:
- name: AccountInfoResponse
  property_count: 7
  slug: synthient-account-info-response
- name: AnonymizerStreamEntry
  property_count: 7
  slug: synthient-anonymizer-stream-entry
- name: DomainLookupResponse
  property_count: 12
  slug: synthient-domain-lookup-response
- name: HoneypotHTTPSStreamEntry
  property_count: 7
  slug: synthient-honeypot-httpsstream-entry
- name: JA4TStreamEntry
  property_count: 7
  slug: synthient-ja4-tstream-entry
- name: ProxyStreamEntry
  property_count: 6
  slug: synthient-proxy-stream-entry
- name: TorrentStreamEntry
  property_count: 9
  slug: synthient-torrent-stream-entry
jsonld:
- class_count: 42
  name: Synthient Context
  property_count: 128
  slug: synthient-context
layout: provider
mcp_servers:
- description: ''
  name: Synthient API MCP Server
  slug: synthient-mcp-yml
modified: '2026-09-28'
name: Synthient API
nav: Providers
network: true
overview: 'Synthient API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Anonymizers API, Helios API, and 4 more. Tagged areas include Company, IP, Data Enrichment, Cybersecurity, and Data.


  The Synthient API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synthient API''s developer surface includes CLI, authentication, pricing, engineering blog, documentation, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Synthient API Plans Pricing
  plan_count: 4
  slug: synthient-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 14
  name: Synthient API Rate Limits
  slug: synthient-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Synthient API API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: synthient-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.22
  coverage:
    artifact_dirs: 36
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 69.2
    discoverability: 88.3
    operational_transparency: 57.1
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/synthient/synthient-2026-10-11T130535.png
security:
- kind: authentication
  name: Synthient API Authentication
  slug: synthient-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Synthient API Domain Security
  slug: synthient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Synthient API Vulnerability Disclosure
  slug: synthient-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: synthient-lookup-intelligence
  slug: synthient-lookup-intelligence
  url: https://artifacts.apis.io/synthient/skills/synthient-lookup-intelligence.md
slug: synthient
tags:
- Company
- IP
- Data Enrichment
- Cybersecurity
- Data
website: https://synthient.com/
---
