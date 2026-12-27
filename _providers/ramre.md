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
- group: company
  title: ''
  type: Blog
  url: https://aoreltd.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://aoreltd.com/news/feed/
- group: auth
  href: https://artifacts.apis.io/ramre/security/ramre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ramre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aoreltd.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aoreltd.com/terms-and-conditions-of-use
created: '2026-07-17'
description: 'Ramre (RamRe) is the brand associated with Ram Reinsurance, now operating as American Overseas Group Limited (AOG) — a Bermuda-based insurance holding company that is tax resident in the United Kingdom. Through its U.S. subsidiaries the group writes non-standard automobile insurance and provides related management services, and it operates as a reinsurer through a subsidiary based in Barbados. The company was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network as a stub for enrichment. An enrichment pass found no public developer program, API, documentation, or SDK surface: this is a financial-services holding company whose public web presence (ramre.com now redirects to aoreltd.com) is corporate and investor-relations oriented, with no machine-readable API artifacts to catalog.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ramre.png
layout: provider
modified: '2026-10-06'
name: Ramre
nav: Providers
network: true
overview: 'Ramre is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Reinsurance, Financial Services, and Auto Insurance.


  Ramre''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - barbados
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ramre/ramre-2026-09-02T152837.png
security:
- kind: domain-security
  name: Ramre Domain Security
  slug: ramre-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ramre
tags:
- Company
- Insurance
- Reinsurance
- Financial Services
- Auto Insurance
- Bermuda
website: https://aoreltd.com/
---
