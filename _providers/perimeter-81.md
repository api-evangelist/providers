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
  - '{''url'': ''https://www.perimeter81.com/'', ''status'': 301, ''note'': ''declared website redirects to https://sase.checkpoint.com:443/ — a different registrable domain (perimeter81.com -> checkpoint.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: Perimeter 81 Agentic Access
  operation_count: 107
  slug: perimeter-81-agentic-access
  summary_line: 107 operations · 63 acting
api_count: 1
apis:
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Application API from Perimeter 81 — 3 operation(s) for application.
  name: Perimeter 81 Application API
  slug: perimeter-81-application-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Enhanced Network API allows you to manage and configure enhanced networks.
  name: Perimeter 81 Enhanced Networks API
  slug: perimeter-81-enhanced-networks-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Enhanced Region API allows you to manage and configure enhanced regions, including scale units.
  name: Perimeter 81 Enhanced Regions API
  slug: perimeter-81-enhanced-regions-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Enhanced Route Tables API allows you to manage and configure enhanced route tables of static and dynamic tunnels.
  name: Perimeter 81 Enhanced Route Tables API
  slug: perimeter-81-enhanced-route-tables-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Enhanced Tunnel API allows you to manage and configure enhanced tunnels.
  name: Perimeter 81 Enhanced Tunnels API
  slug: perimeter-81-enhanced-tunnels-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Firewall Policy API from Perimeter 81 — 1 operation(s) for firewall policy.
  name: Perimeter 81 Firewall Policy API
  slug: perimeter-81-firewall-policy-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Gateways API from Perimeter 81 — 2 operation(s) for gateways.
  name: Perimeter 81 Gateways API
  slug: perimeter-81-gateways-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The IPSec-Redundant API from Perimeter 81 — 2 operation(s) for ipsec-redundant.
  name: Perimeter 81 IPSec-Redundant API
  slug: perimeter-81-ipsec-redundant-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The IPSec-Single API from Perimeter 81 — 2 operation(s) for ipsec-single.
  name: Perimeter 81 IPSec-Single API
  slug: perimeter-81-ipsec-single-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: This API allows you to manage and configure standard networks using the old API and keep you BC.
  name: Perimeter 81 Networks API
  slug: perimeter-81-networks-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Objects Addresses API from Perimeter 81 — 2 operation(s) for objects addresses.
  name: Perimeter 81 Objects Addresses API
  slug: perimeter-81-objects-addresses-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Objects Services API from Perimeter 81 — 2 operation(s) for objects services.
  name: Perimeter 81 Objects Services API
  slug: perimeter-81-objects-services-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The OpenVPN API from Perimeter 81 — 2 operation(s) for openvpn.
  name: Perimeter 81 OpenVPN API
  slug: perimeter-81-openvpn-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Regions API from Perimeter 81 — 3 operation(s) for regions.
  name: Perimeter 81 Regions API
  slug: perimeter-81-regions-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Route Table API from Perimeter 81 — 1 operation(s) for route table.
  name: Perimeter 81 Route Table API
  slug: perimeter-81-route-table-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Standard Network API allows you to manage and configure standard networks.
  name: Perimeter 81 Standard Networks API
  slug: perimeter-81-standard-networks-api
- baseURL: https://api.perimeter81.com/api/rest
  baseurl_source: declared
  description: The Wireguard API from Perimeter 81 — 2 operation(s) for wireguard.
  name: Perimeter 81 Wireguard API
  slug: perimeter-81-wireguard-api
artifact_total: 41
collections:
- collection_type: open
  name: Harmony SASE Public Application API
  slug: open-perimeter-81-application-api
- collection_type: open
  name: Harmony SASE Public Application Enhanced Networks API
  slug: open-perimeter-81-enhanced-networks-api
- collection_type: open
  name: Harmony SASE Public Application Enhanced Regions API
  slug: open-perimeter-81-enhanced-regions-api
- collection_type: open
  name: Harmony SASE Public Application Enhanced Route Tables API
  slug: open-perimeter-81-enhanced-route-tables-api
- collection_type: open
  name: Harmony SASE Public Application Enhanced Tunnels API
  slug: open-perimeter-81-enhanced-tunnels-api
- collection_type: open
  name: Harmony SASE Public Application Firewall Policy API
  slug: open-perimeter-81-firewall-policy-api
- collection_type: open
  name: Harmony SASE Public Application Gateways API
  slug: open-perimeter-81-gateways-api
- collection_type: open
  name: Harmony SASE Public Application IPSec-Redundant API
  slug: open-perimeter-81-ipsec-redundant-api
- collection_type: open
  name: Harmony SASE Public Application IPSec-Single API
  slug: open-perimeter-81-ipsec-single-api
- collection_type: open
  name: Harmony SASE Public Application Networks API
  slug: open-perimeter-81-networks-api
- collection_type: open
  name: Harmony SASE Public Application Objects Addresses API
  slug: open-perimeter-81-objects-addresses-api
- collection_type: open
  name: Harmony SASE Public Application Objects Services API
  slug: open-perimeter-81-objects-services-api
- collection_type: open
  name: Harmony SASE Public Application OpenVPN API
  slug: open-perimeter-81-openvpn-api
- collection_type: open
  name: Harmony SASE Public Application Regions API
  slug: open-perimeter-81-regions-api
- collection_type: open
  name: Harmony SASE Public Application Route Table API
  slug: open-perimeter-81-route-table-api
- collection_type: open
  name: Harmony SASE Public Application Standard Networks API
  slug: open-perimeter-81-standard-networks-api
- collection_type: open
  name: Harmony SASE Public Application Wireguard API
  slug: open-perimeter-81-wireguard-api
common:
- group: commercial
  href: https://artifacts.apis.io/perimeter-81/plans/perimeter-81-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perimeter-81-plans-pricing.yml
- group: other
  title: Check Point
  type: ParentCompany
  url: https://apis.io/providers/checkpoint/
- group: other
  href: https://artifacts.apis.io/perimeter-81/capabilities/perimeter-81-capability-edges.yml
  title: Perimeter 81 Business Capability Map
  type: CapabilityMap
  url: capabilities/perimeter-81-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perimeter-81/mcp/perimeter-81-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/perimeter-81-mcp.yml
- group: other
  href: https://artifacts.apis.io/perimeter-81/overlays/perimeter-81-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/perimeter-81-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/perimeter-81/security/perimeter-81-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perimeter-81-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perimeter81.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.perimeter81.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://support.perimeter81.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.swaggerhub.com/apis/Check-Point/Harmony-SASE-API
- group: start
  title: ''
  type: GettingStarted
  url: https://support.perimeter81.com/docs/api-getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.perimeter81.com/
- group: company
  title: ''
  type: Blog
  url: https://www.perimeter81.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.perimeter81.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perimeter81.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.perimeter81.com/
- group: design
  href: https://artifacts.apis.io/perimeter-81/lifecycle/perimeter-81-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perimeter-81-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/perimeter-81/llms/perimeter-81-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perimeter-81-llms.txt
- group: agent
  href: https://artifacts.apis.io/perimeter-81/well-known/perimeter-81-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perimeter-81-well-known.yml
- group: agent
  href: https://artifacts.apis.io/perimeter-81/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Perimeter 81 is a cloud-native Secure Access Service Edge (SASE) and Zero Trust Network Access (ZTNA) platform, now part of Check Point as Check Point Harmony SASE following its 2023 acquisition. It lets organizations build and manage secure, software-defined networks that connect a distributed workforce to on-premises resources, cloud infrastructure, and SaaS applications without legacy hardware appliances. The Harmony SASE Public API (v2.3) exposes programmatic control over networks, regions and points-of-presence, gateways, IPSec/WireGuard/OpenVPN tunnels, route tables, firewall policies, and network objects, using a two-step API-key-to-JWT access-token authentication model across US, EU, Australia, and India regional gateways.
image: https://www.perimeter81.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Perimeter 81
nav: Providers
network: true
overview: 'Perimeter 81 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Application API, Enhanced Networks API, Enhanced Regions API, and 14 more. Tagged areas include Company, Cybersecurity, SASE, Zero Trust, and Networking.


  The Perimeter 81 catalog on APIs.io includes 1 Spectral governance ruleset.


  Perimeter 81''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Perimeter 81 Plans Pricing
  plan_count: 0
  slug: perimeter-81-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Perimeter 81 API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: perimeter-81-rules
score:
  band: thin
  composite: 29.7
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
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 57.9
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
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
screenshot: https://apis.io/screenshots/perimeter-81/perimeter-81-2026-09-02T151050.png
security:
- kind: authentication
  name: Perimeter 81 Authentication
  slug: perimeter-81-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Perimeter 81 Domain Security
  slug: perimeter-81-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Define network objects and update a Harmony SASE firewall policy
  slug: perimeter-81-manage-firewall-objects
  url: https://artifacts.apis.io/perimeter-81/skills/perimeter-81-manage-firewall-objects.md
- name: Provision a Harmony SASE enhanced network with a region and IPSec tunnel
  slug: perimeter-81-provision-enhanced-network
  url: https://artifacts.apis.io/perimeter-81/skills/perimeter-81-provision-enhanced-network.md
slug: perimeter-81
tags:
- Company
- Cybersecurity
- SASE
- Zero Trust
- Networking
- VPN
- ZTNA
- Security
- Cloud Security
website: https://www.perimeter81.com/
---
