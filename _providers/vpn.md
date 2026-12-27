---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VPN Agentic Access
  operation_count: 8
  slug: vpn-agentic-access
  summary_line: 8 operations
api_count: 6
apis:
- description: Tailscale provides a REST API for managing tailnets (private mesh networks), devices, users, access control lists, and network configuration. Built on WireGuard, Tailscale enables zero-configuration V
  name: Tailscale API
  slug: tailscale-api
- description: AWS Site-to-Site VPN and AWS Client VPN provide managed VPN solutions on AWS infrastructure. Managed via the AWS EC2 API and AWS CLI for creating virtual private gateways, customer gateways, and VPN c
  name: AWS VPN API
  slug: aws-vpn
- description: Azure VPN Gateway provides managed site-to-site, point-to-site, and VNet-to-VNet VPN connections. Managed via Azure Resource Manager REST API and Azure CLI.
  name: Azure VPN Gateway API
  slug: azure-vpn
- baseURL: https://api.nordvpn.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog API from VPN — 3 operation(s) for catalog.
  name: VPN Catalog API
  slug: vpn-catalog-api
- baseURL: https://api.nordvpn.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Servers API from VPN — 3 operation(s) for servers.
  name: VPN Servers API
  slug: vpn-servers-api
- baseURL: https://api.nordvpn.com/v1
  baseurl_source: declared
  description: The Stats API from VPN — 2 operation(s) for stats.
  name: VPN Stats API
  slug: vpn-stats-api
artifact_total: 20
collections:
- collection_type: open
  name: NordVPN Public Catalog API
  slug: open-vpn-catalog-api
- collection_type: open
  name: NordVPN Public Catalog Servers API
  slug: open-vpn-servers-api
- collection_type: open
  name: NordVPN Public Catalog Stats API
  slug: open-vpn-stats-api
- collection_type: open
  name: NordVPN Public API
  slug: open-vpn
common:
- group: commercial
  href: https://artifacts.apis.io/vpn/plans/vpn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vpn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vpn/rate-limits/vpn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vpn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vpn/finops/vpn-finops.yml
  title: ''
  type: FinOps
  url: finops/vpn-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://nordvpn.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://nordvpn.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/vpn/agentic-access/vpn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vpn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vpn/security/vpn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vpn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vpn/security/vpn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vpn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vpn/security/vpn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vpn-domain-security.yml
- group: docs
  title: VPN Wikipedia Article
  type: Reference
  url: https://en.wikipedia.org/wiki/Virtual_private_network
- group: other
  title: WireGuard Protocol
  type: Standards
  url: https://www.wireguard.com/
- group: other
  title: OpenVPN
  type: Standards
  url: https://openvpn.net/
- group: start
  title: Tailscale
  type: Portal
  url: https://tailscale.com/
- group: company
  title: NordVPN
  type: Website
  url: https://www.nordvpn.com/
- group: company
  title: ProtonVPN
  type: Website
  url: https://protonvpn.com/
- group: other
  title: Gluetun
  type: OpenSource
  url: https://github.com/qdm12/gluetun
- group: other
  href: https://artifacts.apis.io/vpn/compliance/vpn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vpn-compliance.yml
created: '2025'
description: A VPN (Virtual Private Network) creates an encrypted tunnel between a user's device and a remote network, protecting data from interception and masking the user's IP address. VPN technology is widely used for secure remote access to corporate networks, protecting privacy on public Wi-Fi, and bypassing geographic content restrictions. This index documents VPN providers, protocols, and APIs relevant to the VPN technology landscape including NordVPN, OpenVPN, WireGuard, Tailscale, and cloud provider VPN services.
finops:
- has_sources: false
  method: generated
  name: VPN Finops
  primary_unit: request
  service_category: API
  slug: vpn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vpn.png
json_schemas:
- name: VPN Server
  property_count: 11
  slug: vpn-server
jsonld:
- class_count: 0
  name: Vpn Context
  property_count: 7
  slug: vpn-context
layout: provider
modified: '2026-10-06'
name: VPN
nav: Providers
network: true
overview: 'VPN is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Catalog API, Servers API, Stats API, and 3 more. Tagged areas include Encryption, Networking, Privacy, Security, and VPN.


  The VPN catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VPN''s developer surface includes engineering blog, developer portal, and 15 more developer resources.'
plans:
- name: VPN Plans Pricing
  plan_count: 3
  slug: vpn-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: VPN Rate Limits
  slug: vpn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VPN — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vpn-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 32.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 51.0
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 16.7
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/vpn/vpn-2026-06-20T201144.png
security:
- kind: domain-security
  name: VPN Domain Security
  slug: vpn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VPN Vulnerability Disclosure
  slug: vpn-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: VPN Trust Center
  slug: vpn-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: vpn
tags:
- Encryption
- Networking
- Privacy
- Security
- VPN
website: https://www.nordvpn.com/
---
