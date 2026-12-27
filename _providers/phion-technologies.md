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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/phion-technologies/llms/phion-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phion-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/phion-technologies/well-known/phion-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phion-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/phion-technologies/hosts/phion-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phion-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/phion-technologies/vendors/phion-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phion-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/phion-technologies/security/phion-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phion-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.phiontech.com/
- group: company
  title: ''
  type: About
  url: https://www.phiontech.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.phiontech.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.phiontech.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webtool.phiontech.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webtool.phiontech.com/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phion-technologies/
created: '2026-12-18'
description: PHION Technologies Corp. is an Oakland, California company developing over-the-air wireless charging that uses infrared light to deliver safe, long-range, contactless power to IoT devices, sensors, robotics and mobile devices without cords, connectors or charging pads. Its platform pairs transmitters with enabled receivers, manages charging according to power consumption, and uses a fault-tolerant safety system that shuts power delivery down faster than the blink of an eye. It scales by adding transmitters rather than making structural changes. No public developer API or documentation is published on its site; the company offers a customer web tool behind a login.
image: https://static.wixstatic.com/media/ea90ad_6005747513774ba3929564a6e341a26d%7Emv2.png/v1/fit/w_2500,h_1330,al_c/ea90ad_6005747513774ba3929564a6e341a26d%7Emv2.png
layout: provider
modified: '2026-12-23'
name: PHION Technologies
nav: Providers
network: true
overview: 'PHION Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wireless Power, Wireless Charging, Infrared, and IoT.


  PHION Technologies'' developer surface includes support, FAQ, and 10 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PHION Technologies Domain Security
  slug: phion-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phion-technologies
tags:
- Company
- Wireless Power
- Wireless Charging
- Infrared
- IoT
- Robotics
- Hardware
- Energy
website: https://www.phiontech.com/
---
