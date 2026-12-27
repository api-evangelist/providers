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
  href: https://artifacts.apis.io/pivot-robotics/hosts/pivot-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pivot-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/pivot-robotics/vendors/pivot-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pivot-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pivot-robotics/security/pivot-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pivot-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pivotrobotics.com
- group: company
  title: ''
  type: Blog
  url: https://www.pivotrobotics.com/company/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pivotrobotics.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pivotrobotics.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pivot-robotics
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pivotrobotics.com/privacy/
coverage:
  checked: '2026-12-23'
  detail: Pivot Robotics sells vision-driven grinding and inspection cells through demo requests and sales@pivotrobotics.com; its Next.js site links no docs, developer portal or API, serves no sitemap, robots.txt or llms.txt, and contract discovery on pivotrobotics.com, www.pivotrobotics.com and api.pivotrobotics.com found nothing.
  evidence:
  - status: 200
    url: https://www.pivotrobotics.com/
  - status: 200
    url: https://www.pivotrobotics.com/products/processing/
  - status: 200
    url: https://www.pivotrobotics.com/contact/
  - status: 404
    url: https://www.pivotrobotics.com/llms.txt
  - status: 404
    url: https://www.pivotrobotics.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pivot Robotics is a San Francisco based, Y Combinator backed industrial robotics company that builds vision-driven autonomous cells for part processing (grinding, cutting, sanding, machining and spraying) and part inspection (defect detection and gauging) for metalcasting foundries and aerospace and defense manufacturers. It sells through demos and direct sales and publishes no public developer program or API.
layout: provider
modified: '2026-12-23'
name: Pivot Robotics
nav: Providers
network: true
overview: 'Pivot Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Manufacturing, Industrial Automation, and Computer Vision.


  Pivot Robotics'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pivot Robotics Domain Security
  slug: pivot-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pivot-robotics
tags:
- Company
- Robotics
- Manufacturing
- Industrial Automation
- Computer Vision
- Inspection
website: https://pivotrobotics.com
---
