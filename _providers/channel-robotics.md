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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/channel-robotics/llms/channel-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/channel-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/channel-robotics/hosts/channel-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/channel-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/channel-robotics/vendors/channel-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/channel-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/channel-robotics/security/channel-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/channel-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://channelrobotics.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://channelrobotics.com/mcp
  - status: 403
    url: https://www.channelrobotics.com/mcp
  - status: 200
    url: https://channelrobotics.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Channel Robotics builds advanced robotic automation solutions for industrial and logistics environments. Leveraging AI-driven perception and modular hardware, they enable flexible, scalable automation that integrates with existing workflows. Their platform offers remote monitoring, real-time analytics, and easy-to-deploy robot cells, helping manufacturers increase efficiency, reduce downtime, and accelerate digital transformation. Backed by True Ventures, they serve enterprises seeking cutting-edge automation technology.
image: https://static.wixstatic.com/media/2075ef_9fff35569fd14bbeaca435959d9873f4~mv2.png/v1/fill/w_260,h_68,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/Channel%20Robotics%20Logo%20Blue.png
layout: provider
modified: '2026-10-24'
name: Channel Robotics
nav: Providers
network: true
overview: Channel Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Artificial Intelligence, and Industrial.
random_paper: 3
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/channel-robotics/channel-robotics-2026-11-03T123835.png
security:
- kind: domain-security
  name: Channel Robotics Domain Security
  slug: channel-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: channel-robotics
tags:
- Company
- Robotics
- Automation
- Artificial Intelligence
- Industrial
website: https://channelrobotics.com
---
