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
- group: agent
  href: https://artifacts.apis.io/mmbnetworks/llms/mmbnetworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mmbnetworks-llms.txt
- group: other
  href: https://artifacts.apis.io/mmbnetworks/hosts/mmbnetworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mmbnetworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/mmbnetworks/vendors/mmbnetworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mmbnetworks-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://mmbnetworks.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mmbnetworks.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://mmbnetworks.com/insights/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mmbnetworks
- group: auth
  href: https://artifacts.apis.io/mmbnetworks/security/mmbnetworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mmbnetworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mmbnetworks.com
coverage:
  checked: '2026-12-16'
  detail: No public API documentation or machine‑readable contract discovered; only hardware IoT solutions are offered.
  evidence:
  - status: 404
    url: https://api.mmbnetworks.com
  reason: tenant-only
  state: none
created: '2026-12-16'
description: MMB Networks provides end‑to‑end IoT connectivity solutions, offering Zigbee, Bluetooth, Wi‑Fi, Thread modules and gateways. They serve Fortune 500 companies and innovators across energy management, industrial IoT, and smart home sectors, delivering hardware, firmware, certification and cloud services to accelerate product development and deployment. Their Toronto‑based team emphasizes rapid proof‑of‑concept, compliance support, and scalable integration, positioning themselves as a trusted partner for connected‑world technologies.
image: https://mmbnetworks.com/wp-content/uploads/2019/09/cropped-software_rc_header_circle.jpg
layout: provider
modified: '2026-12-16'
name: Mmbnetworks
nav: Providers
network: true
overview: 'Mmbnetworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Connectivity, Zigbee, and Bluetooth.


  Mmbnetworks'' developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mmbnetworks Domain Security
  slug: mmbnetworks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mmbnetworks
tags:
- Company
- IoT
- Connectivity
- Zigbee
- Bluetooth
- Wi-Fi
- Threads
website: https://mmbnetworks.com
---
