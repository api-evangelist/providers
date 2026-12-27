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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OPNsense Agentic Access
  operation_count: 6
  slug: opnsense-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- description: REST API covering all core OPNsense modules including firewall, NAT, interfaces, VPN (IPsec, OpenVPN, WireGuard), routing, DHCP, DNS, users, and system administration. Authentication uses HTTP basic a
  name: OPNsense Core REST API
  slug: core-api
- baseURL: https://opnsense.local/api
  baseurl_source: declared
  description: Core OPNsense service controllers.
  name: OPNsense Core API
  phrasing_intents:
  - id: searchCoreServices
    intent: Search OPNsense services
    question: Which services are running on my firewall?
  - id: getFirmwareStatus
    intent: Check the firmware status
    question: Is my firewall firmware up to date?
  - id: getSystemStatus
    intent: Get overall system status
    question: What is the overall system status of the firewall?
  phrasing_ops: 3
  slug: opnsense-core-api
- baseURL: https://opnsense.local/api
  baseurl_source: declared
  description: Interface and system diagnostics.
  name: OPNsense Diagnostics API
  phrasing_intents:
  - id: getInterfaceNames
    intent: List network interface names
    question: Which network interfaces are available on my firewall?
  phrasing_ops: 1
  slug: opnsense-diagnostics-api
- baseURL: https://opnsense.local/api
  baseurl_source: declared
  description: Firewall filter and aliases.
  name: OPNsense Firewall API
  phrasing_intents:
  - id: getFirewallAliases
    intent: List firewall aliases
    question: What aliases are configured on my firewall?
  - id: reconfigureFirewallAliases
    intent: Apply firewall alias changes
    question: How do I reload the firewall aliases after I edit them?
  phrasing_ops: 2
  slug: opnsense-firewall-api
artifact_total: 12
collections:
- collection_type: open
  name: OPNsense REST Core API
  slug: open-opnsense-core-api
- collection_type: open
  name: OPNsense REST Core Diagnostics API
  slug: open-opnsense-diagnostics-api
- collection_type: open
  name: OPNsense REST Core Firewall API
  slug: open-opnsense-firewall-api
- collection_type: open
  name: OPNsense Core REST API
  slug: open-opnsense
common:
- group: company
  title: ''
  type: Blog
  url: https://opnsense.org/blog/
- group: other
  href: https://artifacts.apis.io/opnsense/capabilities/opnsense-capability-edges.yml
  title: OPNsense Business Capability Map
  type: CapabilityMap
  url: capabilities/opnsense-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opnsense/agentic-access/opnsense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opnsense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opnsense/security/opnsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opnsense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opnsense/authentication/opnsense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opnsense-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/opnsense
- group: company
  title: ''
  type: Website
  url: https://opnsense.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opnsense.org
- group: other
  title: ''
  type: Download
  url: https://opnsense.org/download/
- group: operate
  title: ''
  type: Forums
  url: https://forum.opnsense.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opnsense
- group: other
  title: ''
  type: Business Edition
  url: https://shop.opnsense.com
created: '2026-05-11'
description: OPNsense is an open source FreeBSD-based firewall and routing platform providing stateful packet filtering, VPN (IPsec, OpenVPN, WireGuard), intrusion detection (Suricata), traffic shaping, captive portal, and high availability for home, enterprise, and managed service provider deployments. The platform features a web UI, plugin ecosystem, and a comprehensive Business Edition. OPNsense exposes a REST API for managing every core module and plugin, using HTTP basic authentication with an API key and secret.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opnsense.png
layout: provider
modified: '2026-10-06'
name: OPNsense
nav: Providers
network: true
overview: 'OPNsense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Core API, Diagnostics API, Firewall API, and 1 more. Tagged areas include Firewall, Networking, Security, VPN, and Routing.


  The OPNsense catalog on APIs.io includes 1 Spectral governance ruleset.


  OPNsense''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OPNsense API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: opnsense-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 55.1
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opnsense/opnsense-2026-06-20T191103.png
security:
- kind: authentication
  name: OPNsense Authentication
  slug: opnsense-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OPNsense Domain Security
  slug: opnsense-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: opnsense
tags:
- Firewall
- Networking
- Security
- VPN
- Routing
- Open Source
website: https://opnsense.org
---
