---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/owens-corning/security/owens-corning-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/owens-corning-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/owens-corning/security/owens-corning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owens-corning-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/owenscorning
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/owens-corning
- group: company
  title: ''
  type: Website
  url: https://www.owenscorning.com
- group: company
  title: ''
  type: About
  url: https://www.owenscorning.com/en-us/corporate
- group: company
  title: ''
  type: Investors
  url: https://investor.owenscorning.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.owenscorning.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.owenscorning.com/en-us/corporate/contact-us
created: '2026-03-21'
description: Owens Corning is a global Fortune 500 building and industrial materials leader committed to building a sustainable future through material innovation, providing roofing, insulation, composite materials, and doors. No public APIs or developer portal have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/owens-corning.png
layout: provider
modified: '2026-04-28'
name: Owens Corning
nav: Providers
network: true
overview: Owens Corning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Building Materials, Manufacturing, Insulation, and Roofing.
press:
- date: ''
  title: Owens Corning Roofing
  url: https://www.facebook.com/OwensCorningRoofing/posts/designed-to-support-todays-evolving-roofing-marketplace-roof-scoutour-newest-owe/1382902023872127/
- date: ''
  title: 2022 Owens Corning Sustainability Report
  url: https://www.owenscorning.com/en-us/corporate/sustainability/docs/2023/2022-Owens-Corning-Sustainability-Report.pdf
- date: ''
  title: OC Stock AI Analysis - Owens Corning
  url: https://danelfin.com/stock/OC
- date: ''
  title: Northstar Enterprise + Defense Expands Leadership in ...
  url: https://www.prnewswire.com/news-releases/northstar-enterprise--defense-expands-leadership-in-modular-data-centers-with-owens-corning-collaboration-and-ai-optimized-edge-infrastructure-302591461.html
- date: ''
  title: Owens Corning, Roof Scout Launch Virtual Sales Tool
  url: https://www.roofingcontractor.com/articles/102170-owens-corning-roof-scout-launch-virtual-sales-tool
random_paper: 33
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owens-corning/owens-corning-2026-06-20T191252.png
security:
- kind: domain-security
  name: Owens Corning Domain Security
  slug: owens-corning-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Owens Corning Vulnerability Disclosure
  slug: owens-corning-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: owens-corning
tags:
- Fortune 500
- Building Materials
- Manufacturing
- Insulation
- Roofing
- Composites
website: https://www.owenscorning.com
---
