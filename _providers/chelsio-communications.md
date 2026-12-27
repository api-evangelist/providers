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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.chelsio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chelsio.com/documentation/
- group: operate
  title: ''
  type: Support
  url: https://www.chelsio.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.chelsio.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chelsio.com/privacy/
- group: auth
  href: https://artifacts.apis.io/chelsio-communications/security/chelsio-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chelsio-communications-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chelsio-communications/llms/chelsio-communications-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chelsio-communications-llms.txt
- group: other
  href: https://artifacts.apis.io/chelsio-communications/privacy/chelsio-communications-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chelsio-communications-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Chelsio is a fabless Ethernet-adapter and ASIC vendor whose entire developer surface is downloadable drivers and PDF user guides on service.chelsio.com — there is no developer portal, no API, and every spec and .well-known discovery path on www.chelsio.com returns the WordPress 404 page.
  evidence:
  - status: 404
    url: https://www.chelsio.com/openapi.json
  - status: 404
    url: https://www.chelsio.com/.well-known/agent-card.json
  - status: 200
    url: https://www.chelsio.com/documentation/
  - status: 404
    url: https://service.chelsio.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: Chelsio Communications designs and sells high-performance Ethernet network adapters and ASICs — the Terminator (T4/T5/T6/T7) Unified Wire family — for virtualized enterprise datacenters, hyperscale public and private clouds, cluster computing, GPU-accelerated computing and high-frequency trading. Its 1/10/25/40/50/100GbE adapters fully offload TCP, iSCSI, FCoE, iWARP RDMA and NVMe-oF onto a single chip with single firmware, and the sixth-generation T6 ASIC adds integrated cryptography offload for IPsec/TLS/SSL/DTLS. Chelsio distributes Unified Wire driver packages for Linux, Windows, FreeBSD and VMware ESXi plus the Unified Wire Manager management software as downloads from its service portal; it publishes no public developer program, REST API or machine-readable API contract.
image: https://www.chelsio.com/wp-content/themes/chelsio/images/chlogo/chelsio_logo.jpg
layout: provider
modified: '2026-08-09'
name: Chelsio Communications
nav: Providers
network: true
overview: 'Chelsio Communications is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Hardware, Semiconductors, and Ethernet.


  Chelsio Communications'' developer surface includes documentation, support, engineering blog, and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chelsio-communications/chelsio-communications-2026-09-02T145036.png
security:
- kind: domain-security
  name: Chelsio Communications Domain Security
  slug: chelsio-communications-domain-security
  summary_line: DMARC
slug: chelsio-communications
tags:
- Company
- Networking
- Hardware
- Semiconductors
- Ethernet
- Storage
- RDMA
- Data Center
- Drivers
website: https://www.chelsio.com/
---
