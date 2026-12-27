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
  title: ''
  type: Security
  url: https://www.gov.uk/help/report-vulnerability
- group: agent
  href: https://artifacts.apis.io/api-gov-uk/well-known/api-gov-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/api-gov-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/api-gov-uk/hosts/api-gov-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-gov-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-gov-uk/vendors/api-gov-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api-gov-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/api-gov-uk/security/api-gov-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/api-gov-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/api-gov-uk/security/api-gov-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-gov-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.api.gov.uk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/co-cddo/api-catalogue
- group: operate
  title: ''
  type: Support
  url: https://github.com/co-cddo/api-catalogue/issues/new/choose
- group: docs
  title: ''
  type: Documentation
  url: https://www.gov.uk/guidance/gds-api-technical-and-data-standards
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.api.gov.uk/accessibility.html
- group: other
  title: ''
  type: Dataset
  url: https://raw.githubusercontent.com/co-cddo/api-catalogue/main/data/catalogue.csv
coverage:
  checked: '2026-11-11'
  detail: www.api.gov.uk is a static directory of other government bodies' APIs generated from a CSV in co-cddo/api-catalogue; it serves no API, contract, llms.txt or security.txt of its own (only a site-search index at /search.json).
  evidence:
  - status: 200
    url: https://www.api.gov.uk/
  - status: 404
    url: https://www.api.gov.uk/openapi.json
  - status: 404
    url: https://www.api.gov.uk/llms.txt
  - status: 404
    url: https://www.api.gov.uk/.well-known/security.txt
  - status: 200
    url: https://raw.githubusercontent.com/co-cddo/api-catalogue/main/data/catalogue.csv
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: The UK Government API Catalogue (www.api.gov.uk) is a directory of central and local government APIs, maintained by the Central Digital and Data Office (CDDO) and the Data Standards Authority. It lists APIs from departments such as Companies House, DVLA, DWP, the Environment Agency and HMRC, grouped by organisation, with links to each API's own documentation. The catalogue is a static site generated from a CSV file (data/catalogue.csv) in the co-cddo/api-catalogue GitHub repository; entries are submitted through GitHub issues. Data is Crown copyright under the Open Government Licence v3.0; it publishes no API of its own.
image: https://www.api.gov.uk/images/govuk-large.png
layout: provider
modified: '2026-11-11'
name: UK Government API Catalogue
nav: Providers
network: true
overview: 'UK Government API Catalogue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, United Kingdom, API Catalog, and API Discovery.


  UK Government API Catalogue''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.3
      score: 17.0
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance: null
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
screenshot: https://apis.io/screenshots/api-gov-uk/api-gov-uk-2026-12-08T192400.png
security:
- kind: domain-security
  name: UK Government API Catalogue Domain Security
  slug: api-gov-uk-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: UK Government API Catalogue Vulnerability Disclosure
  slug: api-gov-uk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: api-gov-uk
tags:
- Company
- Government
- United Kingdom
- API Catalog
- API Discovery
- Directory
- Open Data
website: https://www.api.gov.uk
---
