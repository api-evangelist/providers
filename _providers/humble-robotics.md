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
  href: https://artifacts.apis.io/humble-robotics/llms/humble-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humble-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/humble-robotics/hosts/humble-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humble-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/humble-robotics/vendors/humble-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humble-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/humble-robotics/security/humble-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humble-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humblerobotics.ai
- group: company
  title: ''
  type: About
  url: https://humblerobotics.ai/company
- group: company
  title: ''
  type: Newsroom
  url: https://humblerobotics.ai/news-hub
- group: company
  title: ''
  type: Careers
  url: https://humblerobotics.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://humblerobotics.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humblerobotics
created: '2026-12-16'
description: Humble Robotics builds the Humble Hauler, a fully autonomous, cabless, all-electric Class 8 vehicle for dock-to-dock freight transport. Its vision-first L4 autonomy stack (the Humble Driver) is built on a reasoning-based vision-language-action foundation model with automotive camera, LIDAR and radar sensor pods, and the company offers full-service freight hauling with 24/7 remote operational support and charging. Surfaced via the API Evangelist harvest backlog (vc-portfolio); no public developer API, documentation or developer portal is published on humblerobotics.ai.
image: https://cdn.prod.website-files.com/69b25c23c8c90dc5d8a7e2b2/69e79bfe153db6e8979772d8_social%20preview%20seo.jpg
layout: provider
modified: '2026-12-16'
name: Humble Robotics
nav: Providers
network: true
overview: Humble Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Autonomous Trucking, Electric Vehicles, and Freight.
plans:
- name: Humble Robotics Plans Pricing
  plan_count: 0
  slug: humble-robotics-plans-pricing
random_paper: 31
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Humble Robotics Domain Security
  slug: humble-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humble-robotics
tags:
- Company
- Autonomous Vehicles
- Autonomous Trucking
- Electric Vehicles
- Freight
- Logistics
- Physical AI
- Robotics
website: https://humblerobotics.ai
---
