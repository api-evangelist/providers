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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/asr-microelectronics/hosts/asr-microelectronics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asr-microelectronics-hosts.yml
- group: build
  href: https://artifacts.apis.io/asr-microelectronics/packages/asr-microelectronics-packages.yml
  title: ''
  type: SDKs
  url: packages/asr-microelectronics-packages.yml
- group: build
  href: https://artifacts.apis.io/asr-microelectronics/packages/asr-microelectronics-packages.yml
  title: ''
  type: Packages
  url: packages/asr-microelectronics-packages.yml
- group: auth
  href: https://artifacts.apis.io/asr-microelectronics/security/asr-microelectronics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asr-microelectronics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asrmicro.com/en
- group: company
  title: ''
  type: About
  url: https://www.asrmicro.com/en/about/about.html
- group: operate
  title: ''
  type: Support
  url: https://www.asrmicro.com/en/about/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.asrmicro.com/en/about/news.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.asrmicro.com/en/service/investor.html
- group: auth
  title: ''
  type: Security
  url: https://www.asrmicro.com/en/goods/psirt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.asrmicro.com/en/goods/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asrmicro.com/en/index/statement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asrmicro.com/en/index/statement/146.html
created: '2026-12-09'
description: 'ASR Microelectronics Co., Ltd. (翱捷科技股份有限公司, ASR, Shanghai STAR Market 688220.SH) is a fabless semiconductor company founded in April 2015 and headquartered in Zhangjiang Hi-tech Park, Shanghai, with R&D and support centers across China and abroad. It designs wireless communication and very-large-scale chips: cellular baseband chips across standards, multi-protocol non-cellular IoT chips, and custom high-speed SoC design and semiconductor IP licensing services. The company publishes product, investor relations, a security center with security bulletins and a vulnerability disclosure policy on its website; no public developer API was found during identity verification.'
image: https://www.asrmicro.com/public/pc/img/logo4.svg
layout: provider
modified: '2026-12-09'
name: ASR Microelectronics
nav: Providers
network: true
overview: 'ASR Microelectronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Chips, Wireless Communications, and Cellular.


  ASR Microelectronics'' developer surface includes support, engineering blog, and 11 more developer resources.'
plans:
- name: ASR Microelectronics Plans Pricing
  plan_count: 0
  slug: asr-microelectronics-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: ASR Microelectronics Rate Limits
  slug: asr-microelectronics-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ASR Microelectronics Domain Security
  slug: asr-microelectronics-domain-security
  summary_line: no transport/DNS hardening detected
slug: asr-microelectronics
tags:
- Company
- Semiconductors
- Chips
- Wireless Communications
- Cellular
- IoT
- SOC
- Semiconductor IP
- China
website: https://www.asrmicro.com/en
---
