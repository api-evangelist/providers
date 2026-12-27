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
  href: https://artifacts.apis.io/kemper/security/kemper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kemper-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kemperinsurance
- group: company
  title: ''
  type: Website
  url: https://www.kemper.com
- group: company
  title: ''
  type: Blog
  url: https://cloud.kemper.com/en/resources/insurance-insights
created: '2026-03-24'
description: The Kemper family of companies is one of the nation's leading insurers. With approximately $13 billion in assets, Kemper is improving the world of insurance by offering personalized solutions for individuals, families and businesses.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kemper.png
layout: provider
modified: '2026-04-28'
name: Kemper
nav: Providers
network: true
overview: 'Kemper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Auto Insurance, Life Insurance, Financial Services, and Fortune 1000.


  Kemper''s developer surface includes engineering blog and 3 more developer resources.'
press:
- date: ''
  title: 'Kemper Corporation Data Breach: Edelson Lechtzin LLP ...'
  url: https://www.prnewswire.com/news-releases/kemper-corporation-data-breach-edelson-lechtzin-llp-launches-investigation-into-exposure-of-personal-information-302749607.html
- date: ''
  title: Lewis, Kemper E - Institute for Artificial Intelligence and Data ...
  url: https://www.buffalo.edu/ai-data-science/people/ub-affiliated-faculty.host.html/content/authoritative/profiles/lewis-kemper-e.detail.latest-news.html?par_list_start=28
- date: ''
  title: Kemper (KMPR) to Release Earnings on Wednesday
  url: https://www.marketbeat.com/instant-alerts/kemper-kmpr-to-release-earnings-on-wednesday-2026-04-29/
- date: ''
  title: Events & Presentations | Kemper Corporation
  url: https://investors.kemper.com/events-and-presentations/default.aspx
- date: ''
  title: KMPR Kemper Corporation Stock Price & Overview
  url: https://seekingalpha.com/symbol/KMPR
random_paper: 4
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kemper/kemper-2026-06-20T183949.png
security:
- kind: domain-security
  name: Kemper Domain Security
  slug: kemper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kemper
tags:
- Insurance
- Auto Insurance
- Life Insurance
- Financial Services
- Fortune 1000
website: https://www.kemper.com
---
