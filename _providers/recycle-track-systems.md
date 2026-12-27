---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: API documentation for Recycle Track Systems, providing waste management services.
  name: Recycle Track Systems API
  slug: recycle-track-systems-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/recycle-track-systems/plans/recycle-track-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recycle-track-systems-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/recycle-track-systems/hosts/recycle-track-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recycle-track-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/recycle-track-systems/vendors/recycle-track-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recycle-track-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rts.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.rts.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rts.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rts.com/pricing-guide-nyc/
- group: company
  title: ''
  type: Newsroom
  url: https://www.rts.com/article-category/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rts.com/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://www.rts.com/blog/
- group: auth
  href: https://artifacts.apis.io/recycle-track-systems/security/recycle-track-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recycle-track-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rts.com
coverage:
  checked: '2026-12-24'
  detail: No OpenAPI or other machine-readable contract was found on the provider's documented API hosts.
  evidence:
  - status: 404
    url: https://api.rts.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Recycle Track Systems (RTS) provides smart, sustainable waste and recycling solutions for businesses, offering on-demand pickups, waste diversion reporting, and sustainability services. Their platform leverages technology to optimize commercial waste management, reduce landfill use, and help companies meet environmental goals through data-driven insights and compliance reporting.
image: https://www.rts.com/wp-content/uploads/2026/03/RTS-Social-Share-Card.png
layout: provider
modified: '2026-12-20'
name: Recycle Track Systems
nav: Providers
network: true
overview: 'Recycle Track Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Waste Management, Sustainability, Logistics, and Technology.


  Recycle Track Systems'' developer surface includes support, pricing, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Recycle Track Systems Plans Pricing
  plan_count: 29
  slug: recycle-track-systems-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recycle Track Systems Domain Security
  slug: recycle-track-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: recycle-track-systems
tags:
- Company
- Waste Management
- Sustainability
- Logistics
- Technology
website: https://www.rts.com
---
