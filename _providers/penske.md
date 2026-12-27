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
  href: https://artifacts.apis.io/penske/security/penske-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penske-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/penske
- group: company
  title: ''
  type: Website
  url: https://www.penske.com/
created: '2026-05-05'
description: A diversified transportation services conglomerate operating truck leasing, logistics, automotive retail, and professional motorsports across North America. Penske Corporation spans Penske Truck Leasing (full-service leasing, rental, and contract maintenance), Penske Logistics (supply chain management, warehousing, distribution, dedicated contract carriage), Penske Automotive Group (retail automotive dealerships in the US, UK, Germany, Italy, Japan, Australia, and New Zealand), and Team Penske (motorsports). The corporate parent has 73,000+ employees and approximately $43B+ in consolidated revenue. Customer self-service is delivered through web and mobile portals (Penske Fleet Insight, Penske Truck Leasing app, Penske Truck Rental); Penske does not publish a public developer API or partner integration portal. Penske Automotive Group is the publicly traded subsidiary (NYSE - PAG).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/penske.png
layout: provider
modified: '2026-05-09'
name: Penske
nav: Providers
network: true
overview: Penske is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Logistics, Truck Leasing, Automotive, and Fleet Management.
random_paper: 6
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
  coverage:
    artifact_dirs: 3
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
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/penske/penske-2026-06-20T191545.png
security:
- kind: domain-security
  name: Penske Domain Security
  slug: penske-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: penske
tags:
- Transportation
- Logistics
- Truck Leasing
- Automotive
- Fleet Management
- Motorsports
- Supply Chain
- Fortune 1000
website: https://www.penske.com/
---
