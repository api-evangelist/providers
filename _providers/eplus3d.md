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
  href: https://artifacts.apis.io/eplus3d/hosts/eplus3d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eplus3d-hosts.yml
- group: other
  href: https://artifacts.apis.io/eplus3d/vendors/eplus3d-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eplus3d-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.eplus3d.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eplus3d.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.eplus3d.com/blog/
- group: auth
  href: https://artifacts.apis.io/eplus3d/security/eplus3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eplus3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eplus3d.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.eplus3d.com
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Eplus3D provides industrial metal additive manufacturing solutions, offering a portfolio of large‑scale and scalable metal 3D printers such as the Atlas, Forge, and Flex lines. Their systems serve aerospace, automotive, energy, healthcare, and semiconductor industries, delivering high‑precision, high‑volume production with proprietary laser‑based powder bed fusion technology.
layout: provider
modified: '2026-12-01'
name: Eplus3d
nav: Providers
network: true
overview: 'Eplus3d is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Metal 3D Printing, Industrial Solutions, and Aerospace.


  Eplus3d''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eplus3d Domain Security
  slug: eplus3d-domain-security
  summary_line: TLSv1.3
slug: eplus3d
tags:
- Company
- 3D Printing
- Metal 3D Printing
- Industrial Solutions
- Aerospace
website: https://www.eplus3d.com
---
