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
  href: https://artifacts.apis.io/progro-bio/hosts/progro-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/progro-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/progro-bio/vendors/progro-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/progro-bio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.progrobio.com/news
- group: auth
  href: https://artifacts.apis.io/progro-bio/security/progro-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/progro-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.progrobio.com
coverage:
  checked: '2026-12-20'
  detail: ProGro Bio does not offer a public API surface.
  evidence:
  - status: 200
    url: https://www.progrobio.com
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: ProGro Bio is a biotechnology company focused on developing innovative agricultural solutions that enhance crop yields, sustainability, and resilience. Their platform integrates advanced bioengineering, data analytics, and precision farming techniques to help farmers optimize resource use and reduce environmental impact. The company aims to transform modern agriculture through science-driven products and services, supporting growers worldwide in achieving higher productivity while preserving ecosystems.
image: https://cdn.prod.website-files.com/6520e673b2780792633d65bf/656eb80641360d079b8744e4_Photo%20Nov%2021%202023%2C%207%2021%2028%20PM.png
layout: provider
modified: '2026-12-20'
name: ProGro Bio
nav: Providers
network: true
overview: ProGro Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Agriculture, Sustainability, and Precision Agriculture.
random_paper: 24
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProGro Bio Domain Security
  slug: progro-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: progro-bio
tags:
- Company
- Biotechnology
- Agriculture
- Sustainability
- Precision Agriculture
website: https://www.progrobio.com
---
