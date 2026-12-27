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
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/voxel/changelog/voxel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voxel-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.voxelai.com/
- group: design
  href: https://artifacts.apis.io/voxel/conformance/voxel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voxel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voxel/well-known/voxel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voxel-well-known.yml
- group: other
  href: https://artifacts.apis.io/voxel/hosts/voxel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voxel-hosts.yml
- group: other
  href: https://artifacts.apis.io/voxel/vendors/voxel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voxel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voxelai.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voxelai.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.voxelai.com/news
- group: start
  title: ''
  type: Login
  url: https://auth.voxelai.com/u/login/identifier?state=hKFo2SB3T1dJSDNaNWJlYWxVTlRGYWt6cXZIWWxMeFZUQTZEVqFur3VuaXZlcnNhbC1sb2dpbqN0aWTZIDdELXZXUHIzOG9XYnRlM3pmeVM4Yi0yeVhyQnU1aC1qo2NpZNkgOEpITmViU0JVNU5DUTBqVzhDeXFMMHlhYzZLSXFNV1E
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.voxelai.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.voxelai.com/blog
- group: auth
  href: https://artifacts.apis.io/voxel/security/voxel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voxel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voxel/security/voxel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voxelai.com
coverage:
  checked: '2026-12-25'
  detail: The provider's website and marketing pages contain no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://www.voxelai.com/release-notes
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Voxel AI provides AI-driven safety and operational efficiency solutions for manufacturing, logistics, and retail sectors. Their platform uses computer vision and sensor data to detect hazards, reduce product loss, and improve workflow throughput. Voxel’s technology helps companies like MSI and Piston Automotive enhance safety culture and operational insight, offering real-time analytics and actionable alerts across facilities.
image: https://cdn.prod.website-files.com/69811de51fc381e0734583ce/69b1b537621b144c4529db93_standard-og.jpg
layout: provider
modified: '2026-12-24'
name: Voxel
nav: Providers
network: true
overview: 'Voxel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Safety, Industrial, and Manufacturing.


  Voxel''s developer surface includes changelog, engineering blog, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voxel Domain Security
  slug: voxel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Voxel Trust Center
  slug: voxel-trust-center
  summary_line: SOC 2
slug: voxel
tags:
- Company
- Artificial Intelligence
- Safety
- Industrial
- Manufacturing
- Logistics
website: https://voxelai.com
---
