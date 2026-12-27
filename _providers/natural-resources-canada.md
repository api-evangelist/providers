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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/natural-resources-canada/security/natural-resources-canada-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/natural-resources-canada-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/natural-resources-canada/well-known/natural-resources-canada-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/natural-resources-canada-security.txt
- group: auth
  href: https://artifacts.apis.io/natural-resources-canada/well-known/natural-resources-canada-ressources-naturelles-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/natural-resources-canada-ressources-naturelles-security.txt
- group: auth
  href: https://artifacts.apis.io/natural-resources-canada/well-known/natural-resources-canada-digital-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/natural-resources-canada-digital-security.txt
- group: agent
  href: https://artifacts.apis.io/natural-resources-canada/well-known/natural-resources-canada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/natural-resources-canada-well-known.yml
- group: other
  href: https://artifacts.apis.io/natural-resources-canada/hosts/natural-resources-canada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/natural-resources-canada-hosts.yml
- group: other
  href: https://artifacts.apis.io/natural-resources-canada/vendors/natural-resources-canada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/natural-resources-canada-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://natural-resources.canada.ca/corporate/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canada.ca/en/transparency/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://natural-resources.canada.ca/corporate/plans-performance-reports
- group: company
  title: ''
  type: Newsroom
  url: https://www.canada.ca/en/news/advanced-news-search/news-results.html?typ=newsreleases&dprtmnt=naturalresourcescanada&start=&end=
- group: company
  title: ''
  type: Blog
  url: https://blog.canada.ca/
- group: auth
  href: https://artifacts.apis.io/natural-resources-canada/security/natural-resources-canada-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/natural-resources-canada-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/natural-resources-canada/security/natural-resources-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natural-resources-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://natural-resources.canada.ca/
- group: commercial
  href: https://artifacts.apis.io/natural-resources-canada/terms/natural-resources-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/natural-resources-canada-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/natural-resources-canada/data-license/natural-resources-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/natural-resources-canada-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: The provider's main site returns HTML but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://natural-resources.canada.ca/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Natural Resources Canada (NRCan) is the federal department responsible for the sustainable development, management and use of Canada’s natural resources, including energy, minerals, forests, and water. It provides data, research, tools, and services to support industry, government, and the public in making informed decisions about resource stewardship, environmental protection, and economic growth. NRCan’s digital platforms offer APIs for accessing geospatial data, energy statistics, forest resources, and more, enabling developers to integrate authoritative Canadian resource information into applications and analyses.
layout: provider
modified: '2026-10-13'
name: Natural Resources Canada
nav: Providers
network: true
overview: 'Natural Resources Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Natural Resources, Canada, and Environment.


  Natural Resources Canada''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.3
      score: 17.0
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/natural-resources-canada/natural-resources-canada-2026-11-03T140022.png
security:
- kind: domain-security
  name: Natural Resources Canada Domain Security
  slug: natural-resources-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Natural Resources Canada Vulnerability Disclosure
  slug: natural-resources-canada-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: natural-resources-canada
tags:
- Company
- Government
- Natural Resources
- Canada
- Environment
website: https://natural-resources.canada.ca/
---
