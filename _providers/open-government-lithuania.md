---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only public open data access (getall, getone, search, changes) over get.data.gov.lt; no authorization required for open data.
  name: Universal API (UAPI) - read
  slug: open-government-lithuania
- description: Data-provider write surface (insert, upsert, update, patch, delete, wipe) on put.data.gov.lt, authorized with OAuth 2.0 client credentials via /auth/token.
  name: Universal API (UAPI) - write
  slug: uapi-write
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/open-government-lithuania/conventions/open-government-lithuania-conventions.yml
  title: ''
  type: Conventions
  url: conventions/open-government-lithuania-conventions.yml
- group: start
  href: https://artifacts.apis.io/open-government-lithuania/sandbox/open-government-lithuania-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/open-government-lithuania-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/open-government-lithuania/authentication/open-government-lithuania-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-government-lithuania-authentication.yml
- group: auth
  href: https://artifacts.apis.io/open-government-lithuania/scopes/open-government-lithuania-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/open-government-lithuania-scopes.yml
- group: design
  href: https://artifacts.apis.io/open-government-lithuania/lifecycle/open-government-lithuania-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/open-government-lithuania-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/open-government-lithuania/hosts/open-government-lithuania-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-government-lithuania-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-government-lithuania/vendors/open-government-lithuania-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-government-lithuania-vendors.yml
- group: build
  href: https://artifacts.apis.io/open-government-lithuania/packages/open-government-lithuania-packages.yml
  title: ''
  type: SDKs
  url: packages/open-government-lithuania-packages.yml
- group: build
  href: https://artifacts.apis.io/open-government-lithuania/packages/open-government-lithuania-packages.yml
  title: ''
  type: Packages
  url: packages/open-government-lithuania-packages.yml
- group: company
  title: ''
  type: Website
  url: https://data.gov.lt/
- group: auth
  href: https://artifacts.apis.io/open-government-lithuania/security/open-government-lithuania-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-government-lithuania-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: ''
  type: Documentation
  url: https://atviriduomenys.readthedocs.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://atviriduomenys.readthedocs.io/latest/api/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atviriduomenys
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/atviriduomenys/spinta
created: '2026-05-28'
description: data.gov.lt is Lithuania's national open data portal (Lietuvos atvirų duomenų portalas). Its Universal API (UAPI), served by the open-source Spinta framework, exposes published datasets read-only and anonymously at get.data.gov.lt, while data providers write to put.data.gov.lt using OAuth 2.0 client credentials; test environments exist at get-test and put-test.data.gov.lt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-government-lithuania.png
layout: provider
modified: '2026-11-11'
name: Lithuanian Open Data Portal (data.gov.lt)
nav: Providers
network: true
overview: 'Lithuanian Open Data Portal (data.gov.lt) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Datasets, Government, Lithuania, Open Data, and Public APIs.


  Lithuanian Open Data Portal (data.gov.lt)''s developer surface includes sandbox, authentication, documentation, API reference, and 12 more developer resources.'
random_paper: 16
scopes:
- name: Lithuanian Open Data Portal (data.gov.lt) Scopes
  scope_count: 11
  slug: open-government-lithuania-scopes
  summary_line: 11 scopes
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.3
      score: 15.9
      weight: 0.15
    base: 15.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-government-lithuania/open-government-lithuania-2026-06-20T190804.png
security:
- kind: authentication
  name: Lithuanian Open Data Portal (data.gov.lt) Authentication
  slug: open-government-lithuania-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lithuanian Open Data Portal (data.gov.lt) Domain Security
  slug: open-government-lithuania-domain-security
  summary_line: TLSv1.3 · HSTS
slug: open-government-lithuania
tags:
- Datasets
- Government
- Lithuania
- Open Data
- Public APIs
- Public Sector
- UAPI
website: https://data.gov.lt/
---
