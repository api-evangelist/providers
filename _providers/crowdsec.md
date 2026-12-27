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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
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
- acting_count: 32
  human_in_the_loop: 2
  name: Crowdsec Agentic Access
  operation_count: 108
  slug: crowdsec-agentic-access
  summary_line: 108 operations · 32 acting · 2 human-in-the-loop
api_count: 8
apis:
- description: This is the API to manage CrowdSec services
  name: CrowdSec Service API
  slug: crowdsec-service-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The Allow Lists API from Crowdsec — 6 operation(s) for allow lists.
  name: Crowdsec Allow Lists API
  phrasing_intents:
  - id: createAllowlist
    intent: Create an allowlist
    question: How do I create a new allowlist to exempt certain IPs from blocking?
  - id: listAllowlists
    intent: List allowlists
    question: Which allowlists exist in my organization?
  - id: getAllowlist
    intent: Get an allowlist
    question: What are the details of a specific allowlist?
  - id: updateAllowlist
    intent: Update an allowlist
    question: Can I rename an existing allowlist?
  - id: deleteAllowlist
    intent: Delete an allowlist
    question: How do I delete an allowlist I no longer need?
  - id: createAllowlistItems
    intent: Add items to an allowlist
    question: How do I add a list of IP addresses to an allowlist?
  - id: getAllowlistItems
    intent: List items in an allowlist
    question: Which IP addresses or domains are in a given allowlist?
  - id: getAllowlistItem
    intent: Get an allowlist item
    question: What is the value and expiration of one entry in an allowlist?
  phrasing_ops: 13
  slug: crowdsec-allow-lists-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The Blocklists API from Crowdsec — 12 operation(s) for blocklists.
  name: Crowdsec Blocklists API
  phrasing_intents:
  - id: createBlocklist
    intent: Create a blocklist
    question: How do I create a blocklist of IPs?
  - id: getBlocklists
    intent: List blocklists
    question: Which blocklists do I own or share?
  - id: searchBlocklist
    intent: Search blocklists
    question: Which blocklists contain IPs from a given country?
  - id: getBlocklist
    intent: Get a blocklist's details
    question: What is the description of a blocklist?
  - id: updateBlocklist
    intent: Update a blocklist's details
    question: Can I change the description of a blocklist?
  - id: deleteBlocklist
    intent: Delete a blocklist
    question: How do I delete a blocklist I no longer use?
  - id: uploadBlocklistContent
    intent: Replace a blocklist's content
    question: How do I upload a new IP list to a blocklist?
  - id: addIpsToBlocklist
    intent: Add IPs to a blocklist
    question: How do I add IPs to an existing blocklist?
  phrasing_ops: 16
  slug: crowdsec-blocklists-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The CVEs API from Crowdsec — 4 operation(s) for cves.
  name: Crowdsec CVEs API
  phrasing_intents:
  - id: getCve
    intent: Get information about a CVE
    question: What does a particular CVE ID cover?
  - id: getCveIps
    intent: List IPs exploiting a CVE
    question: Which IP addresses are exploiting a given CVE?
  - id: subscribeIntegrationToCve
    intent: Subscribe an integration to a CVE
    question: How do I get an integration to receive threats for a CVE?
  - id: unsubscribeIntegrationFromCve
    intent: Unsubscribe an integration from a CVE
    question: How do I stop an integration from receiving threats for a CVE?
  phrasing_ops: 4
  slug: crowdsec-cves-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The Hub API from Crowdsec — 2 operation(s) for hub.
  name: Crowdsec Hub API
  phrasing_intents:
  - id: getIndex
    intent: Get the hub index file
    question: How do I fetch the hub index file for cscli hub update?
  - id: headIndex
    intent: Check freshness of the hub index
    question: How do I check whether the hub index is stale without downloading it?
  - id: getItemContent
    intent: Get an item from the hub index
    question: How do I read the YAML content of an item in the hub index?
  - id: headItemContent
    intent: Check freshness of a hub item
    question: How do I check if a single hub item has changed without fetching it?
  phrasing_ops: 4
  slug: crowdsec-hub-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The Info API from Crowdsec — 51 operation(s) for info.
  name: Crowdsec Info API
  phrasing_intents:
  - id: getInfo
    intent: Get my user and organization info
    question: Which organization and user details can I see about myself?
  - id: Metrics_getAccountsAllTime
    intent: Get total accounts across all time
    question: How many accounts have been created overall?
  - id: Metrics_getAccountsTimeSeries
    intent: Get monthly accounts over time
    question: How has the number of accounts grown month by month?
  - id: Metrics_getAccountsPastDays
    intent: Get accounts created in the last N days
    question: How many accounts were created in the last 30 days?
  - id: Metrics_getAccountsToMonth
    intent: Get accounts created up to a month
    question: How many accounts existed by the end of a given month?
  - id: Metrics_getDatasetsAllTime
    intent: Get total datasets across all time
    question: How many datasets have been created overall?
  - id: Metrics_getDatasetsBySubject
    intent: Get datasets by subject
    question: How many datasets exist for a given subject?
  - id: Metrics_getDatasetsBySubjectToMonth
    intent: Get datasets by subject up to a month
    question: How many datasets exist for a subject by a given month?
  phrasing_ops: 51
  slug: crowdsec-info-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The Integrations API from Crowdsec — 9 operation(s) for integrations.
  name: Crowdsec Integrations API
  phrasing_intents:
  - id: createIntegration
    intent: Create an integration
    question: How do I send CrowdSec decisions to a firewall?
  - id: getIntegrations
    intent: List integrations
    question: Which integrations are configured for my organization?
  - id: getIntegration
    intent: Get an integration
    question: What type and output format does a given integration use?
  - id: updateIntegration
    intent: Update an integration's details
    question: Can I rename an existing integration?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I cut off a bot's access through an integration?
  - id: headIntegrationContent
    intent: Check whether an integration has content
    question: Does a given integration have any IPs to block?
  - id: getIntegrationContent
    intent: Get an integration's IP list
    question: What IPs does a given integration block?
  - id: getIntegrationContentStream
    intent: Stream an integration's IPs
    question: How do I get only the IPs an integration added since my last sync?
  phrasing_ops: 19
  slug: crowdsec-integrations-api
- baseURL: https://admin.api.crowdsec.net/v1/
  baseurl_source: declared
  description: The Metrics API from Crowdsec — 1 operation(s) for metrics.
  name: Crowdsec Metrics API
  phrasing_intents:
  - id: getMetricsRemediation
    intent: Get remediation metrics
    question: How many remediation actions were taken by each engine?
  phrasing_ops: 1
  slug: crowdsec-metrics-api
artifact_total: 16
asyncapis:
- description: ''
  name: Crowdsec Webhooks
  slug: crowdsec-webhooks
common:
- group: other
  href: https://artifacts.apis.io/crowdsec/capabilities/crowdsec-capability-edges.yml
  title: Crowdsec Business Capability Map
  type: CapabilityMap
  url: capabilities/crowdsec-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crowdsec/agentic-access/crowdsec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crowdsec-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/crowdsec/plans/crowdsec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crowdsec-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crowdsec/rules/crowdsec-rules.yml
  title: ''
  type: Spectral
  url: rules/crowdsec-rules.yml
- group: design
  href: https://artifacts.apis.io/crowdsec/asyncapi/crowdsec-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crowdsec-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/crowdsec/authentication/crowdsec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crowdsec-authentication.yml
- group: design
  href: https://artifacts.apis.io/crowdsec/conformance/crowdsec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crowdsec-conformance.yml
- group: other
  href: https://artifacts.apis.io/crowdsec/overlays/crowdsec-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/crowdsec-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/crowdsec/llms/crowdsec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crowdsec-llms.txt
- group: agent
  href: https://artifacts.apis.io/crowdsec/well-known/crowdsec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crowdsec-well-known.yml
- group: other
  href: https://artifacts.apis.io/crowdsec/hosts/crowdsec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crowdsec-hosts.yml
- group: other
  href: https://artifacts.apis.io/crowdsec/vendors/crowdsec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crowdsec-vendors.yml
- group: build
  href: https://artifacts.apis.io/crowdsec/packages/crowdsec-packages.yml
  title: ''
  type: SDKs
  url: packages/crowdsec-packages.yml
- group: build
  href: https://artifacts.apis.io/crowdsec/packages/crowdsec-packages.yml
  title: ''
  type: Packages
  url: packages/crowdsec-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.crowdsec.net/hc/en-gb
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crowdsec.net/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.crowdsec.net/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.crowdsec.net/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.crowdsec.net/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crowdsec.net/docs/next/appsec/quickstart/envoy-gateway
- group: docs
  title: ''
  type: Documentation
  url: https://doc.crowdsec.net/
- group: auth
  href: https://artifacts.apis.io/crowdsec/security/crowdsec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdsec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crowdsec.net
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.crowdsec.net/mcp
  - status: 403
    url: https://booking.crowdsec.net/mcp
  - status: 200
    url: https://www.crowdsec.net
  - status: 403
    url: https://equityzen.com/company/crowdsec
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: CrowdSec provides curated threat intelligence and a collaborative security platform that leverages community‑driven data to block malicious IPs, detect attacks, and automate response. Their solutions include open‑source agents, a SaaS console, and integrations for developers and enterprises, aiming to reduce the time to block threats from days to minutes. The company emphasizes AI‑driven analytics, open‑source contributions, and a marketplace of security tools.
finops:
- has_sources: true
  method: derived
  name: Crowdsec Finops
  primary_unit: subscription
  service_category: ''
  slug: crowdsec-finops
  template: false
image: https://cms.crowdsec.net/wp-content/uploads/2024/09/Thumbnail-Homepage.png
layout: provider
modified: '2026-10-11'
name: Crowdsec
nav: Providers
network: true
overview: 'Crowdsec is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Allow Lists API, Blocklists API, CVEs API, and 5 more. Tagged areas include Security, Threat Intelligence, Open Source, Community, and Automation.


  The Crowdsec catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Crowdsec''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Crowdsec Plans Pricing
  plan_count: 7
  slug: crowdsec-plans-pricing
- name: Crowdsec Price Estimates
  plan_count: 0
  slug: crowdsec-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Crowdsec API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: crowdsec-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 66.2
    developer_ergonomics: 46.5
    discoverability: 80.4
    operational_transparency: 7.1
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crowdsec/crowdsec-2026-11-03T125657.png
security:
- kind: authentication
  name: Crowdsec Authentication
  slug: crowdsec-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Crowdsec Domain Security
  slug: crowdsec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crowdsec
tags:
- Security
- Threat Intelligence
- Open Source
- Community
- Automation
- CrowdSec
website: https://www.crowdsec.net
---
