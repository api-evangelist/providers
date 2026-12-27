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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bouffalolab/bouffalo_sdk/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bouffalolab/bouffalo_sdk/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://bouffalolab.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bouffalolab
- group: build
  title: BouffaloSDK (bl_mcu_sdk + bl_iot_sdk)
  type: SourceCode
  url: https://github.com/bouffalolab/bouffalo_sdk
- group: auth
  href: https://artifacts.apis.io/bouffalolab/security/bouffalolab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bouffalolab-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bouffalolab/bouffalolab-skills
created: '2026-07-17'
description: Bouffalo Lab (博流智能) is a fabless chip design company founded in 2016 and headquartered in Nanjing, China, focused on ultra-low-power AIoT (AI + IoT) and edge-computing system chips. Its product line centers on RISC-V based microcontrollers with integrated wireless connectivity — the BL602/BL604 (Wi-Fi 2.4G + BLE 5.0), BL702/BL704/BL706 (Zigbee 3.0 + BLE 5.0), BL606P (quad-mode dual-core Wi-Fi/BT/BLE/Zigbee), and the BL616/BL618 and BL808 families — combining wireless radios, audio/video processing, and on-device AI algorithms. The company ships the open-source BouffaloSDK (a merge of bl_mcu_sdk and bl_iot_sdk) under Apache 2.0 through its public GitHub organization, along with hardware abstraction drivers, Matter/Thread support, and NuttX RTOS ports. Bouffalo Lab is a hardware/firmware provider rather than a web-API provider; it exposes no public HTTP/REST developer API, so the enrichment pipeline captures its developer surface (GitHub SDK org) and domain security posture. It
  is a portfolio company of Qiming Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bouffalolab.png
layout: provider
modified: '2026-07-18'
name: Bouffalo Lab
nav: Providers
network: true
overview: Bouffalo Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, RISC-V, Microcontrollers, and IoT.
random_paper: 29
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    - against: base
      contribution: 3.33
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  open_source:
    applies: true
    score: 40.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bouffalolab/bouffalolab-2026-07-25T203651.png
security:
- kind: domain-security
  name: Bouffalo Lab Domain Security
  slug: bouffalolab-domain-security
  summary_line: TLSv1.3
slug: bouffalolab
tags:
- Company
- Semiconductors
- RISC-V
- Microcontrollers
- IoT
- AIoT
- Wireless
- Wi-Fi
- Bluetooth
- Zigbee
- Edge Computing
- Firmware SDK
website: https://bouffalolab.com
---
