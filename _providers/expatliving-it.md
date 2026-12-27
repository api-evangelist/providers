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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Data API providing Italian municipality, province and region statistics.
  name: Expat Living Italy Data API
  slug: expat-living-italy-data-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/expatliving-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/expatliving-it/conformance/expatliving-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/expatliving-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/expatliving-it/llms/expatliving-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expatliving-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/expatliving-it/well-known/expatliving-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/expatliving-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/expatliving-it/hosts/expatliving-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expatliving-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/expatliving-it/vendors/expatliving-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expatliving-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/expatliving-it/security/expatliving-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expatliving-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expatliving.it/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.expatliving.it/api/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.expatliving.it/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.expatliving.it/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.expatliving.it/about
- group: operate
  title: ''
  type: Support
  url: https://www.expatliving.it/contact
- group: company
  title: ''
  type: Blog
  url: https://www.expatliving.it/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eugeniof77/expatliving-data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.expatliving.it/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.expatliving.it/privacy
created: '2026-11-07'
description: Expat Living Italy provides a data‑backed publication for people relocating to or retiring in Italy. It offers granular, sourced numbers for about 7,900 comuni, 107 provinces and 20 regions, covering costs, taxes, demographics and climate. Each figure includes its source, vintage and extraction date, with missing data marked as null. The site aggregates official data from ISTAT, Eurostat, OECD and other agencies, presenting it in an open, machine‑readable API and interactive articles to help expats make informed decisions about where to live in Italy.
image: https://www.expatliving.it/opengraph-image-12o0cb?a3a3d3acf1e892eb
layout: provider
modified: '2026-11-07'
name: Expat Living Italy
nav: Providers
network: true
overview: 'Expat Living Italy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Expats, Retirement, Open Data, and Italy.


  Expat Living Italy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.3
      score: 16.1
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Expat Living Italy Domain Security
  slug: expatliving-it-domain-security
  summary_line: TLSv1.3 · DMARC
slug: expatliving-it
tags:
- Data
- Expats
- Retirement
- Open Data
- Italy
website: https://expatliving.it/
---
