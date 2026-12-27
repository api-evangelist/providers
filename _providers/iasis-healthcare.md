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
  href: https://artifacts.apis.io/iasis-healthcare/security/iasis-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iasis-healthcare-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iasis-healthcare
- group: company
  title: ''
  type: Website
  url: https://www.steward.org
created: '2025-01-01'
description: IASIS Healthcare was a leading owner and operator of acute care hospitals in growing urban markets in the United States before being acquired by Steward Health Care in 2017. Operations and any legacy developer resources have since been consolidated under Steward Health Care.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iasis-healthcare.png
layout: provider
modified: '2026-04-28'
name: IASIS Healthcare
nav: Providers
network: true
overview: IASIS Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Healthcare, Hospitals, and Legacy.
press:
- date: ''
  title: Steward Health Completes Acquisition Of IASIS Healthcare
  url: https://www.prnewswire.com/news-releases/steward-health-completes-acquisition-of-iasis-healthcare-300528426.html
- date: ''
  title: Medicaid Expansion Helps IASIS' Q2 Revenue Amidst Net ...
  url: https://www.beckershospitalreview.com/finance/medicaid-expansion-helps-iasis-q2-revenue-amidst-net-loss/
- date: ''
  title: For-profit hospital chain Iasis Healthcare backs away from ...
  url: https://medcitynews.com/2017/01/iasis-healthcare-backs-away-ipo/
- date: ''
  title: 'Research Update: IASIS Healthcare Corp. Outlook R'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/9951796
- date: ''
  title: Private Hospital Global Market Report 2023
  url: https://finance.yahoo.com/news/private-hospital-global-market-report-141000773.html
random_paper: 23
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.45
  coverage:
    artifact_dirs: 6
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
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IASIS Healthcare Domain Security
  slug: iasis-healthcare-domain-security
  summary_line: DMARC
slug: iasis-healthcare
tags:
- Acquired
- Healthcare
- Hospitals
- Legacy
website: https://www.steward.org
---
