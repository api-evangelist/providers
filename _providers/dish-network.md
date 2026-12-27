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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/dish-network/security/dish-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dish-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dish-network/security/dish-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dish-network-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dish-network
- group: company
  title: ''
  type: Website
  url: https://www.dish.com
- group: company
  title: ''
  type: Website
  url: https://about.echostar.com
created: '2026-03-24'
description: DISH Network is a U.S. television provider offering satellite and streaming TV services, as well as wireless services through its Boost Mobile and DISH Wireless brands. DISH is now part of EchoStar following the 2024 merger that brought DISH and Hughes back together under one parent. No public consumer-facing developer APIs are documented; the Boost Mobile and DISH Wireless networks are operated on a 5G Open RAN architecture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dish-network.png
layout: provider
modified: '2026-04-28'
name: DISH Network
nav: Providers
network: true
overview: DISH Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Television, Satellite, Streaming, Wireless, and Fortune 500.
press:
- date: ''
  title: Dish Using IBM AI for 5G Network, ConnectMaine's New ...
  url: https://broadbandbreakfast.com/dish-using-ibm-ai-for-5g-network-connectmaines-new-grants-intuit-buys-mailchimp-stl-hires-former-ericsson-exec/
- date: ''
  title: DISH Sets Data in Motion with Confluent, Unlocking ...
  url: https://www.prnewswire.com/news-releases/dish-sets-data-in-motion-with-confluent-unlocking-the-power-of-the-first-5g-smart-network-301469480.html
- date: ''
  title: DISH Selects ASAPP for its Customer Experience ...
  url: https://www.asapp.com/press/dish-selects-asapp-for-its-customer-experience-performance-cxp-platform
- date: ''
  title: DISH Selects IBM's AI-Powered Automation and Network ...
  url: https://newsroom.ibm.com/2021-09-14-DISH-Selects-IBMs-AI-Powered-Automation-and-Network-Orchestration-Software-and-Services-for-New-Cloud-Native-5G-Network
- date: ''
  title: DISH Selects Palo Alto Networks to Help Secure 5G Network
  url: https://www.paloaltonetworks.com/company/press/2021/dish-selects-palo-alto-networks-to-help-secure-5g-network
random_paper: 7
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dish-network/dish-network-2026-06-20T180047.png
security:
- kind: domain-security
  name: DISH Network Domain Security
  slug: dish-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DISH Network Vulnerability Disclosure
  slug: dish-network-vulnerability-disclosure
  summary_line: Bugcrowd
slug: dish-network
tags:
- Television
- Satellite
- Streaming
- Wireless
- Fortune 500
website: https://www.dish.com
---
