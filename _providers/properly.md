---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://properly.ca/'', ''status'': 301, ''note'': ''declared website redirects to https://www.pine.ca/homes/ — a different registrable domain (properly.ca -> pine.ca), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/properly/hosts/properly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/properly-hosts.yml
- group: other
  href: https://artifacts.apis.io/properly/vendors/properly-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/properly-vendors.yml
- group: auth
  href: https://artifacts.apis.io/properly/security/properly-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/properly-domain-security.yml
- group: design
  href: https://artifacts.apis.io/properly/lifecycle/properly-lifecycle.yml
  title: Company and API lifecycle
  type: Lifecycle
  url: lifecycle/properly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/properly/conformance/properly-conformance.yml
  title: llms.txt
  type: Conformance
  url: conformance/properly-conformance.yml
- group: company
  title: Properly (redirects)
  type: Website
  url: https://properly.ca/
- group: company
  title: Pine Real Estate
  type: Website
  url: https://www.pine.ca/real-estate
- group: company
  title: ''
  type: Blog
  url: https://www.pine.ca/resources
coverage:
  checked: '2026-12-23'
  detail: Properly is a real‑estate brokerage with no public API program.
  evidence:
  - status: 301
    url: https://properly.ca/
  reason: not-a-software-company
  state: none
created: '2026-07-26'
description: 'Properly was a Toronto-based Canadian digital real estate brokerage founded in 2018 that began as one of the country''s only iBuyers — making algorithmic cash offers on Calgary homes — before pivoting to Sale Assurance, a guaranteed-purchase backstop that let a seller buy their next home before selling the current one, wrapped around an online listing search and a machine-generated home valuation. It sat in the challenger layer of the Canadian value chain alongside HouseSigma, Wahi, and Zolo, competing on visibility into listing data controlled by CREA, the national cooperative that operates REALTOR.ca and the Data Distribution Facility (DDF) syndicating member boards'' listings, in a market where land registration is provincially privatised and the public record is itself a commercial product. Properly was acquired by Pine Canada Financial Corporation in October 2023 and the brand has since been absorbed: properly.ca and www.properly.ca now answer HTTP 301 from an Amazon S3
  and CloudFront redirect bucket to www.pine.ca, and the word "Properly" no longer appears anywhere on the surviving Pine real estate pages. Its API posture is closed and, as of this profile, non-existent. No developer portal, no API program page, no partner or data licensing page, and no published terms of API use were found. The developer., developers., api., docs., app., and blog. subdomains of properly.ca do not resolve in DNS, and every contract path probed — /openapi.json, /swagger.json, /api-docs, /$metadata, /odata — redirects into a Pine 404. The successor host api.pine.ca resolves to an AWS API Gateway that answers every path with HTTP 403 MissingAuthenticationTokenException: a private first-party backend, not a developer product. RESO is absent, which is the honest Canadian answer — Properly and Pine appear nowhere on RESO''s own Canadian membership roster, and no Web API or Data Dictionary certification, OData $metadata document, or Universal Property Identifier usage was observed.
  No open, unlicensed dataset is published. The underlying listings reach the platform through licensed channels — CREA MLS trademark attribution appears in the site footer and listing media is served from cdn.repliers.io, the CDN of the licensed MLS data vendor Repliers, whose own developer guide names "Pine (formerly Properly)" as a customer — which is a brokerage and vendor licensing posture, not anything a third-party developer can sign up for.'
image: https://d2kb91gpwq1s22.cloudfront.net/metadata/pine.webp
layout: provider
modified: '2026-07-26'
name: Properly
nav: Providers
network: true
overview: 'Properly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Canada, Property Listings, MLS, and Valuation.


  Properly''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/properly/properly-2026-10-11T112851.png
security:
- kind: domain-security
  name: Properly Domain Security
  slug: properly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: properly
tags:
- Real Estate
- Canada
- Property Listings
- MLS
- Valuation
- AVM
- PropTech
- Mortgage
website: https://properly.ca/
---
