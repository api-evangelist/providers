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
api_count: 4
apis:
- description: The CKAN Action API exposes the full Data.gov catalog programmatically. It provides read access to packages (datasets), resources (file/URL distributions), organizations (publishers — federal agencies
  name: Data.gov CKAN Action API
  slug: ckan-action-api
- description: Every U.S. federal executive branch agency is required by the Open Government Data Act of 2018 (and predecessor OMB M-13-13) to publish a public enterprise data inventory as a JSON document at /data.j
  name: Project Open Data (data.json) Catalog API
  slug: project-open-data
- description: The Data.gov harvester service ingests dataset metadata from federal, state, local, and tribal data.json endpoints, CKAN sources, and other CSW/WAF sources on a scheduled cadence and writes records in
  name: Data.gov Harvester (datagov-harvester)
  slug: datajson-harvester
- description: 'Inventory.data.gov is a second CKAN instance (also running CKAN 2.11) used by federal agencies as a publishing inventory before public release on catalog.data.gov. Most actions require authorization, '
  name: Inventory.data.gov CKAN API
  slug: inventory-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.data.gov/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/GSA/catalog.data.gov/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/GSA/catalog.data.gov/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/data-gov/security/data-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-gov-domain-security.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/GSA/data.gov
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GSA
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/GSA/catalog.data.gov
- group: start
  title: ''
  type: Portal
  url: https://data.gov/
- group: other
  title: ''
  type: Catalog
  url: https://catalog.data.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://resources.data.gov/
- group: other
  title: ''
  type: Strategy
  url: https://strategy.data.gov/
- group: company
  title: ''
  type: Blog
  url: https://data.gov/news/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/usdatagov
- group: other
  title: ''
  type: Standards
  url: https://resources.data.gov/resources/dcat-us/
- group: operate
  title: ''
  type: Legislation
  url: https://www.congress.gov/115/plaws/publ435/PLAW-115publ435.pdf
- group: operate
  title: ''
  type: Contact
  url: https://data.gov/contact/
- group: commercial
  title: ''
  type: Privacy
  url: https://data.gov/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.gov/privacy-policy/#data-policy
- group: commercial
  href: https://artifacts.apis.io/data-gov/terms/data-gov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/data-gov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/data-gov/privacy/data-gov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/data-gov-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/data-gov/eligibility/data-gov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/data-gov-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/data-gov/data-license/data-gov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/data-gov-data-license.yml
created: '2026-05-25'
description: Data.gov is the United States federal government's open data catalog, operated by the General Services Administration (GSA) Technology Transformation Services. It indexes over 300,000 datasets, tools, and resources from federal, state, local, and tribal governments, as well as universities and non-profits. The catalog runs on CKAN 2.11 and exposes the standard CKAN Action API at catalog.data.gov/api/3/action for programmatic discovery and retrieval of datasets, organizations, groups, tags, and resources. Data.gov also publishes the federal Project Open Data (POD) schema (data.json) catalog endpoint at /data.json on every federal agency site, which Data.gov harvests into the central catalog. Related properties include inventory.data.gov (publisher-facing CKAN inventory), resources.data.gov (open data policy resources), and the api.data.gov shared API gateway used by 25+ federal agencies for 450+ APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-gov.png
layout: provider
modified: '2026-05-25'
name: Data.gov
nav: Providers
network: true
overview: 'Data.gov is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Open Data, Catalog, CKAN, and Datasets.


  Data.gov''s developer surface includes GitHub presence, developer portal, documentation, engineering blog, privacy policy, and 17 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 13.3
      score: 17.4
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.4
    catalog_earned_first_party: 0.0
    catalog_gap: 74.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-gov/data-gov-2026-06-20T175527.png
security:
- kind: domain-security
  name: Data.gov Domain Security
  slug: data-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: data-gov
tags:
- Government
- Open Data
- Catalog
- CKAN
- Datasets
- Federal
- GSA
- Open Government
- Data Catalog
- Government Data
website: https://www.data.gov/
---
