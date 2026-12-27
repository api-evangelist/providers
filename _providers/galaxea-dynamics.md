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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Galaxea Dynamics providing access to product and robotics data.
  name: Galaxea Dynamics API
  slug: galaxea-dynamics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/galaxea-dynamics/llms/galaxea-dynamics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galaxea-dynamics-llms.txt
- group: agent
  href: https://artifacts.apis.io/galaxea-dynamics/well-known/galaxea-dynamics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/galaxea-dynamics-well-known.yml
- group: other
  href: https://artifacts.apis.io/galaxea-dynamics/hosts/galaxea-dynamics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galaxea-dynamics-hosts.yml
- group: other
  href: https://artifacts.apis.io/galaxea-dynamics/vendors/galaxea-dynamics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galaxea-dynamics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galaxea-dynamics.com/policies/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galaxea-dynamics.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/userguide-galaxea
- group: docs
  title: ''
  type: Documentation
  url: https://docs.galaxea-dynamics.com/
- group: auth
  href: https://artifacts.apis.io/galaxea-dynamics/security/galaxea-dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galaxea-dynamics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://galaxea-dynamics.com
created: '2026-12-13'
description: Galaxea Dynamics provides advanced robotic arm and embodied AI solutions, offering a range of products such as the Galaxea LEMO A1Z, humanoid robots, and specialized accessories. Their platform supports developers through a comprehensive documentation hub, developer blog, and Discord community for early access. Targeting industries from robotics research to commercial automation, Galaxea Dynamics emphasizes high‑precision, low‑latency teleoperation and AI‑driven capabilities across its product lineup.
image: http://galaxea-dynamics.com/cdn/shop/files/Leading_Robotic_Arm_Embodied_AI_Solutions_Galaxea_Dynamics.jpg?v=1793703895
layout: provider
modified: '2026-12-13'
name: Galaxea Dynamics
nav: Providers
network: true
overview: 'Galaxea Dynamics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Automation, and Hardware.


  Galaxea Dynamics'' developer surface includes documentation and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Galaxea Dynamics Domain Security
  slug: galaxea-dynamics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: galaxea-dynamics
tags:
- Company
- Robotics
- Artificial Intelligence
- Automation
- Hardware
website: https://galaxea-dynamics.com
---
