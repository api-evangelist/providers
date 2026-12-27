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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://bastille.net/
- group: company
  title: ''
  type: Blog
  url: https://bastille.net/blog/
- group: operate
  title: ''
  type: Support
  url: https://bastille.net/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bastille.net/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/bastille-networks/security/bastille-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bastille-networks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bastille-networks/llms/bastille-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bastille-networks-llms.txt
- group: other
  href: https://artifacts.apis.io/bastille-networks/privacy/bastille-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bastille-networks-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bastille.net/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Bastille Networks is a wireless airspace cybersecurity company that detects, localizes, and continuously monitors radio-frequency emitting devices and threats across 50+ wireless protocols including Bluetooth, BLE, Wi-Fi, cellular, and IoT. Its platform delivers real-time inventory of wireless assets, rogue-device and insider-threat detection, and localization down to a 1-3 meter radius, integrating through an API-led architecture with SIEM, SOAR, XDR, and CAASM tooling such as Splunk, ArcSight, and QRadar. Bastille serves Fortune 100 enterprises, government agencies, classified facilities, and data center operators, and is a portfolio company of Bessemer Venture Partners. It exposes integration APIs to enterprise customers but publishes no public developer portal or OpenAPI specification.
image: https://bastille.net/wp-content/uploads/BAST_Logo_Black_Color_L1R1.png
layout: provider
modified: '2026-07-18'
name: Bastille Networks
nav: Providers
network: true
overview: 'Bastille Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Wireless Security, RF Detection, and Wireless Airspace.


  Bastille Networks'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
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
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bastille-networks/bastille-networks-2026-07-25T202431.png
security:
- kind: domain-security
  name: Bastille Networks Domain Security
  slug: bastille-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bastille-networks
tags:
- Company
- Cybersecurity
- Wireless Security
- RF Detection
- Wireless Airspace
- IoT Security
- OT Security
- Threat Detection
website: https://bastille.net/
---
