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
api_count: 1
apis:
- description: RETS and RESO Web API access to Rapattoni-hosted MLS listing data for licensed third parties. The developer pages are geo-restricted and were not readable from this pass; no base URL is recorded.
  name: Rapattoni MLS Data Services (RETS / RESO Web API)
  slug: mls-data-services
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/rapattoni/hosts/rapattoni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rapattoni-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rapattoni
- group: auth
  href: https://artifacts.apis.io/rapattoni/security/rapattoni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapattoni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rapattoni.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rapattoni.com/dev/665-dev_change_log_rets
created: '2026-10-13'
description: Rapattoni Corporation is a California-based provider of multiple listing service (MLS), association management, accounting and REALTOR association software for boards and MLSs in the United States. It maintains a developer section on rapattoni.com (/dev/) covering its RETS data service and change log and a RESO Web API section for licensed third-party data access to MLS listing data. The rapattoni.com site geo-blocks non-US traffic and returned 403 to every probe in this pass, so no endpoint, base URL or machine-readable contract could be verified; the record holds only what was observable.
layout: provider
modified: '2026-10-13'
name: Rapattoni
nav: Providers
network: true
overview: 'Rapattoni is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, MLS, RESO Web API, and RETS.


  Rapattoni''s developer surface includes documentation and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.8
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
screenshot: https://apis.io/screenshots/rapattoni/rapattoni-2026-11-03T141925.png
security:
- kind: domain-security
  name: Rapattoni Domain Security
  slug: rapattoni-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rapattoni
tags:
- Company
- Real Estate
- MLS
- RESO Web API
- RETS
- Association Management
website: https://rapattoni.com/
---
