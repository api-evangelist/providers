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
  href: https://artifacts.apis.io/2crsi/hosts/2crsi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/2crsi-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/2crsi
- group: auth
  href: https://artifacts.apis.io/2crsi/security/2crsi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2crsi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://2crsi.com/
- group: company
  title: ''
  type: Newsroom
  url: https://2crsi.com/media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://2crsi.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.2crsi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://2crsi.com/terms-of-use
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.2crsi.com/
coverage:
  checked: '2026-11-24'
  detail: 2CRSi is a server hardware manufacturer whose site (2crsi.com) links no developer docs, API reference or llms.txt; its support.2crsi.com IT documentation requires a login, and an unadvertised /mcp route on the investors.2crsi.com IR site answers 405 to GET and 401 to POST with no documentation naming it.
  evidence:
  - status: 200
    url: https://2crsi.com/
  - status: 404
    url: https://2crsi.com/llms.txt
  - status: 200
    url: https://support.2crsi.com/
  - status: 405
    url: https://investors.2crsi.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: 2CRSi is a French designer and manufacturer of high-performance servers, headquartered in Strasbourg, building rackmount, GPU/AI, high-density and rugged servers, workstations, rack and cluster solutions, air, direct-liquid and immersion cooling, plus cloud, edge, hosted and HPC managed services. Surfaced via the apidays Paris 2026 harvest; its site publishes no public developer program or API documentation.
image: https://2crsi.com/Images_site_web_Odoo/Landings/DLC/octorack3.jpg
layout: provider
modified: '2026-11-24'
name: 2CRSi
nav: Providers
network: true
overview: '2CRSi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Servers, Hardware, High Performance Computing, and Data Center.


  2CRSi''s developer surface includes support and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/2crsi/2crsi-2026-12-08T090444.png
security:
- kind: domain-security
  name: 2CRSi Domain Security
  slug: 2crsi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: 2crsi
tags:
- Company
- Servers
- Hardware
- High Performance Computing
- Data Center
- Cooling
- Cloud Computing
website: https://2crsi.com/
---
