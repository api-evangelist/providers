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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: RouterOS Agentic Access
  operation_count: 35
  slug: routeros-agentic-access
  summary_line: 35 operations · 15 acting
api_count: 1
apis:
- description: 'The RouterOS TCP API is the native binary protocol for RouterOS, running on TCP port 8728 (standard) and TCP port 8729 (SSL/TLS). It uses a sentence-based word protocol with variable-length encoding, '
  name: RouterOS TCP API
  slug: routeros-tcp-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: Bridge interface management
  name: RouterOS Bridge API
  slug: routeros-bridge-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: DHCP server and client management
  name: RouterOS DHCP API
  slug: routeros-dhcp-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: DNS cache and configuration
  name: RouterOS DNS API
  slug: routeros-dns-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: Firewall rules, NAT, and address lists
  name: RouterOS Firewall API
  slug: routeros-firewall-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: Network interface management
  name: RouterOS Interface API
  slug: routeros-interface-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: IP address configuration and management
  name: RouterOS IP Address API
  slug: routeros-ip-address-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: Routing tables, BGP, OSPF, and static routes
  name: RouterOS Routing API
  slug: routeros-routing-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: System information, identity, and scripts
  name: RouterOS System API
  slug: routeros-system-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: VPN tunnels and configurations
  name: RouterOS VPN API
  slug: routeros-vpn-api
- baseURL: https://{router-ip}/rest
  baseurl_source: declared
  description: Wireless interface and station management
  name: RouterOS Wireless API
  slug: routeros-wireless-api
artifact_total: 39
collections:
- collection_type: open
  name: RouterOS REST Bridge API
  slug: open-routeros-bridge-api
- collection_type: open
  name: RouterOS REST Bridge DHCP API
  slug: open-routeros-dhcp-api
- collection_type: open
  name: RouterOS REST Bridge DNS API
  slug: open-routeros-dns-api
- collection_type: open
  name: RouterOS REST Bridge Firewall API
  slug: open-routeros-firewall-api
- collection_type: open
  name: RouterOS REST Bridge Interface API
  slug: open-routeros-interface-api
- collection_type: open
  name: RouterOS REST Bridge IP Address API
  slug: open-routeros-ip-address-api
- collection_type: open
  name: RouterOS REST API
  slug: open-routeros-rest-api
- collection_type: open
  name: RouterOS REST Bridge Routing API
  slug: open-routeros-routing-api
- collection_type: open
  name: RouterOS REST Bridge System API
  slug: open-routeros-system-api
- collection_type: open
  name: RouterOS REST Bridge VPN API
  slug: open-routeros-vpn-api
- collection_type: open
  name: RouterOS REST Bridge Wireless API
  slug: open-routeros-wireless-api
common:
- group: commercial
  href: https://artifacts.apis.io/routeros/plans/routeros-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/routeros-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/routeros/rate-limits/routeros-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/routeros-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/routeros/finops/routeros-finops.yml
  title: ''
  type: FinOps
  url: finops/routeros-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://mikrotik.com/supportsec
- group: company
  title: ''
  type: BlogRSS
  url: https://cdn.mikrotik.com/web-assets/supportsec/rss.xml
- group: other
  href: https://artifacts.apis.io/routeros/capabilities/routeros-capability-edges.yml
  title: RouterOS Business Capability Map
  type: CapabilityMap
  url: capabilities/routeros-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/routeros/agentic-access/routeros-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/routeros-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/routeros/security/routeros-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/routeros-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/routeros/security/routeros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routeros-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/routeros/authentication/routeros-authentication.yml
  title: ''
  type: Authentication
  url: authentication/routeros-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mikrotik.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.mikrotik.com/docs/spaces/ROS
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/mikrotik
- group: operate
  title: ''
  type: Forums
  url: https://forum.mikrotik.com
- group: other
  title: ''
  type: Wiki
  url: https://wiki.mikrotik.com
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/routeros/refs/heads/main/vocabulary/routeros-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/routeros/refs/heads/main/json-ld/routeros-context.jsonld
created: '2024-11-07'
description: RouterOS is MikroTik's powerful network operating system designed for managing routers, switches, access points, and other network devices. It provides a comprehensive REST API (v7.1+) and a TCP-based binary API for programmatic management of IP addresses, interfaces, firewall rules, routing, VPN configurations, DHCP, DNS, and system resources. RouterOS powers MikroTik hardware and can also be deployed as a virtual machine (CHR).
examples:
- key_count: 4
  name: RouterOS Get System Resource Example
  slug: routeros-get-system-resource-example
- key_count: 4
  name: RouterOS List Firewall Filters Example
  slug: routeros-list-firewall-filters-example
- key_count: 4
  name: RouterOS List Ip Addresses Example
  slug: routeros-list-ip-addresses-example
finops:
- has_sources: false
  method: generated
  name: RouterOS Finops
  primary_unit: request
  service_category: API
  slug: routeros-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/routeros.png
json_schemas:
- name: RouterOS Firewall Filter Rule
  property_count: 15
  slug: routeros-firewall-filter
- name: RouterOS Interface
  property_count: 8
  slug: routeros-interface
- name: RouterOS IP Address
  property_count: 7
  slug: routeros-ip-address
json_structures:
- name: RouterOS Ip Address Structure
  property_count: 0
  slug: routeros-ip-address-structure
jsonld:
- class_count: 0
  name: Routeros Context
  property_count: 24
  slug: routeros-context
layout: provider
modified: '2026-10-06'
name: RouterOS
nav: Providers
network: true
overview: 'RouterOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Bridge API, DHCP API, DNS API, and 8 more. Tagged areas include Networking, Router, Network Management, Firewall, and Mikro Tik.


  The RouterOS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RouterOS''s developer surface includes engineering blog, authentication, documentation, and 14 more developer resources.'
plans:
- name: RouterOS Plans Pricing
  plan_count: 3
  slug: routeros-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: RouterOS Rate Limits
  slug: routeros-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RouterOS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: routeros-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: RouterOS API Rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 2
    info: 2
    warn: 6
  slug: routeros-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.5
    catalog_earned_first_party: 0.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 69.8
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/routeros/routeros-2026-06-20T193227.png
security:
- kind: authentication
  name: RouterOS Authentication
  slug: routeros-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RouterOS Domain Security
  slug: routeros-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RouterOS Vulnerability Disclosure
  slug: routeros-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: routeros
tags:
- Networking
- Router
- Network Management
- Firewall
- Mikro Tik
website: https://mikrotik.com
---
