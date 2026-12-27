---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.helium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helium.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.helium.com/
- group: company
  title: ''
  type: Blog
  url: https://www.helium.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novalabsxyz
- group: other
  href: https://artifacts.apis.io/nova-labs/grpc/nova-labs-iot-config.proto
  title: Helium gRPC/Protobuf service definitions
  type: Protobuf
  url: grpc/nova-labs-iot-config.proto
- group: build
  href: https://artifacts.apis.io/nova-labs/packages/nova-labs-packages.yml
  title: ''
  type: Packages
  url: packages/nova-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/nova-labs/packages/nova-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/nova-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/nova-labs/cli/nova-labs-cli.yml
  title: ''
  type: CLI
  url: cli/nova-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/nova-labs/llms/nova-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nova-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/nova-labs/security/nova-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nova-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nova-labs/well-known/nova-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nova-labs-well-known.yml
created: '2026-07-17'
description: 'Nova Labs, Inc. is the company behind the Helium Network, a decentralized wireless network that replaces traditional carrier infrastructure with community-hosted Hotspots and is coordinated on the Solana blockchain and incentivized with the HNT token. Helium operates two networks: a global LoRaWAN network for low-power IoT devices and a cellular/Wi-Fi offload network for mobile connectivity (Helium Mobile). Nova Labs open-sources the network''s protocol surface as gRPC/Protobuf service definitions (the helium/proto config, router, and proof-of-coverage services) and publishes a set of first-party client libraries, a command-line tool, and Rust crates for cryptography and protobuf types. This profile was surfaced as an a16z portfolio company and enriched from Nova Labs'' public developer surface; much of the legacy Helium IoT REST API tooling is archived following the network''s migration to Solana.'
image: https://avatars.githubusercontent.com/u/102692623?v=4
layout: provider
modified: '2026-07-20'
name: Nova Labs
nav: Providers
network: true
overview: 'Nova Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wireless, IoT, LoRaWAN, and Connectivity.


  Nova Labs'' developer surface includes documentation, engineering blog, CLI, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 20.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nova-labs/nova-labs-2026-08-07T185558.png
security:
- kind: domain-security
  name: Nova Labs Domain Security
  slug: nova-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nova-labs
tags:
- Company
- Wireless
- IoT
- LoRaWAN
- Connectivity
- Blockchain
- DePIN
- gRPC
- Telecommunications
website: https://www.helium.com/
---
