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
  title: S&P Global
  type: ParentCompany
  url: https://apis.io/providers/s-and-p-global/
- group: auth
  href: https://artifacts.apis.io/ihs/security/ihs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ihs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ihsmarkit
- group: company
  title: ''
  type: Website
  url: https://www.spglobal.com/
- group: other
  title: ''
  type: Successor
  url: https://www.spglobal.com/market-intelligence/en/
- group: other
  title: ''
  type: Historical
  url: https://en.wikipedia.org/wiki/IHS_Markit
created: '2026-03-24'
description: IHS was a global information and analytics company providing critical insight to customers across industries including aerospace, defense, automotive, chemicals, energy, and financial services. IHS merged with Markit in 2016 to form IHS Markit, which was subsequently acquired by S&P Global in 2022. The legacy ihs.com domain now redirects to S&P Global. No public IHS-branded APIs are tracked here; current API offerings live within S&P Global product lines.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ihs.png
layout: provider
modified: '2026-04-28'
name: IHS
nav: Providers
network: true
overview: IHS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Energy, Financial Services, Information Services, and Legacy.
press:
- date: ''
  title: Indian Health Service to Debut EHR in 2025 Amid New ...
  url: https://govciomedia.com/indian-health-service-to-debut-ehr-in-2025-amid-new-modernization-plan/
- date: ''
  title: Press Releases & Official Announcements
  url: https://isimarkets.com/news/press-releases/
- date: ''
  title: Press Releases & Press Information
  url: https://www.ihs.ac.at/news-and-events/media/press-releases/
- date: ''
  title: 'Artificial intelligence: opportunities and implications for the ...'
  url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7322190/
- date: ''
  title: Health IT-enabled infrastructure helps reduce American ...
  url: https://healthit.gov/blog/electronic-health-and-medical-records/health-itenabled-infrastructure-helps-reduce-american-indian-alaska-natives-health-disparities/
random_paper: 4
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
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
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ihs/ihs-2026-06-20T183228.png
security:
- kind: domain-security
  name: IHS Domain Security
  slug: ihs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ihs
tags:
- Analytics
- Energy
- Financial Services
- Information Services
- Legacy
website: https://www.spglobal.com/
---
