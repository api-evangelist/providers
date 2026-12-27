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
- group: other
  href: https://artifacts.apis.io/ulsrobotics/hosts/ulsrobotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ulsrobotics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ulsrobotics/security/ulsrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ulsrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ulsrobotics.com/
- group: operate
  title: ''
  type: Support
  url: https://www.ulsrobotics.com/h-col-139.html
- group: company
  title: ''
  type: Blog
  url: https://www.ulsrobotics.com/h-col-105.html
coverage:
  checked: '2026-12-24'
  detail: www.ulsrobotics.com (Fai-hosted marketing site) links no developer portal, docs or API, and probes of www. and api.ulsrobotics.com for OpenAPI/AsyncAPI/GraphQL/MCP found nothing; the only API trace is a device SDK bundled with the BES-Pro/BES-Ultra research exoskeletons, reported by third-party product listings rather than any ULS publication.
  evidence:
  - status: 200
    url: https://www.ulsrobotics.com/
  - status: 200
    url: https://www.ulsrobotics.com/h-col-139.html
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: ULS Robotics (傲鲨智能, legal entity 上海傲鲨智能科技有限公司 / Shanghai ULS Robotics Co., Ltd.) is a Shanghai-based exoskeleton robotics company founded in April 2018 that researches, manufactures and supplies general-purpose wearable exoskeletons and supporting solutions. Its product lines (VIATRIX, FIT-HV Pro, FIT-U Pro, FIT-GS Pro/Ultra, PES-B, PES-U) cover upper-limb, waist, lower-limb and full-body assist for industrial, logistics, rehabilitation and consumer use. The company publishes a marketing website with product, after-sales and media pages; no public developer API or documentation was found on its site.
image: https://12744139.s21i.faiusr.com/4/ABUIABAEGAAgzoXxzwYo-5X-VjCwCTiLAQ.png
layout: provider
modified: '2026-12-24'
name: ULS Robotics
nav: Providers
network: true
overview: 'ULS Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Exoskeletons, Wearable Robotics, and Industrial Automation.


  ULS Robotics'' developer surface includes support, engineering blog, and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ULS Robotics Domain Security
  slug: ulsrobotics-domain-security
  summary_line: TLSv1.2
slug: ulsrobotics
tags:
- Company
- Robotics
- Exoskeletons
- Wearable Robotics
- Industrial Automation
- Hardware
- China
website: https://www.ulsrobotics.com/
---
