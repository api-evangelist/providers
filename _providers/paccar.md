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
- group: auth
  href: https://artifacts.apis.io/paccar/security/paccar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paccar-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PACCAR
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paccar
- group: company
  title: ''
  type: Website
  url: https://www.paccar.com
- group: company
  title: ''
  type: Investor Relations
  url: https://www.paccar.com/about/investor-relations/
- group: company
  title: ''
  type: Newsroom
  url: https://www.paccar.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.paccar.com/careers/
created: '2026-03-21'
description: PACCAR is a global technology leader in the design, manufacture, and customer support of premium light, medium, and heavy-duty trucks under the Kenworth, Peterbilt, and DAF nameplates. PACCAR also designs and manufactures advanced diesel engines, provides financial services and information technology, and distributes truck parts related to its principal business.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paccar.png
layout: provider
modified: '2026-04-28'
name: PACCAR
nav: Providers
network: true
overview: PACCAR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Fortune 500, Manufacturing, and Trucks.
press:
- date: ''
  title: PACCAR Investor Presentation
  url: https://s202.q4cdn.com/173635405/files/doc_financials/2026/q1/1Q26-Investor-Presentation.pdf
- date: ''
  title: PACCAR Achieves Very Good Annual Revenues and Net ...
  url: https://www.nasdaq.com/press-release/paccar-achieves-very-good-annual-revenues-and-net-income-2026-01-27
- date: ''
  title: PACCAR Inc - Investor Relations
  url: https://investors.paccar.com/overview/default.aspx
- date: ''
  title: PACCAR Achieves Very Good Annual Revenues and Net ...
  url: https://www.paccar.com/news/current-news/2026/paccar-achieves-very-good-annual-revenues-and-net-income/
- date: ''
  title: Financial Results
  url: https://investors.paccar.com/financials/quarterly-results/default.aspx
random_paper: 18
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 4.8
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paccar/paccar-2026-10-11T192726.png
security:
- kind: domain-security
  name: PACCAR Domain Security
  slug: paccar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paccar
tags:
- Automotive
- Fortune 500
- Manufacturing
- Trucks
website: https://www.paccar.com
---
