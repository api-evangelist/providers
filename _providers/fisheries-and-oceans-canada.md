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
  href: https://artifacts.apis.io/fisheries-and-oceans-canada/hosts/fisheries-and-oceans-canada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fisheries-and-oceans-canada-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dfo-mpo.gc.ca/terms-avis/terms-conditions-avis-eng.htm
- group: auth
  href: https://artifacts.apis.io/fisheries-and-oceans-canada/security/fisheries-and-oceans-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fisheries-and-oceans-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.charts.gc.ca/
- group: commercial
  href: https://artifacts.apis.io/fisheries-and-oceans-canada/terms/fisheries-and-oceans-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fisheries-and-oceans-canada-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/fisheries-and-oceans-canada/data-license/fisheries-and-oceans-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fisheries-and-oceans-canada-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.charts.gc.ca/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Fisheries and Oceans Canada (DFO) is the federal department responsible for safeguarding Canada’s waters and managing its fisheries and marine resources. It provides scientific research, policy development, and regulatory services to support sustainable use of marine ecosystems, protect fish stocks, and ensure safe, thriving coastal communities. The department offers data, APIs, and tools for marine navigation, fishery statistics, and environmental monitoring, serving stakeholders including industry, researchers, and the public.
layout: provider
modified: '2026-10-23'
name: Fisheries and Oceans Canada
nav: Providers
network: true
overview: Fisheries and Oceans Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Fisheries, Marine, and Environment.
random_paper: 37
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 7.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fisheries-and-oceans-canada/fisheries-and-oceans-canada-2026-11-03T132058.png
security:
- kind: domain-security
  name: Fisheries and Oceans Canada Domain Security
  slug: fisheries-and-oceans-canada-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fisheries-and-oceans-canada
tags:
- Company
- Government
- Fisheries
- Marine
- Environment
website: http://www.charts.gc.ca/
---
