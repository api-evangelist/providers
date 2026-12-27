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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/securityplatforminc/llms/securityplatforminc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securityplatforminc-llms.txt
- group: other
  href: https://artifacts.apis.io/securityplatforminc/hosts/securityplatforminc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/securityplatforminc-hosts.yml
- group: other
  href: https://artifacts.apis.io/securityplatforminc/vendors/securityplatforminc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/securityplatforminc-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.securityplatform.co.kr/
- group: auth
  href: https://artifacts.apis.io/securityplatforminc/security/securityplatforminc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securityplatforminc-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.securityplatform.co.kr/news
- group: operate
  title: ''
  type: Support
  url: https://www.securityplatform.co.kr/contact
created: '2026-12-21'
description: Security Platform Inc. (시큐리티플랫폼㈜) is a Seoul, South Korea based company that provides hardware-based product security technology for connected devices, from home networks and IoT to smart meters, vehicles and weapon systems. Its AXIO product line includes the AXIO Crypto security cryptographic module, AXIO VPN and AXIO VIEW for home network security, AXIO CAM and AXIO VICS for video security, AXIO eSIM for IoT communication security, AXIO SecureAMI for smart meters and AXIO SecureCAR for automotive security. No public developer API or documentation is published on its website.
image: https://cdn.imweb.me/upload/S20240919850ac1c0a84d4/4c1d71c79c6da.png
layout: provider
modified: '2026-12-24'
name: Security Platform Inc.
nav: Providers
network: true
overview: 'Security Platform Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, IoT Security, Cryptography, and Hardware Security.


  Security Platform Inc.''s developer surface includes engineering blog, support, and 5 more developer resources.'
plans:
- name: Security Platform Inc. Plans Pricing
  plan_count: 0
  slug: securityplatforminc-plans-pricing
random_paper: 31
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Security Platform Inc. Domain Security
  slug: securityplatforminc-domain-security
  summary_line: TLSv1.3
slug: securityplatforminc
tags:
- Company
- Security
- IoT Security
- Cryptography
- Hardware Security
- Home Network
- Automotive Security
- South Korea
website: https://www.securityplatform.co.kr/
---
