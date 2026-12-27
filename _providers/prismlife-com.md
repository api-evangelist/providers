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
  href: https://artifacts.apis.io/prismlife-com/hosts/prismlife-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prismlife-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prismlife-com/vendors/prismlife-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prismlife-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prismlife-com/security/prismlife-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prismlife-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prismlife.com/
coverage:
  checked: '2026-12-23'
  detail: www.prismlife.com, the S3-hosted corporate site of the former OYO group, carries only brand, investor-relations and governance pages with no developer, docs or API links; api.prismlife.com does not resolve and llms.txt, robots.txt and security.txt all 404.
  evidence:
  - status: 200
    url: https://www.prismlife.com/
  - status: 200
    url: https://www.prismlife.com/investor-relations
  - status: 404
    url: https://www.prismlife.com/llms.txt
  - status: 403
    url: https://www.prismlife.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PRISM is the India-headquartered, publicly listed tech-hospitality group formerly known as OYO (legal entity Oravel Stays Limited), backed by SoftBank Vision Fund. It operates a spectrum of hotel, extended-stay, vacation-home, coworking and wedding-venue brands including OYO, Motel 6, Studio 6, Sunday, Palette, Townhouse, Belvilla, DanCenter, Traum, Innov8 and Weddingz.in. Its corporate site publishes investor relations and brand information but no public API or developer program; OYO brand surfaces are profiled separately.
image: https://www.prismlife.com/img/apple-touch-icon.webp
layout: provider
modified: '2026-12-23'
name: PRISM
nav: Providers
network: true
overview: PRISM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Vacation Rentals, Extended Stays, Co-Working, and Wedding Venues.
plans:
- name: PRISM Plans Pricing
  plan_count: 0
  slug: prismlife-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: PRISM Rate Limits
  slug: prismlife-com-rate-limits
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PRISM Domain Security
  slug: prismlife-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prismlife-com
tags:
- Hospitality
- Vacation Rentals
- Extended Stays
- Co-Working
- Wedding Venues
- Corporate Travel
- India
website: https://www.prismlife.com/
---
