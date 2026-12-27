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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Anonymous GraphQL API over the National Open Data Catalogue: datasets, distributions, publishers, filtered and paginated.'
  name: NKOD GraphQL API
  slug: nkod-graphql
- description: Public SPARQL 1.1 endpoint over the DCAT-AP metadata of the National Open Data Catalogue.
  name: NKOD SPARQL Endpoint
  slug: nkod-sparql
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/open-government-czech-republic/conventions/open-government-czech-republic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/open-government-czech-republic-conventions.yml
- group: other
  href: https://artifacts.apis.io/open-government-czech-republic/hosts/open-government-czech-republic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-government-czech-republic-hosts.yml
- group: auth
  href: https://artifacts.apis.io/open-government-czech-republic/security/open-government-czech-republic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-government-czech-republic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.gov.cz/english/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://data.gov.cz/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/otevrenadata
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/datagov-cz/data.gov.cz
- group: company
  title: ''
  type: Twitter
  url: https://x.com/otevrenadata
created: '2026-05-28'
description: The National Open Data Catalogue (Národní katalog otevřených dat, NKOD) of the Czech Republic at data.gov.cz, operated by the Digital and Information Agency (Digitální a informační agentura, DIA). It harvests DCAT-AP metadata from local catalogues of Czech public bodies and publishes it through a web portal, a public SPARQL endpoint, an anonymous GraphQL API over datasets and distributions, and bulk RDF dumps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-government-czech-republic.png
layout: provider
modified: '2026-11-11'
name: Národní katalog otevřených dat (data.gov.cz)
nav: Providers
network: true
overview: 'Národní katalog otevřených dat (data.gov.cz) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Open Data, Czech Republic, DCAT, and SPARQL.


  Národní katalog otevřených dat (data.gov.cz)''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-government-czech-republic/open-government-czech-republic-2026-06-20T190753.png
security:
- kind: domain-security
  name: Národní katalog otevřených dat (data.gov.cz) Domain Security
  slug: open-government-czech-republic-domain-security
  summary_line: DNSSEC
slug: open-government-czech-republic
tags:
- Government
- Open Data
- Czech Republic
- DCAT
- SPARQL
- GraphQL
- Linked Data
- Public APIs
website: https://data.gov.cz/english/
---
