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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AbuseIPDB Agentic Access
  operation_count: 7
  slug: abuseipdb-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.abuseipdb.com/api/v2/
  baseurl_source: declared
  description: Endpoints for downloading the community blacklist.
  name: AbuseIPDB Blacklist API
  phrasing_intents:
  - id: getBlacklist
    intent: Download the AbuseIPDB blacklist
    question: Where can I download the AbuseIPDB community blacklist?
  phrasing_ops: 1
  slug: abuseipdb-blacklist-api
- baseURL: https://api.abuseipdb.com/api/v2/
  baseurl_source: declared
  description: Endpoints for managing your own reports.
  name: AbuseIPDB Management API
  phrasing_intents:
  - id: clearAddress
    intent: Clear my own reports for an IP
    question: How do I remove all the reports I filed about an IP address?
  phrasing_ops: 1
  slug: abuseipdb-management-api
- baseURL: https://api.abuseipdb.com/api/v2/
  baseurl_source: declared
  description: Endpoints for submitting and retrieving abuse reports.
  name: AbuseIPDB Reports API
  phrasing_intents:
  - id: listReports
    intent: List reports filed against an IP
    question: What reports have been filed against a particular IP address?
  - id: reportIp
    intent: Report an abusive IP address
    question: How do I report a single IP address as abusive?
  - id: bulkReportIps
    intent: Report many IPs in one upload
    question: Can I submit abuse reports for a whole list of IPs in one request?
  phrasing_ops: 3
  slug: abuseipdb-reports-api
- baseURL: https://api.abuseipdb.com/api/v2/
  baseurl_source: declared
  description: Endpoints for looking up the abuse data of an IP or CIDR network.
  name: AbuseIPDB Reputation API
  phrasing_intents:
  - id: checkIp
    intent: Check an IP address for abuse
    question: Is this IP address known for abuse?
  - id: checkBlock
    intent: Check a CIDR block for abuse reports
    question: How do I find out whether a /24 network range has any abuse reports?
  phrasing_ops: 2
  slug: abuseipdb-reputation-api
arazzos:
- description: Download the community blacklist and enrich its top entry with a full single-IP check.
  name: AbuseIPDB Blacklist Triage
  slug: abuseipdb-blacklist-triage-workflow
- description: Scan a CIDR network block for reported addresses and deep-check the most abusive host.
  name: AbuseIPDB Block Scan And Check
  slug: abuseipdb-block-scan-and-check-workflow
- description: Upload a CSV of abuse reports in bulk, then spot-check one submitted IP to confirm it landed.
  name: AbuseIPDB Bulk Report Then Verify
  slug: abuseipdb-bulk-report-then-verify-workflow
- description: Check an IP's reputation and conditionally file an abuse report based on its confidence score.
  name: AbuseIPDB Check Then Report
  slug: abuseipdb-check-then-report-workflow
- description: Check an IP and clear your own reports against it when it turns out to be whitelisted or clean.
  name: AbuseIPDB Clear False Positive
  slug: abuseipdb-clear-false-positive-workflow
- description: Check an IP and, when it is abusive, pull its full paginated report history.
  name: AbuseIPDB Investigate IP
  slug: abuseipdb-investigate-ip-workflow
- description: Submit an abuse report for an IP and immediately re-check it to confirm the updated score.
  name: AbuseIPDB Report Then Verify
  slug: abuseipdb-report-then-verify-workflow
artifact_total: 69
collections:
- collection_type: postman
  name: AbuseIPDB APIv2
  slug: postman-abuseipdb-apiv2
- collection_type: open
  name: AbuseIPDB APIv2
  slug: open-abuseipdb-apiv2
- collection_type: open
  name: AbuseIPDB APIv2 Blacklist API
  slug: open-abuseipdb-blacklist-api
- collection_type: open
  name: AbuseIPDB APIv2 Blacklist Management API
  slug: open-abuseipdb-management-api
- collection_type: open
  name: AbuseIPDB APIv2 Blacklist Reports API
  slug: open-abuseipdb-reports-api
- collection_type: open
  name: AbuseIPDB APIv2 Blacklist Reputation API
  slug: open-abuseipdb-reputation-api
common:
- group: design
  href: https://artifacts.apis.io/abuseipdb/rules/abuseipdb-rules.yml
  title: ''
  type: Spectral
  url: rules/abuseipdb-rules.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/rules/abuseipdb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/abuseipdb-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/abuseipdb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/data-model/abuseipdb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abuseipdb-data-model.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/errors/abuseipdb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abuseipdb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/conformance/abuseipdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abuseipdb-conformance.yml
- group: other
  href: https://artifacts.apis.io/abuseipdb/overlays/abuseipdb-blacklist-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abuseipdb-blacklist-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/abuseipdb/llms/abuseipdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abuseipdb-llms.txt
- group: other
  href: https://artifacts.apis.io/abuseipdb/hosts/abuseipdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abuseipdb-hosts.yml
- group: build
  href: https://artifacts.apis.io/abuseipdb/integrations/abuseipdb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/abuseipdb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/abuseipdb/vendors/abuseipdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abuseipdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/abuseipdb/packages/abuseipdb-packages.yml
  title: ''
  type: Packages
  url: packages/abuseipdb-packages.yml
- group: other
  href: https://artifacts.apis.io/abuseipdb/capabilities/abuseipdb-capability-edges.yml
  title: AbuseIPDB Business Capability Map
  type: CapabilityMap
  url: capabilities/abuseipdb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/abuseipdb/agentic-access/abuseipdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abuseipdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/abuseipdb/security/abuseipdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abuseipdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/abuseipdb/authentication/abuseipdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abuseipdb-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/abuseipdb/overview
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-blacklist-triage-workflow.yml
  title: AbuseIPDB Blacklist Triage
  type: Arazzo
  url: arazzo/abuseipdb-blacklist-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-block-scan-and-check-workflow.yml
  title: AbuseIPDB Block Scan And Check
  type: Arazzo
  url: arazzo/abuseipdb-block-scan-and-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-bulk-report-then-verify-workflow.yml
  title: AbuseIPDB Bulk Report Then Verify
  type: Arazzo
  url: arazzo/abuseipdb-bulk-report-then-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-check-then-report-workflow.yml
  title: AbuseIPDB Check Then Report
  type: Arazzo
  url: arazzo/abuseipdb-check-then-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-clear-false-positive-workflow.yml
  title: AbuseIPDB Clear False Positive
  type: Arazzo
  url: arazzo/abuseipdb-clear-false-positive-workflow.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-investigate-ip-workflow.yml
  title: AbuseIPDB Investigate IP
  type: Arazzo
  url: arazzo/abuseipdb-investigate-ip-workflow.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/arazzo/abuseipdb-report-then-verify-workflow.yml
  title: AbuseIPDB Report Then Verify
  type: Arazzo
  url: arazzo/abuseipdb-report-then-verify-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.abuseipdb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.abuseipdb.com/
- group: start
  title: ''
  type: Signup
  url: https://www.abuseipdb.com/register
- group: start
  title: ''
  type: Login
  url: https://www.abuseipdb.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.abuseipdb.com/pricing
- group: commercial
  href: https://artifacts.apis.io/abuseipdb/plans/abuseipdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abuseipdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abuseipdb/rate-limits/abuseipdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abuseipdb-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/rules/abuseipdb-rules.yml
  title: ''
  type: SpectralRules
  url: rules/abuseipdb-rules.yml
- group: design
  href: https://artifacts.apis.io/abuseipdb/vocabulary/abuseipdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abuseipdb-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/abuseipdb/finops/abuseipdb-finops.yml
  title: ''
  type: FinOps
  url: finops/abuseipdb-finops.yml
- group: commercial
  title: Account Plans
  type: Plans
  url: https://www.abuseipdb.com/account/plans
- group: company
  title: ''
  type: Blog
  url: https://www.abuseipdb.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://www.abuseipdb.com/faq.html
- group: operate
  title: ''
  type: Support
  url: https://www.abuseipdb.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://www.abuseipdb.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AbuseIPDB
- group: build
  title: AbuseIPDB Laravel Package
  type: SDKs
  url: https://github.com/AbuseIPDB/laravel
- group: build
  title: laravel-abuseipdb (community)
  type: SDKs
  url: https://github.com/nickurt/laravel-abuseipdb
- group: build
  title: abuseipdb-rb (Ruby gem)
  type: SDKs
  url: https://github.com/falegk/abuseipdb-rb
- group: build
  title: python-abuseipdb
  type: SDKs
  url: https://github.com/meatyite/python-abuseipdb
- group: build
  title: abuseipdb-wrapper (Python)
  type: SDKs
  url: https://github.com/streanger/abuseipdb-wrapper
- group: build
  title: abuseipdb-cli
  type: CLI
  url: https://github.com/kristuff/abuseipdb-cli
created: '2026-05-28'
description: AbuseIPDB is a community-driven project to help system administrators, webmasters, and security analysts check the reputation of IP addresses and report malicious activity. The free APIv2 surface lets developers query a single IP, check a CIDR block, retrieve paginated reports, download a curated blacklist, submit single or bulk abuse reports, and clear their own past reports for an address. AbuseIPDB underpins fail2ban, UFW, Cloudflare WAF, Wazuh, Splunk SOAR, and dozens of other firewall and SIEM integrations across the security community.
examples:
- key_count: 2
  name: AbuseIPDB Blacklist Example
  slug: abuseipdb-blacklist-example
- key_count: 2
  name: AbuseIPDB Bulk Report Example
  slug: abuseipdb-bulk-report-example
- key_count: 2
  name: AbuseIPDB Check Block Example
  slug: abuseipdb-check-block-example
- key_count: 2
  name: AbuseIPDB Check Example
  slug: abuseipdb-check-example
- key_count: 2
  name: AbuseIPDB Report Example
  slug: abuseipdb-report-example
- key_count: 2
  name: AbuseIPDB Reports Example
  slug: abuseipdb-reports-example
features:
- description: Query any IPv4 or IPv6 address for its abuse confidence score, total reports, distinct reporters, and country/ISP metadata.
  name: IP Reputation Lookups
- description: Downloadable daily blacklist of high-confidence abusive IPs, with configurable confidence threshold, country filters, IP version, and result limit.
  name: Community-Sourced Blacklist
- description: Submit single or bulk abuse reports tagged with one or more standard category IDs (e.g. SSH Brute-Force, DDoS, Web App Attack).
  name: Abuse Reporting
- description: Score whole subnets in one call via the CHECK-BLOCK endpoint, with subscriber tiers supporting up to /16 networks.
  name: CIDR Block Checking
- description: 23 standard report categories (DNS Compromise, Open Proxy, Brute-Force, Phishing, etc.) for consistent classification.
  name: Categorised Abuse Taxonomy
- description: Remove your own reports for a given IP via the CLEAR-ADDRESS endpoint if a report was made in error.
  name: Self-Service Report Clearing
- description: Every response carries X-RateLimit-Limit / Remaining / Reset and Retry-After, simplifying back-off in clients.
  name: Standard Rate-Limit Headers
- description: Responses include an `isWhitelisted` flag so consumers can avoid blocking known-good infrastructure.
  name: Whitelist Awareness
finops:
- has_sources: true
  method: derived
  name: AbuseIPDB Finops
  primary_unit: subscription
  service_category: ''
  slug: abuseipdb-finops
  template: false
image: https://www.abuseipdb.com/img/abuseipdb-logo.svg
integrations:
- description: Pre-packaged AbuseIPDB action ships with fail2ban; reports banned offenders directly to AbuseIPDB.
  name: Fail2Ban
- description: Multiple community projects (sefinek/UFW-AbuseIPDB-Reporter, jseutens/ufw-abuseipdb) ingest UFW logs and report or ingest the AbuseIPDB blacklist.
  name: UFW (Uncomplicated Firewall)
- description: sefinek/Cloudflare-WAF-To-AbuseIPDB streams Cloudflare WAF events into AbuseIPDB reports.
  name: Cloudflare WAF
- description: Official splunk-soar-connectors/abuseipdb connector enriches Splunk SOAR playbooks with AbuseIPDB reputation.
  name: Splunk SOAR
- description: marciuscosta/abuseipdb-wazuh-integration wires AbuseIPDB enrichment into Wazuh with a local cache and multi-key support.
  name: Wazuh
- description: goremykin/crowdsec-abuseipdb-blocklist converts CrowdSec data into AbuseIPDB blocklists.
  name: CrowdSec
- description: elhenro/endlessh-auto-report-abuseipdb auto-reports SSH tarpit visitors to AbuseIPDB.
  name: Endlessh
- description: tmiland/abuseipdb-php-nginx-blacklist-create generates an Nginx-ready blocklist file from AbuseIPDB.
  name: Nginx
- description: CcMarc/AbuseIPDB plugs AbuseIPDB into the Zen Cart e-commerce platform.
  name: Zen Cart
- description: AbuseIPDB enrichment is used by SOAR/IR pipelines like malwarekid/SOAR-Flow alongside Wazuh and TheHive.
  name: TheHive
- description: AbuseIPDB sources its IP geolocation, ISP, usage type, and domain data from IPinfo.
  name: IPinfo
json_schemas:
- name: AbuseIPDB Blacklist Entry
  property_count: 4
  slug: abuseipdb-blacklist-entry
- name: AbuseIPDB Check Response
  property_count: 1
  slug: abuseipdb-check-response
- name: AbuseIPDB Report
  property_count: 7
  slug: abuseipdb-report
json_structures:
- name: AbuseIPDB Blacklist Entry Structure
  property_count: 4
  slug: abuseipdb-blacklist-entry-structure
- name: AbuseIPDB Check Response Structure
  property_count: 15
  slug: abuseipdb-check-response-structure
- name: AbuseIPDB Report Structure
  property_count: 7
  slug: abuseipdb-report-structure
jsonld:
- class_count: 0
  name: Abuseipdb Context
  property_count: 34
  slug: abuseipdb-context
layout: provider
modified: '2026-05-30'
name: AbuseIPDB
nav: Providers
network: true
overview: 'AbuseIPDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Blacklist API, Management API, Reports API, and 1 more. Tagged areas include Anti Malware, Blacklist, Cybersecurity, IP Reputation, and Network Security.


  The AbuseIPDB catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AbuseIPDB''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, FAQ, support, and 39 more developer resources.'
plans:
- name: AbuseIPDB Plans Pricing
  plan_count: 6
  slug: abuseipdb-plans-pricing
- name: AbuseIPDB Price Estimates
  plan_count: 0
  slug: abuseipdb-price-estimates
random_paper: 23
rate_limits:
- limit_count: 7
  name: AbuseIPDB Rate Limits
  slug: abuseipdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AbuseIPDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: abuseipdb-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: AbuseIPDB API Rules
  rule_count: 25
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 14
  slug: abuseipdb-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.37
  coverage:
    artifact_dirs: 40
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 71.9
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abuseipdb/abuseipdb-2026-06-20T163451.png
security:
- kind: authentication
  name: AbuseIPDB Authentication
  slug: abuseipdb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AbuseIPDB Domain Security
  slug: abuseipdb-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: abuseipdb-report-and-list
  slug: abuseipdb-report-and-list
  url: https://artifacts.apis.io/abuseipdb/skills/abuseipdb-report-and-list.md
slug: abuseipdb
solutions:
- description: 1,000 checks/day, 100 block checks, 5 blacklist downloads. Aimed at hobby admins and home labs.
  name: Individual (Free)
- description: $25/mo. 10,000 checks/day, 1,000 block checks, 100 bulk reports, customisable blacklist up to 100,000 IPs.
  name: Basic
- description: $99/mo. 50,000 checks/day, 5,000 block checks, 500 bulk reports, customisable blacklist up to 500,000 IPs.
  name: Premium
- description: Custom-priced direct data access for ISPs and large security organisations.
  name: Enterprise
tags:
- Anti Malware
- Blacklist
- Cybersecurity
- IP Reputation
- Network Security
- Public APIs
- Threat Intelligence
use_cases:
- description: Auto-block and report SSH/RDP brute-force sources via fail2ban, UFW, or endlessh integrations.
  name: SSH / RDP Brute-Force Defence
- description: Enrich Cloudflare / Nginx / custom WAF rulesets with the AbuseIPDB blacklist for IP-based pre-filtering.
  name: WAF Augmentation
- description: Add AbuseIPDB context to Splunk SOAR, Wazuh, and TheHive alerts for analyst triage.
  name: SIEM / SOC Enrichment
- description: Score request source IPs before serving e-commerce or login pages to block known-abusive infrastructure.
  name: Bot and Crawler Filtering
- description: Combine AbuseIPDB with VirusTotal, Shodan, GreyNoise and similar feeds (e.g. malwoverview) during incident response.
  name: Threat Hunting and OSINT
- description: Convert nightly access logs into CSV bulk reports to feed the AbuseIPDB community blacklist.
  name: Bulk Reporting from Edge Logs
website: https://www.abuseipdb.com/
---
