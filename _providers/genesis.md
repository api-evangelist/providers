---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Federal Statistical Office Germany
  name: GENESIS
  slug: genesis
- baseURL: https://genesis.destatis.de/genesisWS
  baseurl_source: declared
  description: The catalogue API from GENESIS — 20 operation(s) for catalogue.
  name: GENESIS Catalogue API
  slug: genesis-catalogue-api
- baseURL: https://genesis.destatis.de/genesisWS
  baseurl_source: declared
  description: The data API from GENESIS — 14 operation(s) for data.
  name: GENESIS Data API
  slug: genesis-data-api
- baseURL: https://genesis.destatis.de/genesisWS
  baseurl_source: declared
  description: The find API from GENESIS — 1 operation(s) for find.
  name: GENESIS Find API
  slug: genesis-find-api
- baseURL: https://genesis.destatis.de/genesisWS
  baseurl_source: declared
  description: The helloworld API from GENESIS — 2 operation(s) for helloworld.
  name: GENESIS Helloworld API
  slug: genesis-helloworld-api
- baseURL: https://genesis.destatis.de/genesisWS
  baseurl_source: declared
  description: The metadata API from GENESIS — 6 operation(s) for metadata.
  name: GENESIS Metadata API
  slug: genesis-metadata-api
- baseURL: https://genesis.destatis.de/genesisWS
  baseurl_source: declared
  description: The profile API from GENESIS — 2 operation(s) for profile.
  name: GENESIS Profile API
  slug: genesis-profile-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/genesis/capabilities/genesis-capability-edges.yml
  title: GENESIS Business Capability Map
  type: CapabilityMap
  url: capabilities/genesis-capability-edges.yml
- group: start
  title: ''
  type: SignUp
  url: https://genesis.destatis.de/datenbank/online#modal=register
- group: auth
  href: https://artifacts.apis.io/genesis/authentication/genesis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genesis-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://genesis.destatis.de/datenbank/online/docs/GENESIS-Webservices_Introduction.pdf
- group: docs
  title: ''
  type: APIReference
  url: https://genesis.destatis.de/genesisWS/swagger-ui/index.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.destatis.de/EN/Press/_node.html
- group: auth
  href: https://artifacts.apis.io/genesis/security/genesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.destatis.de/EN/Service/OpenData/api-webservice.html
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Federal Statistical Office Germany
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genesis.png
layout: provider
modified: '2026-05-28'
name: GENESIS
nav: Providers
network: true
overview: 'GENESIS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalogue API, Data API, Find API, and 4 more. Tagged areas include Open Data and Public APIs.


  GENESIS''s developer surface includes signup flow, authentication, documentation, API reference, and 5 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 13.3
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 42.6
    developer_ergonomics: 27.9
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genesis/genesis-2026-06-20T181732.png
security:
- kind: authentication
  name: GENESIS Authentication
  slug: genesis-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GENESIS Domain Security
  slug: genesis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: genesis
tags:
- Open Data
- Public APIs
website: https://www.destatis.de/EN/Service/OpenData/api-webservice.html
---
