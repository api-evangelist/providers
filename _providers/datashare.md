---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/datashare/components/datashare-components.yml
  title: ''
  type: Components
  url: components/datashare-components.yml
- group: auth
  href: https://artifacts.apis.io/datashare/authentication/datashare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datashare-authentication.yml
- group: other
  href: https://artifacts.apis.io/datashare/hosts/datashare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datashare-hosts.yml
- group: build
  href: https://artifacts.apis.io/datashare/packages/datashare-packages.yml
  title: ''
  type: SDKs
  url: packages/datashare-packages.yml
- group: build
  href: https://artifacts.apis.io/datashare/packages/datashare-packages.yml
  title: ''
  type: Packages
  url: packages/datashare-packages.yml
- group: company
  title: ''
  type: Website
  url: http://datashare.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datashare-public
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withdatashare/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WithDataShare
coverage:
  checked: '2026-12-15'
  detail: datashare.co and its docs/app/www subdomains do not resolve in DNS, and the only public developer material is the @datashare/react npm package (0.0.13) and the datashare-public/sasspay-demo repo, whose integration needs a customer-issued DATASHARE_PRIVATE_KEY and DATASHARE_ORGANIZATION_ID and which name no API host; no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is published anywhere reachable.
  evidence:
  - status: 0
    url: http://datashare.co/
  - status: 0
    url: https://docs.datashare.co/
  - status: 200
    url: https://github.com/datashare-public/sasspay-demo
  - status: 200
    url: https://registry.npmjs.org/@datashare/react
  reason: customer-only-docs
  state: gated
created: '2026-12-15'
description: DataShare is a Y Combinator (Summer 2023) data-as-a-service startup based in Austin, Texas, founded by Brian Brunner, that lets software companies embed customer-facing charts, dashboards and data exports directly in their own products. It pairs a managed data warehouse with a front-end framework for in-product business intelligence and connects to sources such as PostgreSQL, MySQL and MongoDB. Its website datashare.co did not resolve in DNS when checked on 2026-12-15.
image: https://bookface-images.s3.amazonaws.com/small_logos/a781f87fe1bbe72d69bfd79f2391a43f15cb2f9b.png
layout: provider
modified: '2026-12-15'
name: DataShare
nav: Providers
network: true
overview: 'DataShare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded Analytics, Dashboards, Data Engineering, and Database.


  DataShare''s developer surface includes authentication and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DataShare Authentication
  slug: datashare-authentication
  summary_line: 1 scheme
slug: datashare
tags:
- Company
- Embedded Analytics
- Dashboards
- Data Engineering
- Database
- Business Intelligence
- Data Export
website: http://datashare.co/
---
