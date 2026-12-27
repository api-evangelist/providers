---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: REST + WebSocket / MQTT integration surface exposed by Helium-compatible LoRaWAN Network Servers (e.g. Nova Labs Console) for provisioning IoT devices, managing organizations and labels, configuring i
  name: Helium Console / LoRaWAN Network Server API
  slug: console-lns
- description: Open-source Solana on-chain programs and TypeScript client SDKs powering the Helium DAO, sub-DAOs, HNT / IOT / MOBILE token emissions, hotspot onboarding (HEM), and rewards distribution. Used by integ
  name: Helium Program Library (Solana)
  slug: helium-program-library
- description: Reference Rust command-line wallet for managing Helium accounts, tokens, and hotspot operations on Solana. Used by hotspot operators and integrators.
  name: Helium Wallet CLI (Rust)
  slug: helium-wallet-rs
- description: Canonical protocol buffer definitions for Helium message formats used across packet routing, oracles, and rewards. Required when implementing Helium-compatible services or tooling.
  name: Helium Protobuf Definitions
  slug: proto
- description: Source repository for docs.helium.com, covering the Mobile and IoT networks, tokens, wallets, and network-data resources. Useful as the authoritative pointer to per-vendor Network Server APIs and inte
  name: Helium Documentation Repository
  slug: docs-repo
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/helium-network/plans/helium-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helium-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/helium-network/rate-limits/helium-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helium-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helium-network/finops/helium-network-finops.yml
  title: ''
  type: FinOps
  url: finops/helium-network-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.helium.com/blog
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/helium/helium-program-library/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/helium/helium-program-library/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/helium/helium-program-library/blob/master/SECURITY.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/helium/helium-program-library/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/helium-network/security/helium-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helium-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helium.com/
- group: company
  title: ''
  type: Website
  url: https://www.hellohelium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helium.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/helium
- group: other
  title: ''
  type: Foundation
  url: https://www.helium.foundation/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helium-systems-inc-
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.helium.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/helium-network/terms/helium-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helium-network-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/helium-network/data-license/helium-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helium-network-data-license.yml
created: '2026-05-23'
description: Helium operates two decentralized wireless networks - a global LoRaWAN network for low-power IoT devices and a cellular + Wi-Fi offload network for mobile connectivity (Helium Mobile). The network is settled on the Solana blockchain with HNT, IOT, and MOBILE tokens. Developer surface includes the Helium Console / LoRaWAN Network Server APIs used to onboard devices and stream uplinks, on-chain Solana programs for the Helium DAO and rewards, the open-source Helium-Program-Library and helium-wallet SDKs, and partner-operated Network Servers (e.g. Nova Labs, MeteoScientific).
finops:
- has_sources: false
  method: generated
  name: Helium Network Finops
  primary_unit: ''
  service_category: API
  slug: helium-network-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helium-network.png
layout: provider
modified: '2026-10-06'
name: Helium Network
nav: Providers
network: true
overview: 'Helium Network is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Wireless, IoT, LoRaWAN, 5G, and DePIN.


  Helium Network''s developer surface includes engineering blog, documentation, GitHub presence, and 16 more developer resources.'
plans:
- name: Helium Network Plans Pricing
  plan_count: 1
  slug: helium-network-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Helium Network Rate Limits
  slug: helium-network-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 4.34
      facet: open_source
      score: 60.0
      weight: 0.1
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 60.0
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helium-network/helium-network-2026-06-20T182625.png
security:
- kind: domain-security
  name: Helium Network Domain Security
  slug: helium-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helium-network
tags:
- Wireless
- IoT
- LoRaWAN
- 5G
- DePIN
- Solana
- Cryptocurrency
website: https://www.helium.com/
---
