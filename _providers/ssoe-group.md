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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ssoe-group/well-known/ssoe-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ssoe-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/ssoe-group/hosts/ssoe-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ssoe-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/ssoe-group/vendors/ssoe-group-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ssoe-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ssoe-group/security/ssoe-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ssoe-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ssoe.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ssoe.com/about-us/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.ssoe.com/about-us/leadership/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ssoe.com/expert-articles/external-ssoe-privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.ssoe.com/about-us/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.ssoe.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ssoe-group
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCYpf19xuAawAPLuXYZDU0zA
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ssoegroup/
coverage:
  checked: '2026-12-24'
  detail: SSOE Group is an architecture and engineering firm whose WordPress site www.ssoe.com links no developer portal, API docs or contract, and pre-flight contract discovery on www.ssoe.com, api.ssoe.com and remotelink.ssoe.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.ssoe.com/
  - status: 200
    url: https://www.ssoe.com/about-us/history/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: SSOE Group is an internationally ranked architecture and engineering firm founded in 1948 and headquartered in Toledo, Ohio, with more than 1,100 employees across offices in the U.S., Mexico and India. It provides architecture, engineering, master planning, commissioning and qualification, program and project management, site evaluation, sustainable design, data/fire/security and hazardous materials consulting. The company publishes no public developer API or documentation.
image: https://www.ssoe.com/wp-content/uploads/2018/06/favicon.ico
layout: provider
modified: '2026-12-24'
name: SSOE Group
nav: Providers
network: true
overview: 'SSOE Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Architecture, Engineering, Construction, and Design.


  SSOE Group''s developer surface includes YouTube channel and 12 more developer resources.'
plans:
- name: SSOE Group Plans Pricing
  plan_count: 0
  slug: ssoe-group-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: SSOE Group Rate Limits
  slug: ssoe-group-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SSOE Group Domain Security
  slug: ssoe-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ssoe-group
tags:
- Company
- Architecture
- Engineering
- Construction
- Design
- Consulting
- Project Management
website: https://www.ssoe.com/
---
